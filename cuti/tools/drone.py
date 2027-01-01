"""Drone-style shots from stills: monocular depth (Depth Anything V2 small) + 2.5D camera move with parallax.
There is no real drone footage in the upload; this turns wide scenery photos / frames into a fly-through:
near things (roofs, palms, pool edge) move and grow faster than far things (hills, sky), like a real drone.
  python3 tools/drone.py            -> assets/footage/dr_<name>_p.mp4 (1080x1920) and dr_<name>_l.mp4 (1920x1080)
"""
import os, sys, subprocess
import numpy as np
import cv2
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
FPS = 30
SHOTS = {
    # name: (source, move, seconds)   source = raw photo path or (raw video, time)
    "aerial": ("raw/FB_IMG_1798762954482.jpg", "descend", 5.0),
    "pool": ("raw/IMG_20261230_191401.jpg", "glide", 5.0),
    "cafe": (("raw/VID_20261231_195324.mp4", 4.0), "orbit", 5.0),
    "lake": (("raw/VID_20261231_102704.mp4", 1.0), "glide", 5.0),
    "garden": ("raw/IMG_20261230_181216.jpg", "rise", 5.0),
    "view": (("raw/VID_20261230_191359.mp4", 1.5), "orbit", 5.0),
    "chalet": (("raw/VID_20241223_151617.mp4", 20.0), "glide", 5.0),
}


def load(src):
    if isinstance(src, tuple):
        path, t = src
        out = f"/tmp/drone_{os.path.basename(path)}_{t}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", path, "-frames:v", "1", out], check=True)
        im = Image.open(out)
    else:
        im = ImageOps.exif_transpose(Image.open(src))
    im = im.convert("RGB")
    im.thumbnail((2600, 2600), Image.LANCZOS)
    return np.array(im)


_pipe = None


def depth(img):
    global _pipe
    if _pipe is None:
        from transformers import pipeline
        _pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")
    im = Image.fromarray(img)
    small = im.copy()
    small.thumbnail((756, 756))
    d = np.array(_pipe(small)["predicted_depth"].squeeze().cpu().numpy(), np.float32)
    d = cv2.resize(d, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
    d = (d - np.percentile(d, 2)) / (np.percentile(d, 98) - np.percentile(d, 2) + 1e-6)
    d = np.clip(d, 0, 1)                                       # 1 = near, 0 = far
    d = cv2.GaussianBlur(d, (0, 0), img.shape[1] / 160)        # soften edges -> stretch instead of tear
    return d


def ease(t):
    return t * t * (3 - 2 * t)


def render(name, img, d, move, secs, OW, OH):
    H, W = d.shape
    S0 = min(W / OW, H / OH) / 1.18       # source px per output px, with 18 % head-room for the move
    n = int(secs * FPS)
    qy, qx = np.mgrid[0:OH, 0:OW].astype(np.float32)
    cx, cy = OW / 2, OH / 2
    out = f"assets/footage/dr_{name}_{'p' if OH > OW else 'l'}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "30", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    u = OH / 100.0                          # 1 % of frame height in px
    for i in range(n):
        t = ease(i / (n - 1))
        # camera program: forward (zoom), rise (vertical parallax), lateral (horizontal parallax), roll
        if move == "glide":      # fly forward low over the scene, slight rise
            fwd, rise, lat, roll = .30 * t, 3.5 * t, 0, (-1.2 + 1.8 * t)
        elif move == "descend":  # high aerial, coming down and forward
            fwd, rise, lat, roll = .42 * t, -4 * t, 1.5 * t, (2.0 - 3.0 * t)
        elif move == "rise":     # pull up and back, revealing
            fwd, rise, lat, roll = .26 * (1 - t), 6 * t, 0, (1.0 - 1.6 * t)
        else:                    # orbit: lateral slide, near things sweep past
            fwd, rise, lat, roll = .12 + .06 * t, 1.0 * t, (-7 + 14 * t), (1.5 - 3 * t)
        a = np.deg2rad(roll)
        rx = (qx - cx) * np.cos(a) - (qy - cy) * np.sin(a)
        ry = (qx - cx) * np.sin(a) + (qy - cy) * np.cos(a)
        sx, sy = W / 2 + rx * S0, H / 2 + ry * S0
        for _ in range(2):                   # fixed-point: look up depth where we sample
            dd = cv2.remap(d, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            mag = 1 + fwd * (.35 + .65 * dd)
            par = (.15 + .85 * dd)
            sx = W / 2 + rx * S0 / mag + lat * u * S0 * (par - .5)
            sy = H / 2 + ry * S0 / mag - rise * u * S0 * (par - .5)
        fr = cv2.remap(img, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    print(out)


if __name__ == "__main__":
    names = sys.argv[1:] or list(SHOTS)
    for nm in names:
        src, move, secs = SHOTS[nm]
        img = load(src)
        d = depth(img)
        cv2.imwrite(f"/tmp/drone_depth_{nm}.jpg", (d * 255).astype(np.uint8))
        render(nm, img, d, move, secs, 1080, 1920)
        render(nm, img, d, move, secs, 1920, 1080)
