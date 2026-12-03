"""Run one shot from shots.json on Revana Seedance 2.0 Mini (refs mode) behind grace/gate.py. Usage: python3 tools/go.py S3_1987_bad [--dry]"""
import json, sys
from pathlib import Path
JOB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(JOB.parents[1] / "grace"))
import revana
k = sys.argv[1]; s = json.load(open(JOB / "shots.json"))["shots"][k]
urls = [revana.upload(str(JOB / r)) for r in s["clip_refs"]]
body = {"model": "seedance-2.0-mini", "input": {"prompt": s["clip"], "image_urls": urls, "resolution": "720p",
        "duration": s["dur"], "aspect_ratio": "9:16", "audio": False}}
if "--dry" in sys.argv: print(revana.quote(body)); sys.exit()
revana.run_task(str(JOB), body, str(JOB / "clips" / f"{k}.mp4"), k)
