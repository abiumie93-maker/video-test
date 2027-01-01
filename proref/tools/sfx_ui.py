"""Synthesised UI SFX for the STUDIO format (reference: clean UI explainer, 2027-01-01), no samples:
  key      one soft keyboard key (typing = several, 55-90 ms apart, placed by studio.py)
  mouse    mouse click (down + up, 35 ms apart)
  swish    soft airy swish 0.35 s (panel slide / circle reveal)
  blip     tiny high blip (chip / pill / number pops)
  tickk    very short tick (percentage counter)
Writes promo/assets/sfx/{key,mouse,swish,blip,tickk}.mp3 (shared bundle)."""
import os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tour", "tools"))
import sfx3 as S  # band, env_exp, click, save, SR

SR = S.SR
rng = np.random.default_rng(11)


def key():
    n = int(.09 * SR)
    a = S.click(n, .002, bright=(1800, 7000), ping=3100, thump=140, g=.8)
    b = S.click(n, .030, bright=(2500, 9000), ping=3900, thump=120, g=.35)
    return a + b


def mouse():
    n = int(.1 * SR)
    return S.click(n, .002, bright=(2000, 8000), ping=2600, thump=190, g=1.0) + S.click(n, .037, bright=(2500, 9000), ping=3000, thump=150, g=.55)


def swish():
    n = int(.42 * SR); t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / .36, 0, 1)) ** 2
    y = np.zeros(n)
    for k in range(6):                                   # sliding band = airy "fff" movement
        lo = 500 + 2200 * k / 6
        seg = S.band(rng.standard_normal(n), lo, lo + 2500)
        y += seg * np.exp(-((t - .06 * k - .06) / .09) ** 2)
    return y / np.abs(y).max() * env


def blip():
    n = int(.12 * SR); t = np.arange(n) / SR
    f = 1500 + 900 * np.exp(-t / .02)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * S.env_exp(n, .03) + .3 * S.click(n, .0, bright=(3000, 9000), ping=3000, thump=200, g=.5)


def tickk():
    n = int(.05 * SR)
    return S.click(n, .001, bright=(3500, 11000), ping=5200, thump=260, g=1.0)


if __name__ == "__main__":
    for nm, fn in [("key", key), ("mouse", mouse), ("swish", swish), ("blip", blip), ("tickk", tickk)]:
        S.save(nm, fn())
