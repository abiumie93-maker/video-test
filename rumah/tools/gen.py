"""Barang rumah - 3 silent promo videos (30 s, no voice) in the powerbank-reference look (pika/tools/fastcut.py + tools/pbfx.py).
  python3 tools/gen.py 1  -> v1  Cermin kaligrafi emas (wall art + lampu dinding)
  python3 tools/gen.py 2  -> v2  Bingkai Doa Masuk & Keluar Rumah + penyangkut kunci (pasang guna double tape)
  python3 tools/gen.py 3  -> v3  Sudut dekor aesthetic (vas abstrak, lilin, reed diffuser, ranting, dulang kayu)
Sound: no voice; ORIGINAL synthesised ambient bed (tools/ambient.py -> assets/music/ambient_vN.wav) + bundled SFX.
End: beg kuning CTA + "follow @khalidkacak"."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut, r3
from pbfx import PB

V = int(sys.argv[1]) if len(sys.argv) > 1 else 1
E = Edit()
F = FastCut(E, WORDS)
P = PB(F)
TOTAL = 30.0
END = 25.0                      # end card (beg kuning + follow) from here
HANDLE = "@khalidkacak"
FT = lambda c: f"assets/footage/c{c}.mp4"

E.css.append("""
  .follow { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1330px; display:flex; align-items:center; gap:20px;
            padding:14px 16px 14px 14px; border-radius:999px; background:rgba(15,15,18,.62); backdrop-filter:blur(12px);
            border:2px solid rgba(255,255,255,.35); box-shadow:0 14px 34px rgba(0,0,0,.45); opacity:0; z-index:19; }
  .follow .av { width:96px; height:96px; border-radius:50%; background:linear-gradient(135deg,#25F4EE,#FE2C55); display:flex; align-items:center;
                justify-content:center; font-family:'Archivo Black'; font-size:52px; color:#fff; border:3px solid #fff; }
  .follow .nm { font-family:Montserrat; font-weight:800; font-size:46px; color:#fff; }
  .follow .nm small { display:block; font-weight:600; font-size:26px; color:#d8dbe0; letter-spacing:.04em; }
  .follow .bt { margin-left:6px; padding:14px 28px 16px; border-radius:16px; background:#FE2C55; color:#fff; font-family:'Archivo Black'; font-size:40px; }
  .shade { position:absolute; inset:0; background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.55)); opacity:0; z-index:9; }
""")

shots = []                      # (start, dur)


def build(specs):
    """specs = [(clip, ms, dur, zoom)]; the first ones are stretched to fill 0..END, the last one runs under the end card."""
    k = END / sum(d for _, _, d, _ in specs[:-1])
    out = [shot(c, ms, round(d * k, 3), z) for c, ms, d, z in specs[:-1]]
    c, ms, _, z = specs[-1]
    out.append(shot(c, ms, round(TOTAL - E.t, 3), z))
    return out


def shot(clip, ms, dur, zoom=(1.0, 1.1), x=0):
    t0 = E.t
    E.shot(t0, dur, FT(clip), ms)
    E.zoom.append((round(t0, 3), "set", zoom[0], x))
    E.zoom.append((round(t0 + .02, 3), "slow", zoom[1], x))
    if t0 > 0:
        E.fx("whoosh-short", t0, .22)
    shots.append((t0, dur))
    E.t = round(t0 + dur, 3)
    return t0


k_ = [0]


def kin(text, t0, t1):
    """One-word kinetic caption (reference style) - our own copy, since the videos have no voice."""
    ws = text.split()
    step = (t1 - t0) / len(ws)
    for i, wd in enumerate(ws):
        a = t0 + i * step
        k_[0] += 1
        n = f"kw{k_[0]}"
        E.html.append(f'      <div id="{n}" class="wd">{wd}</div>')
        E.add(f'tl.fromTo("#{n}", {{opacity:0, scale:1.18}}, {{opacity:1, scale:1, duration:.1, ease:"power2.out"}}, {r3(a)});')
        E.add(f'tl.set("#{n}", {{opacity:0}}, {r3(min(a + step, t1) - .02)});')


def end_card(img, name, sub, chip, title):
    E.html.append('      <div id="shade" class="shade"></div>')
    E.add(f'tl.to("#shade", {{opacity:1, duration:.4}}, {END});')
    F.chrome(title, END + .05, TOTAL - .45, top=300, size=120, tone="green")
    F.pcard(img, name, sub, chip, END + .5, TOTAL - .45, top=700)
    E.html.append(f'''      <div id="follow" class="follow"><div class="av">K</div><div class="nm"><small>FOLLOW UNTUK IDEA RUMAH</small>{HANDLE}</div>
        <div class="bt">+ FOLLOW</div></div>''')
    t = END + 1.2
    E.add(f'tl.fromTo("#follow", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(2)"}}, {t});')
    E.add(f'tl.to("#follow .bt", {{scale:1.08, duration:.3, yoyo:true, repeat:{int((TOTAL - t - .9) / .3)}, ease:"sine.inOut"}}, {t + .5});')
    E.fx("pop", t + .05, .5)
    F.cta(END + 1.9, TOTAL - .45)
    F.fade_out(TOTAL)


if V == 1:
    # ------------------------------------------------------------ CERMIN KALIGRAFI EMAS
    s = build([("1207_002238", 0.3, 2.3, (1.0, 1.12)),      # close-up, lamp on (dark teal)
         ("0823_185837", 0.3, 2.1, (1.0, 1.1)),       # front, lamp lit
         ("0823_190012", 1.0, 2.0, (1.05, 1.15)),     # side angle
         ("1207_002329", 0.5, 2.0, (1.0, 1.1)),       # dark corner, lamp + decor
         ("0909_215357", 2.5, 2.0, (1.0, 1.1)),       # mirror close
         ("1207_002630", 0.5, 2.0, (1.0, 1.12)),      # wide, night
         ("0909_214956", 2.0, 2.1, (1.0, 1.1)),       # side view on the wall
         ("1207_002600", 0.5, 2.0, (1.0, 1.1)),
         ("0909_215237", 8.0, 2.2, (1.0, 1.1)),       # pan to the round mirror
         ("1207_002220", 1.0, 2.0, (1.0, 1.1)),       # wide with lamp
         ("1207_002238", 5.0, 5.0, (1.05, 1.2))])      # behind the end card
    P.flash(.05, "255,190,60", .7)
    F.wbox("POV: dinding rumah lepas upgrade &#10024;", 0, s[1] - .05, top=150, size=50, sfx=None, instant=True)
    F.chrome("MEWAH GILA", .35, s[1] - .05, top=1120, size=128)
    kin("dinding kosong terus jadi macam hotel", s[0] + .3, s[1] - .05)
    P.brackets(70, 520, 940, 1000, "Cermin kaligrafi", s[1] + .1, s[2] - .05)
    kin("cermin plus kaligrafi emas", s[1] + .2, s[2] - .05)
    F.ftag("&#10024;", "KEMASAN EMAS BERKILAT", s[2] + .1, s[3] - .05, 40, 1180)
    kin("kilau dia lain macam", s[2] + .2, s[3] - .05)
    F.ftag("&#128161;", "PADAN DENGAN LAMPU DINDING", s[3] + .1, s[4] - .05, 30, 1180)
    kin("malam pun nampak cantik", s[3] + .2, s[4] - .05)
    F.meter("Level mewah", '<span style="font-size:44px">&#128081;</span>', ["40%", "75%", "100%"], [s[4] + .1, s[4] + .8, s[4] + 1.4],
            [(s[4] + .15, 40, "#FFD23F"), (s[4] + .85, 75, "#FFB020"), (s[4] + 1.45, 100, "#3DDC84")], s[4] + .05, s[5] - .05, top=1050)
    kin("tetamu mesti tanya", s[4] + .2, s[5] - .05)
    P.dotring(540, 860, 330, "&#9733;", "Ruang tamu", s[5] + .1, s[6] - .05, lbl_dy=360)
    kin("sesuai ruang tamu", s[5] + .2, s[6] - .05)
    F.wbox("TAK PERLU RENOVATE &#128077;", s[6] + .1, s[7] - .05, top=200, size=60)
    kin("tukar suasana tanpa renovate", s[6] + .2, s[7] - .05)
    F.chips([("&#127769;", "MALAM", "#2347FF"), ("&#9728;&#65039;", "SIANG", "#FFB020")], s[7] + .1, s[8] - .05, top=1120, gap=.3)
    kin("siang malam tetap cantik", s[7] + .2, s[8] - .05)
    F.ftag("&#128444;", "BINGKAI BULAT ELEGAN", s[8] + .2, s[9] - .05, 40, 1180)
    kin("elegan dari semua sudut", s[8] + .3, s[9] - .05)
    F.chrome("JOM UPGRADE!", s[9] + .1, s[10] - .05, top=1080, size=150, tone="green")
    end_card("assets/img/kaligrafi.jpg", "CERMIN KALIGRAFI", "Hiasan dinding &middot; kemasan emas", "&#10003; RUANG TAMU NAMPAK MEWAH",
             "NAK RUMAH<br>MACAM NI?")
    for p in (s[1] + .1, s[4] + .1, s[9] + .1):
        F.punch(p, 1.2, 1.1)

if V == 2:
    # ------------------------------------------------------------ BINGKAI DOA MASUK/KELUAR RUMAH + PENYANGKUT KUNCI
    s = build([("0909_215316", 0.2, 2.4, (1.0, 1.1)),       # hanging keys on the hooks
         ("0909_215304", 0.4, 2.2, (1.0, 1.12)),      # close-up: Doa / Masuk Rumah / Keluar Rumah
         ("0909_215047", 0.3, 2.2, (1.0, 1.08)),      # peel the red double tape
         ("0909_215203", 1.0, 2.0, (1.0, 1.08)),      # place on the wall
         ("0909_215203", 12.0, 2.0, (1.0, 1.08)),     # press it down
         ("0909_215214", 0.8, 2.4, (1.0, 1.1)),       # hang the key
         ("0909_215248", 2.0, 2.0, (1.0, 1.1)),       # angled view, gold frame
         ("0909_215409", 2.0, 2.0, (1.0, 1.1)),       # next to the round mirror
         ("0909_215237", 2.0, 2.0, (1.0, 1.1)),       # wide on the wall
         ("0909_215316", 2.2, 2.0, (1.05, 1.12)),     # keys again
         ("0909_215304", 3.0, 4.8, (1.05, 1.2))])      # behind the end card
    P.flash(.05, "229,30,40", .7)
    F.wbox("SELALU LUPA LETAK KUNCI? &#128273;", 0, s[1] - .05, top=150, size=54, sfx=None, instant=True)
    F.chrome("STOP!", .35, s[1] - .6, top=1080, size=220, tone="hot")
    kin("ni penyelesaian dia", s[1] - .9, s[1] - .05)
    P.brackets(60, 300, 960, 1180, "Doa + penyangkut kunci", s[1] + .1, s[2] - .05, lbl_y=.86)
    F.ftag("&#129330;", "DOA MASUK RUMAH", s[1] + .5, s[2] - .05, 40, 1560 - 400)
    kin("doa masuk dan keluar rumah", s[1] + .2, s[2] - .05)
    F.step("1", "KOPEK DOUBLE TAPE", "CARA PASANG", s[2], s[3] - .05)
    kin("kopek tape belakang", s[2] + .2, s[3] - .05)
    F.step("2", "TAMPAL KE DINDING", "CARA PASANG", s[3], s[5] - .05)
    kin("tampal terus ke dinding", s[3] + .2, s[4] - .05)
    F.wbox("TAK PERLU DRILL &#128077;", s[4] + .1, s[5] - .05, top=330, size=60)
    kin("tekan kuat kuat siap", s[4] + .2, s[5] - .05)
    F.step("3", "SANGKUT KUNCI", "CARA PASANG", s[5], s[6] - .05)
    P.dotring(560, 1380, 230, "&#128273;", "Penyangkut kunci", s[5] + .5, s[6] - .05, lbl_dy=-330)
    kin("kunci tak hilang lagi", s[5] + .3, s[6] - .05)
    F.ftag("&#10024;", "BINGKAI EMAS CANTIK", s[6] + .1, s[7] - .05, 40, 1180)
    kin("bingkai emas nampak mahal", s[6] + .2, s[7] - .05)
    F.chips([("&#128682;", "MASUK", "#22B565"), ("&#128694;", "KELUAR", "#2347FF")], s[7] + .1, s[8] - .05, top=1120, gap=.3)
    kin("ingat baca setiap kali", s[7] + .2, s[8] - .05)
    F.checklist("SATU BINGKAI", [("Doa masuk rumah", s[8] + .2), ("Doa keluar rumah", s[8] + .7), ("Penyangkut kunci", s[8] + 1.2)],
                s[8] + .05, s[9] + 1.0, top=330)
    kin("sesuai tepi pintu", s[9] + .1, s[10] - .05)
    end_card("assets/img/doa.jpg", "BINGKAI DOA", "Masuk &amp; keluar rumah &middot; penyangkut kunci", "&#10003; PASANG GUNA DOUBLE TAPE",
             "WAJIB ADA<br>TEPI PINTU!")
    for p in (s[1] + .1, s[5] + .1, s[9] + .1):
        F.punch(p, 1.2, 1.1)

if V == 3:
    # ------------------------------------------------------------ SUDUT DEKOR AESTHETIC
    s = build([("1207_002712", 0.5, 2.4, (1.0, 1.12)),      # vase + candle + diffuser, warm
         ("1207_002643", 0.5, 2.0, (1.0, 1.1)),       # dark, candle glow
         ("1207_002703", 1.0, 2.1, (1.0, 1.1)),       # set on the wooden tray
         ("1207_002311", 0.3, 2.0, (1.0, 1.08)),      # candle close-up
         ("1207_002511", 2.5, 2.0, (1.0, 1.1)),       # tray on the console
         ("1207_002254", 1.0, 2.0, (1.0, 1.1)),
         ("1207_002620", 1.0, 2.0, (1.0, 1.12)),
         ("1207_002600", 1.5, 2.0, (1.0, 1.1)),
         ("1207_002343", 3.0, 2.1, (1.0, 1.1)),
         ("1207_002220", 2.0, 2.0, (1.0, 1.12)),      # wide corner with orchid + wall art
         ("1207_002703", 1.5, 5.0, (1.05, 1.2))])      # behind the end card
    P.flash(.05, "255,170,60", .7)
    F.wbox("SUDUT KOSONG JADI MACAM NI &#128525;", 0, s[1] - .05, top=150, size=52, sfx=None, instant=True)
    F.chrome("AESTHETIC", .35, s[1] - .05, top=1080, size=150)
    kin("vibe cafe dalam rumah sendiri", s[0] + .3, s[1] - .05)
    P.dotring(560, 1030, 210, "&#128367;", "Lilin", s[1] + .1, s[2] - .05, lbl_dy=-320)
    kin("cahaya lilin buat tenang", s[1] + .2, s[2] - .05)
    F.checklist("SUDUT DEKOR", [("Vas abstrak", s[2] + .2), ("Lilin", s[2] + .6), ("Reed diffuser", s[2] + 1.0),
                                ("Ranting hiasan", s[2] + 1.4), ("Dulang kayu", s[2] + 1.8)], s[2] + .05, s[3] + .9, top=300)
    kin("semua dalam satu sudut", s[2] + .2, s[3] - .05)
    F.ftag("&#127807;", "WANGI DENGAN REED DIFFUSER", s[3] + .9, s[4] - .05, 20, 1180)
    F.meter("Level cozy", '<span style="font-size:44px">&#128150;</span>', ["30%", "70%", "100%"], [s[4] + .1, s[4] + .8, s[4] + 1.4],
            [(s[4] + .15, 30, "#FFD23F"), (s[4] + .85, 70, "#FF8A3D"), (s[4] + 1.45, 100, "#3DDC84")], s[4] + .05, s[5] - .05, top=1050)
    kin("cozy level maksimum", s[4] + .2, s[5] - .05)
    P.brackets(120, 560, 840, 900, "Vas abstrak", s[5] + .1, s[6] - .05)
    kin("vas bentuk unik", s[5] + .2, s[6] - .05)
    F.wbox("SESUAI MEJA KONSOL &#10024;", s[6] + .1, s[7] - .05, top=200, size=60)
    kin("letak tepi tangga pun cantik", s[6] + .2, s[7] - .05)
    F.chips([("&#127769;", "MALAM", "#2347FF"), ("&#128367;", "LILIN", "#FF8A3D")], s[7] + .1, s[8] - .05, top=1120, gap=.3)
    kin("malam malam lagi feeling", s[7] + .2, s[8] - .05)
    F.ftag("&#127800;", "PADAN DENGAN BUNGA", s[8] + .1, s[9] - .05, 40, 1180)
    kin("tambah bunga lagi lawa", s[8] + .2, s[9] - .05)
    F.chrome("SIAP!", s[9] + .1, s[10] - .05, top=1080, size=220, tone="green")
    end_card("assets/img/dekor.jpg", "SUDUT DEKOR", "Vas &middot; lilin &middot; reed diffuser", "&#10003; RUMAH NAMPAK AESTHETIC",
             "NAK SUDUT<br>MACAM NI?")
    for p in (s[1] + .1, s[4] + .1, s[9] + .1):
        F.punch(p, 1.2, 1.1)

assert abs(E.t - TOTAL) < .05, E.t
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
p = os.path.join(ROOT, f"v{V}", "edit-plan.json")
plan = json.load(open(p))
plan["music_file"] = f"assets/music/ambient_v{V}.wav"
plan["music"] = [(0, .9), (TOTAL - 1.0, .9), (TOTAL, 0)]
json.dump(plan, open(p, "w"), indent=1)
