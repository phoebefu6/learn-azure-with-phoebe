"""Compare python and node canon BY VALUE (RBAC verdicts + Fabric CU ladders). Exit 1 on any difference.
Self-test: --plant perturbs one node number (delayed count on the month-end rung) by +1 and must fail."""
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__))
def sh(cmd): return json.loads(subprocess.check_output(cmd, cwd=H))
r_py, r_js = sh([sys.executable, "rbac_eval.py", "--json"]), sh(["node", "run-rbac-node.js"])
c_py, c_js = sh([sys.executable, "cu_ref.py", "--json"]), sh(["node", "run-cu-node.js"])
if "--plant" in sys.argv:
    c_js["smoothed"][1]["caps"][0]["delayed"] += 1
bad = []
if r_py != r_js:
    for k in r_py:
        if r_py[k] != r_js.get(k): bad.append(("rbac", k))
def walk(a, b, where):
    if isinstance(a, dict):
        if set(a) != set(b): bad.append((where, "keys", sorted(set(a) ^ set(b)))); return
        for k in a: walk(a[k], b[k], where + "." + k)
    elif isinstance(a, list):
        if len(a) != len(b): bad.append((where, "len")); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, where + "[%d]" % i)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if abs(a - b) > 1e-9: bad.append((where, a, b))
    elif a != b: bad.append((where, a, b))
walk(c_py, c_js, "cu")
print("RBAC scores", r_py["scores"], "antilever", r_py["antilever"])
for tag in ("smoothed", "unsmoothed"):
    for r in c_py[tag]:
        print(tag, r["id"], "max_stage", r["max_stage"], "usd/h", r["usd_hour_cents"] / 100, "usd/month", r["usd_month_cents"] / 100,
              [(c["name"], c["minutes"], c["delayed"], c["rejected_interactive"], c["rejected_background"], c["peak_pct10"] / 10) for c in r["caps"]])
print("DIFFERENCES:", bad if bad else "none")
sys.exit(1 if bad else 0)
