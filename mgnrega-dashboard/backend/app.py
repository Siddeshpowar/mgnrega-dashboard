# app.py
import os
import json
from flask import Flask, jsonify, request
from flask_cors import CORS
from models import SessionLocal, engine, Base, District, Snapshot
import redis
from datetime import datetime

# init DB tables if not exist
Base.metadata.create_all(bind=engine)

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
r = redis.from_url(REDIS_URL, decode_responses=True)

app = Flask(__name__)
CORS(app)

def cache_get(key):
    val = r.get(key)
    return json.loads(val) if val else None

def cache_set(key, value, ttl=300):
    r.set(key, json.dumps(value), ex=ttl)

@app.route("/api/districts")
def get_districts():
    # return basic district list for the chosen state
    cached = cache_get("districts_list")
    if cached:
        return jsonify(cached)
    db = SessionLocal()
    rows = db.query(District).filter(District.state == "Maharashtra").all()
    out = [{"id": r.id, "name_en": r.name_en, "name_local": r.name_local, "district_code": r.district_code} for r in rows]
    cache_set("districts_list", out, ttl=3600)
    return jsonify(out)

@app.route("/api/performance")
def performance():
    district_code = request.args.get("district_code")
    month = request.args.get("month")  # optional: "YYYY-MM"
    if not district_code:
        return jsonify({"error": "district_code required"}), 400

    cache_key = f"perf:{district_code}:{month or 'latest'}"
    cached = cache_get(cache_key)
    if cached:
        return jsonify(cached)

    db = SessionLocal()
    d = db.query(District).filter(District.district_code==district_code).first()
    if not d:
        return jsonify({"error":"district not found"}), 404

    q = db.query(Snapshot).filter(Snapshot.district_id==d.id)
    if month:
        q = q.filter(Snapshot.month==month)
    else:
        q = q.order_by(Snapshot.fetched_at.desc()).limit(12)
    rows = q.all()
    out = [{"month": r.month, "metrics": r.metrics, "fetched_at": r.fetched_at.isoformat()} for r in rows]
    cache_set(cache_key, out, ttl=120)  # short cache for freshness
    return jsonify(out)

@app.route("/api/compare")
def compare():
    # compare multiple districts for a given metric and month
    district_codes = request.args.get("district_codes")  # comma separated codes
    month = request.args.get("month")
    metric = request.args.get("metric")  # e.g., 'household_workdays' (example)
    if not district_codes or not metric:
        return jsonify({"error": "district_codes and metric are required"}), 400
    codes = district_codes.split(",")
    db = SessionLocal()
    results = []
    for code in codes:
        d = db.query(District).filter(District.district_code==code).first()
        if not d:
            continue
        snapshot = db.query(Snapshot).filter(Snapshot.district_id==d.id, Snapshot.month==month).order_by(Snapshot.fetched_at.desc()).first()
        val = snapshot.metrics.get(metric) if snapshot else None
        results.append({"district_code":code, "district_name":d.name_local or d.name_en, "value":val})
    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
