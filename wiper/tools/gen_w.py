"""Nakamichi wiper blades — 6 videos, each <= 1 min, TOUR format, beg kuning, NOMUSIC.
User brief (2026-12-22): "Buatkan 6 video.. 2 video nakamichi wiper perodua axia.. 2 video nakamichi wiper proton persona..
2 video cara buka dan pasang wiper (1 perodua axia 1 lagi proton persona) semua video dalam 1 minit sahaja".
Footage (Drive):
  Axia (dark car, night, Dec 2026): AXH = h1222 talking head at the windscreen (100 s: why change, how to remove, Nakamichi
    on his Persona ~2 years, check the model, install), AXS = 225032 selfie "musim hujan" + wiper test, AXT = 224939 test from
    inside, AXI = 224751 install close-up with voice, AXB1/AXB2 = NRD10 box, RAIN = 261116 night drive in rain (no voice).
  Persona (red car, Nov 2025): PSR = 182910 water test + talk, PSC = 174509 soap test seen from inside + talk, PST = 183014
    selfie "pilih model yang betul", silent: PSI1 = 174155 (lift arm, old blade off), PSI2 = 174259 (new blade out of the
    box, hooked on), PSW = 174402 spray test, PSB1/PSB3 = blades in packs (label "NAKAMICHI PERSONA16 16 INCH"),
    PSM = 173642 him with the new blades, PSRAIN = 261119 red Persona in the rain.
  ax1 Axia_MusimHujan   ax2 Axia_2Tahun   ps1 Persona_Clear   ps2 Persona_Sabun   axp Axia_CaraPasang   psp Persona_CaraPasang
  python3 tools/mkwords.py && python3 tools/gen_w.py [names]
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen6
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour

AXH, AXS, AXT, AXI = "h1222", "c261222_225032", "c261222_224939", "c261222_224751"
AXB1, AXB2, RAIN = "c261222_225320", "c261222_225314", "c261116_193115"
PSR, PSC, PST = "c251110_182910", "c251110_174509", "c251110_183014"
PSI1, PSI2, PSW = "c251110_174155", "c251110_174259", "c251110_174402"
PSB1, PSB3, PSM, PSRAIN = "c251110_173444", "c251110_173458", "c251110_173642", "c261119_123412"
gen6.GAIN.update({AXH: 1.5, AXI: 1.8, PSI1: 2.2, PSI2: 2.2, PSW: 1.6, AXS: .9, AXT: 1.0})
SHOP_AX = ("assets/img/prod_ax.jpg", "Nakamichi<br><i>Wiper Blade</i>", "untuk Perodua Axia<br>senyap &middot; sekali lap clear",
           "&#10003; ada di beg kuning")
SHOP_PS = ("assets/img/prod_ps.jpg", "Nakamichi<br><i>Wiper Blade</i>", "untuk Proton Persona<br>senyap &middot; sekali lap clear",
           "&#10003; ada di beg kuning")
QUIET = dict(min_gap=99)          # silent b-roll with its own ambience: keep it whole


def opener(T, src_, ms, t1, push=1.1):
    """full-screen b-roll already on screen at frame 0, hidden later by a brush wipe."""
    sid = T.E.shot(0, t1, src_, ms, layer=1)
    T.A(f'tl.fromTo("#{sid}", {{scale:1}}, {{scale:{push}, duration:{r3(t1)}, ease:"none"}}, 0);')
    return sid


def finish(v, T, cta, shop, cta_src, cta_ms, bg_src, bg_ms, tail=1.4):
    X, E = v.X, v.E
    v_end = E.t
    shop_end = r3(v_end + tail)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + bg_src + ".mp4", bg_ms, style="transform:scale(1.08);")
    T.cut(FOOT + cta_src + ".mp4", cta - .05, v_end, ms=cta_ms, push=1.06)
    X.shop(*shop, cta, shop_end)
    T.follow(shop_end, total, "assets/img/avatar_khalid.jpg")
    T.captions()
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, v.name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/original3.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print(v.name, "voice ends", r3(v_end), "total", total)


def setup(name, talk):
    v = W6(name, talk=talk)
    T = Tour(v.X)
    o = lambda t, c: v.o(t, c)
    s = lambda w, n, c: v.o(src(c, w, n), c)
    return v, v.X, v.E, T, o, s


# ==================================================================== Axia 1: "musim hujan jangan buat main"
def ax1():
    v, X, E, T, o, s = setup("ax1", [AXS, AXH])
    v.run(AXS, 0.0, 13.0)        # guys, musim-musim hujan ni jangan buat main ... wiper berkualiti macam Nakamichi
    v.run(AXH, 4.15, 10.3)       # lagi-lagi kalau wiper dah pakai lebih 2 tahun, kena tukar sebab wiper ni getah
    v.run(AXH, 72.35, 75.77)     # tengok ni, wiper blade untuk Axia nampak memang sangat cantik
    v.run(AXS, 19.0, 41.5)       # korang tengok ni ... clear terus vision ... sekali je ... beg kuning, terbaik, approved

    hend = o(10.0, AXS)
    hb = X.behind(FOOT + RAIN + ".mp4", 0, hend, ms=1.0, height=1250, push=1.1, fade=0)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("musim hujan ni", 0.0), [("Jangan Buat Main!", 0.0, 100, "y")], s("pandangan", 3.6, AXS) - .05, top=150, cut_sfx=False)
    T.title(("pandangan masa", s("pandangan", 3.6, AXS)), [("Memandu", s("memandu", 4.9, AXS), 130), ("Penting!", s("penting", 6.2, AXS), 140, "y")],
            s("dapatkan", 7.9, AXS) - .05, top=150, cut_sfx=False)
    T.title(("dapatkan wiper", s("dapatkan", 7.9, AXS)), [("Berkualiti", s("berkualiti", 9.1, AXS), 130, "y")], s("macam", 10.0, AXS), top=150)
    T.cut(FOOT + AXB1 + ".mp4", s("macam", 10.0, AXS), o(13.0, AXS), ms=0.0, push=1.1)
    T.title(("macam wiper", s("macam", 10.0, AXS)), [("Nakamichi", s("Nakamichi", 12.1, AXS), 140, "y")], o(13.0, AXS), top=150, cut_sfx=False)

    T.flash(o(4.15, AXH) + .02)
    T.title(("dah pakai lebih", s("lebih", 6.1, AXH)), [("2 Tahun?", s("tahun", 6.9, AXH), 150, "y")], s("korang", 7.3, AXH), top=150, cut_sfx=False)
    T.title(("kena tukar sebab", s("sebab", 8.9, AXH)), [("Wiper = Getah", s("getah", 9.8, AXH) - .1, 112, "y")], o(10.3, AXH) + .25, top=150)
    T.flash(o(72.35, AXH) + .02)
    T.title(("wiper blade untuk", s("blade", 72.9, AXH)), [("Perodua Axia", s("Axia", 74.0, AXH), 116, "y")], o(75.77, AXH), top=150, cut_sfx=False)

    T.flash(o(19.0, AXS) + .02)
    T.title(("korang tengok ni", s("tengok", 19.7, AXS)), [("Clear Terus!", s("clear", 23.1, AXS), 140, "y")], o(26.5, AXS), top=150, cut_sfx=False)
    T.title(("sekali je", s("sekali", 30.5, AXS)), [("Terus Cerah!", s("cerah", 35.0, AXS), 130, "y")], o(36.6, AXS), top=150)
    finish(v, T, s("dapatkan", 37.6, AXS), SHOP_AX, AXB2, 0.0, AXT, 34.0)


# ==================================================================== Axia 2: "original Axia dah 2 tahun"
def ax2():
    v, X, E, T, o, s = setup("ax2", [AXH, AXT])
    v.run(AXH, 34.3, 42.3)       # ini saya dah pakai lebih 2 tahun dan ini adalah original Axia. okey, tapi kita nak tukar yang lebih okey
    v.run(AXH, 42.55, 57.9)      # kalau pernah tengok video saya, saya promote Nakamichi ... Persona ... Perodua Axia wife saya
    v.run(AXH, 58.05, 71.25)     # sangat bersyukur ... hampir 2 tahun dekat Persona ... wiper blade dia sangat-sangat bagus
    v.run(AXT, 20.9, 31.0)       # sebelah sini dengan sebelah sini, sekali libas je, memang bersih guys
    v.run(AXT, 42.6, 48.7)       # so korang dapatkan brand Nakamichi ni dekat beg kuning, memang terbaik, approved

    hend = o(42.3, AXH)
    hb = X.behind(FOOT + AXT + ".mp4", 0, hend, ms=21.0, height=1250, push=1.1, fade=0)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("wiper original Axia", 0.0), [("Dah 2 Tahun!", 0.0, 130, "y")], s("tukar", 40.9, AXH) - .05, top=150, cut_sfx=False)
    T.title(("kita tukar yang", s("tukar", 40.9, AXH)), [("Lebih Okey", s("lebih", 41.7, AXH), 140, "y")], hend, top=150, cut_sfx=False)

    T.title(("saya memang promote", s("promote", 45.3, AXH)), [("Nakamichi", s("Nakamichi", 46.4, AXH), 140, "y")], o(47.4, AXH), top=150)
    T.cut(FOOT + PSRAIN + ".mp4", s("untuk", 49.9, AXH), o(52.75, AXH), ms=.5, push=1.1)
    T.title(("untuk", s("untuk", 49.9, AXH)), [("Proton Persona", s("Proton", 52.2, AXH) - .9, 110)], o(52.75, AXH), top=150, cut_sfx=False)
    T.cut(FOOT + AXB1 + ".mp4", s("untuk", 55.8, AXH), o(57.9, AXH), ms=.3, push=1.1)
    T.title(("dan untuk", s("untuk", 55.8, AXH)), [("Perodua Axia", s("Perodua", 56.5, AXH), 116, "y")], o(57.9, AXH), top=150, cut_sfx=False)
    T.flash(o(58.05, AXH) + .02)
    T.title(("dah pakai hampir", s("hampir", 62.0, AXH)), [("2 Tahun", s("tahun", 62.9, AXH), 160, "y")], o(64.9, AXH), top=150, cut_sfx=False)
    T.title(("sampai sekarang", s("sampai", 65.2, AXH)), [("Masih Bagus!", s("sangat", 69.9, AXH), 130, "y")], o(71.25, AXH) + .2, top=150)

    T.flash(o(20.9, AXT) + .02)
    T.title(("sekali", s("sekali", 23.1, AXT)), [("Libas Je!", s("libas", 26.7, AXT), 150, "y")], s("memang", 28.9, AXT) - .05, top=150, cut_sfx=False)
    T.title(("memang", s("memang", 28.9, AXT)), [("Bersih!", s("bersih", 29.6, AXT), 170, "y")], o(31.0, AXT), top=150)
    finish(v, T, s("dapatkan", 43.4, AXT), SHOP_AX, AXB2, 0.0, AXT, 34.0)


# ==================================================================== Persona 1: water test "clear"
def ps1():
    v, X, E, T, o, s = setup("ps1", [PSR, PST])
    v.run(PSR, 30.9, 47.85)      # oh, clear guys, memang clear. so inilah brand Nakamichi punya wiper, harga pun tak mahal
    v.run(PST, 0.25, 9.66)       # so ini brand dia, Nakamichi. pastikan pilih model yang betul untuk size yang sesuai
    v.run(PSR, 0.15, 9.45)        # so guys kita nak cuba wiper baru daripada Nakamichi, kita gunakan air, spray, tengok
    v.run(PST, 9.65, 13.2)       # so terus checkout dekat beg kuning guys, harga tengah murah sekarang

    T.title(("wiper baru Persona", 0.0), [("Clear Gila!", 0.0, 140, "y")], s("inilah", 43.3, PSR) - .05, top=150, cut_sfx=False)
    T.title(("inilah", s("inilah", 43.3, PSR)), [("Nakamichi", s("Nakamichi", 44.5, PSR), 140, "y")], s("harga", 46.8, PSR) - .05, top=150)
    T.title(("harga pun", s("harga", 46.8, PSR)), [("Tak Mahal!", s("mahal", 47.6, PSR) - .1, 140, "y")], o(47.85, PSR) + .2, top=150, cut_sfx=False)

    T.flash(o(0.25, PST) + .02)
    T.cut(FOOT + PSB3 + ".mp4", s("pastikan", 5.5, PST), o(9.66, PST), ms=.3, push=1.1)
    T.title(("pastikan pilih", s("pilih", 6.6, PST)), [("Model Betul", s("model", 6.8, PST), 130, "y")], o(9.66, PST), top=150, cut_sfx=False)

    T.flash(o(0.15, PSR) + .02)
    T.title(("jom cuba", s("cuba", 1.5, PSR)), [("Wiper Baru", s("wiper", 2.0, PSR), 140, "y")], s("gunakan", 4.3, PSR) - .05, top=150, cut_sfx=False)
    T.title(("guna air,", s("gunakan", 4.3, PSR)), [("Spray &amp; Lap", s("spray", 5.5, PSR), 130, "y")], o(9.45, PSR), top=150)
    finish(v, T, s("checkout", 10.2, PST), SHOP_PS, PSB1, 0.0, PSW, 20.0)


# ==================================================================== Persona 2: soap test seen from inside
def ps2():
    v, X, E, T, o, s = setup("ps2", [PSC, AXH])
    v.run(PSC, 28.0, 34.35)      # dekat dalam memang tak jelas lah, kita cuba, wow, sekali je dah hilang guys
    v.run(AXH, 47.45, 52.75)     # so saya dapatkan Nakamichi untuk saya punya Persona, Proton Persona
    v.run(PSC, 0.1, 10.6)        # ok guys sekarang aku cuba spray sabun ... kita akan tengok daripada dalam ni, boleh nampak?
    v.run(PSC, 34.3, 55.2)       # dan bunyi ni memang senyap ... percaya dengan brand Nakamichi ... beg kuning, approved

    T.title(("cermin penuh sabun", 0.0), [("Sekali Lap?", 0.0, 140, "y")], s("wow", 31.8, PSC) - .05, top=150, cut_sfx=False)
    T.title(("wow,", s("wow", 31.8, PSC)), [("Terus Hilang!", s("hilang", 33.6, PSC) - .1, 130, "y")], o(34.35, PSC) + .2, top=150)

    T.flash(o(47.45, AXH) + .02)
    T.cut(FOOT + PSRAIN + ".mp4", o(47.45, AXH), o(52.75, AXH), ms=0.2, push=1.1)
    T.title(("saya pakai", s("dapatkan", 48.2, AXH)), [("Nakamichi", s("Nakamichi", 49.0, AXH), 130), ("Proton Persona", s("persona", 51.2, AXH), 110, "y")],
            o(52.75, AXH), top=150, cut_sfx=False)

    T.flash(o(0.1, PSC) + .02)
    T.title(("cuba spray", s("spray", 2.1, PSC)), [("Sabun", s("sabun", 2.5, PSC), 160, "y")], s("tengok", 5.4, PSC) - .05, top=150, cut_sfx=False)
    T.title(("kita tengok dari", s("tengok", 5.4, PSC)), [("Dalam Kereta", s("dalam", 6.2, PSC), 120, "y")], o(10.6, PSC), top=150)
    T.flash(o(34.3, PSC) + .02)
    T.title(("bunyi dia", s("bunyi", 35.7, PSC)), [("Senyap!", s("senyap", 39.0, PSC), 170, "y")], o(42.0, PSC), top=150, cut_sfx=False)
    T.title(("boleh percaya", s("percaya", 48.6, PSC)), [("Nakamichi", s("Nakamichi", 51.0, PSC), 140, "y")], s("dapatkan", 52.6, PSC) - .05, top=150)
    finish(v, T, s("dapatkan", 52.6, PSC), SHOP_PS, PSB1, 0.0, PSW, 20.0)


# ==================================================================== Axia: cara buka & pasang
def axp():
    v, X, E, T, o, s = setup("axp", [AXH, AXI, AXT])
    v.run(AXH, 11.0, 16.3)       # hari ni kita nak buat macam mana cara nak tukar kepala wiper untuk kereta Axia wife saya
    v.run(AXH, 19.55, 32.45)     # yang ni, kat bawah ada klip, tarik ... turunkan ke bawah, simple ... yang ni pun sama
    v.run(AXH, 75.85, 78.45)     # ini adalah dia punya plastik, korang kena buka dulu
    v.run(AXH, 87.2, 89.2)       # pastikan korang cek dulu dia punya model
    v.run(AXH, 89.25, 96.2)      # so yang ni model Axia, korang masukkan juga kat sini, ada klip ni, naikkan dia ke atas
    v.run(AXI, 11.9, 23.0)       # yang bahagian sini masukkan ke dalam dahulu, lepas tu masukkan ke sini, tolak sana sampai lock
    v.run(AXT, 22.9, 31.0)       # sekali libas je, memang bersih guys
    v.run(AXT, 42.6, 48.7)      # so korang dapatkan brand Nakamichi ni dekat beg kuning

    hend = o(16.3, AXH)
    hb = X.behind(FOOT + AXI + ".mp4", 0, hend, ms=1.0, height=1250, push=1.1, fade=0)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("cara tukar wiper", 0.0), [("Perodua Axia", 0.0, 120, "y")], hend, top=150, cut_sfx=False, tail=("senang je!", 0.0))

    T.flash(o(19.55, AXH) + .02)
    T.title(("1. tanggal wiper lama", s("yang", 19.7, AXH)), [("Tarik Klip", s("tarik", 21.9, AXH), 140, "y")], s("turunkan", 23.3, AXH) - .05,
            top=150, cut_sfx=False)
    T.title(("lepas tu", s("turunkan", 23.3, AXH)), [("Turun Ke Bawah", s("turunkan", 23.3, AXH) + .15, 110, "y")], o(26.0, AXH), top=150)
    T.title(("sebelah lagi", s("sama", 27.0, AXH)), [("Sama Je", s("sama", 27.0, AXH) + .15, 140, "y")], o(32.45, AXH), top=150, cut_sfx=False)

    T.flash(o(75.85, AXH) + .02)
    T.title(("2. wiper baru", s("plastik", 76.9, AXH) - .4), [("Buka Plastik", s("plastik", 76.9, AXH), 130, "y")], o(78.45, AXH), top=150)
    T.title(("pastikan", s("pastikan", 87.3, AXH)), [("Cek Model!", s("model", 88.9, AXH) - .2, 150, "y")], o(89.2, AXH) + .2, top=150, cut_sfx=False)
    T.flash(o(89.25, AXH) + .02)
    T.title(("3. pasang", s("masukkan", 91.6, AXH)), [("Masuk Klip", s("klip", 94.2, AXH) - .3, 130), ("Naik Ke Atas", s("naikkan", 94.7, AXH), 120, "y")],
            o(96.2, AXH), top=150)
    T.title(("masukkan", s("masukkan", 13.6, AXI)), [("Ke Dalam Dulu", s("dalam", 14.4, AXI), 116, "y")], s("tolak", 19.7, AXI) - .05, top=150)
    T.title(("lepas tu tolak", s("tolak", 19.7, AXI)), [("Sampai Lock!", s("lock", 21.9, AXI) - .1, 130, "y")], o(23.0, AXI) + .2, top=150, cut_sfx=False)

    T.flash(o(22.9, AXT) + .02)
    T.title(("siap! sekali", s("sekali", 23.1, AXT)), [("Libas Je!", s("libas", 26.7, AXT), 150, "y")], s("memang", 28.9, AXT) - .05, top=150, cut_sfx=False)
    T.title(("memang", s("memang", 28.9, AXT)), [("Bersih!", s("bersih", 29.6, AXT), 170, "y")], o(31.0, AXT), top=150)
    finish(v, T, s("dapatkan", 43.4, AXT), SHOP_AX, AXB2, 0.0, AXT, 34.0)


# ==================================================================== Persona: cara buka & pasang (mostly silent footage)
def psp():
    v, X, E, T, o, s = setup("psp", [PSR, PST, PSI1, PSI2, PSW])
    v.run(PSR, 30.9, 34.9)              # oh, clear guys
    v.run(PST, 5.1, 9.66)               # korang pastikan pilih model yang betul untuk dapatkan size yang sesuai
    t_lift = E.t; v.run(PSI1, 0.0, 4.0, **QUIET)       # lift the arm, old blade laid down
    t_off = E.t; v.run(PSI1, 14.0, 24.0, **QUIET)      # press the clip, slide the old blade down and off
    t_box = E.t; v.run(PSI2, 0.0, 3.0, **QUIET)        # Nakamichi pack
    t_pl = E.t; v.run(PSI2, 12.5, 16.5, **QUIET)       # new blade out, plastic off
    t_on = E.t; v.run(PSI2, 27.0, 35.5, **QUIET)       # hook onto the arm, pull up till it clicks
    t_dn = E.t; v.run(PSI2, 38.0, 42.0, **QUIET)       # lay the arm back down
    t_ts = E.t; v.run(PSW, 16.5, 21.0, **QUIET)        # spray + wipe test
    v.run(PST, 9.65, 13.2)              # terus checkout dekat beg kuning guys, harga tengah murah sekarang

    T.title(("cara tukar wiper", 0.0), [("Proton Persona", 0.0, 116, "y")], o(34.9, PSR), top=150, cut_sfx=False, tail=("buat sendiri!", 0.0))
    T.flash(o(5.1, PST) + .02)
    T.cut(FOOT + PSB3 + ".mp4", o(5.1, PST), o(9.66, PST), ms=.3, push=1.1)
    T.title(("1. pastikan", s("pastikan", 5.5, PST)), [("Model Betul", s("model", 6.8, PST), 130, "y")], o(9.66, PST), top=150, cut_sfx=False)

    def step(t0, t1, script, bolds):
        T.flash(t0 + .02)
        T.title((script, t0 + .15), [(b, t0 + .35 + k * .9, z) + (("y",) if k == len(bolds) - 1 else ()) for k, (b, z) in enumerate(bolds)],
                t1, top=150)
    step(t_lift, t_off, "2. angkat", [("Lengan Wiper", 120)])
    step(t_off, t_box, "3. wiper lama", [("Tekan Klip", 130), ("Tolak Ke Bawah", 110)])
    step(t_box, t_on, "4. wiper baru", [("Buka Kotak", 130), ("Cabut Plastik", 120)])
    step(t_on, t_dn, "5. pasang", [("Sangkut Klip", 130), ("Tarik Sampai Klik", 100)])
    E.fx("click-soft", t_on + 6.5, .6)
    step(t_dn, t_ts, "6. siap", [("Turunkan Lengan", 110)])
    step(t_ts, o(9.65, PST), "7. uji", [("Spray &amp; On Wiper", 104)])
    finish(v, T, s("checkout", 10.2, PST), SHOP_PS, PSB1, 0.0, PSW, 20.0)


if __name__ == "__main__":
    for n in (sys.argv[1:] or ["ax1", "ax2", "ps1", "ps2", "axp", "psp"]):
        globals()[n]()
