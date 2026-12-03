"""Static dolls + moving camera: carry head boxes set by eye on frame 0 through the clip with a per-frame
similarity transform per head (ORB matches near that doll only, frame 0 -> frame i, RANSAC), so parallax
between the mantel, the floor and the tree does not pull a box off its head. Writes the paste_group.py heads JSON.
Usage: python3 tools/cam_boxes.py CLIP OUT.json NAME=X,Y,W,H ...  (boxes in clip pixels, NAMES order)"""
import cv2, json, sys, numpy as np
cap = cv2.VideoCapture(sys.argv[1]); F = []
ok, f = cap.read()
while ok: F.append(f); ok, f = cap.read()
boxes = [tuple(int(v) for v in a.split("=")[1].split(",")) for a in sys.argv[3:]]
orb = cv2.ORB_create(3000, fastThreshold=7); g0 = cv2.cvtColor(F[0], cv2.COLOR_BGR2GRAY); H0, W0 = g0.shape
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True); out = [[] for _ in boxes]
G = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]
for j, (x, y, w, h) in enumerate(boxes):
    mk = np.zeros_like(g0); mk[max(0, y - h // 2):min(H0, y + h * 3), max(0, x - w):min(W0, x + w * 2)] = 255
    k0, d0 = orb.detectAndCompute(g0, mk); Mp = np.array([[1, 0, 0], [0, 1, 0]], float)
    for i, g in enumerate(G):
        M = Mp
        if i:
            k, d = orb.detectAndCompute(g, None); m = sorted(bf.match(d0, d), key=lambda q: q.distance)[:300]
            Mn, inl = cv2.estimateAffinePartial2D(np.float32([k0[q.queryIdx].pt for q in m]), np.float32([k[q.trainIdx].pt for q in m]), method=cv2.RANSAC, ransacReprojThreshold=2.0)
            if Mn is not None and inl.sum() >= 12: M = Mn
        Mp = M; s = float(np.hypot(M[0, 0], M[1, 0]))
        cx, cy = M @ [x + w / 2, y + h / 2, 1]; top = (M @ [x + w / 2, y, 1])[1]
        out[j].append({"cx": float(cx), "cy": float(cy), "top": int(round(top)), "w": w * s, "h": int(h * s), "ang": 0.0})
        if i % 24 == 0: print(j, i, "zoom", round(s, 3), "inliers", 0 if i == 0 else int(inl.sum()))
json.dump([list(r) for r in zip(*out)], open(sys.argv[2], "w"))  # [frame][head], as paste_group.py reads it
