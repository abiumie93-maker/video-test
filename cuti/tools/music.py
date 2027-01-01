"""(cuti) holiday-vlog variant: 104 BPM, D major I-V-vi-IV, ukulele-ish strums + glock hook. Usage: music.py <sec> <outname>
ORIGINAL background music, synthesized from scratch (no samples, no third-party recording), so TikTok's audio
fingerprinting has nothing to match and the post keeps its sound ("original sound") with a beg kuning link.
  python3 tools/music.py [seconds] -> assets/music/original.wav (48 kHz stereo, -18 LUFS-ish, loops cleanly at bar ends)
Bright light-pop groove, 100 BPM, Fmaj7 - G6 - Em7 - Am7 (IV-V-iii-vi in C): soft keys, sub bass, kick/clap/hats,
pentatonic pluck hook. Deterministic (fixed seed) so the track is reproducible.
"""
import os, sys
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
BPM = 104
BEAT = 60 / BPM
BAR = 4 * BEAT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(7)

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


_PC = {}
def pluck(m, dur):
    """Karplus-Strong pluck (cached per pitch/duration)."""
    key = (m, round(dur, 2))
    if key in _PC:
        return _PC[key]
    f = hz(m); p = int(SR / f); n = int(dur * SR)
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .996
    _PC[key] = out * env(n, .002, 9, rel=.05) * .22
    return _PC[key]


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


PROG = [  # D - A - Bm - G
    ([62, 66, 69, 74], 38),
    ([61, 64, 69, 73], 45),
    ([62, 66, 71, 74], 47),
    ([62, 67, 71, 74], 43),
]
HOOK = [(0, 78), (.5, 81), (1, 83), (1.5, 81), (2.5, 78), (3, 76)]
HOOK2 = [(0, 74), (.5, 76), (1, 78), (2, 81), (3, 78)]
STRUM = [(0, 1), (1, .6), (1.5, .8), (2.5, .6), (3, .9), (3.5, .6)]   # island strum D-DU-UDU


def glock(m, dur=1.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t / .5) + .3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .12)
    return s * env(n, .002, 9, rel=.05) * .12


def shaker():
    n = int(.07 * SR); t = np.arange(n) / SR
    return sosfilt(_hp, rng.uniform(-1, 1, n)) * np.minimum(1, t / .02) * np.exp(-t / .03) * .12


for b in range(bars):
    t0 = b * BAR
    chord, root = PROG[b % 4]
    sec = "intro" if b < 2 else ("break" if b % 16 in (14, 15) else "groove")
    if sec == "intro" or sec == "break":
        for k, m in enumerate(chord):
            add(keys(m, BAR + .4), t0 + k * .012, pan=-.25 + .17 * k, g=1.0)
        for k, m in enumerate(chord):
            add(pluck(m + 12, 1.6), t0 + k * .03, pan=.2, g=.7)
    else:
        for st, g in STRUM:
            up = (st % 1) != 0
            notes = chord[::-1] if up else chord
            for k, m in enumerate(notes):
                add(pluck(m, .7), t0 + st * BEAT + k * .011, pan=.15 - .1 * k, g=g * .8)
        for k, m in enumerate(chord[:3]):
            add(keys(m - 12, BAR), t0 + k * .01, pan=-.3, g=.45)
    if sec != "intro":
        for st, d, mm in [(0, 1.4, root), (1.5, .45, root), (2, 1.0, root + 7), (3, .45, root + 12), (3.5, .45, root)]:
            add(bass(mm, d * BEAT), t0 + st * BEAT)
    if sec == "groove":
        for st in (0, 1.75, 2):
            add(kick(), t0 + st * BEAT, g=.8)
        for st in (1, 3):
            add(clap(), t0 + st * BEAT, pan=.05, g=.8)
        for k in range(16):
            add(shaker(), t0 + k * BEAT / 4 + (.01 if k % 2 else 0), pan=-.35, g=1 if k % 4 == 2 else .6)
    if sec == "groove" and (b // 4) % 2 == 1:
        for st, m in (HOOK if b % 2 == 0 else HOOK2):
            add(glock(m + 12), t0 + st * BEAT, pan=.3)
    if b % 16 == 15:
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
out = os.path.join(ROOT, "assets", "music", (sys.argv[2] if len(sys.argv) > 2 else "original") + ".wav")
import wave
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print(out, f"{len(mix) / SR:.1f}s", bars, "bars")
