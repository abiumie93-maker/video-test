"""Barang rumah - 3 silent promo videos (30 s, no voice) in the powerbank-reference look (pika/tools/fastcut.py + tools/pbfx.py).
  python3 tools/gen.py 1  -> v1  Lampu dinding emas (the gold wall sconce, NOT the mirror)
  python3 tools/gen.py 2  -> v2  Bingkai Doa Masuk & Keluar Rumah + penyangkut kunci (pasang guna double tape)
  python3 tools/gen.py 3  -> v3  Sudut dekor aesthetic (vas abstrak, lilin, reed diffuser, ranting, dulang kayu)
Sound: no voice, no music (user: "Lagu semua buang") - SFX only. tools/ambient.py kept for reference.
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
    k = END / sum(sp[2] for sp in specs[:-1])
    out = [shot(sp[0], sp[1], round(sp[2] * k, 3), sp[3], **(sp[4] if len(sp) > 4 else {})) for sp in specs[:-1]]
    sp = specs[-1]
    out.append(shot(sp[0], sp[1], round(TOTAL - E.t, 3), sp[3], **(sp[4] if len(sp) > 4 else {})))
    return out


def frame(s, px, py, tx=540, ty=760):
    """Static re-frame: scale the source by s so that source point (px,py) lands at screen (tx,ty), clamped to cover."""
    X = min(0, max(1080 - 1080 * s, tx - s * px)); Y = min(0, max(1920 - 1920 * s, ty - s * py))
    return f"transform-origin:0 0; transform:translate({X:.0f}px,{Y:.0f}px) scale({s});"


def shot(clip, ms, dur, zoom=(1.0, 1.1), x=0, fr=None, filt=None):
    t0 = E.t
    style = (frame(*fr) if fr else "") + (f" filter:{filt};" if filt else "")
    E.shot(t0, dur, FT(clip), ms, style=style)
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
    # ------------------------------------------------------------ LAMPU DINDING EMAS (wall sconce above the mirror)
    LAMP = dict(fr=(1.6, 420, 380))
    s = build([("1207_002238", 0.2, 2.4, (1.0, 1.08)),                         # lamp close-up, lit (hook)
         ("0823_185837", 0.3, 2.3, (1.0, 1.1), LAMP),                              # day: lamp framed
         ("0823_190012", 0.4, 2.2, (1.0, 1.1), dict(fr=(1.6, 340, 420))),          # side angle
         ("1207_002238", 2.4, 2.4, (1.0, 1.06)),                                   # lit shade, mirror glow below
         ("0909_215357", 4.6, 2.2, (1.0, 1.08), dict(fr=(1.35, 300, 320))),
         ("1207_002238", 5.2, 2.2, (1.0, 1.08)),                                   # night: lamp glow on the wall
         ("0823_190012", 2.6, 2.2, (1.0, 1.08), dict(fr=(1.4, 560, 420))),
         ("0909_214956", 2.4, 2.2, (1.0, 1.08), dict(fr=(1.45, 540, 260, 540, 520))),
         ("0823_185837", 2.6, 2.2, (1.05, 1.15), dict(fr=(1.4, 420, 400))),
         ("1207_002238", 8.0, 2.3, (1.0, 1.08)),                                   # night wide: lamp + wall + decor
         ("0823_185837", 0.1, 5.0, (1.0, 1.12))])                                 # behind the end card
    P.flash(.05, "255,190,60", .7)
    F.wbox("POV: lepas pasang lampu ni &#10024;", 0, s[1] - .05, top=150, size=54, sfx=None, instant=True)
    F.chrome("LAMPU EMAS", .35, s[1] - .05, top=1120, size=128)
    F.ring(480, 720, s[1] + .1, s[2] - .1, color="#FFB020", size=620, light="#FFE3A0")
    F.ftag("&#128161;", "LAMPU DINDING", s[1] + .25, s[2] - .05, 40, 1240)
    F.ftag("&#10024;", "KEMASAN EMAS / BRASS", s[2] + .1, s[3] - .05, 40, 1240)
    P.brackets(150, 330, 780, 760, "Cahaya warm", s[3] + .1, s[4] - .05)
    F.meter("Level mewah", '<span style="font-size:44px">&#128081;</span>', ["40%", "75%", "100%"], [s[4] + .1, s[4] + .8, s[4] + 1.4],
            [(s[4] + .15, 40, "#FFD23F"), (s[4] + .85, 75, "#FFB020"), (s[4] + 1.45, 100, "#3DDC84")], s[4] + .05, s[5] - .05, top=1200)
    F.wbox("MALAM LAGI CANTIK &#127769;", s[5] + .1, s[6] - .05, top=200, size=60)
    F.chips([("&#9728;&#65039;", "SIANG", "#FFB020"), ("&#127769;", "MALAM", "#2347FF")], s[6] + .1, s[7] - .05, top=1240, gap=.3)
    F.ftag("&#128444;", "PADAN DENGAN HIASAN DINDING", s[7] + .1, s[8] - .05, 20, 1240)
    F.checklist("LAMPU DINDING EMAS", [("Design kon klasik", s[8] + .2), ("Cahaya warm", s[8] + .6), ("Nampak mewah", s[8] + 1.0)],
                s[8] + .05, s[9] - .05, top=1150)
    F.chrome("JOM UPGRADE!", s[9] + .1, s[10] - .05, top=1150, size=150, tone="green")
    end_card("assets/img/lampu.jpg", "LAMPU DINDING EMAS", "Lampu dinding &middot; kemasan emas", "&#10003; RUMAH NAMPAK MEWAH",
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
    P.brackets(60, 300, 960, 1180, "Doa + penyangkut kunci", s[1] + .1, s[2] - .05, lbl_y=.86)
    F.ftag("&#129330;", "DOA MASUK RUMAH", s[1] + .5, s[2] - .05, 40, 1560 - 400)
    F.step("1", "KOPEK DOUBLE TAPE", "CARA PASANG", s[2], s[3] - .05)
    F.step("2", "TAMPAL KE DINDING", "CARA PASANG", s[3], s[5] - .05)
    F.wbox("TAK PERLU DRILL &#128077;", s[4] + .1, s[5] - .05, top=330, size=60)
    F.step("3", "SANGKUT KUNCI", "CARA PASANG", s[5], s[6] - .05)
    P.dotring(560, 1380, 230, "&#128273;", "Penyangkut kunci", s[5] + .5, s[6] - .05, lbl_dy=-330)
    F.ftag("&#10024;", "BINGKAI EMAS CANTIK", s[6] + .1, s[7] - .05, 40, 1180)
    F.chips([("&#128682;", "MASUK", "#22B565"), ("&#128694;", "KELUAR", "#2347FF")], s[7] + .1, s[8] - .05, top=1120, gap=.3)
    F.checklist("SATU BINGKAI", [("Doa masuk rumah", s[8] + .2), ("Doa keluar rumah", s[8] + .7), ("Penyangkut kunci", s[8] + 1.2)],
                s[8] + .05, s[9] + 1.0, top=330)
    end_card("assets/img/doa.jpg", "BINGKAI DOA", "Masuk &amp; keluar rumah &middot; penyangkut kunci", "&#10003; PASANG GUNA DOUBLE TAPE",
             "WAJIB ADA<br>TEPI PINTU!")
    for p in (s[1] + .1, s[5] + .1, s[9] + .1):
        F.punch(p, 1.2, 1.1)

if V == 3:
    # ------------------------------------------------------------ SUDUT DEKOR AESTHETIC (only the bright, sharp, same-tone shots)
    LIFT = dict(filt="brightness(1.22) contrast(1.06) saturate(1.05)")
    BR = dict(filt="brightness(1.08) contrast(1.05)")
    s = build([("1207_002712", 0.3, 2.4, (1.0, 1.1), BR),                       # vase + candle + diffuser (hook)
         ("1207_002703", 0.4, 2.3, (1.0, 1.1), dict(fr=(1.35, 470, 1060, 540, 900), **BR)),   # candle
         ("1207_002311", 0.1, 2.2, (1.0, 1.08), LIFT),                           # candle close-up
         ("1207_002712", 1.4, 2.3, (1.0, 1.1), dict(fr=(1.3, 400, 800), **BR)),  # vase
         ("1207_002511", 4.7, 2.3, (1.0, 1.1), LIFT),                            # tray on the console (no hand after 4.6 s)
         ("1207_002703", 2.8, 2.3, (1.0, 1.1), dict(fr=(1.35, 700, 1000, 540, 900), **BR)),   # reed diffuser
         ("1207_002254", 1.0, 2.2, (1.0, 1.1), LIFT),
         ("1207_002311", 4.6, 2.2, (1.0, 1.08), LIFT),                           # wider, with flowers
         ("1207_002712", 0.8, 2.2, (1.05, 1.15), dict(fr=(1.25, 540, 1000), **BR)),
         ("1207_002703", 4.3, 2.2, (1.0, 1.1), BR),
         ("1207_002703", 1.0, 5.0, (1.05, 1.18), BR)])                           # behind the end card
    P.flash(.05, "255,170,60", .7)
    F.wbox("SUDUT KOSONG JADI MACAM NI &#128525;", 0, s[1] - .05, top=150, size=52, sfx=None, instant=True)
    F.chrome("AESTHETIC", .35, s[1] - .05, top=1150, size=150)
    F.ring(300, 720, s[1] + .1, s[2] - .1, color="#FFB020", size=460, light="#FFE3A0")
    F.ftag("&#128367;", "LILIN LED", s[1] + .25, s[2] - .05, 40, 1300)
    F.checklist("SUDUT DEKOR", [("Vas abstrak", s[2] + .2), ("Lilin", s[2] + .6), ("Reed diffuser", s[2] + 1.0),
                                ("Ranting hiasan", s[2] + 1.4), ("Dulang kayu", s[2] + 1.8)], s[2] + .05, s[3] + .9, top=300)
    P.brackets(170, 380, 740, 900, "Vas abstrak", s[3] + 1.15, s[4] - .05)
    F.meter("Level cozy", '<span style="font-size:44px">&#128150;</span>', ["30%", "70%", "100%"], [s[4] + .1, s[4] + .8, s[4] + 1.4],
            [(s[4] + .15, 30, "#FFD23F"), (s[4] + .85, 70, "#FF8A3D"), (s[4] + 1.45, 100, "#3DDC84")], s[4] + .05, s[5] - .05, top=1250)
    F.ftag("&#127807;", "WANGI: REED DIFFUSER", s[5] + .1, s[6] - .05, 40, 1300)
    F.wbox("SESUAI MEJA KONSOL &#10024;", s[6] + .1, s[7] - .05, top=200, size=60)
    F.ftag("&#127800;", "PADAN DENGAN BUNGA", s[7] + .1, s[8] - .05, 40, 1300)
    F.chips([("&#127769;", "MALAM", "#2347FF"), ("&#128367;", "LILIN", "#FF8A3D")], s[8] + .1, s[9] - .05, top=1300, gap=.3)
    F.chrome("SIAP!", s[9] + .1, s[10] - .05, top=1150, size=220, tone="green")
    end_card("assets/img/dekor.jpg", "SUDUT DEKOR", "Vas &middot; lilin &middot; reed diffuser", "&#10003; RUMAH NAMPAK AESTHETIC",
             "NAK SUDUT<br>MACAM NI?")
    for p in (s[1] + .1, s[4] + .1, s[9] + .1):
        F.punch(p, 1.2, 1.1)

assert abs(E.t - TOTAL) < .05, E.t
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
p = os.path.join(ROOT, f"v{V}", "edit-plan.json")
plan = json.load(open(p))
plan["music_file"] = f"assets/music/ambient_v{V}.wav"   # input only; level 0 + NOMUSIC=1 -> no music in the mix
plan["music"] = []
json.dump(plan, open(p, "w"), indent=1)
