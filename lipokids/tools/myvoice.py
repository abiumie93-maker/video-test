"""Turn the narrator lines (assets/tts/<hash>.wav, Malay male TTS) into HIS voice with Seed-VC zero-shot voice conversion
(user 2026-12-11: "Guna suara aku yang ini"). Reference = his clean car talk (t14 1.9-20.7 s).
  python3 tools/myvoice.py <seed-vc dir>   -> assets/tts/mine/<hash>.wav (48 kHz stereo, -17 LUFS); tts.say_tts then uses them."""
import glob, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VC = os.path.abspath(sys.argv[1])
mine = os.path.join(ROOT, "assets", "tts", "mine"); os.makedirs(mine, exist_ok=True)
tmp = tempfile.mkdtemp()
ref = os.path.join(tmp, "ref.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-ss", "1.9", "-to", "20.7", "-i", os.path.join(ROOT, "assets/a_t14.wav"),
                "-ac", "1", "-ar", "44100", ref], check=True)
for src in sorted(glob.glob(os.path.join(ROOT, "assets", "tts", "*.wav"))):
    h = os.path.basename(src)[:-4]
    dst = os.path.join(mine, f"{h}.wav")
    if os.path.exists(dst):
        continue
    od = os.path.join(tmp, h); os.makedirs(od)
    subprocess.run([sys.executable, "inference.py", "--source", src, "--target", ref, "--output", od, "--diffusion-steps", "25",
                    "--fp16", "False"], cwd=VC, check=True)
    out = glob.glob(os.path.join(od, "*.wav"))[0]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-i", out, "-af", "loudnorm=I=-17:TP=-2:LRA=11", "-ar", "48000", "-ac", "2", dst],
                   check=True)
    print(h, "->", dst)
