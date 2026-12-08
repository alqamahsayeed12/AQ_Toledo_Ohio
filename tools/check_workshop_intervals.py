"""Recheck every regional station window and the notebook's offline CMR behavior.

Run with Python 3.11+: python tools/check_workshop_intervals.py (no network or keys).
"""
import ast
import csv
import hashlib
import json
from datetime import datetime, timedelta, timezone
from math import isclose
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
delta = timedelta(hours=1)

def rows(name):
    with (ASSETS / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def utc(ts):
    return datetime.fromisoformat(ts).astimezone(timezone.utc)

def main():
    for item in json.loads((ASSETS / "provenance.json").read_text()):
        assert hashlib.sha256((ASSETS / item["file"]).read_bytes()).hexdigest() == item["sha256"], item["file"]
    hourly = {}
    for r in rows("atlas_airnow_intervals.csv"):
        end = utc(r["interval_end_utc"])
        key = r["station_id"], end
        assert key not in hourly and utc(r["interval_start_utc"]) == end-delta
        hourly[key] = r
    windows = rows("atlas_airnow_three_hour.csv")
    assert len(windows) == 6*24
    for r in windows:
        sid, start, end = r["station_id"], utc(r["window_start_edt"]), utc(r["window_end_edt"])
        assert end-start == 3*delta
        hours = [hourly.get((sid,start+i*delta), {}) for i in (1,2,3)]
        usable = [h for h in hours if h.get("value") and float(h["value"])>=0 and h["quality_flag"] in ("G","K","R")]
        assert int(r["n_hours"]) == len(usable)
        if len(usable) != 3:
            assert r["pm25"] == "" and r["quality"] == "incomplete"
            continue
        mean = sum(float(h["value"]) for h in usable)/3
        assert isclose(float(r["pm25"]),mean)
        assert r["quality"] == ("G" if all(h["quality_flag"]=="G" for h in usable) else "suspect")
        if sid=="390950024" and end==utc("2026-07-16T06:00:00Z"):
            assert round(mean,1)==11.4
    for day,value,flag in [(16,439.8,"K"),(17,240.3,"K"),(18,9.9,"G")]:
        r=hourly["390950024",utc(f"2026-07-{day}T19:00:00Z")]
        assert (float(r["value"]),r["quality_flag"]) == (value,flag)
    nb=json.loads((ROOT/"Incident_Data_Acquisition_2hr.ipynb").read_text())
    cell=next("".join(c["source"]) for c in nb["cells"] if "def cmr_query(" in "".join(c["source"]))
    func=next(n for n in ast.parse(cell).body if isinstance(n,ast.FunctionDef) and n.name=="cmr_query")
    env=dict(ASSETS=ASSETS,RAW=ASSETS,LIVE=False,CASE_REPLAY_ALLOWED=True,json=json,recovery=lambda s:ASSETS/s)
    exec(compile(ast.Module(body=[func],type_ignores=[]),"<notebook CMR cell>","exec"),env)
    p=ASSETS/"cmr_granules_TEMPO_NO2_L3.json"
    params=dict(parse_qsl(urlsplit(json.loads(p.read_text())["feed"]["id"]).query))
    query=env["cmr_query"]
    assert len(query("granules",params,p.name))==13
    for key,alt in [("collection_concept_id","C2930763263-LARC_CLOUD"),("bounding_box","-90,40,-89,41"),
                    ("temporal","2025-10-21T11:00:00Z,2025-10-22T00:00:00Z")]:
        assert query("granules",{**params,key:alt},p.name)==[]
    print("Verified bundled checksums, all 144 station windows, Erie reference hours and CMR cache isolation.")

if __name__=="__main__":
    main()
