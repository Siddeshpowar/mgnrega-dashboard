# backend/seed.py
import json
from models import SessionLocal, Base, engine, District, Snapshot
with open("seed_data/districts_maharashtra.json") as f:
    arr = json.load(f)
db = SessionLocal()
for i,d in enumerate(arr, start=1):
    exists = db.query(District).filter(District.district_code==d["district_code"]).first()
    if not exists:
        db.add(District(id=i, state="Maharashtra", district_code=d["district_code"], name_en=d["name_en"], name_local=d.get("name_local")))
db.commit()
print("Seeded districts")
