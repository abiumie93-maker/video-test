"""Synthesised dark / suspense SFX (numpy only, no samples, so nothing for TikTok to match):
  heartbeat  lub-dub low thump (1.1 s)          drone  dark evolving low drone bed (150 s, very quiet under the voice)
  glitch     digital stutter / bit-crush (.4 s)  stamp  rubber-stamp slam: thud + paper slap (1.2 s)
  boom       sub drop with long tail (2.6 s)      tick   clock tick (.1 s)
  sting      dissonant low strike + swell (2.2 s)  bleep  1 kHz censor beep (1 s; mix trims it to DUR)
Writes assets/sfx/<name>.mp3 (= promo/assets/sfx bundle via symlink); peaks/durations in tools/common.py PEAK/DUR."""
import os, subprocess, wave
import numpy as np

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx")
rng = np.random.default_rng(11)


def lp(x, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[f > hi] = 0
    return np.fft.irfft(X, len(x))


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def ex(n, tau, at=0.0):
    t = np.arange(n) / SR - at
    return np.where(t >= 0, np.exp(-np.maximum(t, 0) / tau), 0)


def thump(n, at, f0=55, g=1.0, tau=.09):
    t = np.arange(n) / SR - at
    f = f0 * (1 + 1.2 * np.exp(-np.maximum(t, 0) / .02))          # pitch drop
    ph = 2 * np.pi * np.cumsum(np.where(t >= 0, f, 0)) / SR
    return g * np.sin(ph) * ex(n, tau, at)


def heartbeat():
    n = int(1.1 * SR)
    return thump(n, .03, 52, 1.0) + thump(n, .27, 48, .75, .11)


def drone():
    n = int(150 * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for f, a, r in [(41.2, 1.0, .05), (61.7, .55, .031), (82.4, .35, .023), (87.3, .18, .017), (123.5, .12, .041)]:
        y += a * np.sin(2 * np.pi * f * t + 2 * np.sin(2 * np.pi * r * t)) * (.75 + .25 * np.sin(2 * np.pi * r * .7 * t + f))
    noise = lp(rng.standard_normal(n), 400) * .25 * (.6 + .4 * np.sin(2 * np.pi * .043 * t))
    y = y + noise
    fade = np.minimum(1, np.minimum(t / 3, (t[-1] - t) / 3))
    return y * fade


def glitch():
    n = int(.4 * SR); y = np.zeros(n); pos = 0
    while pos < n:
        L = int(rng.uniform(.012, .045) * SR)
        kind = rng.integers(3)
        seg = (np.sign(np.sin(2 * np.pi * rng.uniform(200, 1800) * np.arange(L) / SR)) if kind == 0 else
               bp(rng.standard_normal(L), 800, 9000) if kind == 1 else np.zeros(L))
        y[pos:pos + L] = seg[:max(0, min(L, n - pos))] * rng.uniform(.4, 1)
        pos += L
    y = np.round(y * 6) / 6
    return y * ex(n, .25)


def stamp():
    n = int(1.2 * SR)
    slap = bp(rng.standard_normal(n), 300, 5000) * ex(n, .012, .02)
    return thump(n, .02, 70, 1.0, .16) + .5 * slap / (np.abs(slap).max() + 1e-9)


def boom():
    n = int(2.6 * SR); t = np.arange(n) / SR
    f = 30 + 60 * np.exp(-t / .12)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * ex(n, .7, .03)
    hit = lp(rng.standard_normal(n), 1200) * ex(n, .05, .03) * .4
    return y + hit


def tick():
    n = int(.1 * SR)
    y = bp(rng.standard_normal(n), 2500, 7000) * ex(n, .004, .002)
    return y / (np.abs(y).max() + 1e-9) + .3 * np.sin(2 * np.pi * 1800 * np.arange(n) / SR) * ex(n, .01, .002)


def sting():
    n = int(2.2 * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for f in (55, 58.3, 82.4, 116.5, 164.8):                         # minor-second cluster
        y += np.sin(2 * np.pi * f * t) * ex(n, .9, .03)
    swell = bp(rng.standard_normal(n), 2000, 8000) * np.clip((t - .03) / 1.6, 0, 1) ** 2 * np.exp(-np.maximum(t - 1.6, 0) / .15) * .25
    return y / 3 + swell + thump(n, .03, 45, .8, .3)


def bleep():
    n = int(1.0 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 1000 * t)
    edge = np.minimum(1, np.minimum(t / .008, (t[-1] - t) / .008))
    return y * edge


def save(name, y, peak=-1.0):
    y = y / (np.abs(y).max() + 1e-9) * 10 ** (peak / 20)
    wav = f"/tmp/_{name}.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ac", "2", "-b:a", "192k", os.path.join(OUT, f"{name}.mp3")], check=True)
    os.remove(wav)
    print(name, round(len(y) / SR, 2), "s")


if __name__ == "__main__":
    for nm, fn in [("heartbeat", heartbeat), ("drone", drone), ("glitch", glitch), ("stamp", stamp), ("boom", boom),
                   ("tick", tick), ("sting", sting), ("bleep", bleep)]:
        save(nm, fn())
