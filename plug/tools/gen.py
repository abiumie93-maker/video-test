"""Kepala Plug 3 Pin (EU 2-pin charger -> UK/MY 3-pin converter with fuse), ~1 min, STUDIO format
(proref/README.md: clean UI explainer -- light canvas scenes, serif lead + tight bold key word, red accents,
circle reveals, top panel slide, glass prompt card, pills, counter + rings, beg kuning button, follow card).
Footage: a = VID_20261223_232827 (hands demo, voice), b = VID_20261223_234352 (wall socket + phone 67W MAX, voice).
    python3 tools/gen.py p1   ->  p1/index.html + p1/audio.json
    NOMUSIC=1 bash tools/vfin.sh p1 Plug3Pin_Studio
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "..", "proref", "tools"))
os.chdir(ROOT)
from studio import Studio, esc  # noqa: E402


def words(p):
    d = json.load(open(p))
    return d if isinstance(d, list) else d["words"]


WA = words("tr/a/transcript.json")
for c in (44, 80, 110):                       # later chunks re-transcribed for accurate timing
    WA = [w for w in WA if not (c <= w["start"] < c + 30)] + [dict(w, start=w["start"] + c, end=w["end"] + c) for w in words(f"tr/c{c}/transcript.json")]
WA.sort(key=lambda w: w["start"])
WB = words("tr/b/transcript.json")

proj = sys.argv[1] if len(sys.argv) > 1 else "p1"
S = Studio({"a": WA, "b": WB})
S.capfix = {"benar-benar": "", "masih": "", "back": "beg", "connect": "kuning", "approved": "APPROVED!", "nya": "", "result": "result-nya"}
S.capy_px = 1560
S.capcls = "cap dark"
R = '<span class="r">'

# ------------------------------------------------------------------ voice edit (source seconds)
T1 = S.say("a", 0.35, 3.70)                        # guys, korang ada tak kepala plug yang 2 pin macam ni?
T2 = S.say("a", 4.15, 8.75)                        # setiap kali nak cucuk ... bermasalah kan. so apa lagi, saya dapatkan
T3 = S.say("a", 9.18, 17.32)                       # 3 pin plug macam ni, siap ada fuse. jom kita try ... ok ke tak
T4 = S.say("a", 17.81, 19.95)                      # ok. simple je, harga pun murah
T5 = S.say("a", 20.44, 21.02)                      # korang just
S.say("a", 21.52, 24.71)                           # cabut je kat sini
T6 = S.say("a", 27.35, 30.86, vat=26.6)            # lepas tu korang keluarkan, nampak tak dari tu
T7 = S.say("a", 31.27, 33.08)                      # korang just masukkan ni sahaja
S.say("a", 33.68, 34.48)                           # haa macam tu
T9 = S.say("a", 35.02, 36.73)                      # nampak tak, slot in sahaja
T10 = S.say("a", 37.22, 38.74, vat=100.6)          # so lepas ni korang boleh charge
T11 = S.say("a", 39.17, 45.73, vat=129.9)          # dekat mana-mana plug. so daripada 2 pin, jadilah 3 pin. simple kan?
T12 = S.say("b", 0.36, 3.95)                       # okay guys, dah siap pasang. senang je. tinggal cucuk je. so kita cuba hidupkan
T13 = S.say("b", 7.70, 19.0, vat=6.1)                       # quick charge 67W maximum guys. tengok ni, 67W. RM45 ... beg kuning. approved
_i = next(i for i, c in enumerate(S.capw) if c[1] >= T13)   # "Quick" (transcript put it at 4.2, spoken at 7.8)
S.capw.insert(_i, ("Quick", round(T13 + .06, 3), round(T13 + .4, 3)))
TEND = S.t
TOTAL = round(TEND + 3.0, 3)

w = S.w
# ------------------------------------------------------------------ 1) hook: panel already on frame 0 (thumbnail)
S.panel(0, T2 + .05, h=660, push=.5, instant=True)
S.lead(0, "guys, korang ada tak", 150, size=64)
S.key(0, "kepala plug", 250, size=118, sfx=False)
S.key(0, "[2 pin?]", 390, size=150, sfx=False)
S.zoom(w("2", after=T1), 1.14, .25)
S.sfx("whoosh-short", w("2", after=T1) - .05, .3)

# ------------------------------------------------------------------ 2) problem: canvas, 2-pin vs 3-pin socket
c_in = T2 + .05
c_out = w("so", after=T2 + 2)
S.canvas_in(c_in, cy="60%")
S.unzoom(c_in + .5, .1)
S.scene(c_in, c_out + .6)
S.lead(c_in + .25, "setiap kali nak cucuk...", 190, size=60)
S.key(w("bermasalah"), "[bermasalah!]", 285, size=130)
eu = S.card(c_in + .35, 90, 640, 420, 480, img="assets/img/eu.jpg", rot=-5)
sock = S.uid("sk")
S.add(f'''<div id="{sock}" class="el card" style="left:600px; top:650px; width:400px; height:420px; border-radius:40px; background:linear-gradient(160deg,#fff,#E4E4E8);">
<svg width="400" height="420" viewBox="0 0 400 420"><rect x="40" y="40" width="320" height="340" rx="34" fill="#F6F6F8" stroke="#D3D3D8" stroke-width="3"/>
<rect x="176" y="90" width="48" height="96" rx="8" fill="#2A2A30"/><rect x="92" y="236" width="90" height="46" rx="8" fill="#2A2A30"/>
<rect x="218" y="236" width="90" height="46" rx="8" fill="#2A2A30"/><text x="200" y="350" text-anchor="middle" font-family="Inter Tight" font-weight="700"
font-size="30" fill="#8C8C92">soket 3 pin</text></svg></div>''')
S.A(f"tl.fromTo('#{sock}', {{opacity:0, y:60, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.5, ease:'back.out(1.5)'}}, {c_in + .5});")
S.A(f"tl.to('#{eu}', {{x:120, rotation:4, duration:.5, ease:'power2.in'}}, {c_in + 1.1});")
S.A(f"tl.to('#{eu}', {{x:95, duration:.06, yoyo:true, repeat:5}}, {c_in + 1.6});")
S.tag(c_in + 1.6, "✕ tak muat", 380, 1150, rot=-4)
S.tag(w("bermasalah") + .3, "✕ longgar", 610, 1250, rot=5)
S.wpill(c_out - .05, f"so... apa {R}penyelesaian</span> dia?", 1420, sfx="blip")
S.canvas_out(c_out + .35, cy="55%")

# ------------------------------------------------------------------ 3) solution: the converter + fuse
S.overlay(T3 - .2, T3 + 6.2)
S.lead(T3 - .1, "saya dapatkan", 170, size=60)
S.key(T3 + .05, "kepala plug [3 pin]", 250, size=112)
S.zoom(T3 + .05, 1.12, .5)
t_fuse = w("fuse")
t_jom = w("jom")
S.wpill(t_fuse - .1, f'✓ siap ada {R}FUSE</span>', 1300, out=t_jom - .2)
S.A(f"tl.to('#thw', {{scale:1.24, duration:.22, ease:'expo.out'}}, {t_fuse});")
S.sfx("whoosh-short", t_fuse - .05, .3)
S.unzoom(t_fuse + 1.0)
t_jom = w("jom")
S.prompt(t_jom - .1, T4 + .05, "✦ TEST", "ok ke tak ok?", t_type=w("result") - .2, y=1150)

# ------------------------------------------------------------------ 4) simple + murah (panel)
S.panel(T4 - .05, T5 + .2, h=560, push=.45)
S.lead(T4 + .25, "simple je,", 150, size=64)
S.hl(w("harga"), "harga pun", "MURAH", 250, size=110)

# ------------------------------------------------------------------ 5) 3 steps canvas with the real footage in a card
c2 = T5 + .05
c2o = T9 + .05
S.canvas_in(c2, cy="40%")
S.scene(c2, c2o + .6)
S.lead(c2 + .2, "cara pasang?", 120, size=60)
S.key(c2 + .35, "[3] langkah je", 195, size=116)
steps = [(c2 + .5, "01", "buka skru"), (T6 + .05, "02", "buka"), (T7 + .05, "03", "masukkan")]
xs = [70, 400, 730]
sids = []
for i, ((ts, n, lab), x) in enumerate(zip(steps, xs)):
    eid = S.uid("sp")
    sids.append(eid)
    S.add(f'<div id="{eid}" class="el" style="left:{x}px; top:355px; width:280px; text-align:center;">'
          f'<div class="num" style="font-size:110px; line-height:1;">{n}</div>'
          f'<div class="bul" style="justify-content:center; font-size:44px; margin-top:4px;"><i style="background:#EF3E2C"></i><span>{esc(lab)}</span></div></div>')
    S.A(f"tl.fromTo('#{eid}', {{opacity:0, y:30, filter:'blur(8px)'}}, {{opacity:1, y:0, filter:'blur(0px)', duration:.4, ease:'power3.out'}}, {ts});")
    S.sfx("tickk", ts + .03, .3)
    for p in sids[:-1]:
        S.A(f"tl.to('#{p}', {{opacity:.35, duration:.3}}, {ts}); tl.set('#{p} i', {{backgroundColor:'#C7C7CC'}}, {ts});")
    if i:
        S.curve(ts - .1, xs[i - 1] + 225, 410, x + 55, 410, bend=.5, width=3)
vy, vh = 600, 1120
S.vcard(c2 + .1, T6 + .02, 150, vy, 780, vh, "assets/footage/a.mp4", 20.44, rot=-1.5)
S.vcard(T6 + .02, T7 + .02, 150, vy, 780, vh, "assets/footage/a.mp4", 26.6, rot=1.2, anim=False)
S.vcard(T7 + .02, c2o + .6, 150, vy, 780, vh, "assets/footage/a.mp4", 31.27, rot=-1, anim=False)
S.sfx("whoosh-short", T6, .25)
S.sfx("whoosh-short", T7, .25)
S.tag(T5 + 1.0, "skru je", 700, 700, rot=6, ok=True, out=T6 - .1)
S.canvas_out(c2o, cy="50%")
S.overlay(T9, T10)
S.wpill(w("slot") - .1, f'{R}slot in</span> je ✓', 1300)
S.zoom(w("slot"), 1.15, .4)
S.unzoom(T10 - .3, .3)

# ------------------------------------------------------------------ 6) charge anywhere (panel) -> 2 pin -> 3 pin canvas
t_dar = w("daripada", after=T11)
S.panel(T10 + .1, t_dar + .1, h=600, push=.45)
S.lead(T10 + .35, "lepas ni boleh charge dekat", 150, size=58)
S.key(w("mana-mana"), "[mana-mana] plug", 240, size=112)
c3 = t_dar - .25
c3o = T12 - .4
S.canvas_in(c3, cy="30%")
S.scene(c3, c3o + .6)
S.key(c3 + .3, "2 pin", 190, size=150, out=w("jadilah") - .05)
k3 = S.key(w("jadilah"), "[3 pin]", 190, size=150)
S.card(c3 + .45, 70, 520, 380, 440, img="assets/img/eu.jpg", rot=-5)
S.tag(c3 + .9, "✕ 2 pin", 120, 900, rot=-6)
S.curve(w("jadilah") - .2, 330, 990, 640, 1000, bend=.8, width=4)
fc = S.card(w("jadilah"), 500, 470, 520, 580, img="assets/img/final.jpg", rot=3)
S.tag(w("jadilah") + .3, "✓ 3 pin", 760, 1000, rot=5, ok=True)
S.hl(w("simple", after=T11 + 3), "", "simple kan?", 1230, size=104)
S.canvas_out(c3o, cy="50%")

# ------------------------------------------------------------------ 7) real test: wall socket + 67W
S.overlay(T12, T13)
S.wpill(w("cucuk", after=T12) - .1, f'tinggal {R}cucuk</span> je ✓', 1300)
t_hid = T12 + 3.35
S.sfx("click-soft", t_hid + .25, .6)
S.zoom(t_hid, 1.12, .4)
S.unzoom(T13, .2)
S.overlay(T13, T13 + 6)
t67 = w("67W", after=T13)
S.zoom(T13 + .1, 1.1, 1.2)
S.glass(t67 - .3, t67 + 2.6, "QUICK CHARGE", [("⚡", "67W MAX", 1.0, "#EF3E2C", t67), ("·", "charger biasa", .3, "rgba(255,255,255,.45)", t67 + .4)], y=1150)
S.nocap.append([t67 - .3, t67 + 2.6])
S.A(f"tl.to('#thw', {{scale:1.24, duration:.22, ease:'expo.out'}}, {t67});")
S.sfx("whoosh-short", t67 - .05, .3)

c4 = w("tengok", after=T13) - .1
S.canvas_in(c4, cy="45%")
S.scene(c4, w("benda", after=c4) - .05)
S.lead(c4 + .2, "tengok ni, quick charge", 170, size=60)
S.rings(c4 + .3, 470)
S.counter(c4 + .3, 0, 67, 360, size=250, suffix="W", dur=1.0)
S.icon(c4 + 1.3, "zap", 760, 330, size=110)
S.card(c4 + .6, 250, 760, 580, 580, img="assets/img/phone.jpg", rot=2)
S.hl(c4 + 1.3, "", "67W MAX", 1400, size=96)

# CTA
t_ben = w("benda", after=c4)
t_beg = w("back", after=c4)
t_app = w("approved", after=c4)
S.scene(t_ben - .05, TEND + .15)
S.lead(t_ben, "murah je, dapatkan terus dekat", 140, size=56)
S.key(t_ben + .15, "[beg kuning]", 215, size=130)
S.card(t_ben + .2, 210, 420, 660, 700, img="assets/img/final.jpg", rot=-2)
S.tag(t_ben + .6, "✓ siap ada fuse", 100, 1020, rot=-5, ok=True)
S.tag(t_ben + .9, "✓ 2 pin → 3 pin", 560, 1090, rot=4, ok=True)
S.ybtn(t_ben + .5, "TEKAN BEG KUNING", 1330, t_click=t_beg + .1)
S.wpill(t_ben + 1.2, "kepala plug 3 pin", 1540, sfx="blip")
S.stamp(t_app + .05, "APPROVED ✓", 230, 760, rot=-10)

# follow @khalidkacak
S.scene(TEND + .1, TOTAL)
S.sfx("whoosh-short", TEND + .05, .3)
av = S.uid("av")
S.add(f'<div id="{av}" class="el" style="left:400px; top:560px; width:280px; height:280px; border-radius:50%; overflow:hidden; border:10px solid #fff;'
      f' box-shadow:0 24px 60px rgba(20,20,30,.2);"><img src="assets/img/avatar_khalid.jpg" style="width:100%; height:100%; object-fit:cover;"></div>')
S.A(f"tl.fromTo('#{av}', {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.5, ease:'back.out(1.8)'}}, {TEND + .2});")
S.sfx("pop", TEND + .22, .4)
S.lead(TEND + .35, "follow for more", 900, size=64)
S.key(TEND + .5, "@khalidkacak", 990, size=112, sfx=False)
fb = S.uid("fb")
S.add(f'<div id="{fb}" class="el cx" style="top:1170px; background:#151517; color:#fff; font-weight:800; font-size:48px; padding:20px 60px 26px;'
      f' border-radius:999px; letter-spacing:-.02em;"><span id="{fb}a">+ Follow</span><span id="{fb}b" style="display:none">✓ Following</span></div>')
S.A(f"tl.fromTo('#{fb}', {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, ease:'back.out(1.8)'}}, {TEND + .7});")
S.cursor(TEND + 1.0, 760, 1420, 600, 1215, click=True)
S.A(f"tl.to('#{fb}', {{backgroundColor:'#EF3E2C', duration:.15}}, {TEND + 1.6});")
S.A(f"tl.set('#{fb}a', {{display:'none'}}, {TEND + 1.62}); tl.set('#{fb}b', {{display:'inline'}}, {TEND + 1.62});")

S.write(proj, total=TOTAL)
print("T:", [round(x, 2) for x in (T1, T2, T3, T4, T5, T6, T7, T9, T10, T11, T12, T13, TEND)])
