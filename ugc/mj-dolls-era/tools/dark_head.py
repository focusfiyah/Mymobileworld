"""Track one black blank head on a light background frame by frame (no feature matching, so it follows a doll
that zooms faster than the background). Writes the paste_group.py heads JSON (one head).
Usage: python3 tools/dark_head.py CLIP OUT.json X,Y,W,H   (frame-0 head box; V < 70 counts as head)"""
import cv2, json, sys, numpy as np
cap = cv2.VideoCapture(sys.argv[1]); x, y, w, h = [int(v) for v in sys.argv[3].split(",")]
cx = x + w / 2; out = []; ok, f = cap.read(); ratio = h / w
while ok:
    v = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 2] < 70
    col = int(cx); hw = int(w); yy = int(y + 0.5 * hw * ratio)  # start inside the head, walk up to its top
    while yy > 0 and v[yy - 6:yy, col - 3:col + 4].mean() > 0.4: yy -= 1
    top = yy
    # width measured at 40% of the head height below the top, repeated with the new width
    for _ in range(3):
        r = top + int(0.4 * hw * ratio); row = v[r]; L = R = col
        while L > 0 and row[L - 1]: L -= 1
        while R < len(row) - 1 and row[R + 1]: R += 1
        hw = R - L + 1; col = (L + R) // 2
    cx = (L + R) / 2; y = top; w = hw
    out.append([{"cx": float(cx), "cy": float(top + hw * ratio / 2), "top": int(top), "w": float(hw), "h": int(hw * ratio), "ang": 0.0}])
    ok, f = cap.read()
json.dump(out, open(sys.argv[2], "w")); print(len(out), "frames; w first/last", round(out[0][0]["w"]), round(out[-1][0]["w"]))
