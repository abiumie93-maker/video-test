import sys, time, numpy as np, torch, cv2
from PIL import Image
from diffusers import StableDiffusionXLInpaintPipeline
torch.set_num_threads(4)
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
X0, Y0, CW, CH = 476, 250, 768, 1024
img = Image.open("src.jpg").convert("RGB")
m = np.load("inpaint_mask.npy")
crop = img.crop((X0, Y0, X0 + CW, Y0 + CH))
# pre-fill the mask with champagne + soft low-frequency shading so the model keeps the colour
a = np.asarray(crop).astype(np.float32)
mm = np.clip(m[Y0:Y0 + CH, X0:X0 + CW], 0, 1)[..., None]
rng = np.random.default_rng(seed)
shade = cv2.GaussianBlur(rng.normal(0, 1, (CH, CW)).astype(np.float32), (0, 0), 28)
shade = shade / (np.abs(shade).max() + 1e-6)
champ = np.array([232, 208, 172], np.float32)[None, None, :] * (1 + .10 * shade[..., None])
a = a * (1 - mm) + champ * mm
crop = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
crop.save(f"pre_{seed}.png")
STR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.82
mk = Image.fromarray((np.clip(m[Y0:Y0 + CH, X0:X0 + CW] * 1.0, 0, 1) * 255).astype(np.uint8))
mk = mk.point(lambda v: 255 if v > 20 else 0)
pipe = StableDiffusionXLInpaintPipeline.from_pretrained("diffusers/stable-diffusion-xl-1.0-inpainting-0.1", variant="fp16", torch_dtype=torch.bfloat16)
pipe.set_progress_bar_config(disable=False)
prompt = ("photo of a Malay woman wearing a light champagne beige satin hijab tudung (champagne gold color, not green) neatly wrapped around her face, the hijab fully covers "
          "her hair, ears and neck and drapes smoothly over her chest and shoulders, a matching champagne chiffon selendang shawl over her "
          "shoulder, elegant soft fabric folds, olive green embroidered baju kurung, fitting room, natural light, realistic smartphone photo, high detail")
neg = "black hijab, dark inner cap, green hijab, olive hijab, visible hair, bare neck, bun, deformed, blurry, cartoon, painting, extra fingers, extra hands, text, watermark, bad anatomy"
t = time.time()
out = pipe(prompt=prompt, negative_prompt=neg, image=crop, mask_image=mk, width=CW, height=CH, num_inference_steps=26,
           strength=STR, guidance_scale=7.0, generator=torch.Generator().manual_seed(seed)).images[0]
out.save(f"gen_{seed}.png")
print("done", seed, round(time.time() - t), "s")
