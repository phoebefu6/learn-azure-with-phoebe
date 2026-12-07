/* learn-azure-with-phoebe - Fabric capacity smoothing and throttling simulator (AzureFabricCu).
   Rules from Microsoft Learn "Understand capacity throttling and smoothing" (updated 2026-11-20) and
   "Capacity Metrics app compute page", read 2026-12-07: 30-second timepoints (2,880 a day); F<n> gives
   n CUs = n x 30 CU-seconds per timepoint; interactive operations smoothed over a minimum of 5 minutes
   (the up-to-64-minute stretch for large operations is NOT modelled), background over 24 hours;
   overage carries forward and idle capacity burns it down; stages by future usage already consumed:
   10 minutes overage protection, then interactive delay (20 s), over 60 minutes interactive rejection,
   over 24 hours background rejection. Only operations submitted after throttling starts are affected.
   Integer CU-seconds throughout; Python reference materials/cu_ref.py must match every number. */
(function (root) {
  "use strict";
  var W10 = 20, W60 = 120, W24 = 2880;

  function Bit(n) {
    this.n = n;
    this.a = new Float64Array(n + 2);
    this.b = new Float64Array(n + 2);
  }
  Bit.prototype._add = function (t, i, v) { i += 1; while (i <= this.n + 1) { t[i] += v; i += i & -i; } };
  Bit.prototype._sum = function (t, i) { var s = 0; i += 1; while (i > 0) { s += t[i]; i -= i & -i; } return s; };
  Bit.prototype.rangeAdd = function (l, r, v) {
    this._add(this.a, l, v); this._add(this.a, r + 1, -v);
    this._add(this.b, l, v * (l - 1)); this._add(this.b, r + 1, -v * r);
  };
  Bit.prototype.prefix = function (i) { if (i < 0) return 0; return this._sum(this.a, i) * i - this._sum(this.b, i); };
  Bit.prototype.rangeSum = function (l, r) { return this.prefix(r) - this.prefix(l - 1); };

  function opsFor(D, wsSet, monthEnd) {
    var T = D.timepoints_per_day, out = [], d, i;
    for (d = 0; d < D.days; d++) {
      var off = d * T;
      for (i = 0; i < D.background.length; i++) {
        var b = D.background[i];
        if (wsSet[D.workspaces.indexOf(b.ws)]) out.push([off + b.start, 1, b.cus, b.name]);
      }
      for (i = 0; i < D.interactive.length; i++) {
        var q = D.interactive[i];
        if (wsSet[q[2]]) out.push([off + q[0], 0, q[1] * 10, "report query"]);
      }
    }
    var me = D.month_end;
    if (monthEnd && wsSet[D.workspaces.indexOf(me.ws)]) out.push([(D.report_day - 1) * T + me.start, 1, me.cus, me.name]);
    /* stable sort by (start, kind), same order as Python's sorted(key=(start, kind)) */
    out = out.map(function (o, k) { return [o, k]; });
    out.sort(function (x, y) { return (x[0][0] - y[0][0]) || (x[0][1] - y[0][1]) || (x[1] - y[1]); });
    return out.map(function (x) { return x[0]; });
  }

  function simulate(D, sku, wsList, monthEnd, smooth, trackSeries) {
    if (smooth === undefined) smooth = true;
    var T = D.timepoints_per_day, N = T * D.days, C = sku * 30, wsSet = {};
    wsList.forEach(function (w) { wsSet[w] = 1; });
    var bit = new Bit(N + W24 + 5), ops = opsFor(D, wsSet, monthEnd);
    var rs = (D.report_day - 1) * T, re = D.report_day * T;
    var stageTp = [0, 0, 0, 0], prot = 0, delayed = 0, rejI = 0, rejB = 0, carry = 0, peak = 0, overTp = 0, k = 0;
    var series = trackSeries ? { load: [], stage: [], carry: [] } : null;
    for (var t = 0; t < N; t++) {
      var f10 = carry + bit.rangeSum(t, t + W10 - 1);
      var f60 = carry + bit.rangeSum(t, t + W60 - 1);
      var f24 = carry + bit.rangeSum(t, t + W24 - 1);
      var st = f24 > C * W24 ? 3 : f60 > C * W60 ? 2 : f10 > C * W10 ? 1 : 0;
      var inrep = t >= rs && t < re;
      if (inrep) { stageTp[st]++; if (st === 0 && carry > 0) prot++; }
      while (k < ops.length && ops[k][0] === t) {
        var o = ops[k++], span;
        if (o[1] === 0) {
          if (st >= 2) { if (inrep) rejI++; continue; }
          if (st === 1 && inrep) delayed++;
          span = smooth ? W10 : 1;
        } else {
          if (st === 3) { if (inrep) rejB++; continue; }
          span = smooth ? W24 : 1;
        }
        bit.rangeAdd(t, t + span - 1, Math.floor(o[2] / span));
      }
      var load = bit.rangeSum(t, t);
      carry = Math.max(0, carry + load - C);
      if (inrep) {
        var pct = Math.floor((load * 1000) / C);
        if (pct > peak) peak = pct;
        if (load > C) overTp++;
        if (series) { series.load.push(load); series.stage.push(st); series.carry.push(carry); }
      }
    }
    var maxStage = 0;
    for (var s = 0; s < 4; s++) if (stageTp[s] > 0) maxStage = s;
    return {
      sku: sku, max_stage: maxStage, minutes: stageTp.map(function (n) { return n / 2; }), stage_tp: stageTp,
      protection_tp: prot, delayed: delayed, rejected_interactive: rejI, rejected_background: rejB,
      peak_pct10: peak, over_tp: overTp, carry_end: carry, series: series
    };
  }

  function ladder(D, smooth, trackSeries) {
    if (smooth === undefined) smooth = true;
    var cents = Math.round(D.price.usd_per_cu_hour * 100);
    return D.rungs.map(function (r) {
      var caps = r.capacities.map(function (c) {
        var res = simulate(D, c.sku, c.ws, r.monthEnd, smooth, trackSeries);
        res.name = c.name;
        return res;
      });
      var cu = 0, month = 0, mx = 0;
      r.capacities.forEach(function (c) { cu += c.sku; month += c.sku * cents * (c.hours || D.hours_per_month); });
      caps.forEach(function (c) { if (c.max_stage > mx) mx = c.max_stage; });
      return { id: r.id, label: r.label, cu: cu, max_stage: mx, usd_hour_cents: cu * cents, usd_month_cents: month, caps: caps };
    });
  }

  var api = { simulate: simulate, ladder: ladder, STAGES: ["none", "interactive delay", "interactive rejection", "background rejection"] };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.AzureFabricCu = api;
})(this);
