# fetcher.py
import os
import time, json
import requests
from models import SessionLocal, District, Snapshot
from datetime import datetime
import logging
from requests.adapters import HTTPAdapter, Retry

logging.basicConfig(level=logging.INFO)
API_BASE = os.getenv("MGNREGA_API_BASE", "https://api.data.gov.in")  # placeholder; replace with actual endpoint if different
# For example the true dataset URL may vary; in practice you'll use the exact data.gov.in endpoint

# This fetcher is written defensively:
# - uses retries
# - stores snapshot (month string)
# - if API fails, it logs and keeps previous snapshots for offline use

session = requests.Session()
retries = Retry(total=5, backoff_factor=1, status_forcelist=[429,500,502,503,504])
session.mount('https://', HTTPAdapter(max_retries=retries))

def fetch_for_district(district_code):
    # Example endpoint — you must replace with real API parameters
    # For the assignment assume the data.gov.in API returns a JSON with 'records' or metrics
    url = f"https://api.data.gov.in/resource/REPLACE_ENDPOINT?district_code={district_code}&apikey={os.getenv('DATA_GOV_API_KEY','')}"
    logging.info("Fetching: %s", url)
    try:
        resp = session.get(url, timeout=20)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        logging.exception("Failed to fetch from API for %s: %s", district_code, e)
        return None

def process_and_store(district, raw_json):
    db = SessionLocal()
    # Define how to extract meaningful metrics from raw_json. For the demo we'll put raw as metrics.
    month = datetime.utcnow().strftime("%Y-%m")
    snapshot = Snapshot(district_id=district.id, month=month, metrics=raw_json)
    db.add(snapshot)
    db.commit()
    logging.info("Saved snapshot for %s (%s)", district.name_en, month)

def run_once():
    db = SessionLocal()
    districts = db.query(District).filter(District.state=="Maharashtra").all()
    for d in districts:
        raw = fetch_for_district(d.district_code)
        if raw:
            process_and_store(d, raw)
        else:
            logging.warning("No fresh data for %s; leaving existing snapshots intact", d.name_en)

if __name__ == "__main__":
    run_once()
