"""Studio relight for home talking-head footage (STUDIO format): the reference was shot in a dark room with a blue
backlight; ours is usually a bright living room. Person mask (MediaPipe selfie_multiclass, tools/cutout.py) ->
background darkened, desaturated, tinted blue + soft blur + radial glow behind the head; person kept bright with a
touch of contrast. One mp4 out (no alpha), so Hyperframes just plays it.

    python3 tools/relight.py assets/footage/main.mp4 161.0 212.0   ->  assets/footage/main_relit_161.mp4
Place with data-media-start = source_seconds - 161.0.
"""
import os, sys, subprocess
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cutout import segmenter  # noqa: E402


def main():
    src, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    out = src.rsplit(".", 1)[0] + f"_relit_{int(a)}.mp4"
    W, H, FPS = 1080, 1920, 30
    seg = segmenter()
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(a), "-i", src, "-t", str(b - a), "-vf", f"scale={W}:{H},fps={FPS}",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "30", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # blue backlight glow behind the head (upper middle) + dark corners
    glow = np.exp(-(((xx - W * .5) / (W * .55)) ** 2 + ((yy - H * .30) / (H * .28)) ** 2))[..., None]
    vign = np.clip(1 - .55 * ((((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .45) / (H * .7)) ** 2)), 0, 1)[..., None]
    tint = np.array([.32, .40, .95], np.float32)       # blue
    prev = None
    n = 0
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        small = cv2.resize(fr, (W // 4, H // 4))
        m = seg(np.ascontiguousarray(small)).astype(np.float32)
        m = cv2.resize(m, (W, H))
        m = np.clip((m - .35) / .3, 0, 1)
        m = prev * .5 + m * .5 if prev is not None else m      # temporal smoothing (less edge flicker)
        prev = m
        mm = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
        f = fr.astype(np.float32) / 255
        lum = f.mean(axis=2, keepdims=True)
        bg = cv2.GaussianBlur(f, (0, 0), 5)
        bg = (bg * .35 + lum * .65) * .34                       # desaturate + darken
        bg = bg * (.55 + .45 * tint) + glow * tint * .22        # blue cast + backlight glow
        bg *= vign
        person = np.clip((f - .5) * 1.06 + .5, 0, 1) * (.92 + .08 * vign)
        o = person * mm + bg * (1 - mm)
        enc.stdin.write((np.clip(o, 0, 1) * 255).astype(np.uint8).tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    print(out, n, "frames")


if __name__ == "__main__":
    main()
