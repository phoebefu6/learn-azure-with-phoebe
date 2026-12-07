"""Python reference for assets/azure-fabric-cu.js: the Fabric capacity smoothing and throttling
simulator. Must reproduce every ladder number exactly (compare-canon.py).

Documented rules used (Microsoft Learn, "Understand capacity throttling and smoothing", updated
2026-11-20, and "Capacity Metrics app compute page", read 2026-12-07):
- Timepoints are 30 seconds; 2,880 in 24 hours. A capacity of F<n> provides n CUs, so n x 30
  CU-seconds per timepoint.
- Interactive operations are smoothed over a minimum of 5 minutes (up to 64 minutes for large ones:
  NOT modelled, we always use the 5-minute minimum = 10 timepoints); background operations over 24 hours.
- Overage carries forward; unused capacity in a later timepoint burns it down.
- Stages by future usage already consumed: <= 10 minutes overage protection; 10 to 60 minutes
  interactive delay (20 seconds at submission); 60 minutes to 24 hours interactive rejection;
  over 24 hours background rejection. We read "usage" the way the metrics app charts it: carryforward
  plus smoothed usage already scheduled into the next 10 minutes / 60 minutes / 24 hours, divided by
  the capacity of that window; above 100% the stage applies.
- Throttling only affects operations submitted after it starts (in-flight work completes).
Modelled, and labelled on the widget: the workload (constructed), the 5-minute interactive window,
and that a delayed interactive operation still runs in the same timepoint.
Usage: python3 cu_ref.py [--json]"""
import json, os, sys

H = os.path.dirname(os.path.abspath(__file__))
W10, W60, W24 = 20, 120, 2880


class Bit:
    """Range add / range sum over integer arrays (two Fenwick trees). Exact integer arithmetic."""

    def __init__(self, n):
        self.n = n
        self.a = [0] * (n + 2)
        self.b = [0] * (n + 2)

    def _add(self, t, i, v):
        i += 1
        while i <= self.n + 1:
            t[i] += v
            i += i & -i

    def _sum(self, t, i):
        s = 0
        i += 1
        while i > 0:
            s += t[i]
            i -= i & -i
        return s

    def range_add(self, l, r, v):  # inclusive
        self._add(self.a, l, v)
        self._add(self.a, r + 1, -v)
        self._add(self.b, l, v * (l - 1))
        self._add(self.b, r + 1, -v * r)

    def prefix(self, i):
        if i < 0:
            return 0
        return self._sum(self.a, i) * i - self._sum(self.b, i)

    def range_sum(self, l, r):
        return self.prefix(r) - self.prefix(l - 1)


def ops_for(D, ws_set, month_end, smooth=True):
    """Every operation across the simulated days, sorted by start timepoint: (start, kind, cus, name)."""
    T, out = D["timepoints_per_day"], []
    for d in range(D["days"]):
        off = d * T
        for b in D["background"]:
            if D["workspaces"].index(b["ws"]) in ws_set:
                out.append((off + b["start"], 1, b["cus"], b["name"]))
        for t, c10, w in D["interactive"]:
            if w in ws_set:
                out.append((off + t, 0, c10 * 10, "report query"))
    me = D["month_end"]
    if month_end and D["workspaces"].index(me["ws"]) in ws_set:
        out.append(((D["report_day"] - 1) * T + me["start"], 1, me["cus"], me["name"]))
    out.sort(key=lambda o: (o[0], o[1]))
    return out


def simulate(D, sku, ws_set, month_end, smooth=True):
    T, days = D["timepoints_per_day"], D["days"]
    N = T * days
    C = sku * 30
    bit = Bit(N + W24 + 5)
    ops = ops_for(D, ws_set, month_end)
    rs, re_ = (D["report_day"] - 1) * T, D["report_day"] * T
    stage_tp = [0, 0, 0, 0]
    prot_tp = 0
    delayed = rej_i = rej_b = 0
    carry = 0
    peak = 0
    over_tp = 0
    k = 0
    for t in range(N):
        fut10 = carry + bit.range_sum(t, t + W10 - 1)
        fut60 = carry + bit.range_sum(t, t + W60 - 1)
        fut24 = carry + bit.range_sum(t, t + W24 - 1)
        if fut24 > C * W24:
            st = 3
        elif fut60 > C * W60:
            st = 2
        elif fut10 > C * W10:
            st = 1
        else:
            st = 0
        inrep = rs <= t < re_
        if inrep:
            stage_tp[st] += 1
            if st == 0 and carry > 0:
                prot_tp += 1
        while k < len(ops) and ops[k][0] == t:
            start, kind, cus, name = ops[k]
            k += 1
            if kind == 0:
                if st >= 2:
                    if inrep:
                        rej_i += 1
                    continue
                if st == 1 and inrep:
                    delayed += 1
                span = W10 if smooth else 1
            else:
                if st == 3:
                    if inrep:
                        rej_b += 1
                    continue
                span = W24 if smooth else 1
            bit.range_add(t, t + span - 1, cus // span)
        load = bit.range_sum(t, t)
        carry = max(0, carry + load - C)
        if inrep:
            pct = (load * 1000) // C  # tenths of a percent, integer
            if pct > peak:
                peak = pct
            if load > C:
                over_tp += 1
    return {
        "sku": sku, "max_stage": max([i for i in range(4) if stage_tp[i] > 0] or [0]),
        "minutes": [n // 2 if n % 2 == 0 else n / 2 for n in stage_tp], "stage_tp": stage_tp,
        "protection_tp": prot_tp, "delayed": delayed, "rejected_interactive": rej_i, "rejected_background": rej_b,
        "peak_pct10": peak, "over_tp": over_tp, "carry_end": carry,
    }


def ladder(D, smooth=True):
    out = []
    for r in D["rungs"]:
        caps = [dict(name=c["name"], **simulate(D, c["sku"], set(c["ws"]), r["monthEnd"], smooth)) for c in r["capacities"]]
        cents = round(D["price"]["usd_per_cu_hour"] * 100)
        cu = sum(c["sku"] for c in r["capacities"])
        month = sum(c["sku"] * cents * c.get("hours", D["hours_per_month"]) for c in r["capacities"])
        out.append({
            "id": r["id"], "label": r["label"], "cu": cu, "max_stage": max(c["max_stage"] for c in caps),
            "usd_hour_cents": cu * cents, "usd_month_cents": month, "caps": caps,
        })
    return out


def load():
    return json.load(open(os.path.join(H, "fabric-workload.json")))


STAGES = ["none", "interactive delay", "interactive rejection", "background rejection"]

if __name__ == "__main__":
    D = load()
    L = ladder(D)
    U = ladder(D, smooth=False)
    if "--json" in sys.argv:
        print(json.dumps({"smoothed": L, "unsmoothed": U}, indent=1))
    else:
        for tag, lad in (("smoothed", L), ("UNSMOOTHED (anti-lever)", U)):
            print("==", tag)
            for r in lad:
                print(r["id"], "CU", r["cu"], "usd/h", r["usd_hour_cents"] / 100, "usd/month", r["usd_month_cents"] / 100, "max stage:", STAGES[r["max_stage"]])
                for c in r["caps"]:
                    print("   ", c["name"], "F%d" % c["sku"], "min per stage", c["minutes"], "protection tp", c["protection_tp"], "delayed", c["delayed"],
                          "rej int", c["rejected_interactive"], "rej bg", c["rejected_background"],
                          "peak%", c["peak_pct10"] / 10, "over tp", c["over_tp"], "carry@24h", c["carry_end"])
