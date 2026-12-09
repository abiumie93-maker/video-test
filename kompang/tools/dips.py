"""Quiet dips (song-end candidates) + per-section key/tempo, from songseg.py features.
  python3 tools/dips.py <wav>   (run songseg.py first)"""
import sys, numpy as np
f = np.load(sys.argv[1] + ".feat.npy", allow_pickle=True).item()
C, L, tempo = f["C"], f["L"], f["tempo"]
T = len(L)
Ls = np.convolve(L, np.ones(2) / 2, "same")
thr = np.median(L) - 7
dips = []
t = 0
while t < T:
    if Ls[t] < thr:
        u = t
        while u < T and Ls[u] < thr: u += 1
        dips.append((t, u, Ls[t:u].min())); t = u
    t += 1
fmt = lambda t: "%d:%04.1f" % (t / 2 // 60, t / 2 % 60)
print("median dB %.1f, thr %.1f" % (np.median(L), thr))
NAMES = "C C# D D# E F F# G G# A A# B".split()
maj = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
mnr = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
def key(c):
    best = max(((np.corrcoef(c, np.roll(p, k))[0, 1], NAMES[k] + m) for k in range(12) for p, m in ((maj, ""), (mnr, "m"))))
    return "%s(%.2f)" % (best[1], best[0])
edges = [0] + [(a + b) // 2 for a, b, _ in dips] + [T]
for a, b in zip(edges[:-1], edges[1:]):
    if b - a < 6: continue
    print(f"{fmt(a)} - {fmt(b)}  {(b-a)/2:6.1f}s  key {key(C[a:b].mean(0)):10s} tempo {np.median(tempo[a:b]):4.0f}  dB {L[a:b].mean():5.1f}")
