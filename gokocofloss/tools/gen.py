"""Gokoco Oral Irrigator - 3 videos in the "affiliate fast-cut" format (pika/tools/fastcut.py).
  python3 tools/gen.py 1  -> v1  UNBOXING: c230958 (buka kotak, senyap) + b-roll, suara dari c232712
  python3 tools/gen.py 2  -> v2  TEST: cuba depan kamera (c232712) - hook pancutan "sampai ke atas"
  python3 tools/gen.py 3  -> v3  STOP CUNGKIL GIGI: masalah -> penyelesaian -> 3 langkah guna
Sound: voice + SFX only -> NOMUSIC=1 python3 tools/mix.py vN render.mp4 out.mp4"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut

V = int(sys.argv[1]) if len(sys.argv) > 1 else 1
E = Edit()
F = FastCut(E, WORDS)
A, HTML, w, end = E.add, E.html, F.w, F.end
T = "c232712"                                    # talking (3:19)
UB, JET, TANK, BATH = "c230958", "c231129", "c231335", "c231143"   # unboxing, jet at mirror, tank on/off, held in bathroom
BTN1, BTN2, USB = "c231209", "c231216", "c231354"                 # buttons close-ups, charging port
FT = lambda c: f"assets/footage/{c}.mp4"


def broll(seg, src, ms, a=None, b=None):
    a = seg["out"] if a is None else a
    b = end(seg) if b is None else b
    F.no_reframe.add(seg["name"])
    return E.shot(a, b - a, FT(src), ms)


def amb(name, a, b, clip):
    """Natural-sound stretch of a b-roll clip, picture in sync (no words)."""
    s = E.say(name, a, b, clip=clip)
    E.synced(s)
    F.no_caption.add(name)
    F.no_reframe.add(name)
    return s


# voice lines (source seconds of c232712, cut on silences with tools/snap.py, checked by window transcription)
L = dict(intro=(0.93, 9.72),         # Guys, tak lengkaplah kalau ada electric toothbrush daripada Gokoco tapi korang tak dapatkan oral irrigator
         intro2=(11.83, 14.32),      # (jeda 2 s dibuang) daripada Gokoco juga.
         guna=(18.18, 24.82),        # (pencuci gigi -tersasul- dibuang) Yang ini adalah pencuci gigi selepas korang berus gigi ataupun selepas korang makan, korang boleh cuci gigi korang menggunakan yang ini.
         kepala=(42.93, 45.75),      # Dia bagi korang empat jenis kepala, nampak?
         kepala2=(49.79, 52.73),     # ("So empat jenis kepala ni menggun.." tersekat, dibuang) Empat jenis kepala ini ada fungsi-fungsi yang berbeza.
         sesuai=(56.57, 62.45),      # So yang ini memang sangat sesuai, terutama lepas korang dah makan. So bila korang makan, korang rasa tak selesa kan?
         cungkil=(62.45, 67.59),     # Ramai ... suka sangat cungkil gigi. So itu adalah tindakan yang kurang bagus.
         bahaya=(75.01, 79.40),      # cungkil gigi guna pencungkil gigi, sebab dia keras dan dia boleh membuatkan pendarahan.
         selamat=(79.50, 83.75),     # Tapi kalau korang pakai yang ini, dia lebih selamat dan juga tembakan dia memang kuat.
         isi=(83.85, 85.90),         # So korang just isi air saja dekat sini.
         sedut=(91.67, 95.82),       # Bawah ini adalah dia punya tempat sedut air itu. Korang lock dekat sini.
         mode=(103.50, 106.26),      # dekat sini dia ada manual dengan auto.
         auto=(106.26, 109.68),      # So kalau korang terus tekan auto, dia akan tembakan kuat tahu, macam itu kan?
         wah=(115.20, 117.40),       # Wah, sampai ke atas tu. Memang kuat.
         soft=(118.00, 120.65),      # So saya cadangkan korang adjust dulu kepada soft.
         manual=(120.95, 122.40),    # Korang tekan manual.
         atas=(123.09, 126.75),      # Pergi ke atas sekali, yang soft ni, yang bawah ni boleh pergi ke pulse.
         normal=(128.03, 130.98),    # Ini normal, pulse ataupun soft.
         tembak=(130.98, 136.95),    # So bila soft, korang tembak, tekan on dan korang tembak tutup mulut. Sebab kalau tak, nanti memang dia akan tembak.
         sisa=(137.05, 143.02),      # So yang ni memang kekuatan ni okey untuk keluarkan semua makanan-makanan atau sisa-sisa makanan korang.
         tutup=(143.02, 144.40),     # So korang tutup mulut macam ni.
         klinik=(158.53, 163.25),    # So bila korang buat ni, korang akan rasa macam korang dekat klinik gigi. Sebab dia tembakan kuat kan?
         bersih=(183.65, 187.10),    # Kalau korang nak gigi korang sentiasa bersih dan tak berbau,
         cta=(174.69, 179.85))       # So kalau korang nak, boleh dapatkan Gokoco oral irrigator ni dekat beg kuning. Approved!


def say(name, key, sync=True):
    a, b = L[key]
    s = E.say(name, a, b, clip=T)
    if sync:
        E.synced(s)
    return s


def cta_block(k, j):
    F.ftag("&#10024;", "GIGI SENTIASA BERSIH", w(k, "bersih"), w(k, "tak") - .05, 60, 1180, cls="good")
    F.ftag("&#128068;", "TAK BERBAU", w(k, "tak"), end(k) - .05, 60, 1180, cls="good")
    F.pcard("assets/img/hero.jpg", "GOKOCO", "Oral Irrigator &middot; Water Flosser", "&#10003; 4 KEPALA &middot; 3 MOD",
            w(j, "dapatkan") - .05, w(j, "beg") - .15, top=1150)
    F.cta(w(j, "beg") - .1, TOTAL - .45)
    F.wbox("APPROVED &#128077;", w(j, "Approved") - .05, TOTAL - .45, top=200, size=64, cls="yel")
    F.fade_out(TOTAL)


def mode_widget(seg_on, t0, t1):
    F.meter("Tekanan air", '<span style="font-size:40px">&#128167;</span>', ["SOFT", "NORMAL", "PULSE"],
            [t0, t0 + .9, t0 + 1.8], [(t0 + .1, 40, "#3DDC84"), (t0 + 1.0, 70, "#1E9BFF"), (t0 + 1.9, 95, "#FF4D8D")],
            t0, t1, top=1020, shake=False)


if V == 1:
    # ------------------------------------------------------------ UNBOXING
    h = say("h", "intro", sync=False)          # box on the table
    h2 = say("h2", "intro2", sync=False)
    a1 = amb("a1", 25.5, 30.5, UB)             # opening the box
    s1 = say("s1", "guna", sync=False)         # device out of its bag
    s2 = say("s2", "kepala", sync=False)       # nozzles in hand
    s2b = say("s2b", "kepala2", sync=False)
    s3 = say("s3", "sesuai", sync=False)       # held in the bathroom
    a2 = amb("a2", 66.5, 71.0, UB)             # tank off
    s4 = say("s4", "isi", sync=False)          # tank on (c231335)
    s5 = say("s5", "sedut", sync=False)
    s6 = say("s6", "mode", sync=False)         # buttons close-up
    s7 = say("s7", "atas", sync=False)
    s8 = say("s8", "normal")                   # talking
    a3 = amb("a3", 0.3, 5.3, USB)              # charging port
    a4 = amb("a4", 6.0, 10.0, JET)             # jet at the mirror
    k = say("k", "bersih")
    j = say("j", "cta", sync=False)
    T_END = E.hold(1.0)
    TOTAL = round(E.t, 3)
    broll(h, UB, 1.0); broll(h2, UB, 1.0 + h["dur"])
    broll(s1, UB, 55.0)
    broll(s2, UB, 39.5); broll(s2b, UB, 39.5 + s2["dur"])
    broll(s3, BATH, 0.0, s3["out"], s3["out"] + 4.0); broll(s3, UB, 49.5, s3["out"] + 4.0)
    broll(s4, TANK, 0.5)
    broll(s5, TANK, 9.0)
    broll(s6, BTN2, 0.0)
    broll(s7, BTN1, 0.0)
    broll(j, UB, 97.5, j["out"], TOTAL)

    F.wbox("UNBOXING &#128230;", 0, h["out"] + 2.4, top=150, size=70, sfx=None, instant=True)
    F.ring(540, 860, w(h, "electric"), w(h, "oral") - .05, size=700)
    F.chrome('GOKOCO<br><span style="font-size:.26em">ORAL IRRIGATOR</span>', w(h, "oral"), end(h2) - .05, top=1060, size=200)
    F.wbox("APA DALAM KOTAK? &#128064;", a1["out"] + .1, end(a1) - .05, top=200, size=62, sfx="whoosh")
    F.chrome("PENCUCI GIGI", w(s1, "pencuci"), w(s1, "ataupun") - .05, top=1060, size=150)
    F.ftag("&#129701;", "LEPAS BERUS GIGI", w(s1, "berus"), w(s1, "makan") - .05, 60, 1180)
    F.ftag("&#127860;", "LEPAS MAKAN", w(s1, "makan"), end(s1) - .05, 60, 1180, cls="good")
    F.chrome("4 JENIS KEPALA", w(s2, "empat"), end(s2) - .05, top=1060, size=140)
    F.ring(540, 860, w(s2, "empat"), end(s2) - .05, size=760)
    F.wbox("FUNGSI BERBEZA &#9989;", s2b["out"], end(s2b) - .05, top=200, size=62)
    F.ftag("&#127860;", "SESUAI LEPAS MAKAN", w(s3, "sesuai"), w(s3, "bila") - .05, 60, 1180, cls="good")
    F.ftag("&#128553;", "RASA TAK SELESA?", w(s3, "bila"), end(s3) - .05, 60, 1180, cls="bad")
    F.checklist("DALAM KOTAK", [("Oral irrigator", a2["out"] + .5), ("4 kepala muncung", a2["out"] + 1.3),
                                ("Kabel USB", a2["out"] + 2.1), ("Pouch hitam", a2["out"] + 2.9)], a2["out"] + .1, end(a2) - .05, top=560)
    F.step("1", "ISI AIR", "CARA", s4["out"], end(s4) - .05)
    F.step("2", "LOCK TANGKI", "CARA", s5["out"], end(s5) - .05)
    F.wbox("&#128167; PENYEDUT AIR", w(s5, "sedut") - .1, w(s5, "lock") - .05, top=330, size=60)
    F.chrome("LOCK!", w(s5, "lock"), end(s5) - .05, top=1060, size=170)
    F.chips([("&#9995;", "MANUAL", "#1E9BFF"), ("&#9889;", "AUTO", "#22B565")], w(s6, "manual"), end(s6) - .05, top=1180, gap=.45)
    F.ftag("&#11014;", "ATAS = SOFT", w(s7, "atas"), w(s7, "bawah") - .05, 60, 1180, cls="good")
    F.ftag("&#11015;", "BAWAH = PULSE", w(s7, "bawah"), end(s7) - .05, 60, 1180)
    F.wbox("3 MOD TEKANAN", s8["out"], end(s8) - .05, top=200, size=64)
    mode_widget(s8, w(s8, "normal"), end(s8) - .05)
    F.wbox("&#128268; CAS GUNA USB", a3["out"] + .1, end(a3) - .05, top=200, size=64, sfx="click-soft")
    F.chrome("TEMBAKAN KUAT!", a4["out"] + .2, end(a4) - .05, top=1060, size=130, tone="hot")
    cta_block(k, j)
    for word in [(h, "oral"), (s2, "empat"), (s5, "lock"), (s6, "manual"), (k, "bersih"), (j, "beg")]:
        F.punch(w(*word))

if V == 2:
    # ------------------------------------------------------------ TEST
    h = say("h", "wah", sync=False)            # jet at the mirror (b-roll) under the real reaction
    a = say("a", "intro"); a2 = say("a2", "intro2")
    b = say("b", "guna")
    c = say("c", "kepala"); c2 = say("c2", "kepala2")
    d = say("d", "isi"); d2 = say("d2", "sedut")
    e = say("e", "mode"); e2 = say("e2", "auto")
    g = say("g", "soft"); g2 = say("g2", "manual"); g3 = say("g3", "atas"); g4 = say("g4", "normal")
    i = say("i", "tembak"); i2 = say("i2", "sisa"); i3 = say("i3", "tutup")
    dm = amb("dm", 144.40, 149.40, T)          # in the mouth (natural sound)
    kl = say("kl", "klinik")
    k = say("k", "bersih")
    j = say("j", "cta")
    T_END = E.hold(1.0)
    TOTAL = round(E.t, 3)
    broll(h, JET, 7.0)
    E.shot(T_END, TOTAL - T_END, FT(T), 179.85)

    F.vignette("40,140,255", 0, end(h))
    F.wbox("TEST ORAL IRRIGATOR &#128166;", 0, end(h) - .05, top=150, size=62, sfx=None, instant=True)
    F.chrome("SAMPAI KE ATAS!", w(h, "sampai"), w(h, "Memang") - .05, top=1060, size=120, tone="hot")
    F.chrome("KUAT GILA!", w(h, "Memang"), end(h) - .05, top=1060, size=170, tone="hot")
    E.fx("whoosh", a["out"], .45)
    F.ring(760, 700, w(a, "oral") - .1, end(a2) - .05)
    F.chrome('GOKOCO<br><span style="font-size:.26em">ORAL IRRIGATOR</span>', w(a, "oral"), end(a2) - .05, top=1060, size=200)
    F.ftag("&#129701;", "LEPAS BERUS GIGI", w(b, "berus"), w(b, "makan") - .05, 60, 1180)
    F.ftag("&#127860;", "LEPAS MAKAN", w(b, "makan"), end(b) - .05, 60, 1180, cls="good")
    F.icard("assets/img/nozzles.jpg", w(c, "empat"), end(c) - .05, top=330, size=760)
    F.chrome("4 JENIS KEPALA", w(c, "empat"), end(c) - .05, top=1100, size=130)
    F.wbox("FUNGSI BERBEZA &#9989;", c2["out"], end(c2) - .05, top=200, size=62)
    F.step("1", "ISI AIR", "CARA", d["out"], end(d) - .05)
    F.step("2", "LOCK TANGKI", "CARA", d2["out"], end(d2) - .05)
    F.icard("assets/img/tank.jpg", d["out"] + .1, w(d2, "lock") - .05, top=330, size=700)
    F.chrome("LOCK!", w(d2, "lock"), end(d2) - .05, top=1060, size=170)
    F.chips([("&#9995;", "MANUAL", "#1E9BFF"), ("&#9889;", "AUTO", "#22B565")], w(e, "manual"), end(e) - .05, top=1180, gap=.45)
    F.ftag("&#9888;", "AUTO = TERUS KUAT", w(e2, "auto"), end(e2) - .05, 60, 1180, cls="bad")
    F.wbox("TIPS: MULA DENGAN SOFT &#128161;", g["out"] + .1, end(g2) - .05, top=200, size=58, cls="yel")
    F.icard("assets/img/buttons.jpg", g3["out"] + .05, end(g4) - .05, top=330, size=700)
    F.ftag("&#11014;", "ATAS = SOFT", w(g3, "atas"), w(g3, "bawah") - .05, 60, 1180, cls="good")
    F.ftag("&#11015;", "BAWAH = PULSE", w(g3, "bawah"), end(g3) - .05, 60, 1180)
    mode_widget(g4, g4["out"] + .1, end(g4) - .05)
    F.wbox("&#9888; TUTUP MULUT!", w(i, "tutup"), end(i) - .05, top=200, size=64, cls="red")
    F.chrome("SISA MAKANAN KELUAR", w(i2, "keluarkan"), end(i2) - .05, top=1060, size=100, tone="green")
    F.wbox("JOM CUBA &#128526;", dm["out"] + .1, end(dm) - .05, top=200, size=64)
    F.chrome("MACAM DI KLINIK GIGI", w(kl, "klinik") - .3, end(kl) - .05, top=1060, size=100)
    cta_block(k, j)
    for word in [(h, "sampai"), (a, "oral"), (c, "empat"), (d2, "lock"), (e2, "auto"), (g, "soft"), (i, "tutup"), (kl, "klinik"), (j, "beg")]:
        F.punch(w(*word))

if V == 3:
    # ------------------------------------------------------------ STOP CUNGKIL GIGI
    h = say("h", "cungkil")
    h2 = say("h2", "bahaya")
    s = say("s", "selamat")
    a = say("a", "intro"); a2 = say("a2", "intro2")
    b = say("b", "guna", sync=False)
    c = say("c", "sesuai")
    d = say("d", "isi"); d2 = say("d2", "sedut")
    g = say("g", "soft")
    i = say("i", "tembak")
    i2 = say("i2", "sisa", sync=False)
    kl = say("kl", "klinik")
    k = say("k", "bersih")
    j = say("j", "cta")
    T_END = E.hold(1.0)
    TOTAL = round(E.t, 3)
    broll(s, JET, 6.5, w(s, "tembakan") - .1, end(s))
    broll(b, BATH, 0.0)
    broll(i2, JET, 14.0, i2["out"], i2["out"] + 3.0); broll(i2, TANK, 12.5, i2["out"] + 3.0)
    E.shot(T_END, TOTAL - T_END, FT(T), 179.85)

    F.vignette("255,40,40", 0, end(h2))
    F.wbox("SUKA CUNGKIL GIGI? &#129320;", 0, end(h) - .05, top=150, size=62, sfx=None, instant=True)
    F.chrome("KURANG BAGUS!", w(h, "kurang"), end(h) - .05, top=1060, size=140, tone="hot")
    F.wbox("&#9888; STOP CUNGKIL GIGI", h2["out"], end(h2) - .05, top=150, size=62, cls="red", sfx="error")
    F.ftag("&#10007;", "KERAS", w(h2, "keras"), w(h2, "pendarahan") - .05, 60, 1180, cls="bad")
    F.ftag("&#10007;", "BOLEH BERDARAH", w(h2, "pendarahan"), end(h2) - .05, 60, 1180, cls="bad")
    F.chrome("LEBIH SELAMAT", w(s, "selamat") - .2, w(s, "tembakan") - .1, top=1060, size=130, tone="green")
    F.chrome("TEMBAKAN KUAT!", w(s, "tembakan"), end(s) - .05, top=1060, size=130)
    E.fx("whoosh", a["out"], .45)
    F.ring(760, 700, w(a, "oral") - .1, end(a2) - .05)
    F.chrome('GOKOCO<br><span style="font-size:.26em">ORAL IRRIGATOR</span>', w(a, "oral"), end(a2) - .05, top=1060, size=200)
    F.ftag("&#129701;", "LEPAS BERUS GIGI", w(b, "berus"), w(b, "makan") - .05, 60, 1180)
    F.ftag("&#127860;", "LEPAS MAKAN", w(b, "makan"), end(b) - .05, 60, 1180, cls="good")
    F.ftag("&#127860;", "SESUAI LEPAS MAKAN", w(c, "sesuai"), w(c, "bila") - .05, 60, 1180, cls="good")
    F.ftag("&#128553;", "RASA TAK SELESA?", w(c, "bila"), end(c) - .05, 60, 1180, cls="bad")
    F.step("1", "ISI AIR &amp; LOCK", "CARA GUNA", d["out"], end(d2) - .05)
    F.step("2", "PILIH MOD SOFT", "CARA GUNA", g["out"], end(g) - .05)
    F.step("3", "TUTUP MULUT, TEMBAK", "CARA GUNA", i["out"], end(i) - .05)
    F.wbox("&#9888; TUTUP MULUT!", w(i, "tutup"), end(i) - .05, top=340, size=64, cls="red")
    F.chrome("SISA MAKANAN KELUAR", w(i2, "keluarkan"), end(i2) - .05, top=1060, size=100, tone="green")
    F.chrome("MACAM DI KLINIK GIGI", w(kl, "klinik") - .3, end(kl) - .05, top=1060, size=100)
    cta_block(k, j)
    for word in [(h, "cungkil"), (h2, "pendarahan"), (s, "selamat"), (a, "oral"), (g, "soft"), (i, "tutup"), (kl, "klinik"), (j, "beg")]:
        F.punch(w(*word))

F.captions()
F.camera()
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
