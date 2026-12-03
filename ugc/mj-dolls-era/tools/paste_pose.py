"""Paste the real printed head (refs/front_NAME.jpg inside refs/mask_NAME.png) onto the blank head found by headbox.py.
Usage: python3 tools/paste_pose.py CLIP HEAD.json NAME OUT.mp4"""
import cv2, numpy as np, json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from headbox import frames
clip, hj, name, outp = sys.argv[1:5]
TINT = np.array([float(x) for x in (sys.argv[5] if len(sys.argv) > 5 else "1,1,1").split(",")], np.float32)  # B,G,R gain to match the scene light
src = cv2.imread(f"refs/front_{name}.jpg").astype(np.float32); m = cv2.imread(f"refs/mask_{name}.png", 0)
ys, xs = np.where(m > 0); st, sl, sr = ys.min(), xs.min(), xs.max()
# head width = widest row in the top 60% of the mask height
rows = [(m[y] > 0).sum() for y in range(st, ys.max())]; sw = max(rows[:int(len(rows) * 0.6)])
scx = np.mean([np.where(m[y] > 0)[0].mean() for y in range(st, st + int(len(rows) * 0.6)) if (m[y] > 0).any()])
a = cv2.GaussianBlur(cv2.erode(m, np.ones((13, 13), np.uint8)), (0, 0), 3).astype(np.float32) / 255
F = frames(clip); B = json.load(open(hj))
def smooth(k, r=2):
    v = np.array([b[k] for b in B], float); o = v.copy()
    for i in range(len(v)): o[i] = np.median(v[max(0, i - r):i + r + 1])
    return o
cx, top, w, ang = smooth("cx"), smooth("top"), smooth("w", 4), np.clip(smooth("ang", 3), -15, 15)
H, W = F[0].shape[:2]; out = cv2.VideoWriter(outp, cv2.VideoWriter_fourcc(*"mp4v"), 24, (W, H)); mx = 0
for i, f in enumerate(F):
    s = w[i] * 1.04 / sw; mx = max(mx, s)
    M = np.array([[s, 0, cx[i] - s * scx], [0, s, top[i] - 2 - s * st]], np.float32)
    R = cv2.getRotationMatrix2D((float(cx[i]), float(top[i] + w[i] * 0.7)), float(ang[i]), 1.0)
    M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2]
    fw = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_AREA); aw = cv2.warpAffine(a, M, (W, H))[..., None]
    ff = f.astype(np.float32)
    fw = cv2.GaussianBlur(fw * TINT, (0, 0), 0.7) + 0.6 * (ff - cv2.GaussianBlur(ff, (0, 0), 1.5))
    out.write((ff * (1 - aw) + fw * aw).clip(0, 255).astype(np.uint8))
out.release(); print("max scale", round(mx, 2), "frames", len(F))
