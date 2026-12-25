"""Follow one doll head from a box set by eye on frame 0 (OpenCV MIL tracker). For clips where headbox.py
cannot split the head from a dark outfit or background. Writes the same JSON as headbox.py.
Usage: python3 tools/track_head.py CLIP X,Y,W,H OUT.json   (box in the clip's pixels: head left, top, width, height)"""
import cv2, json, sys
cap = cv2.VideoCapture(sys.argv[1]); x, y, w, h = [int(v) for v in sys.argv[2].split(",")]
ok, f = cap.read(); tr = cv2.TrackerMIL_create(); tr.init(f, (x, y, w, h)); out = []
while ok:
    good, b = tr.update(f)
    if good: bx, by, bw, bh = b; out.append({"cx": bx + bw / 2, "cy": by + bh / 2, "top": int(by), "w": float(bw), "h": int(bh), "ang": 0.0})
    else: out.append(None)
    ok, f = cap.read()
json.dump(out, open(sys.argv[3], "w")); print(len(out), "frames;", sum(o is None for o in out), "missing")
