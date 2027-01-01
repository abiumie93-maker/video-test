"""Audio for the vlog: natural sound of each shot (cut to the edit, 30 ms fades) + SFX + original synthesized music
(tools/music.py, ducked under speech) -> loudnorm -15 LUFS / -1.5 dBTP, muxed onto the silent render.
  python3 tools/vmix.py <proj> <render.mp4> <out.mp4>      (NOMUSIC=1 -> no music)
"""
import os, sys, json, subprocess, re
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SR = 48000
proj, ren, out = sys.argv[1:4]
P = json.load(open(f"{proj}/audio.json"))
N = int((P["total"] + .5) * SR)
mix = np.zeros((N, 2), np.float32)
_cache = {}


def load(path):
    if path not in _cache:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        _cache[path] = np.frombuffer(raw, np.float32).reshape(-1, 2)
    return _cache[path]


def place(sig, t, g):
    i = int(round(t * SR))
    if i < 0:
        sig, i = sig[-i:], 0
    n = min(len(sig), N - i)
    if n > 0:
        mix[i:i + n] += sig[:n] * g


fade = int(.03 * SR)
for a in P["aud"]:
    src = load(a["wav"])
    s = src[int(a["ms"] * SR): int((a["ms"] + a["d"]) * SR)].copy()
    if len(s) == 0:
        continue
    f = min(fade, len(s) // 2)
    ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
    s[:f] *= ramp
    s[-f:] *= ramp[::-1]
    place(s, a["t"], a["g"])
# tame ambient: normalise natural sound bed so quiet/loud phone clips sit together (speech stays on top via gains)
nat = mix.copy()
mix[:] = 0
for name, t, g in P["sfx"]:
    if g <= 0:
        continue
    s = load(f"assets/sfx/{name}.mp3")
    place(s, t - P["peak"].get(name, 0), g)
sfx = mix.copy()
mus = np.zeros_like(mix)
if os.environ.get("NOMUSIC") != "1":
    mf = f"assets/music/{os.path.basename(proj)}.wav"
    if not os.path.exists(mf):
        subprocess.run([sys.executable, "tools/music.py", str(P["total"] + 3), os.path.basename(proj)], check=True)
    m = load(mf)[:N]
    env = np.full(N, .62, np.float32)
    for a, b in P["duck"]:
        i, j = int(a * SR), int(b * SR)
        env[i:j] = .16
    # smooth the ducking (150 ms)
    k = int(.15 * SR)
    env = np.convolve(env, np.ones(k) / k, mode="same").astype(np.float32)
    fi, fo = int(.3 * SR), int(3.0 * SR)
    env[:fi] *= np.linspace(0, 1, fi)
    end = int(P["total"] * SR)
    env[end - fo:end] *= np.linspace(1, 0, fo)
    env[end:] = 0
    mus[:len(m)] = m * env[:len(m), None]
full = nat + sfx + mus
os.makedirs("renders", exist_ok=True)
raw = f"{proj}/mix_raw.wav"
import wave
full = np.clip(full, -1, 1)
w = wave.open(raw, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((full * 32767).astype(np.int16).tobytes()); w.close()
# two-pass loudnorm
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", raw, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
js = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = (f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-y", "-loglevel", "error", "-i", raw, "-af", ln, "-ar", "48000", f"{proj}/mix.wav"], check=True)
if ren != "-":
    subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-y", "-loglevel", "error", "-i", ren, "-i", f"{proj}/mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "alimiter=limit=0.8:attack=3:release=60:level=disabled", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out], check=True)
print("mixed", out)
