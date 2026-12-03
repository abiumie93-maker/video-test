"""PIKA Infrared Thermometer - 1 video in the "affiliate fast-cut" format of the user's reference clip
(SVID_20261201_221520: Threads/TikTok affiliate phone-cooler ad).

Look of the reference, rebuilt here:
  * one-word captions (Montserrat 900, white, centre, ~75% down), each word on its beat
  * hard re-frame every ~1.1 s (feels like fast cuts), punch-in on key words
  * chrome 3D title with blue glow, electric glow ring around the product
  * white box labels ("SEJUK"-style), floating icon tags (black circle icon + white skewed strip)
  * glass UI widget (temperature bar), glass product card, beg-kuning CTA
Sound: voice + SFX only (beg kuning: TikTok mutes non-library music) -> NOMUSIC=1 python3 tools/mix.py v1 ...
Run: python3 tools/gen.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import Edit, write_project, ROOT, WORDS

E = Edit()
A = E.add
HTML = E.html
FT = "assets/footage/main.mp4"
def r3(x): return round(max(x, 0), 3)
n_ = [0]
def uid(p): n_[0] += 1; return f"{p}{n_[0]}"

# ---------------------------------------------------------------- voice edit (source seconds of main.mp4)
h = E.say("h", 19.35, 21.40, clip="main")    # Guys, 38.8!            (hook: red screen close-up)
a = E.say("a", 21.50, 25.70, clip="main")    # So anak aku memang demam sekarang ni, kalau rasa badan panas kan, Pia kan?
b = E.say("b", 3.55, 6.50, clip="main")      # Jadi kita gunakan Pika thermometer ni, infrared thermometer.
c = E.say("c", 6.75, 8.32, clip="main")      # Jadi ini adalah penutupnya, kita buka
d = E.say("d", 9.08, 10.00, clip="main")     # kita on kat situ
e = E.say("e", 11.45, 13.30, clip="main")    # Jadi kita masukkan ke dalam.
f = E.say("f", 29.00, 32.40, clip="main")    # So jangan lupa dapatkan Pika thermometer untuk anak-anak korang kat rumah.  (product images)
i = E.say("i", 33.50, 36.60, clip="main")    # So korang boleh dapatkan Pika thermometer ni dekat beg kuning.
g = E.say("g", 25.85, 26.65, clip="main")    # Cepat sihat tau.  (voice over the hug shot)
for s in (h, a, b, c, d, e, i): E.synced(s)
T_END = E.hold(1.5)
TOTAL = round(E.t, 3)
E.shot(g["out"], TOTAL - g["out"], FT, 37.2)
o = E.o
def w(seg, text):
    return E.w(text, None, seg["name"])

# product image shots (blurred backdrop inside the camera; the sharp card rides on top)
F_IMG = [("main", f["out"], f["out"] + 1.15), ("measure", f["out"] + 1.15, f["out"] + 2.3), ("colours", f["out"] + 2.3, f["out"] + f["dur"])]
for im, t0, t1 in F_IMG:
    E.shot(t0, t1 - t0, f"assets/img/{im}.jpg", kind="img", style="filter:blur(34px) brightness(.55) saturate(1.2); transform:scale(1.15)")

# ---------------------------------------------------------------- look
E.css.append("""
  #cam video { filter: contrast(1.08) saturate(1.12) brightness(1.02); }
  .wd { position:absolute; left:0; right:0; top:1440px; text-align:center; font-family:Montserrat; font-weight:900; font-size:52px;
        letter-spacing:.02em; color:#fff; text-transform:uppercase; opacity:0; z-index:30;
        text-shadow:0 3px 12px rgba(0,0,0,.8), 0 0 3px rgba(0,0,0,.9); }
  .chrome { position:absolute; left:0; right:0; text-align:center; font-family:'Archivo Black'; line-height:.92; text-transform:uppercase;
        background:linear-gradient(180deg,#ffffff 0%,#eef2f6 36%,#7f8a96 50%,#f7f9fb 64%,#aeb8c2 100%);
        -webkit-background-clip:text; background-clip:text; color:transparent; opacity:0; z-index:15;
        filter:drop-shadow(0 0 20px rgba(40,160,255,.95)) drop-shadow(0 6px 8px rgba(0,0,0,.6)); }
  .chrome.hot { filter:drop-shadow(0 0 24px rgba(255,50,40,.95)) drop-shadow(0 6px 8px rgba(0,0,0,.6)); }
  .wbox { position:absolute; background:#fff; color:#111; font-family:Montserrat; font-weight:600; font-size:58px; padding:4px 24px 9px;
          box-shadow:0 10px 26px rgba(0,0,0,.35); opacity:0; z-index:18; white-space:nowrap; }
  .wbox.c { left:0; right:0; margin:0 auto; width:fit-content; }
  .ftag { position:absolute; display:flex; align-items:center; opacity:0; z-index:17; }
  .ftag .ic { width:108px; height:108px; border-radius:50%; background:#111; border:4px solid #fff; display:flex; align-items:center;
              justify-content:center; color:#fff; font-family:'Archivo Black'; font-size:46px; position:relative; z-index:2; box-shadow:0 6px 18px rgba(0,0,0,.45); }
  .ftag .tx { margin-left:-28px; padding:10px 28px 13px 46px; background:rgba(255,255,255,.95); color:#151515; font-family:Montserrat; font-weight:700;
              font-size:46px; transform:skewX(-8deg); box-shadow:0 6px 18px rgba(0,0,0,.3); white-space:nowrap; }
  .ring { position:absolute; width:620px; height:620px; opacity:0; z-index:12; pointer-events:none; }
  .glassw { position:absolute; padding:22px 30px 26px; border-radius:38px; background:rgba(18,22,30,.55); backdrop-filter:blur(14px);
            border:2px solid rgba(255,255,255,.28); box-shadow:0 18px 40px rgba(0,0,0,.35); opacity:0; z-index:16; color:#fff; font-family:Montserrat; }
  .glassw .row { display:flex; align-items:center; gap:18px; font-weight:700; font-size:40px; }
  .glassw .num { margin-left:auto; font-family:'Archivo Black'; font-size:52px; position:relative; width:230px; height:60px; text-align:right; }
  .glassw .num span { position:absolute; right:0; top:0; opacity:0; }
  .glassw .track { margin-top:16px; height:26px; border-radius:13px; background:rgba(255,255,255,.22); overflow:hidden; }
  .glassw .fill { height:100%; width:4%; border-radius:13px; background:#3DDC84; box-shadow:0 0 18px rgba(255,255,255,.4); }
  #heat { position:absolute; inset:0; opacity:0; z-index:10; pointer-events:none;
          background:radial-gradient(ellipse at 50% 45%, rgba(255,40,30,0) 42%, rgba(255,40,30,.55) 100%); }
  .icard { position:absolute; left:90px; top:300px; width:900px; height:900px; border-radius:42px; overflow:hidden; opacity:0; z-index:14;
           border:6px solid rgba(255,255,255,.9); box-shadow:0 30px 60px rgba(0,0,0,.55); }
  .icard img { width:100%; height:100%; object-fit:cover; display:block; }
  .chips { position:absolute; left:0; right:0; top:1240px; display:flex; justify-content:center; gap:22px; z-index:17; }
  .chip { width:300px; padding:14px 0 16px; border-radius:22px; text-align:center; color:#fff; font-family:'Archivo Black'; font-size:54px; opacity:0;
          box-shadow:0 10px 24px rgba(0,0,0,.4); line-height:1.05; }
  .chip small { display:block; font-family:Montserrat; font-weight:800; font-size:28px; letter-spacing:.08em; }
  .pcard { position:absolute; left:0; right:0; margin:0 auto; top:1050px; width:900px; display:flex; align-items:center; gap:28px; padding:22px;
           border-radius:36px; background:rgba(25,25,28,.6); backdrop-filter:blur(14px); border:2px solid rgba(255,255,255,.3);
           box-shadow:0 20px 44px rgba(0,0,0,.4); opacity:0; z-index:16; color:#fff; }
  .pcard .im { width:210px; height:210px; border-radius:26px; background:#eaf3f8; overflow:hidden; flex:none; }
  .pcard .im img { width:100%; height:100%; object-fit:cover; }
  .pcard .nm { font-family:'Archivo Black'; font-size:64px; letter-spacing:.08em; line-height:1; }
  .pcard .sb { font-family:Montserrat; font-weight:600; font-size:32px; color:#d9dde3; margin-top:6px; }
  .pcard .ch { display:inline-block; margin-top:14px; padding:8px 18px; border-radius:999px; background:#FFD23F; color:#1a1406;
               font-family:Montserrat; font-weight:800; font-size:28px; }
  #cta { position:absolute; left:0; right:0; margin:0 auto; top:1560px; width:fit-content; display:flex; align-items:center; gap:22px; padding:16px 40px 18px 18px;
         border-radius:999px; background:#fff; box-shadow:0 14px 34px rgba(0,0,0,.45); opacity:0; z-index:19; }
  #cta .bag { width:96px; height:96px; border-radius:50%; background:#FFC928; display:flex; align-items:center; justify-content:center; }
  #cta .t { font-family:'Archivo Black'; font-size:56px; color:#111; }
  #cta-ar { position:absolute; left:0; right:0; top:1720px; text-align:center; font-size:90px; color:#FFC928; opacity:0; z-index:19;
            text-shadow:0 4px 12px rgba(0,0,0,.6); font-family:'Archivo Black'; }
  #fade { position:absolute; inset:0; background:#000; opacity:0; z-index:40; }
""")

def chrome(lines, t0, t1, top, size, hot=False, sfx=True):
    i_ = uid("ch")
    HTML.append(f'      <div id="{i_}" class="chrome{" hot" if hot else ""}" style="top:{top}px; font-size:{size}px">{lines}</div>')
    A(f'tl.fromTo("#{i_}", {{opacity:0, scale:1.25, scaleX:1.5, filter:"blur(14px)"}}, '
      f'{{opacity:1, scale:1, scaleX:1, filter:"blur(0px)", duration:.4, ease:"expo.out", clearProps:"filter"}}, {r3(t0)});')
    A(f'tl.to("#{i_}", {{opacity:.55, duration:.05, yoyo:true, repeat:3}}, {r3(t0 + .45)});')
    A(f'tl.to("#{i_}", {{opacity:0, scale:.94, duration:.2}}, {r3(t1)});')
    if sfx: E.fx("impact-bass-1", t0 + .05, .45)
    return i_

def wbox(text, t0, t1, left=None, top=200, size=58, sfx="pop", instant=False):
    i_ = uid("wb")
    pos = f"left:{left}px; " if left is not None else ""
    HTML.append(f'      <div id="{i_}" class="wbox{"" if left is not None else " c"}" style="{pos}top:{top}px; font-size:{size}px">{text}</div>')
    if instant: A(f'tl.set("#{i_}", {{opacity:1}}, 0);')
    else: A(f'tl.fromTo("#{i_}", {{opacity:0, clipPath:"inset(0 100% 0 0)", scale:1.12}}, {{opacity:1, clipPath:"inset(0 0% 0 0)", scale:1, duration:.28, ease:"power3.out"}}, {r3(t0)});')
    A(f'tl.to("#{i_}", {{opacity:0, duration:.15}}, {r3(t1)});')
    if sfx: E.fx(sfx, t0 + .05)
    return i_

def ftag(icon, text, t0, t1, left, top, from_x=-90):
    i_ = uid("ft")
    HTML.append(f'      <div id="{i_}" class="ftag" style="left:{left}px; top:{top}px"><div class="ic">{icon}</div><div class="tx">{text}</div></div>')
    A(f'tl.fromTo("#{i_}", {{opacity:0, x:{from_x}, filter:"blur(8px)"}}, {{opacity:1, x:0, filter:"blur(0px)", duration:.32, ease:"expo.out"}}, {r3(t0)});')
    A(f'tl.to("#{i_}", {{y:-10, duration:.6, yoyo:true, repeat:{max(int((t1 - t0) / .6) - 1, 0)}, ease:"sine.inOut"}}, {r3(t0 + .35)});')
    A(f'tl.to("#{i_}", {{opacity:0, x:{-from_x // 2}, duration:.18}}, {r3(t1)});')
    E.fx("whoosh-short", t0, .3)
    return i_

def ring(cx, cy, t0, t1, color="#1E9BFF", size=620):
    i_ = uid("rg")
    r_ = size * .37
    HTML.append(f'''      <div id="{i_}" class="ring" style="left:{cx - size // 2}px; top:{cy - size // 2}px; width:{size}px; height:{size}px">
        <svg width="{size}" height="{size}" viewBox="{-size // 2} {-size // 2} {size} {size}"><defs><filter id="{i_}b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
        <radialGradient id="{i_}g"><stop offset="55%" stop-color="{color}" stop-opacity="0"/><stop offset="100%" stop-color="{color}" stop-opacity=".25"/></radialGradient></defs>
        <circle r="{r_ * 1.25:.0f}" fill="url(#{i_}g)"/>
        <circle r="{r_:.0f}" fill="none" stroke="{color}" stroke-width="30" opacity=".6" filter="url(#{i_}b)"/>
        <circle class="r1" r="{r_:.0f}" fill="none" stroke="#A8E2FF" stroke-width="6" stroke-linecap="round" stroke-dasharray="{r_ * 1.6:.0f} {r_ * .5:.0f} {r_ * .4:.0f} {r_ * .6:.0f}"/>
        <circle class="r2" r="{r_ * 1.13:.0f}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="40 26" opacity=".85"/></svg></div>''')
    A(f'tl.fromTo("#{i_}", {{opacity:0, scale:.55}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(1.8)"}}, {r3(t0)});')
    A(f'tl.to("#{i_} .r1", {{rotation:360, svgOrigin:"0 0", duration:{round(t1 - t0, 2)}, ease:"none"}}, {r3(t0)});')
    A(f'tl.to("#{i_} .r2", {{rotation:-200, svgOrigin:"0 0", duration:{round(t1 - t0, 2)}, ease:"none"}}, {r3(t0)});')
    A(f'tl.to("#{i_}", {{scale:1.06, duration:.3, yoyo:true, repeat:{max(int((t1 - t0) / .3) - 1, 0)}, ease:"sine.inOut"}}, {r3(t0 + .35)});')
    A(f'tl.to("#{i_}", {{opacity:0, scale:1.2, duration:.2}}, {r3(t1)});')
    E.fx("whoosh", t0, .35)
    return i_

# ---------------------------------------------------------------- HOOK: 38.8 on the screen
HTML.append('      <div id="heat"></div>')
A('tl.set("#heat", {opacity:.55}, 0);')
A(f'tl.to("#heat", {{opacity:1, duration:.45, yoyo:true, repeat:9, ease:"sine.inOut"}}, 0);')
A(f'tl.to("#heat", {{opacity:0, duration:.5}}, {r3(o(24.3, "a"))});')
temps = ["36.2", "36.9", "37.4", "37.9", "38.4", "38.8"]
spans = "".join(f'<span id="tn{k}">{v}&deg;C</span>' for k, v in enumerate(temps))
HTML.append(f'''      <div id="tw" class="glassw" style="left:0; right:0; margin:0 auto; top:990px; width:700px">
        <div class="row"><svg width="46" height="62" viewBox="0 0 46 62"><rect x="15" y="3" width="16" height="40" rx="8" fill="none" stroke="#fff" stroke-width="4"/>
          <circle cx="23" cy="49" r="10" fill="#FF4D4D" stroke="#fff" stroke-width="4"/><rect x="20" y="20" width="6" height="26" fill="#FF4D4D"/></svg>
          <span>Suhu badan</span><div class="num">{spans}</div></div>
        <div class="track"><div id="tw-f" class="fill"></div></div></div>''')
A('tl.set("#tw", {opacity:1}, 0); tl.set("#tn0", {opacity:1}, 0);')
t_388 = w(h, "38.8")
steps = [0.0, .2, .4, .6, t_388 - .15, t_388 + .05]
for k in range(1, len(temps)):
    A(f'tl.set("#tn{k - 1}", {{opacity:0}}, {r3(steps[k])}); tl.set("#tn{k}", {{opacity:1}}, {r3(steps[k])});')
A(f'tl.to("#tw-f", {{width:"55%", backgroundColor:"#FFB020", duration:.45, ease:"power1.in"}}, 0);')
A(f'tl.to("#tw-f", {{width:"92%", backgroundColor:"#FF3B3B", duration:.35, ease:"power2.out"}}, {r3(t_388 - .3)});')
A(f'tl.to("#tw", {{x:8, duration:.05, yoyo:true, repeat:5}}, {r3(t_388 + .05)});')
A(f'tl.to("#tw", {{opacity:0, y:-30, duration:.25}}, {r3(a["out"] + .5)});')
wbox("ANAK DEMAM?", 0, a["out"] - .05, top=150, size=66, sfx=None, instant=True)
chrome("38.8&deg;C", t_388, a["out"] - .05, top=1130, size=210, hot=True)
E.fx("error", t_388 + .1, .5)

# ---------------------------------------------------------------- A: memang demam, badan panas
wbox("DEMAM", w(a, "demam"), w(a, "kalau") - .05, left=560, top=600, size=72, sfx="error")
ftag("&#127777;", "BADAN PANAS", w(a, "panas"), a["out"] + a["dur"] - .1, 80, 1180)

# ---------------------------------------------------------------- B: Pika thermometer, infrared
E.fx("whoosh", b["out"], .45)
ring(380, 440, w(b, "Pika") - .1, b["out"] + b["dur"] - .1)
chrome('PIKA<br><span style="font-size:.56em">THERMOMETER</span>', w(b, "Pika"), b["out"] + b["dur"] - .1, top=1060, size=200)
ftag("IR", "INFRARED", w(b, "infrared"), b["out"] + b["dur"] - .1, 560, 820, from_x=90)

# ---------------------------------------------------------------- C/D: buka penutup, on
wbox("PENUTUP", w(c, "penutupnya"), w(c, "buka") - .05, left=600, top=430, size=60)
wbox("BUKA &#10003;", w(c, "buka"), c["out"] + c["dur"] - .05, left=600, top=430, size=60)
ring(910, 600, d["out"] + .05, d["out"] + d["dur"] - .05, color="#3DDC84", size=520)
wbox("ON", w(d, "on"), d["out"] + d["dur"] - .05, left=640, top=860, size=64, sfx="click-soft")

# ---------------------------------------------------------------- E: masuk telinga
ftag("&#128066;", "TELINGA / DAHI", w(e, "masukkan"), e["out"] + e["dur"] - .05, 80, 1180)
E.fx("riser", f["out"] - 1.6, .18)

# ---------------------------------------------------------------- F: product images, rapid
for k, (im, t0, t1) in enumerate(F_IMG):
    cid = uid("ic")
    HTML.append(f'      <div id="{cid}" class="icard"><img src="assets/img/{im}.jpg"/></div>')
    A(f'tl.fromTo("#{cid}", {{opacity:0, scale:1.1, filter:"blur(10px)"}}, {{opacity:1, scale:1, filter:"blur(0px)", duration:.28, ease:"expo.out"}}, {r3(t0)});')
    A(f'tl.to("#{cid}", {{scale:1.035, duration:{round(t1 - t0 - .3, 2)}, ease:"none"}}, {r3(t0 + .3)});')
    A(f'tl.set("#{cid}", {{opacity:0}}, {r3(t1)});')
    E.fx("whoosh-short", t0, .45)
t0, t1 = F_IMG[0][1], F_IMG[0][2]
ftag("2", "IN 1: DAHI / TELINGA", t0 + .2, t1 - .05, 70, 1220)
t0, t1 = F_IMG[1][1], F_IMG[1][2]
ftag("1s", "1 SAAT", t0 + .15, t1 - .05, 40, 1220)
ftag("&#8596;", "3~5 CM", t0 + .4, t1 - .05, 560, 1220, from_x=90)
t0, t1 = F_IMG[2][1], F_IMG[2][2]
HTML.append('''      <div class="chips"><div id="cp0" class="chip" style="background:#22B565">36.9<small>NORMAL</small></div>
        <div id="cp1" class="chip" style="background:#F29A1F">37.9<small>TINGGI</small></div>
        <div id="cp2" class="chip" style="background:#E5383B">39.9<small>DEMAM</small></div></div>''')
for k in range(3):
    A(f'tl.fromTo("#cp{k}", {{opacity:0, y:40, scale:.8}}, {{opacity:1, y:0, scale:1, duration:.25, ease:"back.out(2)"}}, {r3(t0 + .12 + k * .2)});')
    E.fx("pop", t0 + .15 + k * .2, .45)
A(f'tl.to(".chip", {{opacity:0, duration:.15}}, {r3(t1 - .05)});')

# ---------------------------------------------------------------- I: product card + beg kuning
HTML.append('''      <div id="pc" class="pcard"><div class="im"><img src="assets/img/card.jpg"/></div>
        <div><div class="nm">PIKA</div><div class="sb">Infrared Thermometer &middot; 2 in 1</div><div class="ch">&#10003; WARANTI 1 TAHUN</div></div></div>''')
t_pc = w(i, "dapatkan") - .05
A(f'tl.fromTo("#pc", {{opacity:0, y:60, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.4, ease:"expo.out"}}, {r3(t_pc)});')
A(f'tl.to("#pc", {{opacity:0, duration:.2}}, {r3(i["out"] + i["dur"] - .05)});')
E.fx("notification", t_pc + .1, .4)
HTML.append('''      <div id="cta"><div class="bag"><svg width="58" height="56" viewBox="0 0 74 70"><path d="M6 22 H68 L60 64 H14 Z" fill="#1a1406"/>
        <path d="M22 24 C 22 2, 52 2, 52 24" fill="none" stroke="#1a1406" stroke-width="7"/></svg></div><div class="t">TEKAN BEG KUNING</div></div>
      <div id="cta-ar">&#8595;</div>''')
t_beg = w(i, "beg") - .1
A(f'tl.fromTo("#cta", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)"}}, {r3(t_beg)});')
A(f'tl.to("#cta", {{scale:.94, duration:.09, yoyo:true, repeat:1}}, {r3(t_beg + .45)});')
A(f'tl.to("#cta", {{scale:1.05, duration:.32, yoyo:true, repeat:5, ease:"sine.inOut"}}, {r3(t_beg + .7)});')
A(f'tl.set("#cta-ar", {{opacity:1}}, {r3(t_beg + .3)}); tl.fromTo("#cta-ar", {{y:-20}}, {{y:20, duration:.3, yoyo:true, repeat:7, ease:"sine.inOut"}}, {r3(t_beg + .3)});')
A(f'tl.to("#cta, #cta-ar", {{opacity:0, duration:.25}}, {r3(g["out"] + .9)});')
E.fx("impact-bass-1", t_beg + .05, .4); E.fx("click-soft", t_beg + .45)

# ---------------------------------------------------------------- G: cepat sihat (hug) + end
wbox("CEPAT SIHAT, PIA &#10084;", g["out"] + .05, TOTAL - .3, top=180, size=64)
A(f'tl.to("#fade", {{opacity:1, duration:.35}}, {r3(TOTAL - .4)});')
HTML.append('      <div id="fade"></div>')

# ---------------------------------------------------------------- one-word captions
words = []
for s in E.vo:
    for x in WORDS:
        if x["file"] == s["clip"] and s["src_in"] - .05 <= x["start"] < s["src_out"] - .05:
            words.append((round(s["out"] + x["start"] - s["src_in"], 3), x["text"], round(s["out"] + s["dur"], 3)))
words.sort()
for k, (t0, txt, seg_end) in enumerate(words):
    nxt = words[k + 1][0] if k + 1 < len(words) else seg_end
    t1 = min(nxt, t0 + .75, seg_end)
    t1 = max(t1, t0 + .16)
    shown = txt.rstrip(".,") if not txt.endswith(("?", "!")) else txt
    sid = f"wd{k}"
    HTML.append(f'      <div id="{sid}" class="wd">{shown}</div>')
    A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.18}}, {{opacity:1, scale:1, duration:.1, ease:"power2.out"}}, {r3(t0 - .02)});')
    A(f'tl.set("#{sid}", {{opacity:0}}, {r3(t1 - .02)});')

# ---------------------------------------------------------------- camera: re-frame every ~1.1 s, punch on key words
cycle = [(1.0, 0), (1.12, 30), (1.05, -20), (1.16, -40), (1.08, 20)]
k = 0
for s in E.vo:
    if s["name"] == "f":
        E.zoom.append((s["out"], "set", 1.0, 0)); continue
    t = s["out"]
    while t < s["out"] + s["dur"] - .5:
        E.zoom.append((round(t, 3), "set", *cycle[k % len(cycle)]))
        if t > s["out"] + .1: E.fx("whoosh-short", t, .18)
        k += 1; t += 1.1
for seg, word in [(a, "demam"), (b, "Pika"), (b, "infrared"), (e, "masukkan"), (i, "beg")]:
    tp = w(seg, word)
    E.zoom.append((round(tp, 3), "punch", 1.24, 0))
    E.zoom.append((round(tp + .5, 3), "ease", 1.08, 0))
E.zoom.append((round(g["out"], 3), "set", 1.0, 0))
E.zoom.append((round(g["out"] + .05, 3), "slow", 1.1, 0))
E.music = [(0, 0), (TOTAL, 0)]

write_project(E, os.path.join(ROOT, "v1"), TOTAL, card_lift=False, bg="#000")
p = json.load(open(os.path.join(ROOT, "v1/edit-plan.json"))); p["music_file"] = "assets/music/be-chillin.mp3"
json.dump(p, open(os.path.join(ROOT, "v1/edit-plan.json"), "w"), indent=1)
