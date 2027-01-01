import numpy as np, cv2
L = lambda n: np.load(f"m_{n}.npy")
face, body, other = L("face"), L("body"), L("other")
H, W = face.shape
fb = (face > .5).astype(np.uint8)
ys, xs = np.nonzero(fb)
fx0, fx1, fy0, fy1 = xs.min(), xs.max(), ys.min(), ys.max()
fw, fh = fx1 - fx0, fy1 - fy0
cx, cy = (fx0 + fx1) / 2, (fy0 + fy1) / 2
S = np.zeros((H, W), np.uint8)
# head wrap: ellipse a bit larger than the head (covers hair + ears)
cv2.ellipse(S, (int(cx), int(cy - fh * .06)), (int(fw * .72), int(fh * .70)), 0, 0, 360, 1, -1)
# bawal drape: smooth shape from the jaw down over the shoulders to the upper chest
pts = np.array([[cx - fw * .62, cy + fh * .05], [cx - fw * .95, fy1 + fh * .35], [cx - fw * 1.18, fy1 + fh * .80],
                [cx - fw * .70, fy1 + fh * 1.02], [cx, fy1 + fh * 1.10], [cx + fw * .70, fy1 + fh * 1.02],
                [cx + fw * 1.18, fy1 + fh * .80], [cx + fw * .95, fy1 + fh * .35], [cx + fw * .62, cy + fh * .05]], np.int32)
cv2.fillPoly(S, [pts], 1)
# selendang: chiffon band over the left shoulder (viewer's left) hanging down the arm
band = np.array([[cx - fw * 1.05, fy1 + fh * .30], [cx - fw * .70, fy1 + fh * .45], [cx - fw * 1.05, fy1 + fh * 2.30],
                 [cx - fw * 1.42, fy1 + fh * 2.20]], np.int32)
cv2.fillPoly(S, [band], 1)
S = cv2.GaussianBlur(S.astype(np.float32), (0, 0), 6)
S = (S > .5).astype(np.uint8)
# face opening (forehead hairline down to chin), phone + hand stay in front
yy, xx = np.mgrid[0:H, 0:W]
opening = fb.copy()
opening[: int(fy0 + fh * .15)] = 0
opening = cv2.erode(opening, np.ones((11, 11), np.uint8))
opening &= ((((xx - cx) / (fw * .47)) ** 2 + ((yy - (cy + fh * .04)) / (fh * .52)) ** 2) <= 1).astype(np.uint8)
bb = (body > .5).astype(np.uint8)
neck = (bb & (yy < fy1 + .3 * fh) & (np.abs(xx - cx) < fw * .6)).astype(np.uint8)
front = cv2.dilate(((other > .5).astype(np.uint8) | (bb & (1 - neck))), np.ones((5, 5), np.uint8))
front[: int(fy1 - 5)] = 0          # nothing is in front of the head itself
M = S & (1 - opening) & (1 - front)
np.save("shape.npy", M.astype(np.float32))
np.save("geom.npy", np.array([cx, cy, fw, fh, fy1], np.float32))
img = cv2.imread("src.jpg").astype(np.float32)
ov = img * (1 - .6 * M[..., None]) + np.array([172, 208, 232]) * .6 * M[..., None]
cv2.imwrite("shape_ov.jpg", cv2.resize(ov, (W // 2, H // 2))[120:760, 200:620].astype(np.uint8))
