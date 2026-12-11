"""Lipo-Kids (Rosswell) — 10 promo videos, EXPLAINER format (explainer/tools/expl.py), each < 1 min, beg kuning + FOLLOW.
  python3 tools/mkwords.py && python3 tools/gen.py v01 [v02 ...]   -> vNN/ (Hyperframes project + edit-plan.json)
  bash tools/fin.sh vNN NAME   -> render + NOMUSIC mix -> renders/NAME.mp4

Voice (all the user's own clips, no music in them): t14 (car, with the box), t10/t11 (home with the kids, mirrored
selfie -> flipped back), t2 (POV spoon + daughter tasting; burned-in captions at y~1540 hidden with a 1.3x zoom from the top),
k3 ("makan apa tu?"). t1/t0/t19 not used for sound: CapCut music bed / other product / burned claims.
Health-claim safety: no immunity / fever / allergy / focus lines on screen or in the cut voice; images with claims are not
used (only "5 bahan utama", sachet + bahan, and a crop of the box in hand without the claim list).
"""
import os, sys, json, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(os.path.dirname(HERE)), "explainer", "tools"))
from common import Edit, write_project, ROOT, WORDS
from expl import Expl, r3

GAIN = {"t14": .71, "t10": 1.0, "t11": 1.04, "t2": 1.31, "k3": 1.39}
BURNED = {"t2"}
ZOOM = "transform:scale(1.3); transform-origin:50% 0%;"
TALK = ["t14", "t10", "t11"]
_db = {}


def snap(clip, t, win=.12):
    if clip not in _db:
        w = wave.open(os.path.join(ROOT, "assets", f"a16_{clip}.wav"))
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        n = len(a) // 160
        _db[clip] = 20 * np.log10(np.sqrt((a[:n * 160].reshape(n, 160) ** 2).mean(1) + 1e-12))
    db = _db[clip]
    i0, i1 = max(0, int((t - win) * 100)), min(len(db), int((t + win) * 100) + 1)
    return round((i0 + int(np.argmin(db[i0:i1]))) / 100, 2)


class V:
    """One video: E (edit), X (explainer helpers)."""
    def __init__(self, name, text_top=1120):
        self.name = name
        self.E = Edit()
        self.X = Expl(self.E, WORDS, TALK, text_top=text_top, root=ROOT)
        self.X.cap_fix.update({"LiPo": "Lipo", "Lipo-Kids?": "Lipo-Kids?"})

    def say(self, name, clip, a, b, snap_a=True, snap_b=True, style=None):
        a = snap(clip, a) if snap_a else a
        b = snap(clip, b) if snap_b else b
        s = self.E.say(name, a, b, clip=clip)
        s["gain"] = GAIN[clip]
        st = ZOOM if (clip in BURNED and style is None) else (style or "")
        self.E.shot(s["out"], s["dur"], f"assets/footage/{clip}.mp4", a, style=st)
        return s

    def w(self, s, word, near=None):
        return self.X.w(s, word, near)

    def end(self, s):
        return self.X.end(s)

    def finish(self, cta):
        """cta = the voice segment that says 'dapatkan ... beg kuning' (shop card starts on it)."""
        E, X = self.E, self.X
        v_end = E.t
        E.hold(1.4)
        shop_end = E.t
        E.hold(2.5)
        total = r3(E.t)
        E.shot(v_end, total - v_end, "assets/footage/b17.mp4", 1.2, style="filter:blur(6px) brightness(.9);")
        X.shop("assets/img/kotak.jpg", "Lipo<i>-Kids</i>", "Rosswell &middot; 30 sachet<br>rasa oren &amp; mixberries",
               "&#10003; ada di beg kuning", cta["out"] + .15, shop_end)
        X.follow(shop_end, total)
        X.captions()
        X.camera()
        X.fade_out(total)
        X.make_cutouts()
        E.music = [(0, 0), (total, 0)]
        proj = os.path.join(ROOT, self.name)
        write_project(E, proj, total, card_lift=False, bg="#000")
        p = json.load(open(os.path.join(proj, "edit-plan.json")))
        p["music_file"] = "assets/music/inspiration.mp3"
        json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
        if not os.path.lexists(os.path.join(proj, "assets")):
            os.symlink("../assets", os.path.join(proj, "assets"))
        if total >= 60:
            raise SystemExit(f"{self.name} too long: {total}")


# ============================================================== voice lines (source seconds)
L = {
    # t14 — car, holding the box
    "A2": ("t14", 1.92, 5.95),    # Berapa yang korang sanggup spend untuk kesihatan anak korang sehari?
    "A3": ("t14", 6.10, 9.62, False),    # 10 ringgit, 20 ringgit, 30 ringgit.
    "A4": ("t14", 9.62, 11.38),   # Tak perlu, parents, sebenarnya.
    "A5": ("t14", 11.50, 17.42),  # Kita hanya perlukan 3 ringgit sahaja sehari untuk kesihatan anak-anak kita yang tersayang.
    "A6": ("t14", 17.45, 20.66),  # Dengan memberikan mereka Lipo Kids, guys.
    "A8": ("t14", 31.18, 33.42),  # Untuk anak korang yang picky eaters.
    "A9": ("t14", 33.42, 39.95),  # Yang susah sangat nak makan sayur / buah / makanan berhasiat.
    "A11": ("t14", 56.98, 58.95),  # Dalam ni ada multivitamin dan multimineral
    "A12": ("t14", 61.12, 62.75),  # Dapatkan sekarang!
    # t10 / t11 — home with the kids
    "B1": ("t10", 1.70, 4.45),    # it's time for Lipo Kids.
    "B2": ("t10", 4.62, 10.90),   # Lipo Kids ni untuk anak-anak. So dia pun dalam bentuk sachet juga. Dan dia sedap.
    "B3": ("t10", 11.92, 15.66),  # Rasa apa ya? Rasa buah-buah ya? Yang ni. Rasa buah-buah.
    "B5": ("t11", 9.48, 11.45),   # Semua Pia suka tak? Suka.
    "B5b": ("t11", 12.95, 15.25),  # Oh, sedap. Ini memang bagus.
    "B6": ("t11", 16.25, 18.10),  # Bismillah dulu. Bismillahirrahmanirrahim
    "B7": ("t11", 19.00, 21.00),  # Cakap, jemput makan guys
    "B8": ("t11", 25.30, 30.85),  # Jadi korang boleh dapatkan Lipo Kids untuk anak-anak korang dekat beg kuning dekat bawah.
    "B9": ("t11", 32.62, 38.25),  # Pada saya, ini adalah satu investment untuk kesihatan anak-anak kita.
    "B10": ("t11", 38.30, 41.95),  # Okay, bye. Bye bye.
    # t2 — POV + Sofia tasting
    "C1": ("t2", 0.22, 1.95),     # Sedap ke Lipo-Kids ni?
    "C2": ("t2", 1.94, 8.50, False),     # Okey, jom aku tunjukkan korang macam mana tekstur dia dan ... macam mana rasa dia.
    "C3": ("t2", 9.40, 15.95, False),    # Lipo-Kids ni korang boleh makan terus, ataupun campur dengan air masak, ataupun ... peti ais.
    "C4": ("t2", 15.98, 18.30),   # So ini tekstur dia lah.
    "C5": ("t2", 21.10, 23.00),   # so kita bagi dulu Sofia makan
    "C6": ("t2", 32.55, 35.62),   # Rasa macam mana, Pia? Manis! Manis kan? Ada honey.
    "C7": ("t2", 38.70, 43.20),   # Untuk satu sachet ini boleh dapatkan dua sudu, guys.
    "C8": ("t2", 48.15, 49.30),   # Memang sedap, guys.
    "C9": ("t2", 49.42, 54.82),   # So kalau anak korang jenis yang memilih makanan, memang sesuai sangat bagi dia Lipo-Kids ini.
    "C10": ("t2", 57.48, 59.98),  # dan dalam masa yang sama rasanya sedap sebab dia ada honey
    "C11": ("t2", 61.50, 64.95),  # jadi, jangan lupa guys, dapatkan terus Lipo-Kids ini dekat beg kuning
    # k3 — daughter eating a sachet at the table
    "K1": ("k3", 0.25, 1.70),     # Makan apa tu?
}


def say(v, key, **kw):
    c, a, b, *ns = L[key]
    if ns:   # hand-checked edges (whisper re-listen), no snapping
        kw.setdefault("snap_a", False); kw.setdefault("snap_b", False)
    return v.say(key, c, a, b, **kw)


T = lambda *parts: [list(p) for p in parts]   # title rows helper


# ============================================================== the 10 videos
def v01():
    """RM3 sehari — hook: berapa sanggup spend sehari?"""
    v = V("v01"); X = v.X
    a2 = say(v, "A2"); a3 = say(v, "A3"); a4 = say(v, "A4"); a5 = say(v, "A5"); a6 = say(v, "A6")
    a8 = say(v, "A8"); a9 = say(v, "A9"); a11 = say(v, "A11"); a12 = say(v, "A12")
    X.title([[("berapa korang sanggup", "sr", 84, .05)], [("spend", "sn", 116, v.w(a2, "spend")), ("sehari?", "sn gd", 116, v.w(a2, "sehari"))]],
            0, v.end(a2))
    X.title([[("RM10", "sn", 120, v.w(a3, "10")), ("RM20", "sn", 120, v.w(a3, "20")), ("RM30?", "sn rd", 120, v.w(a3, "30"))]],
            a3["out"], v.end(a3))
    X.leak(a4["out"])
    X.title([[("tak perlu", "sr rd", 110, v.w(a4, "Tak"))], [("sebenarnya", "sn", 92, v.w(a4, "sebenarnya"))]], a4["out"], v.end(a4))
    X.section("RM3", [("sahaja sehari", v.w(a5, "sahaja"))], v.w(a5, "3") - .3, v.w(a5, "untuk"), color="gd")
    X.behind("assets/footage/b17.mp4", a6["out"], v.end(a6), ms=2.0)
    X.title([[("dengan", "sr", 88, v.w(a6, "Dengan"))], [("Lipo-Kids", "sn gd", 124, v.w(a6, "Lipo"))]], v.w(a6, "Dengan"), v.end(a6))
    X.behind("assets/footage/k8.mp4", a8["out"], v.end(a9), ms=.3)
    X.title([[("anak", "sr", 92, v.w(a8, "anak")), ("picky eater?", "sn gd", 104, v.w(a8, "picky"))]], a8["out"], v.end(a8))
    X.title([[("susah makan", "sr", 84, v.w(a9, "susah"))], [("sayur", "sn", 100, v.w(a9, "sayur")), ("buah", "sn", 100, v.w(a9, "buah"))],
             [("makanan berhasiat", "sn gd", 92, v.w(a9, "berhasiat"))]], a9["out"], v.end(a9))
    X.behind("assets/img/sachet_bahan.png", a11["out"], v.end(a11), kind="img", card=True)
    X.title([[("multivitamin", "sn", 96, v.w(a11, "multivitamin"))], [("&amp; multimineral", "sr gd", 92, v.w(a11, "multimineral"))]],
            a11["out"], v.end(a11))
    v.finish(a12)


def v02():
    """Anak picky eater?"""
    v = V("v02"); X = v.X
    a8 = say(v, "A8"); a9 = say(v, "A9"); c9 = say(v, "C9"); c6 = say(v, "C6"); b3 = say(v, "B3"); c8 = say(v, "C8"); c11 = say(v, "C11")
    X.title([[("anak korang", "sr", 92, .05)], [("picky eater?", "sn gd", 124, v.w(a8, "picky"))]], 0, v.end(a8))
    X.behind("assets/footage/k8.mp4", a9["out"], v.end(a9), ms=.3)
    X.section(1, [("susah makan sayur", v.w(a9, "sayur") - .3)], a9["out"], v.w(a9, "Yang", near=35.5), color="rd", blur=False)
    X.section(2, [("susah makan buah", v.w(a9, "buah") - .3)], v.w(a9, "Yang", near=35.5), v.w(a9, "Yang", near=37.5), color="rd", blur=False)
    X.section(3, [("makanan berhasiat?", v.w(a9, "berhasiat") - .3)], v.w(a9, "Yang", near=37.5), v.end(a9), color="rd", blur=False)
    X.leak(c9["out"])
    X.title([[("memang", "sr", 90, v.w(c9, "memang")), ("sesuai", "sn gd", 110, v.w(c9, "sesuai"))]], v.w(c9, "memang"), v.end(c9))
    X.title([[("manis!", "sn gd", 120, v.w(c6, "Manis"))], [("ada", "sr", 88, v.w(c6, "honey") - .2), ("honey", "sn", 104, v.w(c6, "honey"))]],
            v.w(c6, "Manis"), v.end(c6))
    X.behind("assets/img/bahan5.jpg", b3["out"], v.end(b3), kind="img", card=True)
    X.title([[("rasa", "sr", 92, v.w(b3, "Rasa", near=14.8)), ("buah-buah", "sn gd", 104, v.w(b3, "buah-buah", near=15.0))]],
            v.w(b3, "Rasa", near=14.8), v.end(b3))
    X.title([[("memang", "sr", 92, c8["out"] + .05), ("sedap", "sn gd", 116, v.w(c8, "sedap"))]], c8["out"], v.end(c8))
    v.finish(c11)


def v03():
    """Sedap ke Lipo-Kids ni? — taste test with the kids."""
    v = V("v03"); X = v.X
    c1 = say(v, "C1"); c5 = say(v, "C5"); c6 = say(v, "C6"); b2 = say(v, "B2"); b3 = say(v, "B3"); b5 = say(v, "B5"); b5b = say(v, "B5b")
    c10 = say(v, "C10"); c11 = say(v, "C11")
    X.title([[("sedap ke", "sr", 100, .05)], [("Lipo-Kids", "sn gd", 124, .3), ("ni?", "sn", 124, .55)]], 0, v.end(c1))
    X.leak(c5["out"])
    X.title([[("tanya", "sr", 88, c5["out"] + .05), ("Sofia", "sn gd", 108, v.w(c5, "Sofia"))]], c5["out"], v.end(c5))
    X.title([[("manis!", "sn gd", 124, v.w(c6, "Manis"))], [("ada honey", "sr", 92, v.w(c6, "honey"))]], v.w(c6, "Manis"), v.end(c6))
    X.behind("assets/footage/s7.mp4", b2["out"], v.end(b2), ms=3.0)
    X.title([[("dalam bentuk", "sr", 86, v.w(b2, "bentuk") - .3)], [("sachet", "sn gd", 120, v.w(b2, "sachet"))]],
            v.w(b2, "bentuk") - .3, v.w(b2, "Dan"))
    X.title([[("rasa", "sr", 92, v.w(b3, "Rasa", near=14.8)), ("buah-buah", "sn gd", 104, v.w(b3, "buah-buah", near=15.0))]],
            v.w(b3, "Rasa", near=14.8), v.end(b3))
    X.title([[("Pia", "sr", 96, b5["out"] + .05), ("suka?", "sn gd", 116, v.w(b5, "suka"))]], b5["out"], v.end(b5))
    X.title([[("sedap", "sn gd", 124, v.w(b5b, "sedap"))]], v.w(b5b, "sedap"), v.end(b5b))
    X.behind("assets/img/kotak_tangan.jpg", c10["out"], v.end(c10), kind="img", card=True)
    X.title([[("sedap sebab", "sr", 88, v.w(c10, "sedap"))], [("ada honey", "sn gd", 112, v.w(c10, "honey"))]], v.w(c10, "sedap"), v.end(c10))
    v.finish(c11)


def v04():
    """3 cara makan Lipo-Kids."""
    v = V("v04"); X = v.X
    c3 = say(v, "C3"); c7 = say(v, "C7"); c6 = say(v, "C6"); c11 = say(v, "C11")
    X.title([[("3 cara", "sn gd", 130, .05)], [("bagi anak makan", "sr", 90, .3)]], 0, v.w(c3, "makan") - .1)
    X.section(1, [("makan terus", v.w(c3, "terus") - .2)], v.w(c3, "makan") - .1, v.w(c3, "campur") - .1, color="gd")
    X.section(2, [("campur air masak", v.w(c3, "air") - .2)], v.w(c3, "campur") - .1, v.w(c3, "biarkan") - .1, color="gd")
    X.section(3, [("sejuk beku", v.w(c3, "sejuk") - .1), ("dalam peti ais", v.w(c3, "peti") - .1)], v.w(c3, "biarkan") - .1, v.end(c3), color="gd")
    X.leak(c7["out"])
    X.title([[("1 sachet", "sn", 116, v.w(c7, "satu"))], [("=", "sr", 96, v.w(c7, "dua") - .2), ("2 sudu", "sn gd", 116, v.w(c7, "dua"))]],
            v.w(c7, "satu"), v.end(c7))
    X.title([[("manis!", "sn gd", 124, v.w(c6, "Manis"))], [("ada honey", "sr", 92, v.w(c6, "honey"))]], v.w(c6, "Manis"), v.end(c6))
    v.finish(c11)


def v05():
    """Rutin petang dengan anak-anak — Pia suka tak?"""
    v = V("v05"); X = v.X
    b5 = say(v, "B5"); b1 = say(v, "B1"); b2 = say(v, "B2"); b3 = say(v, "B3"); b6 = say(v, "B6"); b7 = say(v, "B7"); b8 = say(v, "B8")
    b10 = say(v, "B10")
    X.title([[("Pia", "sr", 100, .05), ("suka tak?", "sn gd", 118, v.w(b5, "suka"))]], 0, v.end(b5))
    X.leak(b1["out"])
    X.title([[("it's time for", "sr", 88, b1["out"] + .05)], [("Lipo-Kids", "sn gd", 124, v.w(b1, "Lipo"))]], b1["out"], v.end(b1))
    X.behind("assets/footage/s7.mp4", b2["out"], v.end(b2), ms=8.0)
    X.title([[("untuk", "sr", 86, v.w(b2, "untuk")), ("anak-anak", "sn", 104, v.w(b2, "anak-anak"))]], v.w(b2, "untuk"), v.w(b2, "So"))
    X.title([[("dalam bentuk", "sr", 86, v.w(b2, "bentuk") - .3)], [("sachet", "sn gd", 120, v.w(b2, "sachet"))]], v.w(b2, "bentuk") - .3, v.w(b2, "Dan"))
    X.title([[("dan dia", "sr", 88, v.w(b2, "Dan")), ("sedap", "sn gd", 116, v.w(b2, "sedap"))]], v.w(b2, "Dan"), v.end(b2))
    X.behind("assets/img/bahan5.jpg", b3["out"], v.end(b3), kind="img", card=True)
    X.title([[("rasa", "sr", 92, v.w(b3, "Rasa", near=14.8)), ("buah-buah", "sn gd", 104, v.w(b3, "buah-buah", near=15.0))]],
            v.w(b3, "Rasa", near=14.8), v.end(b3))
    X.title([[("bismillah", "sr gd", 104, b6["out"] + .05)]], b6["out"], v.end(b6))
    X.title([[("jemput makan", "sn", 100, v.w(b7, "Jemput"))], [("guys", "sr gd", 96, v.w(b7, "guys"))]], b7["out"], v.end(b7))
    X.title([[("bye", "sr", 110, b10["out"] + .1), ("bye!", "sn gd", 120, b10["out"] + .6)]], b10["out"], v.end(b10))
    v.finish(b8)


def v06():
    """1 sachet = 2 sudu — jimat."""
    v = V("v06"); X = v.X
    c7 = say(v, "C7"); a5 = say(v, "A5"); c6 = say(v, "C6"); c8 = say(v, "C8"); a11 = say(v, "A11"); c11 = say(v, "C11")
    X.title([[("1 sachet", "sn", 120, .05)], [("boleh dapat", "sr", 88, v.w(c7, "boleh")), ("2 sudu", "sn gd", 120, v.w(c7, "dua"))]],
            0, v.end(c7))
    X.leak(a5["out"])
    X.section("RM3", [("sahaja sehari", v.w(a5, "sahaja"))], v.w(a5, "3") - .3, v.end(a5), color="gd")
    X.title([[("manis!", "sn gd", 124, v.w(c6, "Manis"))], [("ada honey", "sr", 92, v.w(c6, "honey"))]], v.w(c6, "Manis"), v.end(c6))
    X.title([[("memang", "sr", 92, c8["out"] + .05), ("sedap", "sn gd", 116, v.w(c8, "sedap"))]], c8["out"], v.end(c8))
    X.behind("assets/img/sachet_bahan.png", a11["out"], v.end(a11), kind="img", card=True)
    X.title([[("multivitamin", "sn", 96, v.w(a11, "multivitamin"))], [("&amp; multimineral", "sr gd", 92, v.w(a11, "multimineral"))]],
            a11["out"], v.end(a11))
    v.finish(c11)


def v07():
    """Makan apa tu? — daughter eating a sachet."""
    v = V("v07"); X = v.X
    k1 = say(v, "K1"); b2 = say(v, "B2"); b3 = say(v, "B3"); c10 = say(v, "C10"); a11 = say(v, "A11"); b8 = say(v, "B8")
    X.title([[("makan", "sr", 104, .05), ("apa tu?", "sn gd", 124, .35)]], 0, v.end(k1))
    X.leak(b2["out"])
    X.title([[("Lipo-Kids", "sn gd", 120, v.w(b2, "Lipo"))], [("untuk anak-anak", "sr", 86, v.w(b2, "untuk"))]], b2["out"], v.w(b2, "So"))
    X.behind("assets/footage/s7.mp4", v.w(b2, "So"), v.end(b2), ms=14.0)
    X.title([[("bentuk", "sr", 88, v.w(b2, "bentuk")), ("sachet", "sn gd", 116, v.w(b2, "sachet"))]], v.w(b2, "bentuk") - .1, v.w(b2, "Dan"))
    X.title([[("dan dia", "sr", 88, v.w(b2, "Dan")), ("sedap", "sn gd", 116, v.w(b2, "sedap"))]], v.w(b2, "Dan"), v.end(b2))
    X.title([[("rasa", "sr", 92, v.w(b3, "Rasa", near=14.8)), ("buah-buah", "sn gd", 104, v.w(b3, "buah-buah", near=15.0))]],
            v.w(b3, "Rasa", near=14.8), v.end(b3))
    X.title([[("sebab ada", "sr", 88, v.w(c10, "sebab"))], [("honey", "sn gd", 124, v.w(c10, "honey"))]], v.w(c10, "sedap"), v.end(c10))
    X.behind("assets/img/sachet_bahan.png", a11["out"], v.end(a11), kind="img", card=True)
    X.title([[("multivitamin", "sn", 96, v.w(a11, "multivitamin"))], [("&amp; multimineral", "sr gd", 92, v.w(a11, "multimineral"))]],
            a11["out"], v.end(a11))
    v.finish(b8)


def v08():
    """Investment untuk anak-anak."""
    v = V("v08"); X = v.X
    b9 = say(v, "B9"); b5 = say(v, "B5"); b5b = say(v, "B5b"); b2 = say(v, "B2"); c6 = say(v, "C6"); c8 = say(v, "C8"); b8 = say(v, "B8")
    X.title([[("pada saya", "sr", 92, .05)], [("ini satu", "sr", 88, v.w(b9, "ini")), ("investment", "sn gd", 112, v.w(b9, "investment"))]],
            0, v.end(b9))
    X.leak(b5["out"])
    X.title([[("Pia", "sr", 100, b5["out"] + .05), ("suka?", "sn gd", 118, v.w(b5, "suka"))]], b5["out"], v.end(b5))
    X.title([[("sedap", "sn gd", 124, v.w(b5b, "sedap"))]], v.w(b5b, "sedap"), v.end(b5b))
    X.behind("assets/footage/b4.mp4", b2["out"], v.end(b2), ms=1.0)
    X.title([[("bentuk", "sr", 88, v.w(b2, "bentuk")), ("sachet", "sn gd", 116, v.w(b2, "sachet"))]], v.w(b2, "bentuk") - .1, v.w(b2, "Dan"))
    X.title([[("dan dia", "sr", 88, v.w(b2, "Dan")), ("sedap", "sn gd", 116, v.w(b2, "sedap"))]], v.w(b2, "Dan"), v.end(b2))
    X.title([[("manis!", "sn gd", 124, v.w(c6, "Manis"))], [("ada honey", "sr", 92, v.w(c6, "honey"))]], v.w(c6, "Manis"), v.end(c6))
    X.title([[("memang", "sr", 92, c8["out"] + .05), ("sedap", "sn gd", 116, v.w(c8, "sedap"))]], c8["out"], v.end(c8))
    v.finish(b8)


def v09():
    """Apa ada dalam Lipo-Kids?"""
    v = V("v09"); X = v.X
    a11 = say(v, "A11"); c10 = say(v, "C10"); b3 = say(v, "B3"); b2 = say(v, "B2"); c11 = say(v, "C11")
    X.title([[("apa ada dalam", "sr", 92, .05)], [("Lipo-Kids?", "sn gd", 124, .35)]], 0, v.w(a11, "ada") + .1)
    X.behind("assets/img/sachet_bahan.png", a11["out"], v.end(a11), kind="img", card=True)
    X.section(1, [("multivitamin &amp;", v.w(a11, "multivitamin")), ("multimineral", v.w(a11, "multimineral"))],
              v.w(a11, "ada") + .1, v.end(a11), color="gd", blur=False)
    X.section(2, [("ada honey", v.w(c10, "honey") - .2)], c10["out"], v.end(c10), color="gd")
    X.behind("assets/img/bahan5.jpg", b3["out"], v.end(b3), kind="img", card=True)
    X.section(3, [("mix berries", v.w(b3, "buah-buah", near=13.1))], b3["out"], v.end(b3), color="gd")
    X.leak(b2["out"])
    X.title([[("bentuk", "sr", 88, v.w(b2, "bentuk")), ("sachet", "sn gd", 116, v.w(b2, "sachet"))]], v.w(b2, "bentuk") - .1, v.w(b2, "Dan"))
    X.title([[("dan dia", "sr", 88, v.w(b2, "Dan")), ("sedap", "sn gd", 116, v.w(b2, "sedap"))]], v.w(b2, "Dan"), v.end(b2))
    v.finish(c11)


def v10():
    """Jom tengok tekstur + rasa (unboxing feel)."""
    v = V("v10"); X = v.X
    c2 = say(v, "C2"); c4 = say(v, "C4"); c7 = say(v, "C7"); c5 = say(v, "C5"); c6 = say(v, "C6"); c9 = say(v, "C9"); c11 = say(v, "C11")
    X.title([[("jom tengok", "sr", 96, .05)], [("tekstur", "sn", 112, v.w(c2, "tekstur")), ("&amp; rasa", "sn gd", 112, v.w(c2, "rasa"))]],
            0, v.end(c2))
    X.leak(c4["out"])
    X.title([[("ini", "sr", 96, c4["out"] + .05), ("teksturnya", "sn gd", 108, v.w(c4, "tekstur"))]], c4["out"], v.end(c4))
    X.title([[("1 sachet", "sn", 116, v.w(c7, "satu"))], [("=", "sr", 96, v.w(c7, "dua") - .2), ("2 sudu", "sn gd", 116, v.w(c7, "dua"))]],
            v.w(c7, "satu"), v.end(c7))
    X.title([[("Sofia", "sn gd", 110, v.w(c5, "Sofia")), ("rasa dulu", "sr", 88, v.w(c5, "makan"))]], c5["out"], v.end(c5))
    X.title([[("manis!", "sn gd", 124, v.w(c6, "Manis"))], [("ada honey", "sr", 92, v.w(c6, "honey"))]], v.w(c6, "Manis"), v.end(c6))
    X.title([[("anak", "sr", 92, v.w(c9, "anak")), ("memilih makanan?", "sn gd", 92, v.w(c9, "memilih"))]], v.w(c9, "anak"), v.w(c9, "memang"))
    X.title([[("memang", "sr", 90, v.w(c9, "memang")), ("sesuai", "sn gd", 110, v.w(c9, "sesuai"))]], v.w(c9, "memang"), v.end(c9))
    v.finish(c11)


ALL = dict(v01=v01, v02=v02, v03=v03, v04=v04, v05=v05, v06=v06, v07=v07, v08=v08, v09=v09, v10=v10)
if __name__ == "__main__":
    for n in sys.argv[1:] or list(ALL):
        ALL[n]()
