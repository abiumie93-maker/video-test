"""Penimbang pintar — "journey turun berat" (84.40 kg Ogos 2025 -> 72.90 kg Dis 2026), 3 videos, each < 1 min.
  python3 tools/mkwords.py && python3 tools/gen.py [v1 v2 v3]   -> vN/ (Hyperframes project + edit-plan.json)
  bash tools/fin.sh vN NAME   -> render + mix (WITH music: CC0 FreePD, ducked under the voice) -> renders/NAME.mp4

Footage (tools/conv.sh): weigh-ins w<MMDD> (date from the file name; readings read off the display), u24 = 2024 unboxing +
app (voice: demucs vocals only, the old edit had a music bed; burned captions at y~1600 hidden by a 1.3x zoom from the top),
hw = home workout 2025-07-30 (own burned labels), sg = sunning/grounding 2025-10-31, pu1/pu2 = pull-up bar 2026-07-22,
fw = fun walk selfie 2026-10-28 (voice), md = Fun Walk medal, wk = walk selfie 2026-11-02 (picture only).
Look: explainer type (Playfair italic + Montserrat), dark glass weigh-in card with a counting number + delta chip,
journey progress bar 84.4 -> 72.9, white pills for dates / exercise names, light leaks, FOLLOW @khalidkacak at the end.
"""
import os, sys, json, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(os.path.dirname(HERE)), "explainer", "tools"))
from common import Edit, write_project, ROOT, WORDS
from expl import Expl, r3

GAIN = {"u24": 1.0, "fw": 3.6}
TOP0 = "transform-origin:50% 0%;"           # u24: zoom from the top (hides the old burned captions)
START, END = 84.40, 72.90
_db = {}

CSS = """
  .wc { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:32; opacity:0; text-align:center;
        padding:24px 56px 30px; border-radius:46px; background:rgba(12,14,22,.6); backdrop-filter:blur(16px);
        border:2px solid rgba(255,255,255,.18); box-shadow:0 24px 60px rgba(0,0,0,.35); }
  .wc .dt { display:inline-block; font-family:Montserrat; font-weight:800; font-size:34px; letter-spacing:.08em; color:#12131A;
            background:#F7C948; padding:8px 24px; border-radius:999px; }
  .wc .kg { display:block; font-family:Montserrat; font-weight:900; font-size:178px; line-height:1; color:#fff; letter-spacing:-.04em;
            margin-top:12px; font-variant-numeric:tabular-nums; white-space:nowrap; }
  .wc .kg small { font-size:62px; font-weight:800; margin-left:12px; color:rgba(255,255,255,.75); letter-spacing:0; }
  .wc .dl { display:inline-block; margin-top:14px; font-family:Montserrat; font-weight:800; font-size:44px; padding:6px 26px;
            border-radius:999px; color:#06210f; background:#3DDC84; opacity:0; }
  .wc .dl.up { background:#E5484D; color:#fff; }
  .wc .nt { display:block; margin-top:12px; font-family:'Playfair Display'; font-style:italic; font-weight:500; font-size:52px;
            color:#fff; opacity:0; white-space:nowrap; }
  .pb { position:absolute; left:90px; width:900px; top:200px; z-index:33; opacity:0; }
  .pb .tr { position:relative; height:20px; border-radius:999px; background:rgba(255,255,255,.28); box-shadow:0 4px 16px rgba(0,0,0,.3); }
  .pb .fi { position:absolute; left:0; top:0; bottom:0; width:100%; transform:scaleX(0); transform-origin:0 50%; border-radius:999px; background:linear-gradient(90deg,#F7C948,#3DDC84); }
  .pb .dot { position:absolute; top:50%; left:0%; width:42px; height:42px; margin:-21px 0 0 -21px; border-radius:50%; background:#fff;
             box-shadow:0 0 0 7px rgba(61,220,132,.45), 0 6px 18px rgba(0,0,0,.4); }
  .pb .lb { display:flex; justify-content:space-between; margin-top:16px; font-family:Montserrat; font-weight:800; font-size:34px;
            color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.7); }
  .pb .lb span:last-child { color:#3DDC84; }
  .pill { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:33; opacity:0; white-space:nowrap;
          font-family:Montserrat; font-weight:800; font-size:44px; color:#12131A; background:#fff; padding:12px 34px;
          border-radius:999px; box-shadow:0 12px 34px rgba(0,0,0,.35); }
  .cap { background:rgba(12,14,22,.55); padding:6px 24px 10px; border-radius:20px; }
  .pill.yl { background:#F7C948; }
  .ttl.bx { background:rgba(12,14,22,.68); padding:26px 46px 34px; border-radius:40px; opacity:0;
            box-shadow:0 20px 50px rgba(0,0,0,.35); background:rgba(12,14,22,.8); display:flex; flex-direction:column; justify-content:center; }
  .pill.dk { background:rgba(12,14,22,.7); color:#fff; backdrop-filter:blur(10px); }
  .prod { position:absolute; left:0; right:0; margin:0 auto; width:900px; top:820px; z-index:33; opacity:0; display:flex;
          align-items:center; gap:30px; padding:24px; border-radius:40px; background:rgba(255,255,255,.93);
          box-shadow:0 30px 70px rgba(0,0,0,.45); }
  .prod .im { width:250px; height:250px; border-radius:28px; overflow:hidden; flex:none; background:#111; }
  .prod .im img { width:100%; height:100%; object-fit:cover; }
  .prod .nm { font-family:Montserrat; font-weight:800; font-size:62px; letter-spacing:-.02em; color:#15161c; line-height:1; }
  .prod .nm i { font-family:'Playfair Display'; font-style:italic; font-weight:500; color:#2f9e5b; }
  .prod .sb { font-family:Montserrat; font-weight:600; font-size:31px; color:#4a4d57; margin-top:10px; line-height:1.25; }
  .prod .ch { display:inline-block; margin-top:16px; padding:8px 20px; border-radius:999px; background:#F7C948; color:#1a1406;
              font-family:Montserrat; font-weight:800; font-size:28px; }
  .log { position:absolute; left:70px; top:330px; z-index:32; opacity:0; padding:26px 34px; border-radius:36px; width:520px;
         background:rgba(12,14,22,.62); backdrop-filter:blur(14px); border:2px solid rgba(255,255,255,.16); }
  .log .h { font-family:'Playfair Display'; font-style:italic; font-size:46px; color:#F7C948; margin-bottom:8px; }
  .log .r { display:flex; justify-content:space-between; font-family:Montserrat; font-weight:700; font-size:38px; color:#fff;
            padding:6px 0; opacity:0; font-variant-numeric:tabular-nums; }
  .log .r b { font-weight:900; }
  .log .r.up b { color:#FF7A7D; }
  .log .r.lo b { color:#3DDC84; }
"""


def snap(clip, t, win=.12):
    if clip not in _db:
        w = wave.open(os.path.join(ROOT, "assets", f"a16_{clip}.wav"))
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        n = len(a) // 160
        _db[clip] = 20 * np.log10(np.sqrt((a[:n * 160].reshape(n, 160) ** 2).mean(1) + 1e-12))
    db = _db[clip]
    i0, i1 = max(0, int((t - win) * 100)), min(len(db), int((t + win) * 100) + 1)
    return round((i0 + int(np.argmin(db[i0:i1]))) / 100, 2)


# voice lines (source seconds); comment = what he says
L = {
    "U1": ("u24", 0.00, 3.71),      # Orang yang tengah dalam proses nak turunkan berat badan, korang wajib ada...
    "U2": ("u24", 72.00, 75.00),    # Tengok kat situ, 83.95 kat situ.
    "U3": ("u24", 83.86, 86.80),    # Semua orang macam saya ni memang dikira sebagai obese
    "U4": ("u24", 94.80, 96.80),    # Kat sini, visceral fat saya yang tinggi.
    "U5": ("u24", 106.80, 111.00),  # So kat sini, kita boleh target untuk berapa berat badan yang kita nak.
    "U6": ("u24", 111.62, 117.80),  # Yang penting kat sini kita nak tengok body age kita. Contoh saya, 31. Tapi body age saya 41.
    "U9": ("u24", 120.00, 126.00),  # So kita nak tinggikan metabolism ... exercise, ... sedikit puasa, ... kalori defisit.
    "FW": ("fw", 1.45, 6.00),       # Jom, fun walk 5 km hari ni.
}
# weigh-ins: clip, media start, reading (kg), date shown, time into the shot when the number is final on the display
W = {
    "w0813": (0.4, 84.40, "13 OGOS 2025", .3),
    "w0823": (0.0, 82.50, "23 OGOS 2025", .3),
    "w0905": (0.0, 81.70, "5 SEP 2025", .3),
    "w1031": (1.7, 79.75, "31 OKT 2025", 1.9),
    "w1109": (3.0, 79.10, "9 NOV 2025", 1.2),
    "w1110": (1.3, 78.80, "10 NOV 2025", 1.6),
    "w1116": (1.4, 79.95, "16 NOV 2025", 1.6),
    "w0218": (3.2, 79.20, "18 FEB 2026", 1.2),
    "w1212": (0.45, 72.90, "12 DIS 2026", .3),
}


class J:
    def __init__(self, name, music, text_top=1120):
        self.name, self.music_file = name, music
        self.E = Edit()
        self.X = Expl(self.E, WORDS, [], text_top=text_top, root=ROOT)
        self.X.cap_fix.update({"obese": "obese", "ni.": "ni"})
        self.E.css.append(CSS)
        self.A, self.H = self.E.js.append, self.E.html.append
        self.n = 0
        self.bar = None

    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    # ---------------------------------------------------------------- picture + voice
    def shot(self, t0, d, src, ms=0.0, push=1.1, s0=1.0, style="", kind="video"):
        sid = self.E.shot(t0, d, src, ms, kind=kind, style=style)
        self.A(f'tl.fromTo("#{sid}", {{scale:{s0}}}, {{scale:{push}, duration:{r3(d)}, ease:"none"}}, {r3(t0)});')
        return sid

    def talk(self, key, push=1.36, ox=50, pic=None):
        """pic=(src, media_start): his voice over other footage (VO) instead of the lip-synced shot."""
        clip, a, b = L[key]
        a, b = snap(clip, a, .06), snap(clip, b, .06)
        s = self.E.say(key, a, b, clip=clip)
        s["gain"] = GAIN[clip]
        if pic:
            self.shot(s["out"], s["dur"], pic[0], pic[1], push=1.12)
        elif clip == "u24":
            self.shot(s["out"], s["dur"], f"assets/footage/{clip}.mp4", a, push=push, s0=1.3, style=f"transform-origin:{ox}% 0%;")
        else:
            self.shot(s["out"], s["dur"], f"assets/footage/{clip}.mp4", a, push=1.08)
        return s

    def broll(self, d, src, ms=0.0, push=1.12, s0=1.0, style="", whoosh=True, kind="video"):
        t0 = self.E.hold(d)
        self.shot(t0, d, src, ms, push, s0, style, kind)
        if whoosh:
            self.E.fx("whoosh-short", t0, .22)
        return t0, r3(t0 + d)

    def w(self, s, word, near=None):
        return self.X.w(s, word, near)

    def end(self, s):
        return self.X.end(s)

    # ---------------------------------------------------------------- overlays
    def pill(self, text, t0, t1, top=1500, cls="", sfx="pop"):
        i = self.uid("pl")
        self.H(f'      <div id="{i}" class="pill {cls}" style="top:{top}px">{text}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:.7, y:20}}, {{opacity:1, scale:1, y:0, duration:.32, ease:"back.out(2)"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, scale:.9, duration:.18}}, {r3(t1 - .18)});')
        if sfx:
            self.E.fx(sfx, t0 + .05, .25)
        self.X.quiet.append((r3(t0), r3(t1)))

    def weigh(self, key, d=2.2, prev=None, top=300, note=None, slow=False, count=True):
        """A weigh-in shot with the dark glass card: date, number counting to the reading, delta chip (vs prev)."""
        ms, kg, date, settle = W[key]
        t0, t1 = self.broll(d, f"assets/footage/{key}.mp4", ms, push=1.08 if not slow else 1.14)
        i = self.uid("wc")
        frm = prev if (prev is not None and count) else kg
        dl = ""
        if prev is not None:
            dv = kg - prev
            dl = f'<span id="{i}_d" class="dl{" up" if dv > 0 else ""}">{"+" if dv > 0 else "&minus;"}{abs(dv):.2f} kg</span>'
        nt = f'<span id="{i}_t" class="nt">{note}</span>' if note else ""
        self.H(f'      <div id="{i}" class="wc" style="top:{top}px"><span class="dt">{date}</span>'
               f'<span class="kg"><span id="{i}_n">{frm:.2f}</span><small>kg</small></span>{dl}{nt}</div>')
        ta = t0 + .05
        tc = t0 + max(settle, .35)
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:40, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"expo.out"}}, {r3(ta)});')
        if frm != kg:
            self.A(f'(function(){{ const o={{v:{frm}}}, el=document.getElementById("{i}_n"); '
                   f'tl.to(o, {{v:{kg}, duration:.75, ease:"power2.out", onUpdate:()=>{{el.textContent=o.v.toFixed(2);}}}}, {r3(tc - .75)}); }})();')
        self.E.fx("pop", tc, .3)
        if dl:
            self.A(f'tl.fromTo("#{i}_d", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2.2)"}}, {r3(tc + .05)});')
            self.E.fx("notification", tc + .05, .22)
        if nt:
            self.A(f'tl.fromTo("#{i}_t", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.3, ease:"power3.out"}}, {r3(tc + .25)});')
        self.A(f'tl.to("#{i}", {{opacity:0, y:-20, duration:.2, ease:"power2.in"}}, {r3(t1 - .2)});')
        if self.bar:
            self.bar_to(kg, tc - .3)
        self.X.quiet.append((r3(t0), r3(t1)))
        return t0, t1, tc

    def bar_on(self, t0):
        i = self.uid("pb")
        self.bar = i
        self.H(f'      <div id="{i}" class="pb"><div class="tr"><div id="{i}_f" class="fi"></div><div id="{i}_o" class="dot"></div></div>'
               f'<div class="lb"><span>{START:.1f} kg</span><span>{END:.1f} kg</span></div></div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, {r3(t0)});')

    def bar_off(self, t1):
        self.A(f'tl.to("#{self.bar}", {{opacity:0, duration:.3}}, {r3(t1 - .3)});')
        self.bar = None

    def bar_to(self, kg, t):
        f = max(0, min(1, (START - kg) / (START - END))) * 100
        self.A(f'tl.to("#{self.bar}_f", {{scaleX:{f / 100:.3f}, duration:.7, ease:"power2.inOut"}}, {r3(t)});')
        self.A(f'tl.to("#{self.bar}_o", {{x:{f * 9:.0f}, duration:.7, ease:"power2.inOut"}}, {r3(t)});')

    def title(self, lines, t0, t1, top=None, punch=True, sfx=None, box=None):
        """box: dark backing (for white app screens / old burned text); a str adds inline CSS."""
        self.X.title(lines, t0, t1, top=top, punch=punch, sfx=sfx)
        if box:
            h = self.E.html[-1]
            i = h.split('id="')[1].split('"')[0]
            extra = box if isinstance(box, str) else ""
            self.E.html[-1] = h.replace('class="ttl" style="', f'class="ttl bx" style="{extra}')
            if t0 - .1 <= 0:
                self.A(f'tl.set("#{i}", {{opacity:1}}, 0);')
            else:
                self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:.94}}, {{opacity:1, scale:1, duration:.22, ease:"power2.out"}}, {r3(t0 - .1)});')

    def log(self, rows, t0, t1, head="log berat aku"):
        """rows = [(date, kg, t)]: a list that fills in row by row (V3)."""
        i = self.uid("lg")
        rs = []
        prev = None
        for k, (dt, kg, t) in enumerate(rows):
            cls = "" if prev is None else (" up" if kg > prev else "")
            if kg == min(r[1] for r in rows):
                cls = " lo"
            rs.append(f'<div id="{i}_{k}" class="r{cls}"><span>{dt}</span><b>{kg:.2f}</b></div>')
            self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.25, ease:"power3.out"}}, {r3(t)});')
            prev = kg
        self.H(f'      <div id="{i}" class="log"><div class="h">{head}</div>{"".join(rs)}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')

    def prod(self, t0, t1):
        i = self.uid("pd")
        self.H(f'''      <div id="{i}" class="prod"><div class="im"><img src="assets/img/scale.jpg"/></div>
        <div><div class="nm">Penimbang <i>pintar</i></div><div class="sb">Bluetooth &middot; sambung app<br>berat, BMI, lemak, otot, air</div>
        <div class="ch">&#10003; yang aku guna</div></div></div>''')
        self.A(f'tl.to("#dim", {{opacity:1, duration:.3}}, {r3(t0 - .1)});')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:70, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.45, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        self.X.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("notification", t0 + .1, .3)

    def reveal(self, prev, d=3.6, top=1180, total_note=True):
        """72.90: riser into the final weigh-in, freeze frame, impact, '-11.5 kg'."""
        E = self.E
        E.fx("riser", E.t + .35, .3)
        ms, kg, date, settle = W["w1212"]
        t0, t1, tc = self.weigh("w1212", d=d, prev=prev, top=top, slow=True,
                                note=("total &minus;11.50 kg" if total_note else None))
        E.fx("impact-bass-1", tc, .5)
        self.X.punch(tc, 1.16)
        # freeze on the last good frame once the clip would have run out (display goes 0.00 after ~3.6 s)
        if ms + d > 3.3:
            fz = t0 + (3.3 - ms)
            sid = E.shot(fz, t1 - fz, "assets/img/w1212_f.jpg", kind="img")
            self.A(f'tl.fromTo("#{sid}", {{scale:1.1}}, {{scale:1.14, duration:{r3(t1 - fz)}, ease:"none"}}, {r3(fz)});')
        return t0, t1, tc

    # ---------------------------------------------------------------- end + build
    def finish(self, prod=False, bg=("assets/footage/w1212.mp4", 1.0)):
        E, X = self.E, self.X
        if prod:
            t0 = E.hold(2.8)
            E.shot(t0, 2.8, "assets/img/w1212_f.jpg", kind="img", style="filter:blur(8px) brightness(.85); transform:scale(1.1);")
            self.prod(t0 + .1, t0 + 2.8)
        t0 = E.hold(3.2)
        total = r3(E.t)
        X.follow(t0, total, lines=[("journey aku belum habis", "sr", 74, t0), ("follow", "sn", 112, t0 + .3)],
                 bg=bg)
        X.captions()
        X.camera()
        X.fade_out(total)
        # music: up between voice lines, ducked under his voice
        hi, lo = .55, .12
        win = []
        for s in sorted(E.vo, key=lambda s: s["out"]):
            a, b = s["out"], s["out"] + s["dur"]
            if win and a - win[-1][1] < .8:
                win[-1][1] = b
            else:
                win.append([a, b])
        kf = [(0, hi)]
        for a, b in win:
            kf += [(max(kf[-1][0] + .01, a - .35), hi), (max(kf[-1][0] + .02, a - .05), lo), (b + .05, lo), (b + .4, hi)]
        kf += [(max(kf[-1][0] + .01, total - 1.5), hi), (total, 0)]
        E.music = [(r3(t), l) for t, l in kf]
        proj = os.path.join(ROOT, self.name)
        write_project(E, proj, total, card_lift=False, bg="#000")
        p = json.load(open(os.path.join(proj, "edit-plan.json")))
        p["music_file"] = self.music_file
        json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
        if not os.path.lexists(os.path.join(proj, "assets")):
            os.symlink("../assets", os.path.join(proj, "assets"))
        if total >= 60:
            raise SystemExit(f"{self.name} too long: {total}")


T = lambda txt, cls, size, t: (txt, cls, size, t)


# ==================================================================== V1 — 84.4 -> 72.9, the whole journey in order
def v1():
    j = J("v1", "assets/music/inspiration.mp3"); E, X = j.E, j.X
    # hook: heaviest vs lightest
    t0, t1 = j.broll(1.7, "assets/footage/w0813.mp4", 1.0, push=1.12, whoosh=False)
    j.title([[T("berat aku dulu", "sr", 78, t0 + .05)], [T("84.4 kg", "sn rd", 168, t0 + .3)]], t0, t1, top=420)
    t0, t1 = j.broll(2.2, "assets/img/w1212_f.jpg", 0, push=1.18, s0=1.06, kind="img", whoosh=False)
    E.fx("impact-bass-1", t0 + .05, .45)
    j.title([[T("sekarang", "sr", 78, t0 + .05)], [T("72.9 kg", "sn gd", 184, t0 + .1)],
             [T("macam mana?", "sr", 84, t0 + 1.0)]], t0, t1, top=1160)
    X.leak(t1)
    # 2024: bought the scale
    t0, t1 = j.broll(1.7, "assets/footage/u24.mp4", 10.5, push=1.38, s0=1.3, style=TOP0)
    j.pill("JULAI 2024", t0 + .1, t1, top=330, cls="yl")
    j.title([[T("mula-mula,", "sr", 80, t0 + .2)], [T("beli penimbang ni", "sn", 92, t0 + .5)]], t0, t1, top=1200)
    u2 = j.talk("U2")
    j.title([[T("83.95", "sn gd", 150, j.w(u2, "83.95"))], [T("kg", "sr", 80, j.w(u2, "83.95") + .2)]], j.w(u2, "83.95") - .1, j.end(u2), top=1150)
    u3 = j.talk("U3")
    j.title([[T("dikira", "sr", 84, j.w(u3, "dikira")), T("OBESE", "sn rd", 120, j.w(u3, "obese"))]], j.w(u3, "dikira"), j.end(u3), top=1200, box=True)
    u9 = j.talk("U9", push=1.32, ox=100)
    j.title([[T("exercise", "sn", 96, j.w(u9, "exercise"))], [T("sedikit", "sr", 80, j.w(u9, "sedikit")), T("puasa", "sn gd", 96, j.w(u9, "puasa"))],
             [T("kalori defisit", "sn", 96, j.w(u9, "kalori"))]], j.w(u9, "exercise") - .1, j.end(u9), top=1120)
    X.leak(E.t)
    # 2025: heaviest -> first drops, with workouts in between
    j.bar_on(E.t)
    _, _, tc = j.weigh("w0813", d=2.4, note="paling berat")
    t0, t1 = j.broll(1.3, "assets/footage/hw.mp4", 18.0)
    j.pill("angkat berat kat rumah", t0 + .05, t0 + 3.75, top=1560)
    j.broll(1.2, "assets/footage/hw.mp4", 36.8)
    j.broll(1.3, "assets/footage/hw.mp4", 82.5)
    j.weigh("w0823", d=2.0, prev=84.40)
    j.weigh("w0905", d=2.0, prev=82.50)
    t0, _ = j.broll(1.5, "assets/footage/sg.mp4", 12.0, push=1.14)
    j.pill("berjemur pagi + puasa", t0 + .05, t0 + 2.75, top=1560)
    j.broll(1.3, "assets/footage/sg.mp4", 25.5)
    j.weigh("w1031", d=2.4, prev=81.70)
    j.weigh("w1110", d=2.3, prev=79.75)
    _, t1, _ = j.weigh("w0218", d=2.3, prev=78.80, note="stuck kat 79...")
    # 2026: push again
    t0, _ = j.broll(1.4, "assets/footage/pu1.mp4", 13.0)
    j.pill("JULAI 2026 &middot; pull-up", t0 + .05, t0 + 2.75, top=1560)
    j.broll(1.4, "assets/footage/pu2.mp4", 19.0)
    fw = j.talk("FW")
    j.pill("OKT 2026", fw["out"] + .05, j.end(fw), top=330, cls="yl", sfx=None)
    j.title([[T("fun walk", "sn", 104, j.w(fw, "fun"))], [T("5 km", "sn gd", 130, j.w(fw, "5"))]], j.w(fw, "fun") - .05, j.end(fw), top=1180)
    j.broll(1.5, "assets/footage/md.mp4", 0.9, push=1.15)
    j.broll(1.2, "assets/footage/wk.mp4", 3.0)
    j.reveal(prev=79.20, d=3.8)
    j.bar_off(E.t)
    j.finish(prod=True)


# ==================================================================== V2 — what I did (numbered sections)
def v2():
    j = J("v2", "assets/music/inventing-flight.mp3"); E, X = j.E, j.X
    t0, t1 = j.broll(2.6, "assets/img/w1212_f.jpg", 0, push=1.2, s0=1.06, kind="img", whoosh=False)
    E.fx("impact-bass-1", t0 + .3, .4)
    j.title([[T("turun", "sr", 90, t0 + .05), T("11.5 kg", "sn gd", 150, t0 + .3)], [T("ni apa aku buat", "sr", 84, t0 + 1.2)]],
            t0, t1, top=1180)
    X.leak(t1)
    u9 = j.talk("U9", push=1.32, ox=100)
    j.title([[T("exercise", "sn", 96, j.w(u9, "exercise"))], [T("sedikit", "sr", 80, j.w(u9, "sedikit")), T("puasa", "sn gd", 96, j.w(u9, "puasa"))],
             [T("kalori defisit", "sn", 96, j.w(u9, "kalori"))]], j.w(u9, "exercise") - .1, j.end(u9), top=1120)
    # 1) weights at home
    t0, t1 = j.broll(1.6, "assets/footage/hw.mp4", 2.0, whoosh=False)
    X.section(1, [("angkat berat kat rumah", t0 + .3)], t0 + .05, t1)
    for ms, d in [(18.0, 1.2), (37.0, 1.2), (46.0, 1.1), (66.0, 1.1), (82.5, 1.3), (91.5, 1.3)]:
        j.broll(d, "assets/footage/hw.mp4", ms)
    # 2) sun + fasting
    t0, t1 = j.broll(1.6, "assets/footage/sg.mp4", 12.5, whoosh=False)
    X.section(2, [("berjemur + puasa", t0 + .3)], t0 + .05, t1)
    j.broll(1.4, "assets/footage/sg.mp4", 21.0)
    j.broll(1.4, "assets/footage/sg.mp4", 26.0)
    # 3) pull-up bar
    t0, t1 = j.broll(1.6, "assets/footage/pu1.mp4", 9.0, whoosh=False)
    X.section(3, [("pull-up kat taman", t0 + .3)], t0 + .05, t1)
    j.broll(1.4, "assets/footage/pu1.mp4", 16.0)
    j.broll(1.4, "assets/footage/pu2.mp4", 12.0)
    j.broll(1.3, "assets/footage/pu2.mp4", 20.5)
    # 4) walking
    t0, t1 = j.broll(1.4, "assets/footage/wk.mp4", 2.0, whoosh=False)
    X.section(4, [("jalan kaki", t0 + .3)], t0 + .05, t1)
    fw = j.talk("FW")
    j.title([[T("fun walk", "sn", 104, j.w(fw, "fun"))], [T("5 km", "sn gd", 130, j.w(fw, "5"))]], j.w(fw, "fun") - .05, j.end(fw), top=1180)
    j.broll(1.5, "assets/footage/md.mp4", 0.9, push=1.15)
    # 5) weigh yourself
    t0, t1 = j.broll(1.4, "assets/footage/w1031.mp4", 0.3, whoosh=False)
    X.section(5, [("timbang selalu", t0 + .3)], t0 + .05, t1)
    u5 = j.talk("U5")
    j.title([[T("target", "sn gd", 110, j.w(u5, "target"))], [T("berat badan kau", "sr", 84, j.w(u5, "berat"))]], j.w(u5, "target") - .1, j.end(u5), top=1200, box=True)
    j.weigh("w0813", d=1.3, count=False)
    j.weigh("w0905", d=1.2, prev=84.40)
    j.weigh("w1110", d=1.9, prev=81.70)
    j.reveal(prev=78.80, d=3.4)
    j.finish()


# ==================================================================== V3 — the scale as witness (product angle)
def v3():
    j = J("v3", "assets/music/celebration.mp3"); E, X = j.E, j.X
    u1 = j.talk("U1", pic=("assets/footage/w1031.mp4", 0.0))     # his 2024 voice over stepping onto the scale
    j.title([[T("nak turunkan", "sr", 84, .05)], [T("berat badan?", "sn", 108, j.w(u1, "berat"))]], .0, j.w(u1, "korang"), top=520)
    j.title([[T("korang wajib ada", "sr", 88, j.w(u1, "korang"))], [T("ni", "sn gd", 150, j.w(u1, "ada", near=3.44) + .1)]],
            j.w(u1, "korang"), j.end(u1) + 1.4, top=520)
    t0, t1 = j.broll(1.4, "assets/img/scale.jpg", 0, push=1.12, kind="img", style="object-fit:contain; background:#111;")
    j.pill("penimbang pintar", t0 + .1, t1, top=1560, cls="yl")
    X.leak(t1)
    t0, t1 = j.broll(1.5, "assets/footage/u24.mp4", 38.0, push=1.38, s0=1.3, style=TOP0)
    j.pill("sambung app kat phone", t0 + .1, t1, top=1500)
    u2 = j.talk("U2")
    j.title([[T("83.95", "sn gd", 150, j.w(u2, "83.95"))], [T("kg &middot; JULAI 2024", "sr", 72, j.w(u2, "83.95") + .2)]], j.w(u2, "83.95") - .1, j.end(u2), top=1150)
    u3 = j.talk("U3")
    j.title([[T("dikira", "sr", 84, j.w(u3, "dikira")), T("OBESE", "sn rd", 120, j.w(u3, "obese"))]], j.w(u3, "dikira"), j.end(u3), top=1200, box=True)
    u4 = j.talk("U4")
    j.title([[T("visceral fat", "sn", 100, j.w(u4, "visceral"))], [T("tinggi", "sr rd", 100, j.w(u4, "tinggi"))]], j.w(u4, "visceral") - .05, j.end(u4), top=1200, box=True)
    u6 = j.talk("U6")
    j.title([[T("umur", "sr", 84, j.w(u6, "31") - .3), T("31", "sn", 130, j.w(u6, "31"))],
             [T("body age", "sr", 84, j.w(u6, "41") - .5), T("41", "sn rd", 130, j.w(u6, "41"))]], j.w(u6, "31") - .35, j.end(u6), top=1150, box=True)
    u5 = j.talk("U5")
    j.title([[T("set", "sr", 88, j.w(u5, "target") - .2), T("target", "sn gd", 110, j.w(u5, "target"))]], j.w(u5, "target") - .25, j.end(u5), top=1200, box=True)
    X.leak(E.t)
    # every weigh-in, ups included, logged
    rows, t_log = [], E.t
    for key, d, prev in [("w0813", 1.3, None), ("w0823", 1.1, 84.40), ("w0905", 1.1, 82.50), ("w1031", 1.5, 81.70),
                         ("w1110", 1.3, 79.75), ("w1116", 1.4, 78.80), ("w0218", 1.4, 79.95)]:
        ms, kg, date, settle = W[key]
        top = 1180
        t0, t1, tc = j.weigh(key, d=d, prev=prev, top=top, count=False)
        rows.append((date.replace(" 20", " '"), kg, tc))
    j.log(rows, t_log + .1, E.t + 4.0)
    for src, ms in [("hw", 18.0), ("hw", 82.5), ("sg", 12.0), ("pu1", 13.0)]:
        t0, _ = j.broll(.85, f"assets/footage/{src}.mp4", ms)
    j.pill("naik turun? biasa. teruskan", E.t - 3.4 + .05, E.t, top=1560)
    j.reveal(prev=79.20, d=3.4)
    j.finish(prod=True)


ALL = dict(v1=v1, v2=v2, v3=v3)
if __name__ == "__main__":
    for n in sys.argv[1:] or list(ALL):
        ALL[n]()
