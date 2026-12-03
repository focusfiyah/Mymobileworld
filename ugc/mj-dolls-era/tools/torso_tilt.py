"""Replace the head tilt with the torso tilt for a light-coloured doll (white suit): PCA of the bright low-saturation
pixels below the head box. Same sign as headbox.py (top of the line to the right = positive).
Usage: python3 tools/torso_tilt.py CLIP HEAD.json OUT.json"""
import cv2, numpy as np, json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from headbox import frames
F = frames(sys.argv[1]); B = json.load(open(sys.argv[2]))
for i, (f, b) in enumerate(zip(F, B)):
    if not b: continue
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); H, W = f.shape[:2]
    y0, y1 = int(b["top"] + b["h"] * 0.9), int(min(H, b["top"] + b["h"] * 3.2)); x0, x1 = int(max(0, b["cx"] - b["w"] * 1.6)), int(min(W, b["cx"] + b["w"] * 1.6))
    m = (hsv[y0:y1, x0:x1, 2] > 185) & (hsv[y0:y1, x0:x1, 1] < 45)
    ys, xs = np.where(m)
    if len(xs) < 500: continue
    p = np.column_stack([xs, ys]).astype(float); p -= p.mean(0)
    v = np.linalg.eigh(np.cov(p.T))[1][:, -1]          # main axis
    if v[1] < 0: v = -v                                 # point down
    b["ang_head"] = b["ang"]; b["ang"] = float(np.degrees(np.arctan2(-v[0], v[1])))
json.dump(B, open(sys.argv[3], "w"))
print("\n".join(f"{i} head {B[i].get('ang_head',0):.1f} torso {B[i]['ang']:.1f}" for i in range(0, len(B), 12)))
