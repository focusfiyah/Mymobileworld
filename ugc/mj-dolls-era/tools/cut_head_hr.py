"""Cut a doll's printed head out of the real phone photo with GrabCut (box set by eye) -> refs/frontHR_NAME.jpg + refs/maskHR_NAME.png.
Usage: python3 tools/cut_head_hr.py NAME REAL.jpg X0,Y0,X1,Y1"""
import cv2, numpy as np, sys
n, real, box = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
im = cv2.imread(real); x0, y0, x1, y1 = box; pad = 120
X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(im.shape[1], x1 + pad), min(im.shape[0], y1 + pad)
c = im[Y0:Y1, X0:X1]; s = 0.5; cs = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
m = np.zeros(cs.shape[:2], np.uint8); r = (int((x0 - X0) * s), int((y0 - Y0) * s), int((x1 - x0) * s), int((y1 - y0) * s))
bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(cs, m, r, bg, fg, 6, cv2.GC_INIT_WITH_RECT)
mm = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
k, lab, st, _ = cv2.connectedComponentsWithStats(mm); mm = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8) * 255
mm = cv2.morphologyEx(mm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
mm = cv2.resize(mm, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_LINEAR); mm = (mm > 127).astype(np.uint8) * 255
cv2.imwrite(f"refs/frontHR_{n}.jpg", c, [cv2.IMWRITE_JPEG_QUALITY, 96]); cv2.imwrite(f"refs/maskHR_{n}.png", mm)
ys, xs = np.where(mm > 0); print(n, "HR head width", xs.max() - xs.min())
