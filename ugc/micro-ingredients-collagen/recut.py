"""Rebuild the cut from plan.json: python3 recut.py TAKES OUT (uses tools/shotcam/autocut.py render/join/check)."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "../../tools/shotcam"))
import autocut as c
takes, out = sys.argv[1:3]; p = json.load(open(os.path.join(here, "plan.json")))
os.makedirs(out, exist_ok=True); parts = [os.path.join(out, f"part{s['n']:02d}.mp4") for s in p["shots"]]
def one(x):
    s, o = x; f = os.path.join(takes, s["file"]); c.render({"file": f, "start": s["start"], "hdr": c.probe(f)["hdr"]}, s["frames"] / 30, o, "veryfast")
with ThreadPoolExecutor(2) as ex: list(ex.map(one, zip(p["shots"], parts)))
cut = os.path.join(out, "cut.mp4"); c.join(parts, cut); n = len(parts); total = sum(x["frames"] for x in p["shots"]) / 30; c.sheet(cut, n, total, os.path.join(out, "sheet.jpg"))
errs, d = c.check(cut, total)
print("FAIL " + "; ".join(errs) if errs else f"CUT_OK {d:.2f}s {n} shots"); sys.exit(bool(errs))
