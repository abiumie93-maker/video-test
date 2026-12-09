"""Meja belajar / meja lipat boleh laras - unboxing + review, 60 s, NO VOICE (user: "Hilangkan suara"), SFX only.
  python3 tools/gen.py   -> v1
Look: pika/tools/fastcut.py + tools/pbfx.py (same as rumah/). Unboxing runs x4 (assets/footage/c004fast.mp4 = 152004 / 4).
Story: hook (Quran on the tilted top in the prayer corner) -> unboxing x4 (1-2-3-4) -> review (tilt, ledge, cup holder,
wood grain, folding legs) -> prayer-corner montage -> end card (beg kuning + follow @khalidkacak)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut, r3
from pbfx import PB

E = Edit()
F = FastCut(E, WORDS)
P = PB(F)
TOTAL = 60.0
END = 55.0                      # end card from here
HANDLE = "@khalidkacak"
FT = lambda c: f"assets/footage/c{c}.mp4"
UNBOX_SRC = 160                 # real seconds of unboxing shown by the x4 clock

E.css.append("""
  .step { top:430px; }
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
    E.t = round(t0 + dur, 3)
    return t0


def build(specs):
    """specs = [(clip, ms, dur, zoom, {opts})]; all but the last are stretched to fill 0..END, the last runs under the end card."""
    k = END / sum(sp[2] for sp in specs[:-1])
    out = [shot(sp[0], sp[1], round(sp[2] * k, 3), sp[3], **(sp[4] if len(sp) > 4 else {})) for sp in specs[:-1]]
    sp = specs[-1]
    out.append(shot(sp[0], sp[1], round(TOTAL - E.t, 3), sp[3], **(sp[4] if len(sp) > 4 else {})))
    return out


def end_card(img, name, sub, chip, title):
    E.html.append('      <div id="shade" class="shade"></div>')
    E.add(f'tl.to("#shade", {{opacity:1, duration:.4}}, {END});')
    F.chrome(title, END + .05, TOTAL - .45, top=300, size=120, tone="green")
    F.pcard(img, name, sub, chip, END + .5, TOTAL - .45, top=700)
    E.html.append(f'''      <div id="follow" class="follow"><div class="av">K</div><div class="nm"><small>FOLLOW UNTUK REVIEW JUJUR</small>{HANDLE}</div>
        <div class="bt">+ FOLLOW</div></div>''')
    t = END + 1.2
    E.add(f'tl.fromTo("#follow", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(2)"}}, {t});')
    E.add(f'tl.to("#follow .bt", {{scale:1.08, duration:.3, yoyo:true, repeat:{int((TOTAL - t - .9) / .3)}, ease:"sine.inOut"}}, {t + .5});')
    E.fx("pop", t + .05, .5)
    F.cta(END + 1.9, TOTAL - .45)
    F.fade_out(TOTAL)


WARM = dict(filt="brightness(1.06) contrast(1.04)")
s = build([
    ("152816", 0.4, 3.0, (1.0, 1.1), WARM),          # 0 hook: Quran on the tilted top, prayer corner
    ("152135", 0.0, 2.4, (1.0, 1.08)),               # 1 hand tilts the top up
    ("004fast", 1.0, 1.8, (1.0, 1.06)),              # 2 unboxing x4: cut the plastic
    ("004fast", 7.6, 1.8, (1.0, 1.06)),              # 3 open the box
    ("004fast", 9.6, 1.6, (1.0, 1.06)),              # 4 pull it out
    ("004fast", 12.8, 1.8, (1.0, 1.06)),             # 5 peel the plastic (underside)
    ("004fast", 16.8, 1.6, (1.0, 1.06)),             # 6 wood-grain top revealed
    ("004fast", 21.2, 2.0, (1.0, 1.06)),             # 7 peel the protective film
    ("004fast", 24.6, 2.4, (1.0, 1.06)),             # 8 unfold the legs
    ("004fast", 29.4, 2.0, (1.0, 1.06)),             # 9 stand it up, tilt strut
    ("152100", 0.5, 3.0, (1.0, 1.1)),                # 10 tilted top + black ledge
    ("152116", 0.3, 2.6, (1.0, 1.08)),               # 11 top raised on the coffee table
    ("152116", 4.6, 1.4, (1.0, 1.08)),               # 12 flat, fixed side with cup hole
    ("152402", 0.3, 2.6, (1.0, 1.08)),               # 13 thick book, hand lowers the top
    ("152328", 1.0, 2.6, (1.0, 1.1)),                # 14 open book on the tilted top
    ("152417", 1.5, 2.6, (1.0, 1.1)),                # 15 glass in the cup holder
    ("152431", 0.3, 2.4, (1.0, 1.08)),               # 16 hand on the wood grain
    ("152342", 3.6, 2.0, (1.0, 1.08)),               # 17 wide, flat with book
    ("004fast", 38.5, 2.0, (1.0, 1.06)),             # 18 fold the legs (x4)
    ("152643", 6.5, 2.6, (1.0, 1.1), WARM),          # 19 prayer corner reveal
    ("152700", 3.0, 2.2, (1.0, 1.08), WARM),         # 20 mihrab panel + table
    ("152802", 2.0, 2.2, (1.0, 1.08), WARM),         # 21 side view, floor chair
    ("152906", 2.5, 2.2, (1.0, 1.08), WARM),         # 22 Quran close
    ("153049", 4.0, 2.2, (1.0, 1.12), WARM),         # 23 push in on the Quran
    ("152116", 0.2, 5.0, (1.05, 1.15)),               # 24 behind the end card (no Quran under the text)
])
nx = lambda i: s[i + 1] - .05

# ---- hook
P.flash(.05, "255,190,60", .7)
F.wbox("MEJA BELAJAR BOLEH LARAS &#128218;", 0, nx(0), top=150, size=54, sfx=None, instant=True)
F.chrome("UNBOXING<br>+ REVIEW", .35, nx(0), top=1120, size=124)
F.ftag("&#128208;", "BOLEH LARAS SUDUT", s[1] + .2, nx(1), 40, 1250)
# ---- unboxing x4
P.speed("x4 LAJU", s[2], nx(9), UNBOX_SRC, 4)
F.step("1", "BUKA KOTAK", "UNBOXING", s[2], nx(4))
F.step("2", "KOPEK PLASTIK", "UNBOXING", s[5], nx(7))
F.ftag("&#10024;", "WAH, CANTIK!", s[6] + .15, nx(6), 40, 1300)
F.wbox("SATISFYING &#128524;", s[7] + .15, nx(7), top=1300, size=60)
F.step("3", "BUKA KAKI", "UNBOXING", s[8], nx(8))
F.step("4", "TERUS BOLEH GUNA", "UNBOXING", s[9], nx(9))
# ---- review
F.wbox("REVIEW &#128064;", s[10], nx(10), top=150, size=60)
F.ftag("&#128208;", "LARAS IKUT SELESA", s[10] + .3, nx(10), 40, 1300)
F.chips([("&#128214;", "CONDONG", "#2347FF"), ("&#9997;&#65039;", "RATA", "#22B565")], s[11] + .15, nx(11), top=1300, gap=.3)
P.dotring(300, 930, 130, "&#9749;", "Lubang cawan", s[12] + .1, nx(12), lbl_dy=-250)
F.ftag("&#128218;", "MUAT BUKU TEBAL", s[13] + .15, nx(13), 40, 1300)
F.chrome("BACA TAK<br>PAYAH TUNDUK", s[14] + .1, nx(14), top=1150, size=104)
F.wbox("LETAK AIR PUN BOLEH &#9749;", s[15] + .1, nx(15), top=200, size=58)
F.ftag("&#129717;", "CORAK KAYU CANTIK", s[16] + .15, nx(16), 40, 1300)
F.checklist("MEJA BOLEH LARAS", [("Laras sudut", s[17] + .2), ("Tempat cawan", s[17] + .6), ("Corak kayu", s[17] + 1.0),
                                 ("Kaki boleh lipat", s[18] + .3)], s[17] + .05, nx(18), top=300)
F.ftag("&#129523;", "LIPAT, SENANG SIMPAN", s[18] + .15, nx(18), 40, 1400)
# ---- prayer corner montage
F.wbox("SUDUT MENGAJI JADI CANTIK &#10024;", s[19] + .1, nx(19), top=200, size=54)
F.chips([("&#128214;", "MENGAJI", "#22B565"), ("&#128218;", "BELAJAR", "#2347FF"), ("&#128195;", "MEMBACA", "#FF8A3D")],
        s[20] + .1, nx(20), top=1350, gap=.25)
F.ftag("&#129681;", "PADAN DENGAN KERUSI LANTAI", s[21] + .1, nx(21), 30, 1350)
F.wbox("Baca Al-Quran lebih selesa &#129293;", s[22] + .1, nx(22), top=1600, size=52)
F.chrome("WAJIB ADA!", s[23] + .1, nx(23), top=230, size=150, tone="green")   # above the Quran, never over its cover
end_card("assets/img/meja.jpg", "MEJA LIPAT BOLEH LARAS", "Laras sudut &middot; tempat cawan &middot; kaki lipat",
         "&#10003; BELAJAR &amp; MENGAJI", "NAK MEJA<br>MACAM NI?")
for i in (1, 10, 14, 19, 23):
    F.punch(s[i] + .1, 1.2, 1.1)

assert abs(E.t - TOTAL) < .05, E.t
F.finish(os.path.join(ROOT, "v1"), TOTAL, write_project)
p = os.path.join(ROOT, "v1", "edit-plan.json")
plan = json.load(open(p))
plan["music"] = []              # no music: NOMUSIC=1 in mix.py as well (beg kuning post)
json.dump(plan, open(p, "w"), indent=1)
print("shots", [round(x, 2) for x in s])
