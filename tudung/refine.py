import sys, time, numpy as np, torch, cv2
from PIL import Image
from diffusers import StableDiffusionXLInpaintPipeline
torch.set_num_threads(4)
base, seed, STR = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
X0, Y0, CW, CH = 476, 300, 768, 1024
src = np.asarray(Image.open("src.jpg").convert("RGB")).astype(np.float32)
M = np.load("shape.npy")[Y0:Y0 + CH, X0:X0 + CW]
g = np.asarray(Image.open(base).convert("RGB")).astype(np.float32)
# fill any newly-masked pixels (e.g. the blue gap by the jaw) with nearby hijab colour before refining
hole = ((M > .5) & (np.abs(g - src[Y0:Y0 + CH, X0:X0 + CW]).sum(2) < 6)).astype(np.uint8)
g = cv2.inpaint(g.astype(np.uint8), hole, 9, cv2.INPAINT_TELEA).astype(np.float32)
mk = Image.fromarray((cv2.dilate((M > .5).astype(np.uint8), np.ones((7, 7), np.uint8)) * 255).astype(np.uint8))
pipe = StableDiffusionXLInpaintPipeline.from_pretrained("diffusers/stable-diffusion-xl-1.0-inpainting-0.1", variant="fp16", torch_dtype=torch.bfloat16)
prompt = ("realistic photo, light champagne beige satin hijab tudung with fine fabric texture, soft sheen and gentle natural folds, "
          "matching champagne chiffon selendang shawl, detailed cloth, natural light, high detail, sharp")
neg = "flat, plastic, cartoon, painting, blurry, green, black, visible hair, deformed, text, watermark"
t = time.time()
out = pipe(prompt=prompt, negative_prompt=neg, image=Image.fromarray(g.astype(np.uint8)), mask_image=mk, width=CW, height=CH,
           num_inference_steps=40, strength=STR, guidance_scale=6.0, generator=torch.Generator().manual_seed(seed)).images[0]
o = np.asarray(out).astype(np.float32)
al = cv2.GaussianBlur(M, (0, 0), 2.2)[..., None]
full = src.copy()
full[Y0:Y0 + CH, X0:X0 + CW] = o * al + full[Y0:Y0 + CH, X0:X0 + CW] * (1 - al)
Image.fromarray(np.clip(full, 0, 255).astype(np.uint8)).save(f"final_{seed}_{STR}.jpg", quality=95)
Image.fromarray(np.clip(full[Y0:Y0 + CH, X0:X0 + CW], 0, 255).astype(np.uint8)).save(f"pf_{seed}_{STR}.jpg")
print("done", round(time.time() - t))
