#!/usr/bin/env python3
"""Exhaustive KCPD/911 public-data pull for the Board of Trade Lofts footprint.

Addresses: 127 W 10th St; 100-block W 10th St; 10th St & Wyandotte St;
10th St & Central St; ZIP 64105. Building centroid 39.1020, -94.58514.
"""
import csv, datetime as dt, json, os, time, urllib.parse, urllib.request

BASE = "https://data.kcmo.org/resource/"
OUT = os.path.dirname(os.path.abspath(__file__))
C = "39.1020,-94.58514"

# Address strings used by KCPD vary (double spaces, block format, intersection format).
ADDRESS = (
    "(upper(address) like '%127 W 10%' OR upper(address) like '%127  W 10%' "
    "OR upper(address) like '%100 W 10TH%' OR upper(address) like '%100-BLK W 10TH%' "
    "OR upper(address) like '%W 10TH ST / WYANDOTTE%' OR upper(address) like '%W 10TH ST & WYANDOTTE%' "
    "OR upper(address) like '%W 10TH ST AND WYANDOTTE%' OR upper(address) like '%W 10TH ST / CENTRAL%' "
    "OR upper(address) like '%W 10TH ST & CENTRAL%' OR upper(address) like '%W 10TH ST AND CENTRAL%')"
)

# dataset year/name -> (id, point column or None)
DATASETS = [
    ("2020", "vsgj-uufz", None),
    ("2021", "w795-ffu6", None),
    ("2022", "x39y-7d3m", "location"),
    ("2023", "bfyq-5nh6", "location"),
    ("2024", "isbe-v4d8", "location"),
    ("2025", "dmnp-9ajg", "location"),
    ("2026", "f7wj-ckmw", "location"),
    ("combined_2019_2024", "egkn-fji8", "geo_location1"),
    ("combined_since2015", "gqy2-yvmn", "geoloc"),
]


def fetch(name, ds, where=None, q=None, select=None, limit=50000):
    p = {"$limit": str(limit)}
    if where:
        p["$where"] = where
    if q:
        p["$q"] = q
    if select:
        p["$select"] = select
    url = BASE + ds + ".json?" + urllib.parse.urlencode(p)
    rows = []
    for a in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "public-records-dossier/1.0"})
            rows = json.loads(urllib.request.urlopen(req, timeout=180).read())
            break
        except Exception as e:
            print("retry", name, a + 1, str(e)[:120])
            time.sleep(2 * (a + 1))
    else:
        print("FAILED", name)
        return []
    meta = {"_meta": {"dataset_id": ds, "dataset_url": "https://data.kcmo.org/d/" + ds,
                      "api_url": url, "where": where, "q": q,
                      "fetched_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                      "row_count": len(rows)}}
    with open(os.path.join(OUT, name + ".json"), "w") as f:
        json.dump(meta | {"rows": rows}, f, indent=1)
    if rows:
        cols = []
        for r in rows:
            for k in r:
                if k not in cols:
                    cols.append(k)
        with open(os.path.join(OUT, name + ".csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                w.writerow({k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in r.items()})
    print(f"{name:44s} {len(rows):6d} rows")
    return rows


def main():
    for year, ds, pt in DATASETS:
        fetch(f"kcpd_{year}_target_addresses", ds, ADDRESS)
        if pt:
            fetch(f"kcpd_{year}_radius150", ds, f"within_circle({pt},{C},150)")
    # 911 calls for service, 2023 city dataset (block-level coordinates, no street address).
    fetch("kcpd_cfs_2023_radius200", "icgu-nqmt", f"within_circle(coordinates,{C},200)")
    fetch("kcpd_cfs_2023_shots_weapons_64105", "icgu-nqmt",
          "postal_code='64105' AND (upper(event_type) like '%SHOT%' OR upper(event_subtype) like '%SHOT%' OR upper(event_type) like '%WEAPON%' OR upper(event_subtype) like '%WEAPON%' OR upper(event_type) like '%HOMICIDE%')")
    # Current 911 calls (2026): complete target-area pull (all incident types).
    fetch("911_2026_target_all_types", "4cef-rqti",
          "(upper(location) like '%100-BLK W 10TH%' OR upper(location) like '%W 10TH ST / WYANDOTTE ST%' OR upper(location) like '%W 10TH ST / CENTRAL ST%' OR upper(location) like '%127 W 10TH%')")
    # Coverage probe for the 911 feed (min/max dates).
    r = fetch("911_coverage_probe", "4cef-rqti", select="min(incident_date) as min_date,max(incident_date) as max_date,count(*) as n")
    print("911 coverage:", r)


if __name__ == "__main__":
    main()
