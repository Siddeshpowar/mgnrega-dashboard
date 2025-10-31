# backend/load_snapshots.py
import json
from models import SessionLocal, District, Snapshot
db = SessionLocal()
arr = json.load(open("seed_data/sample_snapshots.json"))
for item in arr:
    d = db.query(District).filter(District.district_code==item["district_code"]).first()
    if d:
        db.add(Snapshot(district_id=d.id, month=item["month"], metrics=item["metrics"]))
db.commit()
print("loaded snapshots")
