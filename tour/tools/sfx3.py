"""Synthesised SFX matching the user's reference clip (rumah Shah Alam, 2026-12-16), no samples:
  tap      short 2-3 kHz click: every text line that pops in
  shutter  double click 0.14 s apart (2nd louder, bright ~4-8 kHz): every scene cut / new big title
  flash    0.22 s noise swell + ringing bell partials (~1 s): yellow light-leak transition
Writes promo/assets/sfx/{tap,shutter,flash}.mp3 (shared bundle; peaks/durations in tools/common.py PEAK/DUR)."""
import os, subprocess, wave
import numpy as np

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "promo", "assets", "sfx")
rng = np.random.default_rng(7)


def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def env_exp(n, tau, start=0):
    t = np.arange(n) / SR - start
    return np.where(t >= 0, np.exp(-np.maximum(t, 0) / tau), 0)


def click(n, at, bright=(1500, 4500), ping=2300, thump=160, g=1.0):
    t = np.arange(n) / SR - at
    noise = band(rng.standard_normal(n), *bright) * env_exp(n, .0025, at)
    tone = np.sin(2 * np.pi * ping * t) * env_exp(n, .006, at)
    low = np.sin(2 * np.pi * thump * t) * env_exp(n, .015, at) * .25
    y = noise / (np.abs(noise).max() + 1e-9) + .5 * tone + low
    return g * y


def tap():
    n = int(.12 * SR)
    return click(n, .002)


def shutter():
    n = int(.32 * SR)
    a = click(n, .002, bright=(3000, 12000), ping=4200, thump=110, g=.5)
    b = click(n, .142, bright=(3000, 12000), ping=4200, thump=110, g=1.0)
    return a + b


def flash():
    n = int(1.3 * SR); t = np.arange(n) / SR; pk = .22
    swell = np.where(t < pk, (t / pk) ** 1.5, np.where(t < pk + .08, 1, np.exp(-(t - pk - .08) / .14)))
    noise = band(rng.standard_normal(n), 300, 12000) * swell
    noise /= np.abs(noise).max()
    bell = np.zeros(n)
    for f, a in [(165, .5), (330, .35), (585, .5), (1165, .45), (2040, .3), (2350, .2)]:
        bell += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * env_exp(n, .45, pk) * (1 + .15 * np.sin(2 * np.pi * 7 * t))
    bell *= np.clip((t - pk + .02) / .02, 0, 1)
    return .8 * noise + .5 * bell / np.abs(bell).max()


def save(name, y):
    y = y / np.abs(y).max() * .89
    wav = os.path.join(OUT, name + ".wav")
    with wave.open(wav, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-c:a", "libmp3lame", "-b:a", "192k", os.path.join(OUT, name + ".mp3")], check=True)
    os.remove(wav)
    print(name, round(len(y) / SR, 3), "s peak", round(np.abs(y).argmax() / SR, 3))


if __name__ == "__main__":
    for nm, fn in [("tap", tap), ("shutter", shutter), ("flash", flash)]:
        save(nm, fn())
