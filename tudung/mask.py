import sys, numpy as np, cv2
sys.path.insert(0, "../proref/tools")
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from cutout import MODEL
img = cv2.cvtColor(cv2.imread("src.jpg"), cv2.COLOR_BGR2RGB)
H, W = img.shape[:2]
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=MODEL), output_confidence_masks=True))
# run on a crop around the main person (mirror reflection on the left is excluded)
x0, y0, x1, y1 = 430, 250, 1250, 1500
crop = np.ascontiguousarray(img[y0:y1, x0:x1])
r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=crop))
cls = [cv2.resize(np.squeeze(c.numpy_view()), (x1 - x0, y1 - y0)) for c in r.confidence_masks]
full = lambda m: np.pad(m, ((y0, H - y1), (x0, W - x1)))
names = ["bg", "hair", "body", "face", "clothes", "other"]
for n, c in zip(names, cls):
    np.save(f"m_{n}.npy", full(c).astype(np.float32))
ov = img.copy().astype(np.float32)
cols = {"hair": (255, 0, 0), "body": (0, 255, 0), "face": (0, 0, 255), "other": (255, 255, 0)}
for n, c in zip(names, cls):
    if n in cols:
        m = full(c)[..., None]
        ov = ov * (1 - .5 * m) + np.array(cols[n]) * .5 * m
cv2.imwrite("seg.jpg", cv2.cvtColor(cv2.resize(ov.astype(np.uint8), (W // 2, H // 2)), cv2.COLOR_RGB2BGR))
