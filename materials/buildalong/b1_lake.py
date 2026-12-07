# Builder session 1: lay out bmlakeprod the way ADLS Gen2 paths look, against Azurite on a laptop.
# Needs: npm install -g azurite@3.38.0, then in another terminal:
#        azurite --silent --location ./azurite-data --skipApiVersionCheck --blobPort 10010 --queuePort 10011 --tablePort 10012
#        (then AZURITE_BLOB_PORT=10010; drop the port flags if 10000 is free)
#        pip install azure-storage-blob==12.31.1 pyarrow==26.0.1
# Data: 3,000 CONSTRUCTED Brackenmoor appointments, generated here with a fixed seed.
import io, os, random, datetime as dt
import pyarrow as pa, pyarrow.parquet as pq
from azure.storage.blob import BlobServiceClient

# Azurite's well-known dev account; set AZURITE_BLOB_PORT if 10000 is taken (azurite --blobPort 10010)
dev = BlobServiceClient.from_connection_string("UseDevelopmentStorage=true")
port = os.environ.get("AZURITE_BLOB_PORT", "10000")
url = f"http://127.0.0.1:{port}/devstoreaccount1"
svc = BlobServiceClient(account_url=url, credential=dev.credential)
for name in ["raw", "curated", "phi"]:
    c = svc.get_container_client(name)
    if c.exists():
        c.delete_container()
    svc.create_container(name)
print("containers:", [c.name for c in svc.list_containers()])

# 1. constructed appointments for 1-7 November 2026
rng = random.Random(1207)
clinics = ["north", "harbour", "moorside", "riverside", "station"]
rows = []
for i in range(3000):
    day = dt.date(2026, 11, 1) + dt.timedelta(days=rng.randrange(7))
    rows.append({"appointment_id": 100000 + i, "clinic_id": rng.choice(clinics), "patient_ref": f"P{rng.randrange(40000):05d}",
                 "day": day.isoformat(), "slot_minutes": rng.choice([10, 15, 20, 30]), "status": rng.choice(["booked", "attended", "attended", "attended", "no_show", "cancelled"])})
t = pa.Table.from_pylist(rows)
print("rows", t.num_rows, "columns", t.num_columns)

# 2. one Parquet file per day under hive-style folders: year=/month=/day=
raw = svc.get_container_client("raw")
for d in sorted(set(r["day"] for r in rows)):
    part = t.filter(pa.compute.equal(t["day"], d))
    buf = io.BytesIO()
    pq.write_table(part, buf, compression="snappy")
    y, m, dd = d.split("-")
    path = f"appointments/year={y}/month={m}/day={dd}/part-0000.parquet"
    raw.upload_blob(path, buf.getvalue(), overwrite=True)

# 3. "folders" in a flat namespace are just name prefixes
for b in raw.list_blobs(name_starts_with="appointments/year=2026/month=11/day=0"):
    print(f"{b.name:58s} {b.size:>7,d} bytes  tier={b.blob_tier}")
print("prefixes under appointments/year=2026/month=11/:",
      sum(1 for _ in raw.walk_blobs(name_starts_with="appointments/year=2026/month=11/", delimiter="/")))

# 4. read one day back
data = raw.download_blob("appointments/year=2026/month=11/day=03/part-0000.parquet").readall()
back = pq.read_table(io.BytesIO(data))
print("day 3 rows", back.num_rows, "attended", sum(1 for s in back["status"].to_pylist() if s == "attended"))

# 5. the Data Lake (dfs) endpoint is what Azurite does not emulate
try:
    from azure.storage.filedatalake import DataLakeServiceClient
    dl = DataLakeServiceClient(account_url=url, credential={"account_name": "devstoreaccount1", "account_key": dev.credential.account_key})
    dl.get_file_system_client("raw").get_directory_client("appointments").rename_directory("raw/appointments-renamed")
    print("rename worked")
except Exception as e:
    print("directory rename against Azurite failed:", type(e).__name__)
