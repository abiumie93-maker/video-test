"""Align two recordings of the same routine by chroma: for each window of A, best-matching time in B.
  python3 tools/align.py <a.wav> <b.wav> [win_s]   (songseg.py features must exist)"""
import sys, numpy as np
fa = np.load(sys.argv[1] + ".feat.npy", allow_pickle=True).item(); fb = np.load(sys.argv[2] + ".feat.npy", allow_pickle=True).item()
W = int(float(sys.argv[3] if len(sys.argv) > 3 else 12) * 2)
def prep(C):
    C = C - C.mean(1, keepdims=True); return C / (np.linalg.norm(C, axis=1, keepdims=True) + 1e-9)
A, B = prep(fa["C"]), prep(fb["C"])
S = A @ B.T                                   # frame similarity (0.5 s frames)
fmt = lambda t: "%d:%04.1f" % (t / 2 // 60, t / 2 % 60)
# diagonal sums over W frames
for a in range(0, len(A) - W, 8):
    best, bt = -9, 0
    for b in range(0, len(B) - W):
        v = np.trace(S[a:a + W, b:b + W]) / W
        if v > best: best, bt = v, b
    print(f"A {fmt(a)} -> B {fmt(bt)}  off {(bt-a)/2:+7.1f}s  sim {best:.2f}")
