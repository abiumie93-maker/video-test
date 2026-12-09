"""Find song boundaries in a long live recording (numpy only).
  python3 tools/songseg.py <mono16k.wav>
Features every 0.5 s: 12-bin chroma (key/harmony) + tempo (spectral-flux autocorrelation) + loudness.
Novelty = checkerboard kernel over the chroma self-similarity matrix (~20 s each side). Prints the top peaks + a tempo track."""
import sys, wave, numpy as np
w = wave.open(sys.argv[1]); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
n_fft, hop = 4096, 800                                   # 50 ms hop
nfr = (len(x) - n_fft) // hop
win = np.hanning(n_fft).astype(np.float32)
fr = np.fft.rfftfreq(n_fft, 1 / sr)
band = (fr > 80) & (fr < 2500)
pc = (np.round(12 * np.log2(fr[band] / 440)) % 12).astype(int)
CH = np.zeros((nfr, 12), np.float32); FL = np.zeros(nfr, np.float32); RMS = np.zeros(nfr, np.float32)
prev = None
for i in range(nfr):
    seg = x[i * hop:i * hop + n_fft]
    m = np.abs(np.fft.rfft(seg * win))
    np.add.at(CH[i], pc, m[band] ** 2)
    lm = np.log1p(m[:800])
    if prev is not None: FL[i] = np.maximum(lm - prev, 0).sum()
    prev = lm; RMS[i] = np.sqrt((seg ** 2).mean())
# aggregate to 0.5 s
k = 10; T = nfr // k
C = CH[:T * k].reshape(T, k, 12).mean(1); C = C / (np.linalg.norm(C, axis=1, keepdims=True) + 1e-9)
L = 20 * np.log10(RMS[:T * k].reshape(T, k).mean(1) + 1e-6)
# tempo per 0.5 s step from 8 s windows of flux
fl = FL - np.convolve(FL, np.ones(20) / 20, "same")
tempo = np.zeros(T)
for t in range(T):
    a = fl[max(0, t * k - 80):t * k + 80]
    if len(a) < 100: continue
    ac = np.correlate(a, a, "full")[len(a) - 1:]
    lags = np.arange(len(ac)); bpm = 60 / (lags * hop / sr + 1e-9)
    ok = (bpm > 70) & (bpm < 180)
    tempo[t] = bpm[ok][np.argmax(ac[ok])]
# smoothed chroma (4 s) -> SSM novelty
Cs = np.array([C[max(0, t - 4):t + 4].mean(0) for t in range(T)]); Cs /= np.linalg.norm(Cs, axis=1, keepdims=True) + 1e-9
Kh = 40
g = np.outer(np.r_[-np.ones(Kh), np.ones(Kh)], np.r_[-np.ones(Kh), np.ones(Kh)])
g *= np.outer(np.hanning(2 * Kh), np.hanning(2 * Kh))
S = Cs @ Cs.T
nov = np.zeros(T)
for t in range(Kh, T - Kh):
    nov[t] = -(S[t - Kh:t + Kh, t - Kh:t + Kh] * g).sum()
nov = (nov - nov.mean()) / (nov.std() + 1e-9)
pk = [t for t in range(1, T - 1) if nov[t] == nov[max(0, t - 30):t + 30].max() and nov[t] > .8]
fmt = lambda t: "%d:%04.1f" % (t / 2 // 60, t / 2 % 60)
print("novelty peaks:", " ".join(f"{fmt(t)}({nov[t]:.1f})" for t in pk))
print("tempo (median per 10 s) / loudness:")
row = []
for t in range(0, T, 20):
    row.append(f"{fmt(t)} {np.median(tempo[t:t+20]):5.0f} {L[t:t+20].mean():4.0f}")
    if len(row) == 6: print(" | ".join(row)); row = []
print(" | ".join(row))
np.save(sys.argv[1] + ".feat.npy", dict(C=C, L=L, tempo=tempo, nov=nov), allow_pickle=True)
