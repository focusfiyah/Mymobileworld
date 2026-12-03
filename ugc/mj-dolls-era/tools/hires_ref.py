"""Rebuild refs/front_NAME.jpg + mask at full resolution from the real phone photo (refs/real_*.jpg):
SIFT-match the low-res front crop into the real photo, warp the mask, crop. Writes refs/frontHR_NAME.jpg + refs/maskHR_NAME.png.
Usage: python3 tools/hires_ref.py NAME REAL.jpg"""
import cv2, numpy as np, sys
n, real = sys.argv[1], sys.argv[2]
lo = cv2.imread(f"refs/front_{n}.jpg"); m = cv2.imread(f"refs/mask_{n}.png", 0); hi = cv2.imread(real)
s = cv2.SIFT_create(); g = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
ys, xs = np.where(m > 0); pad = 40
roi = (max(0, xs.min() - pad), max(0, ys.min() - pad), min(lo.shape[1], xs.max() + pad), min(lo.shape[0], ys.max() + pad))
mk = np.zeros(m.shape, np.uint8); mk[roi[1]:roi[3], roi[0]:roi[2]] = 255
k1, d1 = s.detectAndCompute(g(lo), mk); k2, d2 = s.detectAndCompute(g(hi), None)
mt = cv2.BFMatcher().knnMatch(d1, d2, k=2); good = [a for a, b in mt if a.distance < 0.75 * b.distance]
A = np.float32([k1[a.queryIdx].pt for a in good]); B = np.float32([k2[a.trainIdx].pt for a in good])
Hm, inl = cv2.findHomography(A, B, cv2.RANSAC, 4.0)
print(n, "matches", len(good), "inliers", int(inl.sum()) if inl is not None else 0)
if inl is None or inl.sum() < 25: sys.exit("NO_MATCH")
mw = cv2.warpPerspective(m, Hm, (hi.shape[1], hi.shape[0]), flags=cv2.INTER_LINEAR)
yy, xx = np.where(mw > 127); x0, y0, x1, y1 = xx.min() - 60, yy.min() - 60, xx.max() + 60, yy.max() + 60
x0, y0 = max(0, x0), max(0, y0)
cv2.imwrite(f"refs/frontHR_{n}.jpg", hi[y0:y1, x0:x1], [cv2.IMWRITE_JPEG_QUALITY, 96]); cv2.imwrite(f"refs/maskHR_{n}.png", mw[y0:y1, x0:x1])
print(n, "HR head width", xx.max() - xx.min(), "(was", xs.max() - xs.min(), ")")
