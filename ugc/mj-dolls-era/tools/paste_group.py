"""Paste the six real printed heads onto the six blank heads of the group shot (boxes from group_heads.py).
Usage: python3 tools/paste_group.py CLIP HEADS.json OUT.mp4 [B,G,R tint]   env SCALE (1.04), SM (median radius, 2), HP (0.6)"""
import cv2, numpy as np, json, sys, os
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from headbox import frames
NAMES = ["red", "y1984", "bad", "dangerous", "y2000s", "white"]
SC = float(os.environ.get("SCALE", "1.04")); SM = int(os.environ.get("SM", "2")); HP = float(os.environ.get("HP", "0.6"))
clip, hj, outp = sys.argv[1:4]
TINT = np.array([float(x) for x in (sys.argv[4] if len(sys.argv) > 4 else "0.9,0.92,0.95").split(",")], np.float32)
F = frames(clip); BB = json.load(open(hj)); N = len(BB)
H, W = F[0].shape[:2]
def ref(name):
    src = cv2.imread(f"refs/front_{name}.jpg").astype(np.float32); m = cv2.imread(f"refs/mask_{name}.png", 0)
    ys, xs = np.where(m > 0); st = ys.min()
    rows = [(m[y] > 0).sum() for y in range(st, ys.max())]; sw = max(rows[:int(len(rows) * 0.6)])
    scx = np.mean([np.where(m[y] > 0)[0].mean() for y in range(st, st + int(len(rows) * 0.6)) if (m[y] > 0).any()])
    a = cv2.GaussianBlur(cv2.erode(m, np.ones((13, 13), np.uint8)), (0, 0), 3).astype(np.float32) / 255
    return src, a, st, sw, scx
R = [ref(n) for n in NAMES]
def track(d):
    B = [r[d] for r in BB]; ok = [i for i, b in enumerate(B) if b]
    B = [b if b else B[min(ok, key=lambda j: abs(j - i))] for i, b in enumerate(B)]
    def sm(k, r):
        v = np.array([b[k] for b in B], float); o = v.copy()
        for i in range(len(v)): o[i] = np.median(v[max(0, i - r):i + r + 1])
        return o
    return sm("cx", SM), sm("top", SM), sm("w", 4), np.clip(sm("ang", 3), -12, 12)
T = [track(d) for d in range(6)]
out = cv2.VideoWriter(outp, cv2.VideoWriter_fourcc(*"mp4v"), 24, (W, H)); mx = 0
for i in range(N):
    ff = F[i].astype(np.float32); o = ff.copy()
    hp = HP * (ff - cv2.GaussianBlur(ff, (0, 0), 1.5))
    for d in range(6):
        src, a, st, sw, scx = R[d]; cx, top, w, ang = (t[i] for t in T[d])
        s = w * SC / sw; mx = max(mx, s)
        M = np.array([[s, 0, cx - s * scx], [0, s, top - 1 - s * st]], np.float32)
        Rm = cv2.getRotationMatrix2D((float(cx), float(top + w * 0.7)), float(ang), 1.0)
        M = (np.vstack([Rm, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2]
        fw = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_AREA); aw = cv2.warpAffine(a, M, (W, H))[..., None]
        fw = cv2.GaussianBlur(fw * TINT, (0, 0), 0.6) + hp
        o = o * (1 - aw) + fw * aw
    out.write(o.clip(0, 255).astype(np.uint8))
out.release(); print("max scale", round(mx, 2), "frames", N)
