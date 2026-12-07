"""Track the 6 blank heads in the group shot. Frame 0: the 6 topmost dark blobs on the shelf, left to right.
Then each head is tracked inside its own window (neighbours whited out), using headbox.head.
Usage: python3 tools/group_heads.py CLIP OUT.json [N_FRAMES]   -> [[box or null]*6 per frame]"""
import cv2, numpy as np, json, sys, os
os.environ.setdefault("MINY", "0")
sys.path.insert(0, __file__.rsplit("/", 1)[0]); import headbox
F = headbox.frames(sys.argv[1]); N = int(sys.argv[3]) if len(sys.argv) > 3 else len(F)
f0 = F[0]; H, W = f0.shape[:2]
dark = (cv2.cvtColor(f0, cv2.COLOR_BGR2HSV)[..., 2] < 40).astype(np.uint8)
dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(dark)
# head seeds: tops of dark blobs, each a column peak; split merged blobs by column
hsv0 = cv2.cvtColor(f0, cv2.COLOR_BGR2HSV)
white = ((hsv0[..., 2] > 200) & (hsv0[..., 1] < 40)).sum(1)
shelf = int(H * 0.4) + int(np.argmax(white[int(H * 0.4):int(H * 0.8)]))  # the white shelf board
print("shelf y", shelf)
cols = []
for x in range(W):
    ys = np.where(dark[:, x])[0]
    ys = ys[(ys > shelf - 160) & (ys < shelf - 15)]
    ok = [y for y in ys if dark[y:y + 15, x].mean() > 0.9]  # a head stays dark 15 px down; a vase rim does not
    cols.append(ok[0] if ok else H)
cols = np.array(cols, float)
seeds = []
order = np.argsort(cols)
for x in order:
    if cols[x] >= H: break
    if all(abs(x - s) > 45 for s in seeds): seeds.append(int(x))
    if len(seeds) == 6: break
seeds.sort(); print("seed x", seeds, "tops", [int(cols[s]) for s in seeds])
sp = np.median(np.diff(seeds))
out = []; prev = [None] * 6
def masked(f, cx, half):
    g = f.copy(); x0, x1 = int(max(0, cx - half)), int(min(W, cx + half))
    g[:, :x0] = 255; g[:, x1:] = 255; return g
for i in range(N):
    f = F[i]; row = []
    for d in range(6):
        if prev[d] is None:
            cx = seeds[d]; g = masked(f, cx, sp * 0.5)
            p0 = {"cx": cx, "top": int(cols[seeds[d]]), "w": sp * 0.4, "h": int(sp * 0.6)}
        else:
            cx = prev[d]["cx"]; g = masked(f, cx, max(prev[d]["w"] * 1.3, sp * 0.45)); p0 = prev[d]
        b = headbox.head(g, p0)
        row.append(b); prev[d] = b or prev[d]
    out.append(row)
    if i > 0: sp = sp * (np.mean([r["w"] for r in row if r]) / max(1e-6, np.mean([r["w"] for r in out[-2] if r]) if any(out[-2]) else 1)) if all(row) and all(out[-2]) else sp
json.dump(out, open(sys.argv[2], "w"))
print(len(out), "frames; missing per doll", [sum(r[d] is None for r in out) for d in range(6)])
