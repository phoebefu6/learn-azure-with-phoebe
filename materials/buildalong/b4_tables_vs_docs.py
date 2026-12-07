# Builder session 4: the same Brackenmoor appointments as relational tables and as JSON documents.
# Needs: pip install duckdb==2.0.1   Data: CONSTRUCTED, generated here with a fixed seed.
import json, random, datetime as dt
import duckdb

rng = random.Random(1207)
clinics = [("north", "North Street"), ("harbour", "Harbour Road"), ("moorside", "Moorside"), ("riverside", "Riverside"), ("station", "Station Square")]
weights = [46, 22, 14, 11, 7]                       # north is by far the busiest clinic
appts = []
for i in range(20000):
    c = rng.choices([c[0] for c in clinics], weights)[0]
    day = dt.date(2026, 11, 1) + dt.timedelta(days=rng.randrange(30))
    appts.append((100000 + i, c, f"P{rng.randrange(8000):05d}", day.isoformat(), rng.choice([10, 15, 20, 30]),
                  rng.choice(["booked", "attended", "attended", "attended", "no_show", "cancelled"])))

# 1. relational: two tables and a join, the way Azure SQL Database would hold them
con = duckdb.connect()
con.execute("CREATE TABLE clinics (clinic_id VARCHAR PRIMARY KEY, name VARCHAR)")
con.execute("CREATE TABLE appointments (appointment_id INTEGER PRIMARY KEY, clinic_id VARCHAR REFERENCES clinics, patient_ref VARCHAR, day DATE, slot_minutes INTEGER, status VARCHAR)")
con.executemany("INSERT INTO clinics VALUES (?, ?)", clinics)
con.executemany("INSERT INTO appointments VALUES (?, ?, ?, ?, ?, ?)", appts)
print(con.execute("""SELECT c.name, count(*) AS appts, round(avg(CASE WHEN status = 'no_show' THEN 1 ELSE 0 END) * 100, 1) AS no_show_pct
                     FROM appointments a JOIN clinics c USING (clinic_id) GROUP BY c.name ORDER BY appts DESC""").fetchall())

# 2. documents: one JSON item per appointment, clinic name copied in (no join at read time)
docs = [{"id": str(a[0]), "clinicId": a[1], "clinicName": dict(clinics)[a[1]], "patientRef": a[2], "day": a[3], "slotMinutes": a[4], "status": a[5]} for a in appts]
print("one document:", json.dumps(docs[0]))
size = sum(len(json.dumps(d).encode()) for d in docs)
print("documents", len(docs), "total bytes", size)

# 3. partition key candidates: how big is the largest logical partition, and how hot?
for key in ["clinicId", "day", "patientRef"]:
    parts = {}
    for d in docs:
        parts[d[key]] = parts.get(d[key], 0) + len(json.dumps(d).encode())
    big = max(parts.values())
    print(f"/{key:10s} partitions {len(parts):5d}  largest {big:>9,d} bytes  share of all data {big / size * 100:5.1f}%")
