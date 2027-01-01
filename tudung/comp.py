import sys, numpy as np, cv2
seed = sys.argv[1]
X0, Y0, CW, CH = 476, 250, 768, 1024
src = cv2.imread("src.jpg").astype(np.float32)
gen = cv2.imread(f"gen_{seed}.png").astype(np.float32)
m = np.load("inpaint_mask.npy")[Y0:Y0 + CH, X0:X0 + CW]
a = cv2.GaussianBlur((m > .08).astype(np.float32), (0, 0), 4)[..., None]
out = src.copy()
reg = out[Y0:Y0 + CH, X0:X0 + CW]
out[Y0:Y0 + CH, X0:X0 + CW] = gen * a + reg * (1 - a)
cv2.imwrite(f"out_{seed}.jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 95])
cv2.imwrite(f"prev_{seed}.jpg", out[Y0:Y0 + CH, X0:X0 + CW])
