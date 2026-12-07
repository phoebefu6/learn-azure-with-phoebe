# Builder session 5: the table shape a Fabric lakehouse stores, written on a laptop with deltalake.
# Needs: pip install deltalake==1.7.0 pyarrow==26.0.1   Data: CONSTRUCTED, fixed seed.
import os, json, shutil, random
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

root = "bm-lakehouse/Tables/appointments"          # a lakehouse keeps managed tables under Tables/
shutil.rmtree("bm-lakehouse", ignore_errors=True)
rng = random.Random(1207)
def batch(day, n):
    return pa.table({"appointment_id": [day * 10000 + i for i in range(n)],
                     "clinic_id": [rng.choice(["north", "harbour", "moorside"]) for _ in range(n)],
                     "day": [f"2026-11-{day:02d}"] * n,
                     "status": [rng.choice(["attended", "attended", "no_show", "cancelled"]) for _ in range(n)]})

write_deltalake(root, batch(1, 400), partition_by=["day"])                 # version 0
write_deltalake(root, batch(2, 380), partition_by=["day"], mode="append")  # version 1
dt = DeltaTable(root)
dt.delete("status = 'cancelled'")                                         # version 2

print("version", dt.version(), "rows now", dt.to_pyarrow_dataset().count_rows())
for h in sorted(dt.history(), key=lambda h: h["version"]):
    print("  v%d %s" % (h["version"], h["operation"]))
print("rows at version 1:", DeltaTable(root, version=1).to_pyarrow_dataset().count_rows())
print("log files:", sorted(f for f in os.listdir(root + "/_delta_log") if f.endswith(".json")))
print("data folders:", sorted(d for d in os.listdir(root) if d.startswith("day=")))
