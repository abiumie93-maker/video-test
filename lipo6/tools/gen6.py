"""lipo6 — 6 videos from the user's own long talking videos (CapCut exports): 3 Lipo-Kids + 3 Lipo-C (2026-12-15).
Brief: "macam biasa ... 3 lipo kids, 3 lipo C. Lipo kids tu jangan potong banyak sangat daripada video yang panjang tu.
Video yang panjang tu maintainkan, tapi selit-selit sikit video-video yang kecil ataupun gambar-gambar yang sesuai,
selit di belakang dia."
So: each video = ONE long source video kept almost whole (only silent gaps tightened, a few other-product / claim lines
dropped), with the small clips / product photos slotted in BEHIND him (cutout) or as short cutaways, key lines,
section numbers, product card + beg kuning, FOLLOW @khalidkacak. Their exports already carry burned-in text (hook titles,
subtitles in e1223, labels): our running captions stay off where they would double up.
Sound: the exports had a CapCut music bed (e1107, e1223) -> voice separated with demucs (tools/vox.sh); our own
ORIGINAL music (tools/music.py, synthesized) low under the voice.
  python3 tools/mkwords.py && python3 tools/gen6.py [k1 k2 k3 c1 c2 c3]
  NOMUSIC= bash tools/fin.sh k1 LIPOKIDS_1_UjianSemut   (etc.)
"""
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


# =========================================================================================== K1: UJIAN SEMUT (e1107)
K1 = "e1107_125353"


def k1():
    """Lipo-Kids vs air gula, semut test. Whole video kept (0-118.7 s; only silent gaps tightened), CapCut
    'thanks for watching' tail dropped. Burned-in: hook title, clock, labels -> our captions only, few lines."""
    v = W6("k1", talk=[K1]); X, E = v.X, v.E
    v.run(K1, 0.0, 118.85, min_gap=.7, keep=.2, long_keep=1.0)
    o = lambda t: v.o(t, K1)
    X.quiet += [(0, o(2.5)), (o(56.0), o(61.2))]          # burned hook title / his picture-in-picture
    E.fx("impact-bass-1", .25, .45)
    X.punch(o(1.3))
    # his face 2.6-7.5: the box behind him
    v.back(4.45, 7.5, K1, "c261215_212225", ms=.3)
    X.title(T([("gula", "sn", 116, o(src(K1, "gula", 12.0)))], [("vs", "sr", 90, o(src(K1, "LiPo", 14.6)) - .3)],
              [("Lipo-Kids", "sn gd", 124, o(src(K1, "Lipo-Kids", 14.6)))]), o(src(K1, "gula", 12.0)), o(16.3))
    X.punch(o(src(K1, "semut", 36.0)))
    X.punch(o(src(K1, "banyaknya", 71.2)), 1.16)
    X.title(T([("langsung tak ada", "sr", 88, o(src(K1, "langsung", 78.0)))], [("0 SEMUT", "sn gd", 150, o(src(K1, "semut", 79.2)))]),
            o(src(K1, "langsung", 78.0)), o(80.4), sfx="impact-bass-1")
    X.title(T([("tak ada", "sr", 88, o(src(K1, "tak", 88.8)))], [("pemanis tiruan", "sn rd", 112, o(src(K1, "pemanis", 89.2)))]),
            o(src(K1, "tak", 88.8)), o(90.0))
    X.quiet.append((o(90.0), o(93.6)))                    # burned "Honey Stevia sebagai pemanis" over his label shot
    v.cut(96.5, 99.6, K1, "c250312_163524", ms=1.0)
    X.title(T([("selamat untuk", "sr", 88, o(src(K1, "selamat", 97.3)))], [("anak-anak", "sn gd", 124, o(src(K1, "anak-anak", 98.0)))]),
            o(src(K1, "selamat", 97.3)), o(99.6))
    # his face again 104-118 (tight close-up: no room behind him) -> short cutaways while he talks
    v.cut(105.0, 107.1, K1, "c250312_163642", ms=8.0)
    v.cut(108.3, 110.9, K1, "c250215_144351", ms=1.0)
    X.title(T([("ibu &amp; ayah", "sr", 88, o(src(K1, "ibu", 108.3)))], [("tak perlu risau", "sn", 104, o(src(K1, "risau", 111.0)))]),
            o(src(K1, "ibu", 108.3)), o(113.2))
    v.cut(113.3, 115.0, K1, "c261215_212225", ms=2.0)
    X.title(T([("boleh beli", "sr", 88, o(src(K1, "beli", 113.6)))], [("tanpa waswas", "sn gd", 112, o(src(K1, "waswas", 114.4)))]),
            o(src(K1, "beli", 113.6)), o(115.0))
    v.finish6("original0", o(src(K1, "check", 115.3)), KIDS, (FOOT + K1 + ".mp4", 108.0))


# =========================================================================================== K2: RM3 SEHARI (e1223)
K2 = "e1223_205447"


def k2():
    """car talk: RM10/20/30? no, RM3 a day. Burned word-subtitles at chest -> no captions of ours, titles high.
    Dropped: "daripada korang korbankan kesihatan mereka", "yang baik untuk kesihatan anak korang" (health claims),
    "Lipo Max untuk parent" (other product) + bye + their follow card."""
    v = W6("k2", talk=[K2], text_top=300); X, E = v.X, v.E
    a1 = src(K2, "cuba", 36.0); m1 = src(K2, "multimineral", 40.5, end=True)
    v.run(K2, 0.0, src(K2, "berhasiat", 32.0, end=True) + .12)
    v.run(K2, a1 - .1, src(K2, "ni.", 38.2, end=True) + .1)
    v.run(K2, src(K2, "Dalam", 38.6) - .08, m1 + .1)
    v.run(K2, src(K2, "Okey", 42.1) - .08, src(K2, "anak.", 47.2, end=True) + .15)
    o = lambda t: v.o(t, K2)
    E.fx("impact-bass-1", .25, .4)
    # tight selfie + burned word-subtitles (RM10 / RM30 / RM3 / sayur ...): short full-frame cutaways, titles only on them
    v.cut(3.0, 5.5, K2, "c250215_144351", ms=1.0)
    v.cut(14.4, 16.9, K2, "c250907_143511", ms=0.5)
    v.cut(src(K2, "picky", 24.0) - .3, 26.0, K2, "c250312_163642", ms=12.0)
    X.title(T([("untuk yang", "sr", 88, o(src(K2, "picky", 24.0)) - .2)], [("picky eaters", "sn gd", 120, o(src(K2, "picky", 24.0)))]),
            o(src(K2, "picky", 24.0)) - .2, o(26.0), top=1150)
    v.cut(29.6, 32.6, K2, "c250312_163524", ms=2.0)
    v.cut(a1, 38.5, K2, "c261215_212251", ms=4.0)
    v.cut(38.6, m1, K2, "c261215_212236", ms=.5, sfx=None)
    X.title(T([("multivitamin", "sn", 96, o(src(K2, "multivitamin", 39.5)))], [("&amp; multimineral", "sn gd", 96, o(src(K2, "multimineral", 40.5)))]),
            o(src(K2, "multivitamin", 39.5)), o(m1), top=1150)
    v.finish6("original1", o(src(K2, "anak.", 47.2)) - .4, KIDS, (FOOT + K2 + ".mp4", 44.5), caps=False)


# =========================================================================================== K3: SATU RUMAH SELESEMA (e0511)
K3 = "e0511_205554"


def k3():
    """flu at home: him sneezing non-stop, Sofia coughing -> Lipo-C for him, Lipo-Kids for her. Whole video kept.
    0-10.8 s words unclear (sneezing) -> no captions there. Close-up selfie -> cutaways instead of behind."""
    v = W6("k3", talk=[K3], text_top=1360); X, E = v.X, v.E
    v.run(K3, 0.0, 69.8, min_gap=.7, keep=.2)
    o = lambda t: v.o(t, K3)
    X.quiet.append((0, o(10.8)))
    X.title(T([("bila selesema", "sr", 90, o(src(K3, "selesema", 7.5)))], [("bersin non-stop", "sn rd", 110, o(src(K3, "non-stop", 9.9)))]),
            o(src(K3, "paling", 6.5)), o(10.8), sfx="impact-bass-1")
    v.thumb()
    v.bignum("100x", o(src(K3, "100", 13.9)), o(16.6), top=1250, color="#F7C948", size=240)
    X.punch(o(src(K3, "100", 13.9)), 1.16)
    X.title(T([("Lipo-C", "sn gd", 112, o(src(K3, "Lipo-C", 21.0)))], [("&amp;", "sr", 84, o(src(K3, "Lipo-Kids", 22.0)) - .25),
              ("Lipo-Kids", "sn gd", 112, o(src(K3, "Lipo-Kids", 22.0)))]), o(src(K3, "Lipo-C", 21.0)), o(22.6))
    X.title(T([("Sofia pun", "sr", 90, o(src(K3, "Sofia", 22.8)))], [("batuk", "sn rd", 124, o(src(K3, "batuk", 23.4)))]),
            o(src(K3, "Sofia", 22.8)), o(24.7))
    X.quiet.append((o(30.6), o(40.5)))            # his burned article screenshots
    v.disc(DISC, o(30.8), o(40.4))
    v.cut(src(K3, "Lipo-C", 41.3), src(K3, "budak-budak", 43.0), K3, "c261215_212203", ms=.2)
    v.cut(src(K3, "budak-budak", 43.0), src(K3, "Terutamanya", 44.5), K3, "c250312_163524", ms=1.5, sfx=None)
    v.cut(src(K3, "liposomal", 45.3), src(K3, "penyerapan", 48.5) + .6, K3, "p4", ms=1.0)
    X.title(T([("liposomal", "sn gd", 110, o(src(K3, "liposomal", 45.3)))], [("ada lipid", "sr", 90, o(src(K3, "lipid", 46.8)))]),
            o(src(K3, "liposomal", 45.3)), o(src(K3, "penyerapan", 48.5)) + .6)
    X.title(T([("1 sachet", "sn gd", 124, o(src(K3, "sachet", 56.5)))], [("satu hari", "sr", 96, o(src(K3, "hari", 57.3)))]),
            o(src(K3, "sachet", 56.5)) - .2, o(58.6))
    v.disc(DISC, o(58.6), o(64.3))
    X.HTML.append('      <style>.shop{top:1240px !important}.bagb{top:1590px !important}.bagar{top:1715px !important}</style>')   # card below his face
    v.finish6("original2", o(src(K3, "dapatkan", 64.6)), KIDS, (FOOT + K3 + ".mp4", 2.0))


# =========================================================================================== C2: 3 KESAN VITAMIN C (e0617_184503)
C2 = "e0617_184503"


def c2():
    """outdoor selfie: 3 effects of vitamin C. Sections 1) 2) 3), the sachet / him drinking BEHIND him."""
    v = W6("c2", talk=[C2]); X, E = v.X, v.E
    v.run(C2, 0.0, src(C2, "dapatkan", 57.0) - .1)
    v.run(C2, src(C2, "dapatkan", 57.0) - .06, 59.45)
    o = lambda t: v.o(t, C2)
    X.quiet.append((0, o(3.7)))                    # burned hook title
    E.fx("impact-bass-1", .25, .4)
    X.punch(o(src(C2, "tiga", 1.0)))
    X.quiet += [(o(4.9), o(8.3)), (o(17.9), o(20.9)), (o(39.8), o(42.4))]   # his burned labels 1. 2. 3.
    v.back(8.4, 16.8, C2, "c260616_080644", ms=3.0)
    X.title(T([("hormon", "sr", 88, o(src(C2, "hormon", 10.5)))], [("kortisol", "sn gd", 120, o(src(C2, "cortisol", 11.3)))]),
            o(src(C2, "hormon", 10.5)), o(13.8))
    v.back(21.0, 27.0, C2, "p1", ms=2.0)
    X.title(T([("lindungi sel", "sr", 88, o(src(C2, "melindungi", 22.0)))], [("free radical", "sn rd", 116, o(src(C2, "free", 25.5)))]),
            o(src(C2, "melindungi", 22.0)), o(27.0), sfx="error")
    v.back(27.1, 36.4, C2, "p4", ms=1.5)
    v.back(42.5, 45.8, C2, "e0617_150952", ms=2.0)
    X.title(T([("bantu hasilkan", "sr", 88, o(src(C2, "penghasilan", 43.8)))], [("collagen", "sn gd", 124, o(src(C2, "collagen", 44.8)))]),
            o(src(C2, "penghasilan", 43.8)), o(45.8))
    v.back(45.9, 56.0, C2, "c260616_080644", ms=14.0)
    X.title(T([("kulit", "sr", 90, o(src(C2, "kulit", 48.0)))], [("lebih plumpy", "sn gd", 116, o(src(C2, "plumpy", 49.0)))]),
            o(src(C2, "kulit", 48.0)), o(51.0))
    v.disc(DISC, o(3.7), o(56.0))
    v.finish6("original3", o(src(C2, "dapatkan", 57.0)), LIPO, (FOOT + C2 + ".mp4", 40.0))


# =========================================================================================== C3: TAK BERCAMPUR DENGAN AIR (e0617_180539)
C3 = "e0617_180539"


def c3():
    """Lipo-C in plain water doesn't mix (fat + water) = real liposomal; how / when to take it. Ends drinking it."""
    v = W6("c3", talk=[C3]); X, E = v.X, v.E
    v.run(C3, 0.0, 54.6)
    o = lambda t: v.o(t, C3)
    X.quiet += [(0, o(3.8)), (o(13.6), o(23.0))]   # burned hook title / burned article card
    E.fx("impact-bass-1", .25, .4)
    X.title(T([("tak", "sr", 92, o(src(C3, "tak", 8.5)))], [("bercampur", "sn gd", 124, o(src(C3, "bercampur", 8.9)))]),
            o(src(C3, "tak", 8.5)), o(11.2))
    v.cut(22.2, 28.4, C3, "p3", ms=11.5)          # covers the end of his burned article card
    X.quiet.append((o(22.2), o(28.4)))            # p3 has its own subtitles
    X.title(T([("lemak", "sn gd", 112, o(src(C3, "lemak", 25.5))), ("+", "sr", 92, o(src(C3, "dengan", 25.9))),
               ("air", "sn", 112, o(src(C3, "air", 26.3)))], [("tak bercampur", "sr", 92, o(src(C3, "bercampur", 27.6)))]),
            o(src(C3, "lemak", 25.5)), o(28.3))
    v.back(28.3, 32.8, C3, "c261213_182408", ms=.5)
    v.checklist([("minum terus", o(src(C3, "minum", 29.3))), ("campur air masak", o(src(C3, "campur", 30.6)))], o(32.75), top=1000)
    v.back(32.8, 46.6, C3, "c260616_080644", ms=20.0)
    X.title(T([("waktu terbaik", "sr", 90, o(src(C3, "terbaik", 33.8)))], [("PAGI", "sn gd", 150, o(src(C3, "pagi", 36.4)))]),
            o(src(C3, "terbaik", 33.8)), o(36.96), sfx="impact-bass-1")
    v.checklist([("perut kosong", o(src(C3, "perut", 41.9))), ("30 minit &rarr; makan", o(src(C3, "setengah", 43.3)))], o(46.6), top=1000)
    v.disc(DISC, o(28.3), o(46.6))
    v.finish6("original4", o(54.0) - 1.2, LIPO, (FOOT + C3 + ".mp4", 30.0))


# =========================================================================================== C1: MANUSIA DULU BOLEH BUAT VITAMIN C (e0617_131552)
C1 = "e0617_131552"


def c1():
    """story: humans once made their own vitamin C, ancestors ate fruit, the body stopped -> we must take it in ->
    liposomal -> 2 jobs (antioxidant, collagen). Burned: small paragraph ~8-17 s, infographic ~57-66 s."""
    v = W6("c1", talk=[C1]); X, E = v.X, v.E
    v.run(C1, 0.0, 99.9)
    o = lambda t: v.o(t, C1)
    X.quiet += [(0, o(3.1)), (o(9.8), o(16.6)), (o(17.8), o(24.25)), (o(56.5), o(66.0))]   # his burned hook / paragraph / fruit line / infographic
    X.title(T([("manusia asalnya", "sr", 90, o(src(C1, "asalnya", 3.5)))], [("boleh buat", "sn", 112, o(src(C1, "cipta", 5.0)))],
              [("vitamin C sendiri", "sn gd", 112, o(src(C1, "vitamin", 5.6)))]), o(src(C1, "asalnya", 3.5)), o(7.5), sfx="impact-bass-1")
    X.title(T([("lama-lama badan", "sr", 88, o(24.3))], [("berhenti buat", "sn rd", 116, o(src(C1, "cipta", 25.5)))]),
            o(24.3), o(28.5), sfx="error")
    X.punch(o(src(C1, "bergenerasi", 33.5)))
    X.title(T([("kena ambil", "sr", 88, o(src(C1, "mengambil", 41.0)))], [("dari luar", "sn gd", 120, o(src(C1, "sumber", 43.5)))]),
            o(src(C1, "mengambil", 41.0)), o(src(C1, "terutamanya", 45.0)))
    v.back(src(C1, "terutamanya", 44.0), 52.8, C1, "c260616_080644", ms=6.0)
    X.title(T([("teknologi", "sr", 88, o(src(C1, "teknologi", 49.5)))], [("liposomal", "sn gd", 124, o(src(C1, "liposomal", 50.5)))]),
            o(src(C1, "teknologi", 49.5)), o(52.8))
    v.back(52.9, 56.4, C1, "p4", ms=4.5)
    v.back(66.2, src(C1, "kulit", 75.0) - .1, C1, "p1", ms=4.0)
    X.title(T([("serap di", "sr", 88, o(src(C1, "serap", 67.5)))], [("usus kecil", "sn gd", 116, o(src(C1, "kecil", 68.5)))]),
            o(src(C1, "serap", 67.5)), o(70.9))
    v.back(src(C1, "kulit", 75.0) - .1, 83.0, C1, "c260616_080644", ms=24.0)
    X.title(T([("jaga kulit", "sr", 90, o(src(C1, "kulit", 75.0)))], [("collagen", "sn gd", 124, o(src(C1, "collagen", 76.0)))]),
            o(src(C1, "kulit", 75.0)), o(78.5))
    X.title(T([("2", "sn gd", 150, o(src(C1, "fungsi", 84.0)))], [("fungsi utama", "sr", 92, o(src(C1, "utamanya", 84.4)))]),
            o(src(C1, "fungsi", 84.0)) - .15, o(src(C1, "Satu", 85.0)) - .05)
    v.back(src(C1, "Satu", 85.0), 92.8, C1, "e0617_150952", ms=4.0)
    v.checklist([("antioksidan", o(src(C1, "antioksidan", 85.5))), ("collagen", o(src(C1, "collagen", 86.8)))], o(92.8), top=1000)
    v.disc(DISC, o(38.2), o(92.8))
    v.finish6("original0", o(src(C1, "dapatkan", 96.0)), LIPO, (FOOT + C1 + ".mp4", 70.0))


if __name__ == "__main__":
    names = sys.argv[1:] or ["k1", "k2", "k3", "c1", "c2", "c3"]
    for n in names:
        globals()[n]()
