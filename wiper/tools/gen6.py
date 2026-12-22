"""W6 helper (from lipo6/tools/gen6.py): run(clip,a,b) keeps a source span with pauses tightened, o() maps source->output."""
import os, sys, json
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen
from gen import V, T, r3, FOOT, ROOT, write_project

KIDS = ("assets/img/kotak.jpg", "Lipo<i>-Kids</i>", "Rosswell &middot; 30 sachet<br>rasa oren &amp; mixberries", "&#10003; ada di beg kuning")
LIPO = gen.LIPO
DISC = gen.DISC
GAIN = {}


def gaps(clip, a, b, min_gap=.5, keep=.13, long_gap=2.0, long_keep=.45):
    """speech runs of clip inside [a, b]: silent stretches longer than min_gap are tightened to 2*keep (long visual
    pauses > long_gap keep 2*long_keep so the picture still breathes). Returns [(a_i, b_i)]."""
    x, sr = sf.read(os.path.join(ROOT, "assets", f"a_{clip}.wav"))
    if x.ndim > 1:
        x = x.mean(1)
    hop = int(sr * .02)
    i0, i1 = int(a * sr) // hop, int(b * sr) // hop
    seg = x[i0 * hop:i1 * hop]
    n = len(seg) // hop
    db = 20 * np.log10(np.sqrt((seg[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    thr = np.percentile(db, 80) - 24
    loud = db > thr
    out, start, k = [], a, 0
    while k < n:
        if not loud[k]:
            j = k
            while j < n and not loud[j]:
                j += 1
            ln = (j - k) * .02
            if ln >= min_gap and k > 0 and j < n:
                kp = long_keep if ln >= long_gap else keep
                ta, tb = a + k * .02 + kp, a + j * .02 - kp
                out.append((r3(start), r3(ta)))
                start = tb
            k = j
        else:
            k += 1
    out.append((r3(start), r3(b)))
    return [(p, q) for p, q in out if q - p > .08]


class W6(V):
    def __init__(self, name, talk, text_top=1130):
        super().__init__(name, talk=talk, text_top=text_top)
        self.segs = []

    def run(self, clip, a, b, **k):
        """keep source [a, b] of clip (silences tightened), lip-synced picture. Returns the segments."""
        out = []
        for p, q in gaps(clip, a, b, **k):
            s = self.E.say(f"{clip[-6:]}_{len(self.segs)}", p, q, clip=clip)
            s["gain"] = GAIN.get(clip, 1.0)
            self.E.synced(s)
            self.segs.append(s)
            out.append(s)
        return out

    def o(self, src, clip=None):
        """output time of a source second (nearest kept moment)."""
        best = None
        for s in self.segs:
            if clip and s["clip"] != clip:
                continue
            t = min(max(src, s["src_in"]), s["src_out"])
            d = abs(t - src)
            if best is None or d < best[0]:
                best = (d, r3(s["out"] + t - s["src_in"]))
        return best[1]

    def at(self, clip, word, near):
        """output time of the transcript word nearest source second `near`."""
        c = [x for x in gen.WORDS if x["file"] == clip and word.lower() in x["text"].lower()]
        c.sort(key=lambda x: abs(x["start"] - near))
        if not c or abs(c[0]["start"] - near) > 3:
            raise ValueError(f"{word} @{near} not in {clip}")
        return self.o(c[0]["start"], clip)

    def cut(self, src_t0, src_t1, clip, src, ms=0.0, **k):
        """short full-frame cutaway over his voice (output times from source seconds)."""
        return self.broll(src, self.o(src_t0, clip), self.o(src_t1, clip), ms=ms, **k)

    def back(self, src_t0, src_t1, clip, src, ms=0.0, **k):
        """clip / photo BEHIND him (top of frame, cutout on top)."""
        if src.endswith((".jpg", ".png")):
            return self.X.behind(src, self.o(src_t0, clip), self.o(src_t1, clip), kind="img", card=True, **k)
        return self.X.behind(FOOT + src + ".mp4", self.o(src_t0, clip), self.o(src_t1, clip), ms=ms, **k)

    def finish6(self, music, cta_t, shop, follow_bg, caps=True, tail=1.6):
        """shop card from cta_t (output) to voice end + tail, then follow; captions, camera, music."""
        X, E = self.X, self.E
        v_end = E.t
        shop_end = r3(max(v_end, cta_t + 2.2) + tail)
        E.hold(shop_end - v_end)
        E.hold(2.6)
        total = r3(E.t)
        E.shot(v_end, r3(shop_end - v_end), follow_bg[0], follow_bg[1], style="filter:blur(8px) brightness(.85); transform:scale(1.08);")
        X.shop(*shop, cta_t, shop_end)
        X.follow(shop_end, total, bg=follow_bg)
        if caps:
            X.captions()
        X.camera()
        X.fade_out(total)
        E.music = [(0, .12), (r3(v_end - .1), .12), (r3(v_end + .5), .4), (r3(total - .5), .4), (total, 0)]
        proj = os.path.join(ROOT, self.name)
        write_project(E, proj, total, card_lift=False, bg="#000")
        p = json.load(open(os.path.join(proj, "edit-plan.json")))
        p["music_file"] = f"assets/music/{music}.wav"
        json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
        if not os.path.lexists(os.path.join(proj, "assets")):
            os.symlink("../assets", os.path.join(proj, "assets"))
        X.make_cutouts()
        kept = sum(s["dur"] for s in self.segs)
        print(self.name, "voice ends", r3(v_end), "total", total, "kept src", r3(kept))


#__VIDEOS__

def src(clip, word, near, end=False):
    """source second of a transcript word (start, or end) nearest `near`."""
    c = [x for x in gen.WORDS if x["file"] == clip and word.lower() in x["text"].lower()]
    c.sort(key=lambda x: abs(x["start"] - near))
    if not c or abs(c[0]["start"] - near) > 3:
        raise ValueError(f"{word} @{near} not in {clip}")
    return c[0]["end"] if end else c[0]["start"]


