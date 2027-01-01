import sys, time, numpy as np, torch, cv2
from PIL import Image
from diffusers import StableDiffusionXLInpaintPipeline
torch.set_num_threads(4)
seed = int(sys.argv[1]); STR = float(sys.argv[2])
X0, Y0, CW, CH = 476, 300, 768, 1024
img = Image.open("src.jpg").convert("RGB")
M = np.load("shape.npy")[Y0:Y0 + CH, X0:X0 + CW]
cx, cy, fw, fh, fy1 = np.load("geom.npy"); cx -= X0; cy -= Y0; fy1 -= Y0
a = np.asarray(img.crop((X0, Y0, X0 + CW, Y0 + CH))).astype(np.float32)
# champagne fill with volume: brighter in the middle of each fabric piece, darker at edges + soft vertical folds
d = cv2.distanceTransform((M > .5).astype(np.uint8), cv2.DIST_L2, 5)
vol = np.clip(d / 40, 0, 1) ** .6
yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
folds = np.where(yy > fy1, .06 * np.sin((xx - cx) / 23 + np.sin(yy / 70)), 0)
rng = np.random.default_rng(seed)
noise = cv2.GaussianBlur(rng.normal(0, 1, (CH, CW)).astype(np.float32), (0, 0), 20); noise /= np.abs(noise).max() + 1e-6
lum = (.80 + .22 * vol + folds + .05 * noise)[..., None]
champ = np.array([236, 214, 180], np.float32)[None, None] * lum
mm = cv2.GaussianBlur(M, (0, 0), 1.5)[..., None]
pre = a * (1 - mm) + champ * mm
Image.fromarray(np.clip(pre, 0, 255).astype(np.uint8)).save(f"pre2_{seed}.png")
mk = Image.fromarray((cv2.dilate((M > .5).astype(np.uint8), np.ones((9, 9), np.uint8)) * 255).astype(np.uint8))
pipe = StableDiffusionXLInpaintPipeline.from_pretrained("diffusers/stable-diffusion-xl-1.0-inpainting-0.1", variant="fp16", torch_dtype=torch.bfloat16)
prompt = ("realistic smartphone photo of a Malay woman wearing a light champagne beige satin bawal hijab tudung, smooth fabric wrapped "
          "around her face, covering hair, ears and neck, draping over her chest, with a matching champagne chiffon selendang shawl hanging "
          "over her shoulder and arm, soft natural folds and sheen, olive green embroidered baju kurung, fitting room, natural light, high detail")
neg = ("black hijab, dark inner cap, green hijab, olive hijab, visible hair, bare neck, deformed face, blurry, cartoon, painting, plastic, "
       "extra fingers, extra hands, text, watermark, bad anatomy")
t = time.time()
out = pipe(prompt=prompt, negative_prompt=neg, image=Image.fromarray(np.clip(pre, 0, 255).astype(np.uint8)), mask_image=mk, width=CW,
           height=CH, num_inference_steps=30, strength=STR, guidance_scale=6.5, generator=torch.Generator().manual_seed(seed)).images[0]
out.save(f"g2_{seed}.png")
# composite back: only inside the shape (feathered), face + everything else original
g = np.asarray(out).astype(np.float32)
al = cv2.GaussianBlur(M, (0, 0), 2.2)[..., None]
full = np.asarray(img).astype(np.float32).copy()
full[Y0:Y0 + CH, X0:X0 + CW] = g * al + full[Y0:Y0 + CH, X0:X0 + CW] * (1 - al)
Image.fromarray(np.clip(full, 0, 255).astype(np.uint8)).save(f"out2_{seed}.jpg", quality=95)
Image.fromarray(np.clip(full[Y0:Y0 + CH, X0:X0 + CW], 0, 255).astype(np.uint8)).save(f"p2_{seed}.jpg")
print("done", seed, STR, round(time.time() - t))
