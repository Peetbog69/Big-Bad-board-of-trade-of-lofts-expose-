#!/usr/bin/env python3
"""KCMO registered Short-Term Rental permits (ArcGIS layer behind the official
Parcel Viewer 'Short Term Rental' layer) filtered for the Board of Trade Lofts.

Source: https://maps.kcmo.org/apps/parcelviewer/ -> layer
https://mapd.kcmo.org/kcgis/rest/services/NPD/ShortTermRental/MapServer/0
The Socrata catalog has no STR-registration dataset; this is the city's own
public registration layer.
"""
import datetime as dt, json, math, os, urllib.parse, urllib.request

URL = "https://mapd.kcmo.org/kcgis/rest/services/NPD/ShortTermRental/MapServer/0/query"
OUT = os.path.dirname(os.path.abspath(__file__))
CENTRAL = (39.1020, -94.58514)
PINS = {str(p) for p in range(251336, 251512)}


def query(where="1=1", geometry=None, out_sr="4326"):
    p = {"f": "json", "where": where, "outFields": "*",
         "returnGeometry": "true", "outSR": out_sr}
    if geometry:
        p.update({"geometry": geometry, "geometryType": "esriGeometryPoint",
                  "inSR": "4326", "spatialRel": "esriSpatialRelIntersects",
                  "distance": "1000", "units": "esriSRUnit_Foot"})
    u = URL + "?" + urllib.parse.urlencode(p)
    d = json.loads(urllib.request.urlopen(u, timeout=120).read())
    return u, d.get("features", [])


def distance_m(lat, lon):
    return math.hypot((lat - CENTRAL[0]) * 111320, (lon - CENTRAL[1]) * 87950)


def main():
    u, feats = query()
    rows = []
    for f in feats:
        a = dict(f["attributes"])
        g = f.get("geometry") or {}
        a["_lat"] = g.get("y")
        a["_lon"] = g.get("x")
        a["_distance_m_from_bot"] = round(distance_m(g["y"], g["x"]), 1) if "y" in g and "x" in g else None
        for k in ("ISSUEDATE", "EXPIREDATE", "APPLYDATE", "CREATED_DATE", "LAST_EDITED_DATE"):
            if isinstance(a.get(k), (int, float)):
                a[k + "_ISO"] = dt.datetime.fromtimestamp(a[k] / 1000, dt.timezone.utc).isoformat()
        rows.append(a)
    meta = {"_meta": {"source": "KCMO Parcel Viewer STR registration layer (ArcGIS REST)",
                      "layer_url": URL, "api_url": u, "query": "1=1",
                      "fetched_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                      "row_count": len(rows),
                      "note": "Full statewide/citywide registered STR permit point layer; filtering done locally."}}
    json.dump(meta | {"rows": rows}, open(os.path.join(OUT, "str_permits_all.json"), "w"), indent=1)

    nearby = [r for r in rows if r["_distance_m_from_bot"] is not None and r["_distance_m_from_bot"] <= 500]
    json.dump({"_meta": meta["_meta"] | {"query": "distance <= 500 m of 39.1020,-94.58514", "row_count": len(nearby)},
               "rows": nearby}, open(os.path.join(OUT, "str_permits_within_500m.json"), "w"), indent=1)

    target = [r for r in rows if
              "127 W 10" in str(r.get("ADDRESS", "")).upper() or
              str(r.get("PARCELNUMBER")) in PINS or
              ("10TH" in str(r.get("ADDRESS", "")).upper() and r.get("ZIPCODE") == "64105") or
              "WYANDOTTE" in str(r.get("ADDRESS", "")).upper()]
    json.dump({"_meta": meta["_meta"] | {"query": "address/PIN target filter", "row_count": len(target)},
               "rows": target}, open(os.path.join(OUT, "str_permits_target.json"), "w"), indent=1)

    print("total registered STR permits:", len(rows))
    print("within 500 m of building:", len(nearby))
    for r in sorted(nearby, key=lambda x: x["_distance_m_from_bot"]):
        print(f"  {r['_distance_m_from_bot']:6.1f} m | {r.get('ADDRESS')} | {r.get('PERMITNUMBER')} | {r.get('PERMITSTATUS')} | PIN {r.get('PARCELNUMBER')}")
    print("target filter:", len(target))
    for r in target:
        print("  ", r.get("ADDRESS"), r.get("PERMITNUMBER"), r.get("PERMITSTATUS"), r.get("PARCELNUMBER"))
    z = [r for r in rows if r.get("ZIPCODE") == "64105"]
    print("all ZIP 64105 registrations:", len(z))
    for r in z[:20]:
        print("  ", r.get("ADDRESS"), r.get("PERMITNUMBER"), r.get("PERMITSTATUS"), r.get("PARCELNUMBER"), r["_distance_m_from_bot"])


if __name__ == "__main__":
    main()
