"""Original "aesthetic" ambient bed, synthesised from scratch (no samples, no third-party music -> nothing for
TikTok / YouTube to match as copyrighted music).
  python3 tools/ambient.py <seed> <root_midi> <seconds> <out.wav>
Soft detuned pad on a 4-chord loop + bell/e-piano arpeggio + warm sub + light air noise, through a long reverb."""
import sys, numpy as np, wave

SR = 48000
seed, root, secs, out = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
rng = np.random.default_rng(seed)
N = int(SR * secs)
t = np.arange(N) / SR
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)

# chord loop (semitones above root): Imaj9 - vi9 - IVmaj7 - Vsus
PROG = [[0, 4, 7, 11, 14], [-3, 0, 4, 7, 11], [-7, -3, 0, 4, 9], [-5, 0, 2, 7, 11]]
bar = 60 / 70 * 4                      # 70 bpm, 4/4
L, R = np.zeros(N), np.zeros(N)


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) ** 2
    e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e


k = 0
while k * bar < secs:
    s0 = int(k * bar * SR); n = min(int((bar + 1.2) * SR), N - s0)
    if n <= 0: break
    tt = np.arange(n) / SR
    ch = PROG[k % 4]
    e = env(n, 1.1, 1.4)
    for i, iv in enumerate(ch):
        f = hz(root + iv)
        for det, pan in ((-0.07, .25), (0.07, .75)):
            ff = f * 2 ** (det / 12)
            w = np.sin(2 * np.pi * ff * tt) + .35 * np.sin(2 * np.pi * 2 * ff * tt + 1) + .12 * np.sin(2 * np.pi * 3 * ff * tt)
            g = .05 * e * (1 + .15 * np.sin(2 * np.pi * .23 * tt + i))
            L[s0:s0 + n] += w * g * (1 - pan); R[s0:s0 + n] += w * g * pan
    # sub
    f = hz(root + ch[0] - 24)
    sub = np.sin(2 * np.pi * f * tt) * .09 * env(n, .4, 1.2)
    L[s0:s0 + n] += sub; R[s0:s0 + n] += sub
    # bell arpeggio (eighths, random skips)
    notes = [root + 12 + x for x in ch] + [root + 24 + ch[1]]
    for j in range(8):
        if rng.random() < .3: continue
        a0 = s0 + int(j * bar / 8 * SR)
        m = int(1.6 * SR); m = min(m, N - a0)
        if m <= 0: continue
        nt = notes[rng.integers(len(notes))]
        f = hz(nt); ta = np.arange(m) / SR
        w = (np.sin(2 * np.pi * f * ta) + .4 * np.sin(2 * np.pi * 2.01 * f * ta) * np.exp(-ta * 6) + .15 * np.sin(2 * np.pi * 3.98 * f * ta) * np.exp(-ta * 9))
        w *= np.exp(-ta * 2.6) * np.minimum(ta / .004, 1) * .07 * (.7 + .3 * rng.random())
        p = rng.random()
        L[a0:a0 + m] += w * (1 - p); R[a0:a0 + m] += w * p
    k += 1

# air / soft vinyl-ish noise
nz = rng.standard_normal(N)
Z = np.fft.rfft(nz); fr = np.fft.rfftfreq(N, 1 / SR)
y = np.fft.irfft(Z / (1 + (fr / 1800) ** 2), N)          # soft low-pass, numpy only


def fftconvolve(a, b):
    n = len(a) + len(b) - 1
    return np.fft.irfft(np.fft.rfft(a, n) * np.fft.rfft(b, n), n)

y /= np.abs(y).max()
L += y * .012; R += np.roll(y, 311) * .012

# reverb: exponentially decaying noise IR, FFT convolution
irn = int(2.8 * SR); ir_t = np.arange(irn) / SR
irL = rng.standard_normal(irn) * np.exp(-ir_t * 2.2); irR = rng.standard_normal(irn) * np.exp(-ir_t * 2.2)
irL /= np.sqrt((irL ** 2).sum()); irR /= np.sqrt((irR ** 2).sum())
wl, wr = fftconvolve(L, irL)[:N], fftconvolve(R, irR)[:N]
L, R = .65 * L + .55 * wl, .65 * R + .55 * wr

# fades + normalise
fade = np.ones(N); fi, fo = int(.8 * SR), int(1.8 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
L *= fade; R *= fade
pk = max(np.abs(L).max(), np.abs(R).max())
st = (np.stack([L, R], 1) / pk * .8 * 32767).astype(np.int16)
with wave.open(out, "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(st.tobytes())
print(out, secs, "s")
