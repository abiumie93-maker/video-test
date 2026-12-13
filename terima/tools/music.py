"""ORIGINAL background music, synthesized from scratch (no samples, no third-party recording), so TikTok's audio
fingerprinting has nothing to match and the post keeps its sound ("original sound") with a beg kuning link.
  python3 tools/music.py [seconds] [variant 0-3] -> assets/music/original<variant>.wav (48 kHz stereo, -18 LUFS-ish, loops cleanly at bar ends)
Bright light-pop groove, 100 BPM, Fmaj7 - G6 - Em7 - Am7 (IV-V-iii-vi in C): soft keys, sub bass, kick/clap/hats,
pentatonic pluck hook. Deterministic (fixed seed) so the track is reproducible.
"""
import os, sys
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
VAR = int(sys.argv[2]) if len(sys.argv) > 2 else 0
SOFT = VAR == 4            # variant 4: gentle, no drums (thank-you / memory videos)
BPM = [100, 92, 108, 96, 72][VAR]
TR = [0, 2, -3, 5, 0][VAR]   # transpose (semitones)
BEAT = 60 / BPM
BAR = 4 * BEAT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(7 + VAR)

bars = int(np.ceil(float(sys.argv[1] if len(sys.argv) > 1 else 76.8) / BAR))
N = int(bars * BAR * SR) + SR
L = np.zeros(N); R = np.zeros(N)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= N:
        return
    sig = sig[:N - i] * g
    L[i:i + len(sig)] += sig * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(sig)] += sig * np.sqrt((1 + pan) / 2) * 1.414


def env(n, a, d, s=0.0, rel=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    e *= s + (1 - s) * np.exp(-np.maximum(0, t - a) / d)
    if rel:
        e *= np.clip((n / SR - t) / rel, 0, 1)
    return e


def keys(m, dur):
    """soft electric-piano-ish tone: sine + few harmonics with faster-decaying highs, slight detune."""
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.zeros(n)
    for k, (amp, dec) in enumerate([(1, 1.6), (.35, .7), (.18, .35), (.08, .2)], 1):
        s += amp * np.sin(2 * np.pi * f * k * t * (1 + .0012 * (k - 1))) * np.exp(-t / dec)
    s += .5 * np.sin(2 * np.pi * f * 1.003 * t) * np.exp(-t / 1.4)
    return s * env(n, .006, 9, rel=.08) * .16


def pluck(m, dur):
    """Karplus-Strong pluck."""
    f = hz(m); p = int(SR / f); n = int(dur * SR)
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .996
    return out * env(n, .002, 9, rel=.05) * .22


def bass(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)
    return np.tanh(1.4 * s) * env(n, .008, .5, .55, rel=.05) * .34


def kick():
    n = int(.32 * SR); t = np.arange(n) / SR
    f = 46 + 90 * np.exp(-t / .035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * .85


_bp = butter(2, [900, 6000], btype="band", fs=SR, output="sos")
_hp = butter(2, 7000, btype="high", fs=SR, output="sos")


def clap():
    n = int(.25 * SR); t = np.arange(n) / SR
    nz = sosfilt(_bp, rng.uniform(-1, 1, n))
    e = np.exp(-t / .07) * (1 + .6 * (np.sin(2 * np.pi * 90 * t) > 0) * (t < .025))
    return nz * e * .5


def hat(open_=False):
    n = int((.2 if open_ else .05) * SR); t = np.arange(n) / SR
    return sosfilt(_hp, rng.uniform(-1, 1, n)) * np.exp(-t / (.07 if open_ else .015)) * .22


CH = {"F": ([65, 69, 72, 76], 41), "G": ([67, 71, 74, 76], 43), "Em": ([64, 67, 71, 74], 40), "Am": ([69, 72, 76, 79], 45),
      "C": ([64, 67, 71, 72], 36), "Dm": ([62, 65, 69, 72], 38)}
PROG = [CH[c] for c in [["F", "G", "Em", "Am"], ["C", "G", "Am", "F"], ["Am", "F", "C", "G"], ["C", "Em", "F", "G"], ["C", "G", "Am", "F"]][VAR]]
PROG = [([m + TR for m in ch], r + TR) for ch, r in PROG]
PENTA = [72, 74, 76, 79, 81, 84, 86, 88]
_r = np.random.default_rng(100 + VAR)
def _motif():
    beats = sorted(_r.choice([0, .5, .75, 1, 1.5, 2, 2.5, 3, 3.5], size=5, replace=False))
    return [(float(t), int(_r.choice(PENTA)) + TR) for t in beats]
HOOK = [(0, 84), (.75, 81), (1.5, 79), (2, 81), (2.5, 76), (3.5, 79)] if VAR == 0 else _motif()
HOOK2 = [(0, 84), (.75, 86), (1.5, 84), (2, 81), (3, 79)] if VAR == 0 else _motif()

for b in range(bars if SOFT else 0):
    t0 = b * BAR
    chord, root = PROG[b % 4]
    for k, m in enumerate(chord):                       # sustained pad-like keys
        add(keys(m, BAR + .6), t0 + k * .02, pan=-.3 + .2 * k, g=.75)
    if b >= 1:
        add(bass(root, BAR * .95), t0, g=.7)            # soft whole-note root
    if b >= 2:                                          # quiet eighth-note arpeggio, chord tones an octave up
        arp = [chord[0] + 12, chord[1] + 12, chord[2] + 12, chord[1] + 12] * 2
        for k, m in enumerate(arp):
            add(pluck(m, .7), t0 + k * BEAT / 2, pan=(.35 if k % 2 else -.35), g=.32)
    if b >= 4 and (b // 4) % 2 == 1:
        for st, m in (HOOK if b % 2 == 0 else HOOK2):
            add(pluck(m, 1.2), t0 + st * BEAT, pan=.15, g=.55)

for b in range(0 if SOFT else bars):
    t0 = b * BAR
    chord, root = PROG[b % 4]
    sec = "intro" if b < 2 else ("break" if b % 16 in (14, 15) else "groove")
    # keys: stabs on 1 and the "and" of 2, sustained in intro/break
    if sec == "groove":
        for st, d in [(0, 1.4), (1.5, .9), (3, 1.0)]:
            for k, m in enumerate(chord):
                add(keys(m, d * BEAT + .3), t0 + st * BEAT + k * .006, pan=-.25 + .17 * k)
    else:
        for k, m in enumerate(chord):
            add(keys(m, BAR + .4), t0 + k * .012, pan=-.25 + .17 * k, g=1.1)
    if sec != "intro":
        # bass: root on 1, octave pickup
        for st, d, mm in [(0, 1.4, root), (1.5, .45, root), (2, 1.0, root), (3, .45, root + 12), (3.5, .45, root)]:
            add(bass(mm, d * BEAT), t0 + st * BEAT)
    if sec == "groove":
        for st in (0, 2, 2.75):
            add(kick(), t0 + st * BEAT)
        for st in (1, 3):
            add(clap(), t0 + st * BEAT, pan=.05)
        for k in range(8):
            add(hat(open_=(k == 7)), t0 + k * BEAT / 2 + (.012 if k % 2 else 0), pan=.35, g=.8 if k % 2 else 1)
    if sec == "groove" and (b // 4) % 2 == 1:
        for st, m in (HOOK if b % 2 == 0 else HOOK2):
            add(pluck(m, .9), t0 + st * BEAT, pan=.3)
    if b % 16 == 15:   # little fill into the next phrase
        for k in range(4):
            add(clap(), t0 + (3 + k / 4) * BEAT, g=.35 + .15 * k)

# room: short stereo reverb tail (decaying noise IR), mixed low
n = int(1.3 * SR); t = np.arange(n) / SR
irL = rng.normal(0, 1, n) * np.exp(-t / .32); irR = rng.normal(0, 1, n) * np.exp(-t / .32)
irL /= np.sqrt((irL ** 2).sum()); irR /= np.sqrt((irR ** 2).sum())
wl = fftconvolve(L, irL)[:N]; wr = fftconvolve(R, irR)[:N]
L2, R2 = L + .22 * wl, R + .22 * wr
# gentle glue + fade out on the last bar
end = int(bars * BAR * SR)
mix = np.stack([L2, R2], 1)[:end]
mix = np.tanh(mix * 1.1) / 1.1
mix *= .5 / np.max(np.abs(mix))
mix[-int(BAR * SR):] *= np.linspace(1, 0, int(BAR * SR))[:, None] ** 1.5
os.makedirs(os.path.join(ROOT, "assets", "music"), exist_ok=True)
out = os.path.join(ROOT, "assets", "music", f"original{VAR}.wav")
import wave
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print(out, f"{len(mix) / SR:.1f}s", bars, "bars")
