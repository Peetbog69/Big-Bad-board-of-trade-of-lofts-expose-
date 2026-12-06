#!/usr/bin/env python3
"""Reproducible KCMO Open Data (Socrata) extracts for the Board of Trade Lofts dossier.

Target: 127 W 10th St (Board of Trade Condominiums/Lofts), 10th & Wyandotte,
Kansas City MO 64105. Building centroid from the KCMO parcel layer:
39.1020 N, -94.58514 W. Condo KIVA PINs 251336-251511 (176 records).
All queries are public; no credentials required. JSON output is raw SoQL results
wrapped with query provenance; CSV output is a flattened copy of the same rows.
"""
import csv
import datetime as dt
import json
import os
import time
import urllib.parse
import urllib.request

BASE = "https://data.kcmo.org/resource/"
HEALTH = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HEALTH))
CRIME = os.path.join(ROOT, "04-crime-and-incidents", "raw")
os.makedirs(HEALTH, exist_ok=True)
os.makedirs(CRIME, exist_ok=True)

CENTRAL = "39.1020,-94.58514"  # lat, lon
PINS = [str(p) for p in range(251336, 251512)]
PIN_SQL = ",".join("'" + p + "'" for p in PINS)


def fetch(name, ds, where=None, q=None, outdir=HEALTH, limit=50000, select=None):
    params = {"$limit": str(limit)}
    if where:
        params["$where"] = where
    if q:
        params["$q"] = q
    if select:
        params["$select"] = select
    url = BASE + ds + ".json?" + urllib.parse.urlencode(params)
    err = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "public-records-dossier/1.0"})
            rows = json.loads(urllib.request.urlopen(req, timeout=180).read().decode("utf-8"))
            break
        except Exception as e:
            err = e
            body = ""
            try:
                body = e.read().decode()[:500]
            except Exception:
                pass
            print("retry", name, attempt + 1, str(e)[:120], body[:200])
            time.sleep(2 * (attempt + 1))
    else:
        raise RuntimeError(f"{name}: {err}")
    meta = {
        "_meta": {
            "dataset_id": ds,
            "dataset_url": "https://data.kcmo.org/d/" + ds,
            "api_url": url,
            "where": where,
            "q": q,
            "fetched_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "row_count": len(rows) if isinstance(rows, list) else 0,
            "note": "Public Socrata SoQL extract; see dataset metadata for update cadence.",
        }
    }
    with open(os.path.join(outdir, name + ".json"), "w") as f:
        json.dump(meta | {"rows": rows}, f, indent=1)
    if isinstance(rows, list) and rows:
        cols = []
        for r in rows:
            for k in r:
                if k not in cols:
                    cols.append(k)
        with open(os.path.join(outdir, name + ".csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                w.writerow({k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in r.items()})
    print(f"{name:46s} {len(rows):6d} rows  {ds}")
    return rows


def main():
    # ---------------- LAYER 3: 311 / HEALTH / CODE ----------------
    # Current 311 call-center issues (2021-2026): address-level, full-text, radius.
    fetch("311_current_address_127w10th", "d4px-6rwg",
          "upper(incident_address) like '%127 W 10TH%'")
    fetch("311_current_q_board_of_trade", "d4px-6rwg", q="Board of Trade")
    fetch("311_current_q_healthy_homes_127w10th", "d4px-6rwg",
          "issue_type='Healthy Homes' AND upper(incident_address) like '%127 W 10TH%'")
    fetch("311_current_radius_150m", "d4px-6rwg",
          f"within_circle(lat_long,{CENTRAL},150)")
    fetch("311_current_address_10th_wyandotte_block", "d4px-6rwg",
          "(upper(incident_address) like '%10TH ST%' OR upper(incident_address) like '%WYANDOTTE%') AND incident_address like '%64105%'")

    # Historic 311 / customer service requests, 2007 - March 2021.
    fetch("311_historic_address_127w10th", "7at3-sxhp",
          "upper(street_address) like '%127 W 10TH%'")
    fetch("311_historic_parcel_pins", "7at3-sxhp",
          f"parcel_id_no in({PIN_SQL})")
    fetch("311_historic_radius_150m", "7at3-sxhp",
          f"within_circle(address_with_geocode,{CENTRAL},150)")
    fetch("311_historic_q_board_of_trade", "7at3-sxhp", q="Board of Trade")

    # Archived property-maintenance / Healthy Homes violations (EnerGov predecessor).
    fetch("property_violations_archived_address", "nhtf-e75a",
          "upper(address) like '%127 W 10TH%'")
    fetch("property_violations_archived_pins", "nhtf-e75a", f"pin in({PIN_SQL})")
    fetch("property_violations_archived_radius_150m", "nhtf-e75a",
          f"within_circle(mapping_location,{CENTRAL},150)")
    # Current NPD (Neighborhood Protection Division) EnerGov violations.
    fetch("npd_violations_address", "vq3e-m9ge",
          "upper(street_address) like '%127 W 10TH%'")
    fetch("npd_violations_pins", "vq3e-m9ge", f"pin in({PIN_SQL})")
    fetch("npd_violations_radius_150m", "vq3e-m9ge",
          f"within_circle(incident_location,{CENTRAL},150)")
    # Dangerous-building cases.
    fetch("dangerous_buildings_address", "ax3m-jhxx",
          "upper(address) like '%127 W 10TH%'")
    fetch("dangerous_buildings_pins", "ax3m-jhxx", f"pin in({PIN_SQL})")
    fetch("dangerous_buildings_radius_150m", "ax3m-jhxx",
          f"within_circle(case_location,{CENTRAL},150)")
    # KCMO Food Permits (health-department permits; pool/spa not published separately).
    fetch("food_permits_address", "sz9c-c5ux",
          "upper(facility_address) like '%127 W 10TH%'")
    fetch("food_permits_q_board_of_trade", "sz9c-c5ux", q="Board of Trade")
    # Building permits (including 168-unit condo conversion record).
    fetch("building_permits_address", "ntw8-aacc",
          "upper(originaladdress1) like '%127 W 10TH%'")
    fetch("str_reported_issues_address", "88d2-t75a",
          "upper(incident_address) like '%127 W 10TH%'")

    # ---------------- LAYER 4: CRIME / 911 ----------------
    fetch("911_calls_block_100_w10th", "4cef-rqti",
          "upper(location) like '%100-BLK W 10TH%'", outdir=CRIME)
    fetch("911_calls_intersection_w10th_wyandotte", "4cef-rqti",
          "upper(location) like '%W 10TH ST / WYANDOTTE ST%'", outdir=CRIME)
    fetch("911_calls_intersection_w10th_central", "4cef-rqti",
          "upper(location) like '%W 10TH ST / CENTRAL ST%'", outdir=CRIME)
    fetch("911_calls_address_127w10th", "4cef-rqti",
          "upper(location) like '%127 W 10TH%'", outdir=CRIME)
    fetch("911_calls_narrative_shots_weapon_100block", "4cef-rqti",
          "(upper(location) like '%100-BLK W 10TH%' OR upper(location) like '%W 10TH ST / WYANDOTTE ST%') AND (upper(type_description) like '%SHOT%' OR upper(subtype) like '%SHOT%' OR upper(type_description) like '%WEAPON%' OR upper(subtype) like '%WEAPON%' OR upper(type_description) like '%ASSAULT%')", outdir=CRIME)

    crime_sets = [
        ("crime_2023_radius150", "bfyq-5nh6", "location"),
        ("crime_2024_radius150", "isbe-v4d8", "location"),
        ("crime_2025_radius150", "dmnp-9ajg", "location"),
        ("crime_2026_radius150", "f7wj-ckmw", "location"),
        ("crime_2019_2024_radius150", "egkn-fji8", "geo_location1"),
        ("crime_since2015_radius150", "gqy2-yvmn", "geoloc"),
    ]
    for name, ds, col in crime_sets:
        fetch(name, ds, f"within_circle({col},{CENTRAL},150)", outdir=CRIME)

    fetch("crime_since2015_address_127w10th", "gqy2-yvmn",
          "(upper(address) like '%127 W 10%' OR upper(address) like '%127  W 10%')", outdir=CRIME)
    fetch("crime_since2015_q_board_of_trade", "gqy2-yvmn", q="Board of Trade", outdir=CRIME)


if __name__ == "__main__":
    main()
