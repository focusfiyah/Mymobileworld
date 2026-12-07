"""Paste the real printed head (refs/front_NAME.jpg inside refs/mask_NAME.png) onto the blank head found by headbox.py.
Usage: python3 tools/paste_pose.py CLIP HEAD.json NAME OUT.mp4"""
import cv2, numpy as np, json, sys, os
SC=float(os.environ.get('SCALE','1.04')); DY=float(os.environ.get('DY','0')); HP=float(os.environ.get('HP','0.6'))
sys.path.insert(0, __file__.rsplit("/", 1)[0]); from headbox import frames
clip, hj, name, outp = sys.argv[1:5]
TINT = np.array([float(x) for x in (sys.argv[5] if len(sys.argv) > 5 else "1,1,1").split(",")], np.float32)  # B,G,R gain to match the scene light
HR = os.environ.get("HR") == "1"  # use the full-resolution cut from the real phone photo (tools/cut_head_hr.py)
src = cv2.imread(f"refs/front{'HR' if HR else ''}_{name}.jpg").astype(np.float32); m = cv2.imread(f"refs/mask{'HR' if HR else ''}_{name}.png", 0)
ys, xs = np.where(m > 0); st, sl, sr = ys.min(), xs.min(), xs.max()
# head width = widest row in the top 60% of the mask height
rows = [(m[y] > 0).sum() for y in range(st, ys.max())]; sw = max(rows[:int(len(rows) * 0.6)])
scx = np.mean([np.where(m[y] > 0)[0].mean() for y in range(st, st + int(len(rows) * 0.6)) if (m[y] > 0).any()])
ER = max(3, int(13 * m.shape[1] / 688)) | 1
a = cv2.GaussianBlur(cv2.erode(m, np.ones((ER, ER), np.uint8)), (0, 0), 3 * ER / 13).astype(np.float32) / 255
CUT = float(os.environ.get('CUT', '1'))  # keep the mask only down to this fraction of its height (chin), feathered: no collar or hair pasted on the outfit
if CUT < 1:
    hgt = ys.max() - st; yc = st + CUT * hgt; fe = 0.04 * hgt
    a *= np.clip((yc - np.arange(a.shape[0], dtype=np.float32)) / fe, 0, 1)[:, None]
F = frames(clip); B = json.load(open(hj))
ok = [i for i, b in enumerate(B) if b]
B = [b if b else B[min(ok, key=lambda j: abs(j - i))] for i, b in enumerate(B)]  # fill misses with the nearest found frame
print("filled", len(B) - len(ok), "frames")
def smooth(k, r=2):
    v = np.array([b[k] for b in B], float); o = v.copy()
    for i in range(len(v)): o[i] = np.median(v[max(0, i - r):i + r + 1])
    return o
SM = int(os.environ.get("SM", "2"))  # median radius for position; 0 = follow every stop-motion pose exactly
cx, top, w, ang = smooth("cx", SM), smooth("top", SM), smooth("w", 4), np.clip(smooth("ang", 3), -15, 15)
H, W = F[0].shape[:2]; out = cv2.VideoWriter(outp, cv2.VideoWriter_fourcc(*"mp4v"), 24, (W, H)); mx = 0
for i, f in enumerate(F):
    s = w[i] * SC / sw; mx = max(mx, s)
    M = np.array([[s, 0, cx[i] - s * scx], [0, s, top[i] - 2 + DY * w[i] - s * st]], np.float32)
    R = cv2.getRotationMatrix2D((float(cx[i]), float(top[i] + w[i] * 0.7)), float(ang[i]), 1.0)
    M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2]
    fw = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4); aw = cv2.warpAffine(a, M, (W, H))[..., None]
    ff = f.astype(np.float32)
    v = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 2]
    b_, g_, r_ = [ff[..., j] for j in range(3)]
    front = (r_ > g_ + 12) & (r_ > b_ + 12) & (v > 90)   # skin-tone mitten hands stay in front of the face
    occ = cv2.GaussianBlur(1 - cv2.dilate(front.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)[..., None]
    if os.environ.get('OCC', '1') == '1': aw = aw * occ
    fw = (cv2.GaussianBlur(fw * TINT, (0, 0), 0.7) if s < 1 else fw * TINT) + HP * (ff - cv2.GaussianBlur(ff, (0, 0), 1.5))
    o = (ff * (1 - aw) + fw * aw).clip(0, 255).astype(np.uint8)
    if os.environ.get('FILL') == '1':  # leftover black of the AI's blank head below the face (light outfits only): fill from the outfit around it
        y0, y1 = int(top[i] + w[i] * 0.9), int(min(H, top[i] + w[i] * 2.0)); x0, x1 = int(max(0, cx[i] - w[i])), int(min(W, cx[i] + w[i]))
        hole = np.zeros((H, W), np.uint8); sub = cv2.cvtColor(o[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)[..., 2] < 45
        hole[y0:y1, x0:x1] = (sub & (aw[y0:y1, x0:x1, 0] < 0.5)).astype(np.uint8) * 255
        o = cv2.inpaint(o, cv2.dilate(hole, np.ones((5, 5), np.uint8)), 6, cv2.INPAINT_TELEA)
    out.write(o)
out.release(); print("max scale", round(mx, 2), "frames", len(F))
