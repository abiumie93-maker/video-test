"""Person cutout (alpha) for the "explainer" format: B-roll goes BEHIND the speaker, like the reference video.

    python3 tools/cutout.py assets/footage/c000133.mp4 [start end]  ->  assets/footage/c000133_cut.webm

MediaPipe "selfie_multiclass_256x256" (everything that is not class 0 = background is the person), temporal smoothing +
soft edge, encoded as VP9 with alpha (yuva420p, keyframe every 1 s) so Hyperframes/Chromium can layer it over the B-roll.
Model: tools/models/selfie_multiclass_256x256.tflite (downloaded on first run from storage.googleapis.com).
Needs: pip install mediapipe; apt-get install -y libegl1 libgles2.
Only the [start, end] source window is written when given (faster); place it with data-media-start = src - start.
"""
import os, subprocess, sys, urllib.request
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, "models", "selfie_multiclass_256x256.tflite")
URL = ("https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/"
       "selfie_multiclass_256x256.tflite")


def segmenter():
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    if not os.path.exists(MODEL):
        os.makedirs(os.path.dirname(MODEL), exist_ok=True)
        urllib.request.urlretrieve(URL, MODEL)
    opt = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=MODEL), output_confidence_masks=True)
    seg = vision.ImageSegmenter.create_from_options(opt)

    def run(rgb):
        r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
        return 1.0 - np.squeeze(r.confidence_masks[0].numpy_view())
    return run


def main():
    src = sys.argv[1]
    a = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    b = float(sys.argv[3]) if len(sys.argv) > 3 else None
    out = src.rsplit(".", 1)[0] + ("_cut.webm" if len(sys.argv) <= 2 else f"_cut_{a:g}.webm")
    w, h = 1080, 1920
    dec = ["ffmpeg", "-v", "error", "-ss", str(a), "-i", src] + (["-t", str(b - a)] if b else []) + \
          ["-vf", f"scale={w}:{h},fps=30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    enc = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", "30", "-i", "-",
           "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "6M", "-g", "30", "-deadline", "realtime",
           "-cpu-used", "8", "-row-mt", "1", "-auto-alt-ref", "0", "-an", out]
    run = segmenter()
    pd = subprocess.Popen(dec, stdout=subprocess.PIPE)
    pe = subprocess.Popen(enc, stdin=subprocess.PIPE)
    prev, n = None, 0
    while True:
        buf = pd.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        rgb = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        m = cv2.resize(run(np.ascontiguousarray(rgb)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
        prev = m if prev is None else .55 * m + .45 * prev          # temporal smoothing (less edge flicker)
        e = np.clip((prev - .35) / .3, 0, 1)
        e = e * e * (3 - 2 * e)                                     # smoothstep
        e = cv2.GaussianBlur(e, (0, 0), 2.2)
        rgba = np.dstack([rgb, (e * 255).astype(np.uint8)])
        pe.stdin.write(rgba.tobytes())
        n += 1
    pe.stdin.close(); pe.wait(); pd.wait()
    print(out, n, "frames", flush=True)
    os._exit(0)  # skip mediapipe teardown noise


if __name__ == "__main__":
    main()
