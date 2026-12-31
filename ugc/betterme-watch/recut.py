"""V1 order for the BetterMe watch quick cut: opens on the lit band on a wrist. usage: python3 recut.py TAKES OUT"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../tools/shotcam"))
import autocut as A
takes, out = sys.argv[1], sys.argv[2]
# (shot, start s). S02/S03 starts avoid the app's "10 million women" claim and its diabetes programme list.
ORDER = [(10, 1.3, 1.9), (1, 2.58, 1.4), (2, 2.45), (3, 0.05), (4, 1.0), (5, 0.5), (6, 2.1), (7, 0.33, 1.2), (8, 1.7), (9, 2.2)]
parts = []
for i, (n, start, *d) in enumerate(ORDER):
    p = os.path.join(out, f"v1_{i:02d}.mp4"); parts.append(p)
    f = os.path.join(takes, f"betterme-wearable-fitness-trac-8204-quick S{n:02d} take1.mp4")
    A.render({"file": f, "start": start, "hdr": A.probe(f)["hdr"]}, d[0] if d else 1.5, p, "veryfast")
cut = os.path.join(out, "v1.mp4"); A.join(parts, cut)
A.sheet(cut, 10, 15, os.path.join(out, "v1_sheet.jpg"))
errs, dur = A.check(cut, 15.0, True)
print("FAIL " + "; ".join(errs) if errs else f"CUT_OK {dur:.2f}s 10 shots")
