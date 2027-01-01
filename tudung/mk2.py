import numpy as np, cv2
L = lambda n: np.load(f"m_{n}.npy")
hair, face, body, other, clothes = L("hair"), L("face"), L("body"), L("other"), L("clothes")
H, W = hair.shape
fb = (face > .5).astype(np.uint8)
ys, xs = np.nonzero(fb)
fx0, fx1, fy0, fy1 = xs.min(), xs.max(), ys.min(), ys.max()
fw, fh = fx1 - fx0, fy1 - fy0
cx = (fx0 + fx1) / 2
print("face box", fx0, fx1, fy0, fy1, fw, fh)
# neck = body-skin component touching the face bottom
bb = (body > .5).astype(np.uint8)
yy0, xx0 = np.mgrid[0:H, 0:W]
neck = (bb & (yy0 < fy1 + .3 * fh) & (np.abs(xx0 - cx) < fw * .6)).astype(np.uint8)
head = ((hair > .4) | (face > .5)).astype(np.uint8) | neck
# hijab volume around the head
hij = cv2.dilate(head, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(fw * .55), int(fw * .55))))
# drape over shoulders / chest: trapezoid from chin down
yy, xx = np.mgrid[0:H, 0:W]
top = fy1 - fh * .25
bot = fy1 + fh * 1.05
t = np.clip((yy - top) / (bot - top), 0, 1)
half = fw * (.75 + .75 * t)
drape = ((yy >= top) & (yy <= bot) & (np.abs(xx - cx) <= half)).astype(np.uint8)
# round the bottom edge
drape &= (((xx - cx) / (fw * 1.6)) ** 2 + ((yy - top) / (bot - top)) ** 2 <= 1.0).astype(np.uint8)
m = hij | drape
# keep: face core (below the hairline) and the phone + hand in front
keep = cv2.erode(fb, np.ones((15, 15), np.uint8))
keep[: int(fy0 + fh * .16)] = 0
hand = bb & (1 - neck)
front = ((other > .5).astype(np.uint8) | hand)
front = cv2.dilate(front, np.ones((7, 7), np.uint8))
m = m & (1 - keep) & (1 - front)
m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)
np.save("inpaint_mask.npy", m); np.save("keep.npy", (keep | front).astype(np.float32))
img = cv2.imread("src.jpg").astype(np.float32)
ov = img * (1 - .55 * m[..., None]) + np.array([0, 0, 255]) * .55 * m[..., None]
cv2.imwrite("mask_ov.jpg", cv2.resize(ov, (W // 2, H // 2))[120:620, 250:600])
print("crop hint x", int(cx - 384), int(cx + 384))
