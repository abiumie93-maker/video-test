"""Energy-based word timing for stretches where whisper.cpp spreads words evenly (no DTW).
Speech chunks = runs of frames above a noise-relative threshold (gaps < 70 ms merged); the known word list is split into
contiguous groups, one per chunk (DP on syllable-count vs chunk length; a chunk may be skipped as noise/breath when it is
short), then each group is spread over its chunk by syllables.
  python3 tools/align.py wa 38 60            -> prints the speech chunks of a_wa.wav 38-60 s
  align(clip, a, b, "word word ...")         -> [(word, start, end)]
"""
import os, re, sys
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOP = .01


def env(clip, a, b):
    x, sr = sf.read(os.path.join(ROOT, "assets", f"a_{clip}.wav"), start=int(a * 48000), stop=int(b * 48000))
    if x.ndim > 1:
        x = x.mean(1)
    n = int(sr * HOP)
    fr = x[: len(x) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    return db


def chunks(clip, a, b, rel=18.0, gap=.07, min_len=.06):
    db = env(clip, a, b)
    floor = np.percentile(db, 10)
    peak = np.percentile(db, 98)
    th = max(floor + 8, peak - rel)
    on = db > th
    segs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]:
                j += 1
            segs.append([i * HOP + a, j * HOP + a])
            i = j
        else:
            i += 1
    m = []
    for s in segs:
        if m and s[0] - m[-1][1] < gap:
            m[-1][1] = s[1]
        else:
            m.append(s)
    return [(round(s, 2), round(e, 2)) for s, e in m if e - s >= min_len]


def syl(w):
    return max(1, len(re.findall(r"[aeiouy]+", w.lower())))


def align(clip, a, b, text, rate=None):
    words = text.split()
    C = chunks(clip, a, b)
    S = [syl(w) for w in words]
    tot_speech = sum(e - s for s, e in C)
    rate = rate or tot_speech / sum(S)          # seconds per syllable
    W, N = len(words), len(C)
    INF = 1e9
    # dp[i][j] = best cost with first i words placed in first j chunks
    dp = [[INF] * (N + 1) for _ in range(W + 1)]
    bk = [[None] * (N + 1) for _ in range(W + 1)]
    dp[0][0] = 0
    pre = [0]
    for s_ in S:
        pre.append(pre[-1] + s_)
    for j in range(1, N + 1):
        L = C[j - 1][1] - C[j - 1][0]
        for i in range(W + 1):
            # skip chunk j (noise / breath / filler)
            if dp[i][j - 1] < INF:
                c = dp[i][j - 1] + 1.5 * L / rate + .8
                if c < dp[i][j]:
                    dp[i][j], bk[i][j] = c, (i, j - 1)
            for k in range(i):
                if dp[k][j - 1] >= INF:
                    continue
                exp = (pre[i] - pre[k]) * rate
                c = dp[k][j - 1] + abs(L - exp) / rate
                if c < dp[i][j]:
                    dp[i][j], bk[i][j] = c, (k, j - 1)
    i, j, groups = W, N, []
    while j > 0:
        k, jj = bk[i][j]
        if k < i:
            groups.append((k, i, C[j - 1]))
        i, j = k, jj
    groups.reverse()
    out = []
    for k, i, (s, e) in groups:
        tot = pre[i] - pre[k]
        t = s
        for w in range(k, i):
            d = (e - s) * S[w] / tot
            out.append((words[w], round(t, 2), round(t + d, 2)))
            t += d
    return out


if __name__ == "__main__":
    clip, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    if len(sys.argv) > 4:
        for w in align(clip, a, b, " ".join(sys.argv[4:])):
            print(f"{w[0]}|{w[1]:.2f}-{w[2]:.2f}", end="  ")
        print()
    else:
        print("  ".join(f"{s:.2f}-{e:.2f}" for s, e in chunks(clip, a, b)))
