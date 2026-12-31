"""Hand-ordered silent cut of Grace's Shot Cam takes. usage: python3 recut.py TAKES_DIR OUT_DIR  ($0)"""
import glob, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/shotcam"))
import autocut as A
# (shot, take, start s, length s, what it shows)
PLAN = [(6,1,0.0,1.6,"both red soles at the lens"), (4,1,1.8,1.7,"peeling the clear film off the sole"),
        (5,1,0.7,1.6,"turning the shoe: heel and slingback side"), (10,2,1.9,1.4,"on foot, kick, from above"),
        (3,2,1.0,1.5,"both on, from above"), (7,1,0.3,1.5,"on foot, strap from the side"),
        (2,1,1.5,1.6,"walking away, sole flash"), (9,1,1.6,1.5,"full outfit, heel kick"),
        (8,1,1.8,1.6,"sole right up to the lens")]
takes, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); parts = []
for i, (n, t, s, d, what) in enumerate(PLAN):
    f = glob.glob(f"{takes}/* S{n:02d} take{t}.mp4")[0]; p = f"{out}/p{i:02d}.mp4"
    A.render({"file": f, "start": s, "hdr": A.probe(f)["hdr"]}, d, p, "medium"); parts.append(p)
cut = f"{out}/cut.mp4"; A.join(parts, cut); total = sum(x[3] for x in PLAN)
A.sheet(cut, len(PLAN), total, f"{out}/sheet.jpg")
errs, dur = A.check(cut, total, True)
print(("FAIL " + "; ".join(errs)) if errs else f"CUT_OK {dur:.2f}s {len(PLAN)} shots")
