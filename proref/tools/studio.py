"""STUDIO format: clean "UI explainer" look from the user's reference (Indonesian creator explaining a Claude Code video
skill, 2027-01-01 -- see proref/README.md). Talking head in a dark blue "studio" (tools/relight.py) alternating with
a light-grey canvas full of soft 3D-ish UI: serif-italic lead line + tight bold key word, red highlight box, folders with
red connector curves, bullet lists, typed input pills + mouse cursor, big counters with rings, dark glass cards over
the talking head, circle reveals and a top panel that slides down over the talking head. 1-3 word white captions.
SFX: key (typing), mouse, swish, blip, tickk, whoosh-short, pop (proref/tools/sfx_ui.py -> promo/assets/sfx).

    from studio import Studio
    S = Studio(words)                  # words = transcript words [{text,start,end}] in SOURCE seconds
    t0 = S.say("main", 161.45, 167.15, video="main_relit_161", vbase=161.0)
    S.panel(...); S.lead(...); S.key(...); ...
    S.write("d1")                      # d1/index.html + d1/audio.json (mix: tools/vmix.py, NOMUSIC)

All times given to the primitives are OUTPUT seconds; S.w("gula") returns the output time of a spoken word.
"""
import os, json, html as H

W, HH = 1080, 1920
RED, INK, GREY = "#EF3E2C", "#151517", "#8C8C92"
PEAK = {"key": .003, "mouse": .002, "swish": .179, "blip": 0.0, "tickk": .001, "whoosh-short": .162, "pop": .12, "whoosh": .162,
        "click-soft": .05, "impact-bass-1": .073, "stamp": .021, "error": .739, "notification": .227}
VOL = {"key": .22, "mouse": .55, "swish": .45, "blip": .35, "tickk": .25, "whoosh-short": .35, "pop": .4, "whoosh": .4,
       "click-soft": .5, "impact-bass-1": .4, "stamp": .5, "error": .4, "notification": .35}

CSS = """
@font-face { font-family:'Inter Tight'; font-weight:600; src:url('assets/fonts/inter-tight-600.woff2') format('woff2'); }
@font-face { font-family:'Inter Tight'; font-weight:700; src:url('assets/fonts/inter-tight-700.woff2') format('woff2'); }
@font-face { font-family:'Inter Tight'; font-weight:800; src:url('assets/fonts/inter-tight-800.woff2') format('woff2'); }
@font-face { font-family:'Instrument Serif'; font-style:italic; src:url('assets/fonts/instrument-serif-400-italic.woff2') format('woff2'); }
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; overflow:hidden; background:#000; font-family:'Inter Tight', sans-serif; }
#thw { position:absolute; inset:0; overflow:hidden; }
#thw video { position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }
.canvasbg { background:
   radial-gradient(900px 700px at 85% 8%, rgba(255,255,255,.9), rgba(255,255,255,0) 70%),
   radial-gradient(1100px 900px at 10% 95%, rgba(205,205,210,.55), rgba(205,205,210,0) 70%),
   radial-gradient(700px 700px at 95% 70%, rgba(215,215,220,.5), rgba(215,215,220,0) 70%),
   linear-gradient(180deg, #F4F4F5 0%, #E9E9EB 100%); }
.canvasbg::before { content:''; position:absolute; left:-220px; top:1250px; width:900px; height:900px; border-radius:50%;
   background:radial-gradient(circle, rgba(255,255,255,.7), rgba(255,255,255,0) 65%); }
#cv { position:absolute; inset:0; z-index:20; overflow:hidden; --r:0px; --hole:0px; --cx:50%; --cy:50%;
   -webkit-mask-image: radial-gradient(circle at var(--cx) var(--cy), transparent var(--hole), #000 calc(var(--hole) + 1px), #000 var(--r), transparent calc(var(--r) + 1px));
   mask-image: radial-gradient(circle at var(--cx) var(--cy), transparent var(--hole), #000 calc(var(--hole) + 1px), #000 var(--r), transparent calc(var(--r) + 1px)); }
.pnl { position:absolute; left:0; top:0; width:1080px; z-index:18; overflow:hidden; box-shadow:0 18px 50px rgba(0,0,0,.35); }
.scene { position:absolute; inset:0; visibility:hidden; }
.el { position:absolute; opacity:0; }
.cx { left:0; right:0; margin:0 auto; width:fit-content; text-align:center; }
.lead { font-family:'Instrument Serif'; font-style:italic; color:#7A7A80; white-space:nowrap; letter-spacing:-.005em; }
.key { font-weight:800; color:#151517; letter-spacing:-.045em; white-space:nowrap; line-height:1; }
.hlw { display:flex; align-items:center; gap:18px; white-space:nowrap; }
.hlw .k { font-weight:800; color:#151517; letter-spacing:-.045em; }
.hl { background:#EF3E2C; color:#fff; font-weight:800; letter-spacing:-.04em; padding:2px 16px 8px; border-radius:6px; }
.card { background:#fff; border-radius:26px; box-shadow:0 24px 60px rgba(20,20,30,.16), 0 3px 10px rgba(20,20,30,.08); overflow:hidden; }
.card img { width:100%; height:100%; object-fit:cover; display:block; }
.lbl { font-weight:700; color:#3A3A40; font-size:28px; letter-spacing:-.02em; text-align:center; white-space:nowrap; }
.bul { font-weight:800; letter-spacing:-.04em; white-space:nowrap; color:#151517; display:flex; align-items:center; gap:22px; }
.bul i { display:inline-block; width:16px; height:16px; border-radius:50%; background:#B9B9BE; }
.pill { background:#fff; border-radius:999px; box-shadow:0 14px 40px rgba(20,20,30,.13), 0 2px 6px rgba(20,20,30,.06);
   display:flex; align-items:center; justify-content:space-between; padding:0 16px 0 34px; font-weight:700; color:#151517; font-size:34px; letter-spacing:-.02em; }
.pill .ph { color:#A3A3A8; }
.pill .btn { background:#151517; color:#fff; font-size:22px; padding:9px 20px; border-radius:999px; }
.num { font-family:'Instrument Serif'; font-style:italic; color:#151517; }
.big { font-weight:800; color:#151517; letter-spacing:-.06em; line-height:1; white-space:nowrap; }
.glass { background:rgba(22,22,26,.74); border:1.5px solid rgba(255,255,255,.14); border-radius:30px; backdrop-filter:blur(18px);
   -webkit-backdrop-filter:blur(18px); box-shadow:0 30px 80px rgba(0,0,0,.45); color:#fff; padding:26px 34px 30px; }
.glass .gt { font-size:24px; color:rgba(255,255,255,.55); font-weight:600; margin-bottom:18px; }
.glass .row { display:flex; align-items:center; gap:14px; font-size:36px; font-weight:700; letter-spacing:-.02em; margin:10px 0 6px; }
.glass .bar { height:12px; border-radius:6px; background:rgba(255,255,255,.14); overflow:hidden; margin-bottom:14px; }
.glass .bar b { display:block; height:100%; border-radius:6px; transform-origin:0 50%; }
.cap { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:30; opacity:0; color:#fff; font-weight:700;
   font-size:62px; letter-spacing:-.02em; white-space:nowrap; text-shadow:0 2px 4px rgba(0,0,0,.45), 0 6px 26px rgba(0,0,0,.35); }
.cur { position:absolute; width:46px; height:46px; z-index:40; opacity:0; }
#ov { position:absolute; inset:0; z-index:22; pointer-events:none; }
#ov .key, #ov .lead, #ov .hlw .k { text-shadow:0 0 18px rgba(255,255,255,.95), 0 0 40px rgba(255,255,255,.8); }
#ov .lead { color:#4A4A50; }
.cap.dark { background:rgba(18,18,22,.78); border-radius:18px; padding:6px 24px 12px; text-shadow:none; font-size:56px; }
.r { color:#EF3E2C; }
.tag { position:absolute; opacity:0; background:#EF3E2C; color:#fff; font-weight:800; font-size:40px; letter-spacing:-.02em; padding:10px 26px 14px;
   border-radius:999px; white-space:nowrap; box-shadow:0 14px 34px rgba(239,62,44,.35); }
.tag.ok { background:#151517; box-shadow:0 14px 34px rgba(0,0,0,.25); }
.wpill { position:absolute; opacity:0; background:#fff; color:#151517; font-weight:700; font-size:44px; letter-spacing:-.02em; padding:16px 36px 20px;
   border-radius:999px; white-space:nowrap; box-shadow:0 18px 44px rgba(20,20,30,.18), 0 2px 8px rgba(20,20,30,.08); }
.prompt { position:absolute; opacity:0; z-index:25; }
.prompt .inp { margin-top:6px; display:flex; align-items:center; justify-content:space-between; background:rgba(255,255,255,.08); border:1.5px solid rgba(255,255,255,.14);
   border-radius:22px; height:96px; padding:0 14px 0 30px; font-size:40px; font-weight:600; }
.prompt .inp .ph { color:rgba(255,255,255,.4); }
.prompt .send { width:68px; height:68px; border-radius:50%; background:#EF3E2C; display:flex; align-items:center; justify-content:center; }
.stampx { position:absolute; opacity:0; color:#EF3E2C; border:9px solid #EF3E2C; border-radius:22px; font-weight:800; font-size:110px; letter-spacing:-.03em;
   padding:4px 34px 14px; white-space:nowrap; background:rgba(255,255,255,.5); }
.ybtn { position:absolute; opacity:0; background:#FFC928; color:#151517; font-weight:800; font-size:50px; letter-spacing:-.03em; border-radius:999px;
   display:flex; align-items:center; gap:20px; padding:22px 48px 26px 40px; white-space:nowrap; box-shadow:0 20px 50px rgba(255,180,0,.45); }
"""

FOLDER = """<svg viewBox="0 0 220 170" width="{w}" height="{h}"><defs>
<linearGradient id="fb{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9A9AF"/><stop offset="1" stop-color="#8E8E95"/></linearGradient>
<linearGradient id="ff{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9D9DE"/><stop offset=".55" stop-color="#BDBDC3"/><stop offset="1" stop-color="#A4A4AB"/></linearGradient></defs>
<path d="M14 24 q0-12 12-12 h56 q8 0 13 7 l8 11 h91 q12 0 12 12 v96 H14z" fill="url(#fb{u})"/>
<g class="fcards">{cards}</g>
<path d="M6 62 q0-10 10-10 h188 q10 0 10 10 l-8 92 q-1 12-13 12 H27 q-12 0-13-12z" fill="url(#ff{u})"/>
<path d="M8 62 q0-9 9-9 h186 q9 0 9 9" fill="none" stroke="rgba(255,255,255,.75)" stroke-width="2"/>
<circle cx="110" cy="112" r="8" fill="none" stroke="rgba(80,80,90,.35)" stroke-width="3"/></svg>"""

CURSOR = ('<svg viewBox="0 0 24 24" width="46" height="46"><path d="M4 2 L4 19 L8.5 14.8 L11.6 21.6 L14.2 20.4 L11.2 13.8 L17.4 13.6 Z" '
          'fill="#151517" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')


def esc(s):
    return H.escape(s, quote=False)


class Studio:
    def __init__(self, words=None, lights="main_relit"):
        self.words_src = words or []      # list (single voice clip) or {key: words}
        self.capfix = {}                  # caption text fixes: {"benar-benar": ""}
        self.t = 0.0
        self.n = 0
        self.segs = []            # (src_a, src_b, out_t)
        self.vclips, self.html, self.cv, self.js, self.aud, self.sfxl = [], [], [], [], [], []
        self.capw = []            # caption words (text, t0, t1)
        self.nocap = []           # intervals without captions
        self.cuts = 0
        self.vcn = 0
        self.capy_px = 1130
        self.capcls = "cap"

    # ------------------------------------------------------------------ basics
    def uid(self, p="e"):
        self.n += 1
        return f"{p}{self.n}"

    def A(self, s):
        self.js.append(s)

    def sfx(self, name, t, g=None):
        self.sfxl.append([name, round(t, 3), VOL.get(name, .4) if g is None else g])

    def say(self, key, a, b, video=None, vbase=0.0, zoom=None, vat=None):
        """voice segment [a,b] of assets/a_<key>.wav at the cursor + matching video (re-framed per cut).
        vat = source second where the VIDEO starts (default a - vbase: picture in sync with the voice)."""
        t = round(self.t, 3)
        d = round(b - a, 3)
        vid = self.uid("v")
        z = zoom if zoom is not None else [1.0, 1.08, 1.03, 1.11][self.cuts % 4]
        self.cuts += 1
        src = f"assets/footage/{video or key}.mp4"
        self.vclips.append(f'<video id="{vid}" class="clip" src="{src}" data-start="{t}" data-duration="{d}" data-track-index="{1 + self.cuts % 2}" '
                           f'data-media-start="{round(a - vbase if vat is None else vat, 3)}" muted playsinline style="transform-origin:50% 38%;"></video>')
        self.A(f"tl.set('#{vid}', {{scale:{z}}}, {t});")
        self.aud.append(dict(wav=f"assets/a_{key}.wav", ms=a, t=t, d=d, g=1.0))
        self.segs.append((a, b, t))
        ws = self.words_src.get(key, []) if isinstance(self.words_src, dict) else self.words_src
        for w in ws:
            if w["start"] >= a - .05 and w["end"] <= b + .12:
                o = t + (w["start"] - a)
                self.capw.append((w["text"], round(max(t, o), 3), round(min(t + d, t + w["end"] - a), 3)))
        self.t = t + d
        return t

    def gap(self, d):
        self.t = round(self.t + d, 3)

    def w(self, text, n=1, after=0.0):
        """output time of the n-th spoken occurrence of `text` (prefix match, case-insensitive) at/after `after`."""
        k = 0
        for tx, t0, t1 in self.capw:
            if t0 >= after and tx.lower().strip(".,?!").startswith(text.lower()):
                k += 1
                if k == n:
                    return t0
        raise KeyError(text)

    def zoom(self, t, s=1.16, d=.6):
        """smooth push on the talking head (the clip playing at t)."""
        self.A(f"tl.to('#thw', {{scale:{s}, duration:{d}, ease:'power2.inOut'}}, {t});")

    def unzoom(self, t, d=.5):
        self.A(f"tl.to('#thw', {{scale:1, duration:{d}, ease:'power2.inOut'}}, {t});")

    # ------------------------------------------------------------------ canvas (full screen) + reveals
    def canvas_in(self, t, cx="50%", cy="55%", d=.55):
        """white circle grows from (cx,cy) to full screen (reference: circle reveal from the hand)."""
        self.A(f"tl.set('#cv', {{'--cx':'{cx}', '--cy':'{cy}', '--hole':'0px', '--r':'0px'}}, {t});")
        self.A(f"tl.to('#cv', {{'--r':'2300px', duration:{d}, ease:'power3.in'}}, {t});")
        self.sfx("swish", t + .12)
        self.nocap.append([t - .25, None])

    def canvas_out(self, t, cx="50%", cy="50%", d=.55):
        """talking head comes back as a growing circle (hole) in the canvas."""
        self.A(f"tl.set('#cv', {{'--cx':'{cx}', '--cy':'{cy}', '--hole':'0px'}}, {t});")
        self.A(f"tl.to('#cv', {{'--hole':'2300px', duration:{d}, ease:'power3.in'}}, {t});")
        self.A(f"tl.set('#cv', {{'--r':'0px', '--hole':'0px'}}, {t + d + .02});")
        self.sfx("swish", t + .1)
        if self.nocap and self.nocap[-1][1] is None:
            self.nocap[-1][1] = t + d * .5

    def scene(self, t0, t1, into="cv"):
        """a group of canvas elements visible t0..t1 (inside the full canvas or a panel id). Returns its id."""
        sid = self.uid("sc")
        self.cv.append((into, f'<div id="{sid}" class="scene">', sid))
        self.A(f"tl.set('#{sid}', {{visibility:'visible'}}, {t0}); tl.set('#{sid}', {{visibility:'hidden'}}, {t1});")
        self._cur = sid
        return sid

    def add(self, html_str):
        """append an element to the current scene."""
        self.cv.append((self._cur, html_str, None))

    # ------------------------------------------------------------------ top panel over the talking head
    def panel(self, t0, t1, h=860, push=.55, instant=False):
        """canvas panel slides down over the top of the talking head; the talking head moves down (face stays visible).
        instant=True: already in place at t0 (use at 0 s so the first frame / thumbnail has the title)."""
        pid = self.uid("pn")
        self.html.append(f'<div id="{pid}" class="pnl canvasbg" style="height:{h}px;"></div>')
        if instant:
            self.A(f"tl.set('#{pid}', {{yPercent:0}}, 0); tl.set('#thw', {{y:{int(h * push)}}}, {t0});")
        else:
            self.A(f"tl.set('#{pid}', {{yPercent:-102}}, 0);")
            self.A(f"tl.to('#{pid}', {{yPercent:0, duration:.55, ease:'expo.out'}}, {t0});")
            self.A(f"tl.to('#thw', {{y:{int(h * push)}, duration:.55, ease:'expo.out'}}, {t0});")
        self.A(f"tl.to('#{pid}', {{yPercent:-102, duration:.45, ease:'power3.in'}}, {t1 - .45});")
        self.A(f"tl.to('#thw', {{y:0, duration:.45, ease:'power3.in'}}, {t1 - .45});")
        if not instant:
            self.sfx("swish", t0 + .05)
        self.sfx("swish", t1 - .3, .3)
        self._cur = pid
        self.capy = (t0, t1, h)
        return pid

    # ------------------------------------------------------------------ text primitives (inside current scene/panel)
    def _in(self, eid, t, y=22, blur=10, d=.45):
        if t <= 0:                        # already on screen at frame 0 (thumbnail)
            self.A(f"tl.set('#{eid}', {{opacity:1, y:0, filter:'blur(0px)'}}, 0);")
            return
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:{y}, filter:'blur({blur}px)'}}, {{opacity:1, y:0, filter:'blur(0px)', duration:{d}, ease:'power3.out'}}, {t});")

    def _out(self, eid, t, d=.3):
        self.A(f"tl.to('#{eid}', {{opacity:0, y:-16, filter:'blur(8px)', duration:{d}, ease:'power2.in'}}, {t});")

    def lead(self, t, text, y, size=52, out=None):
        eid = self.uid("ld")
        self.add(f'<div id="{eid}" class="el cx lead" style="top:{y}px; font-size:{size}px;">{esc(text)}</div>')
        self._in(eid, t, y=10, blur=6)
        if out:
            self._out(eid, out)
        return eid

    def key(self, t, text, y, size=104, out=None, color=None, sfx=True):
        """bold tight key line; [word] = red."""
        eid = self.uid("ky")
        st = f"color:{color};" if color else ""
        body = esc(text).replace("[", '<span class="r">').replace("]", "</span>")
        self.add(f'<div id="{eid}" class="el cx key" style="top:{y}px; font-size:{size}px;{st}">{body}</div>')
        self._in(eid, t)
        if sfx:
            self.sfx("whoosh-short", t - .05, .25)
        if out:
            self._out(eid, out)
        return eid

    def recolor(self, eid, t, color=RED):
        self.A(f"tl.to('#{eid}', {{color:'{color}', duration:.35, ease:'power1.inOut'}}, {t});")

    def keyswap(self, ts, texts, y, size=104, out=None):
        """one key line that changes word (reference: 'sebelum render' -> 'cek lagi' -> 'benerin sendiri')."""
        ids = []
        for i, (t, tx) in enumerate(zip(ts, texts)):
            nxt = ts[i + 1] if i + 1 < len(ts) else out
            ids.append(self.key(t, tx, y, size, out=nxt))
        return ids

    def hl(self, t, word, boxed, y, size=84, out=None):
        """'ketik [satu perintah]': dark word + red box wiping in left -> right."""
        eid = self.uid("hl")
        self.add(f'<div id="{eid}" class="el cx hlw" style="top:{y}px; font-size:{size}px;">'
                 f'{"<span class=k>" + esc(word) + "</span>" if word else ""}<span class="hl" id="{eid}b">{esc(boxed)}</span></div>')
        self._in(eid, t, y=10, blur=6, d=.35)
        self.A(f"tl.fromTo('#{eid}b', {{clipPath:'inset(0% 100% 0% 0%)'}}, {{clipPath:'inset(0% 0% 0% 0%)', duration:.45, ease:'power2.out'}}, {t + .18});")
        self.sfx("blip", t + .2)
        if out:
            self._out(eid, out)
        return eid

    # ------------------------------------------------------------------ objects
    def card(self, t, x, y, w, h, img=None, inner="", out=None, rot=0):
        eid = self.uid("cd")
        body = f'<img src="{img}">' if img else inner
        self.add(f'<div id="{eid}" class="el card" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px; transform:rotate({rot}deg);">{body}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:60, scale:.9, filter:'blur(8px)'}}, {{opacity:1, y:0, scale:1, filter:'blur(0px)', duration:.5, ease:'back.out(1.5)'}}, {t});")
        self.sfx("pop", t + .02, .3)
        if out:
            self._out(eid, out)
        return eid

    def folder(self, t, x, y, w=250, label=None, cards=0, out=None):
        """macOS-like grey folder; `cards` dark cards peek out of it (reference 'agen' folders)."""
        eid = self.uid("fd")
        h = int(w * 170 / 220)
        cs = "".join(f'<rect class="fc" x="{40 + 18 * i}" y="{22 - 4 * i}" width="{120 - 10 * i}" height="90" rx="10" fill="#26262B" '
                     f'transform="rotate({-8 + 8 * i} {100} {70})" opacity="0"/>' for i in range(cards))
        lab = f'<div class="lbl" style="margin-top:6px">{esc(label)}</div>' if label else ""
        self.add(f'<div id="{eid}" class="el" style="left:{x}px; top:{y}px; width:{w}px;">{FOLDER.format(w=w, h=h, u=eid, cards=cs)}{lab}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:40, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.45, ease:'back.out(1.4)'}}, {t});")
        if cards:
            self.A(f"tl.fromTo('#{eid} .fc', {{opacity:0, y:50}}, {{opacity:1, y:0, duration:.35, stagger:.12, ease:'back.out(1.6)'}}, {t + .3});")
        self.sfx("pop", t + .02, .3)
        if out:
            self._out(eid, out)
        return eid

    def curve(self, t, x1, y1, x2, y2, color=RED, width=3, d=.45, out=None, bend=.5):
        """red connector curve drawn from (x1,y1) to (x2,y2) (coordinates in the scene)."""
        eid = self.uid("cu")
        my = y1 + (y2 - y1) * bend
        path = f"M{x1},{y1} C{x1},{my} {x2},{my} {x2},{y2}"
        self.add(f'<svg id="{eid}" class="el" style="left:0; top:0; opacity:1;" width="1080" height="1920" viewBox="0 0 1080 1920">'
                 f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" pathLength="1" '
                 f'stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
        self.A(f"tl.fromTo('#{eid} path', {{strokeDashoffset:1.1}}, {{strokeDashoffset:0, duration:{d}, ease:'power2.inOut'}}, {t});")
        if out:
            self.A(f"tl.to('#{eid}', {{opacity:0, duration:.25}}, {out});")
        return eid

    def bullets(self, items, x, y, size=58, gap=86, out=None):
        """list; items = [(t, text)]. The newest line is dark with a red dot, earlier ones turn grey."""
        ids = []
        for i, (t, tx) in enumerate(items):
            eid = self.uid("bl")
            self.add(f'<div id="{eid}" class="el bul" style="left:{x}px; top:{y + i * gap}px; font-size:{size}px;"><i></i><span>{esc(tx)}</span></div>')
            self._in(eid, t, y=14, blur=6, d=.35)
            self.A(f"tl.set('#{eid} i', {{backgroundColor:'{RED}'}}, {t});")
            self.sfx("tickk", t + .03, .3)
            for pid in ids:
                self.A(f"tl.to('#{pid}', {{color:'#ABABB0', duration:.3}}, {t}); tl.set('#{pid} i', {{backgroundColor:'#C7C7CC'}}, {t});")
            ids.append(eid)
            if out:
                self._out(eid, out)
        return ids

    def pill(self, t, x, y, w, placeholder="", btn="Enter", out=None, h=92):
        eid = self.uid("pi")
        b = f'<span class="btn">{esc(btn)}</span>' if btn else ""
        self.add(f'<div id="{eid}" class="el pill" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px;">'
                 f'<span><span class="ph" id="{eid}p">{esc(placeholder)}</span><span id="{eid}t"></span></span>{b}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:24, scale:.96}}, {{opacity:1, y:0, scale:1, duration:.4, ease:'back.out(1.5)'}}, {t});")
        self.sfx("blip", t + .02, .25)
        if out:
            self._out(eid, out)
        return eid

    def type(self, pid, t, text, cps=14):
        """type text into a pill, letter by letter (key SFX)."""
        spans = "".join(f'<span class="ch" style="opacity:0">{esc(c) if c != " " else "&nbsp;"}</span>' for c in text)
        for i, (par, h_, s_) in enumerate(self.cv):
            if h_.startswith(f'<div id="{pid}"'):
                self.cv[i] = (par, h_.replace(f'<span id="{pid}t"></span>', f'<span id="{pid}t">{spans}</span>'), s_)
        self.A(f"tl.set('#{pid}p', {{display:'none'}}, {t});")
        self.A(f"tl.to('#{pid}t .ch', {{opacity:1, duration:.01, stagger:{round(1 / cps, 3)}}}, {t});")
        for i in range(0, len(text), 2):
            self.sfx("key", t + i / cps, .2)
        return t + len(text) / cps

    def cursor(self, t, x1, y1, x2, y2, click=True, out=None, into=None):
        """mouse arrow glides and clicks (in the current scene)."""
        eid = self.uid("cr")
        self.add(f'<div id="{eid}" class="cur" style="left:{x1}px; top:{y1}px;">{CURSOR}</div>')
        self.A(f"tl.set('#{eid}', {{opacity:1}}, {t});")
        self.A(f"tl.to('#{eid}', {{x:{x2 - x1}, y:{y2 - y1}, duration:.55, ease:'power2.inOut'}}, {t});")
        if click:
            self.A(f"tl.to('#{eid}', {{scale:.82, duration:.08, yoyo:true, repeat:1}}, {t + .6});")
            self.sfx("mouse", t + .6)
        if out:
            self.A(f"tl.to('#{eid}', {{opacity:0, duration:.2}}, {out});")
        return t + .6

    def rings(self, t, y, out=None, cx=540):
        """concentric grey rings (behind counters/icons) that breathe."""
        eid = self.uid("rg")
        circ = "".join(f'<circle cx="300" cy="300" r="{r}" fill="none" stroke="rgba(120,120,130,{a})" stroke-width="2"/>'
                       for r, a in [(120, .35), (175, .25), (235, .18), (295, .1)])
        self.add(f'<svg id="{eid}" class="el" style="left:{cx - 300}px; top:{y - 300}px;" width="600" height="600">{circ}</svg>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, scale:.7}}, {{opacity:1, scale:1, duration:.6, ease:'power3.out'}}, {t});")
        self.A(f"tl.to('#{eid}', {{scale:1.06, duration:1.6, ease:'sine.inOut', yoyo:true, repeat:5}}, {t + .6});")
        if out:
            self._out(eid, out)
        return eid

    def counter(self, t, a, b, y, size=190, suffix="", dur=1.1, out=None, ticks=8):
        """big bold number counting a -> b (reference '7% ... 100%')."""
        eid = self.uid("ct")
        self.add(f'<div id="{eid}" class="el cx big" style="top:{y}px; font-size:{size}px;"><span id="{eid}n">{a}</span>'
                 f'<span style="font-size:.5em; letter-spacing:-.03em">{esc(suffix)}</span></div>')
        self._in(eid, t, y=20, blur=8, d=.35)
        self.A(f"(function(){{const o={{v:{a}}}; tl.to(o, {{v:{b}, duration:{dur}, ease:'power2.out', onUpdate:function(){{"
               f"const e=document.getElementById('{eid}n'); if(e) e.textContent=Math.round(o.v);}}}}, {t + .1});}})();")
        for i in range(ticks):
            self.sfx("tickk", t + .1 + dur * (i / ticks) ** 1.6, .22)
        if out:
            self._out(eid, out)
        return eid

    def icon(self, t, name, x, y, size=120, color=RED, out=None):
        """Lucide icon (node_modules/lucide-static) as inline SVG."""
        eid = self.uid("ic")
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "node_modules", "lucide-static", "icons", f"{name}.svg")
        svg = open(p).read().replace('width="24"', f'width="{size}"').replace('height="24"', f'height="{size}"').replace("currentColor", color)
        self.add(f'<div id="{eid}" class="el" style="left:{x}px; top:{y}px;">{svg}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, scale:.6, rotation:-10}}, {{opacity:1, scale:1, rotation:0, duration:.5, ease:'back.out(2)'}}, {t});")
        self.sfx("blip", t + .02, .25)
        if out:
            self._out(eid, out)
        return eid

    def ring_draw(self, t, x, y, w, h, out=None):
        """hand-drawn red ellipse around something (reference: circle around the 'skill' button)."""
        eid = self.uid("rd")
        self.add(f'<svg id="{eid}" class="el" style="left:{x - 20}px; top:{y - 20}px; opacity:1;" width="{w + 40}" height="{h + 40}">'
                 f'<ellipse cx="{(w + 40) / 2}" cy="{(h + 40) / 2}" rx="{w / 2 + 8}" ry="{h / 2 + 6}" fill="none" stroke="{RED}" stroke-width="5" '
                 f'pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1" transform="rotate(-4 {(w + 40) / 2} {(h + 40) / 2})"/></svg>')
        self.A(f"tl.fromTo('#{eid} ellipse', {{strokeDashoffset:1.1}}, {{strokeDashoffset:0, duration:.5, ease:'power2.inOut'}}, {t});")
        self.sfx("swish", t, .25)
        if out:
            self.A(f"tl.to('#{eid}', {{opacity:0, duration:.25}}, {out});")
        return eid

    # ------------------------------------------------------------------ over the talking head
    def glass(self, t, t1, title, rows, y=1180, w=760):
        """dark glass card over the talking head. rows = [(icon_char, text, fill 0..1, color, t_fill)]."""
        eid = self.uid("gl")
        rh = []
        for i, (ic, tx, fill, col, tf) in enumerate(rows):
            rh.append(f'<div class="row"><span style="opacity:.75">{ic}</span>{esc(tx)}</div>'
                      f'<div class="bar"><b id="{eid}b{i}" style="background:{col};"></b></div>')
            self.A(f"tl.fromTo('#{eid}b{i}', {{scaleX:0}}, {{scaleX:{fill}, duration:.9, ease:'power2.out', immediateRender:true}}, {tf});")
        self.html.append(f'<div id="{eid}" class="el glass" style="left:{(1080 - w) // 2}px; top:{y}px; width:{w}px; z-index:25;">'
                         f'<div class="gt">{esc(title)}</div>{"".join(rh)}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:40, scale:.94, filter:'blur(10px)'}}, {{opacity:1, y:0, scale:1, filter:'blur(0px)', duration:.45, ease:'back.out(1.4)'}}, {t});")
        self.A(f"tl.to('#{eid}', {{opacity:0, y:30, filter:'blur(8px)', duration:.3, ease:'power2.in'}}, {t1 - .3});")
        self.sfx("blip", t + .03)
        self.capy2 = (t, t1, y)
        return eid


    # ------------------------------------------------------------------ extra pieces (plug video, 2027-01-01)
    def vcard(self, t0, t1, x, y, w, h, src, ms, rot=0, anim=True):
        """rounded white-framed card with a VIDEO inside (current scene). ms = source second at t0."""
        eid = self.uid("vc")
        self.vcn += 1
        vid = f"{eid}v"
        self.add(f'<div id="{eid}" class="el card" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px; transform:rotate({rot}deg); border:10px solid #fff;">'
                 f'<video id="{vid}" class="clip" src="{src}" data-start="{round(t0, 3)}" data-duration="{round(t1 - t0, 3)}" data-track-index="{10 + self.vcn % 4}" '
                 f'data-media-start="{round(ms, 3)}" muted playsinline style="width:100%; height:100%; object-fit:cover; display:block;"></video></div>')
        if anim:
            self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:70, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.5, ease:'back.out(1.4)'}}, {t0});")
        else:
            self.A(f"tl.set('#{eid}', {{opacity:1}}, {t0});")
        self.A(f"tl.set('#{eid}', {{opacity:0}}, {round(t1, 3)});")
        return eid

    def overlay(self, t0, t1):
        """scene layer ABOVE the footage (texts/pills on the footage itself)."""
        return self.scene(t0, t1, into="ov")

    def tag(self, t, text, x, y, rot=0, ok=False, out=None, sfx=True):
        """red pill tag ("✕ tak muat") or dark ok tag; pops with a small shake."""
        eid = self.uid("tg")
        self.add(f'<div id="{eid}" class="tag{" ok" if ok else ""}" style="left:{x}px; top:{y}px; transform:rotate({rot}deg);">{esc(text)}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.4, ease:'back.out(2.4)'}}, {t});")
        if not ok:
            self.A(f"tl.to('#{eid}', {{x:10, duration:.05, yoyo:true, repeat:5}}, {t + .35});")
        if sfx:
            self.sfx("blip" if ok else "error", t + (.02 if ok else .05), .3 if ok else .35)
        if out:
            self._out(eid, out)
        return eid

    def wpill(self, t, html_text, y, out=None, x=None, sfx="notification"):
        """white pill label (reference 'edit video ini' bubble); html_text may contain <span class=r>."""
        eid = self.uid("wp")
        pos = f"left:{x}px;" if x is not None else "left:0; right:0; margin:0 auto; width:fit-content;"
        self.add(f'<div id="{eid}" class="wpill" style="{pos} top:{y}px;">{html_text}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:30, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.4, ease:'back.out(1.8)'}}, {t});")
        if sfx:
            self.sfx(sfx, t + .03)
        if out:
            self._out(eid, out)
        return eid

    def prompt(self, t, t1, label, text, t_type, y=1120, w=820, t_send=None):
        """dark glass prompt card over the footage: label, input that types `text`, red send button clicked by a cursor."""
        eid = self.uid("pr")
        spans = "".join(f'<span class="ch" style="opacity:0">{esc(c) if c != " " else "&nbsp;"}</span>' for c in text)
        arrow = ('<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" '
                 'stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>')
        x = (1080 - w) // 2
        self.html.append(f'<div id="{eid}" class="prompt glass" style="left:{x}px; top:{y}px; width:{w}px;"><div class="gt">{esc(label)}</div>'
                         f'<div class="inp"><span><span class="ph" id="{eid}p">tanya apa-apa...</span><span id="{eid}t">{spans}</span></span>'
                         f'<span class="send" id="{eid}s">{arrow}</span></div></div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:40, scale:.94, filter:'blur(10px)'}}, {{opacity:1, y:0, scale:1, filter:'blur(0px)', duration:.45, ease:'back.out(1.4)'}}, {t});")
        self.sfx("blip", t + .03)
        cps = 16
        self.A(f"tl.set('#{eid}p', {{display:'none'}}, {t_type});")
        self.A(f"tl.to('#{eid}t .ch', {{opacity:1, duration:.01, stagger:{round(1 / cps, 3)}}}, {t_type});")
        for i in range(0, len(text), 2):
            self.sfx("key", t_type + i / cps, .2)
        ts = t_send or (t_type + len(text) / cps + .25)
        cid = self.uid("cr")
        bx, by = x + w - 60, y + 125
        self.html.append(f'<div id="{cid}" class="cur" style="left:{bx + 140}px; top:{by + 170}px;">{CURSOR}</div>')
        self.A(f"tl.set('#{cid}', {{opacity:1}}, {ts - .6}); tl.to('#{cid}', {{x:-140, y:-170, duration:.55, ease:'power2.inOut'}}, {ts - .6});")
        self.A(f"tl.to('#{cid}', {{scale:.82, duration:.08, yoyo:true, repeat:1}}, {ts}); tl.to('#{eid}s', {{scale:.85, duration:.08, yoyo:true, repeat:1}}, {ts});")
        self.sfx("mouse", ts)
        self.A(f"tl.to(['#{eid}', '#{cid}'], {{opacity:0, y:30, duration:.3, ease:'power2.in'}}, {t1 - .3});")
        self.nocap.append([t, t1])
        return eid

    def stamp(self, t, text, x, y, rot=-9, out=None):
        eid = self.uid("st")
        self.add(f'<div id="{eid}" class="stampx" style="left:{x}px; top:{y}px; transform:rotate({rot}deg);">{esc(text)}</div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, scale:2.2}}, {{opacity:1, scale:1, duration:.22, ease:'power4.in'}}, {t - .22});")
        self.sfx("stamp", t)
        self.sfx("impact-bass-1", t, .35)
        if out:
            self._out(eid, out)
        return eid

    def ybtn(self, t, text, y, t_click=None, out=None):
        """yellow beg kuning button (lucide shopping-bag) that pulses and gets clicked."""
        eid = self.uid("yb")
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "node_modules", "lucide-static", "icons", "shopping-bag.svg")
        svg = open(p).read().replace('width="24"', 'width="60"').replace('height="24"', 'height="60"').replace('stroke-width="2"', 'stroke-width="2.4"')
        self.add(f'<div id="{eid}" class="ybtn" style="left:0; right:0; margin:0 auto; width:fit-content; top:{y}px;">{svg}<span>{esc(text)}</span></div>')
        self.A(f"tl.fromTo('#{eid}', {{opacity:0, y:40, scale:.85}}, {{opacity:1, y:0, scale:1, duration:.45, ease:'back.out(2)'}}, {t});")
        self.A(f"tl.to('#{eid}', {{scale:1.06, duration:.35, ease:'sine.inOut', yoyo:true, repeat:7}}, {t + .5});")
        self.sfx("pop", t + .02, .35)
        if t_click:
            self.cursor(t_click - .6, 760, y + 260, 640, y + 60, click=True, out=out)
            self.A(f"tl.to('#{eid}', {{scale:.9, duration:.08, yoyo:true, repeat:1}}, {t_click});")
            self.sfx("click-soft", t_click + .02, .5)
        if out:
            self._out(eid, out)
        return eid

    # ------------------------------------------------------------------ captions + output
    def captions(self, y=None, maxw=3, maxc=16):
        y = self.capy_px if y is None else y
        groups, cur = [], []
        ws = []
        for tx, t0, t1 in self.capw:
            k = tx.strip(".,?!").lower()
            if k in self.capfix:
                if not self.capfix[k]:
                    continue
                tx = self.capfix[k]
            ws.append((tx, t0, t1))
        for tx, t0, t1 in ws:
            if cur and (len(cur) >= maxw or t0 - cur[-1][2] > .28 or len(" ".join(c[0] for c in cur + [(tx,)])) > maxc):
                groups.append(cur)
                cur = []
            cur.append((tx, t0, t1))
        if cur:
            groups.append(cur)
        for i, g in enumerate(groups):
            t0 = g[0][1]
            t1 = groups[i + 1][0][1] if i + 1 < len(groups) and groups[i + 1][0][1] - g[-1][2] < .5 else g[-1][2] + .15
            if any(a <= t0 < (b if b is not None else 1e9) for a, b in self.nocap):
                continue
            cid = self.uid("cp")
            yy = y
            txt = " ".join(x[0] for x in g).strip(" ,")
            self.html.append(f'<div id="{cid}" class="{self.capcls}" style="top:{yy}px;">{esc(txt)}</div>')
            self.A(f"tl.set('#{cid}', {{opacity:1}}, {t0}); tl.set('#{cid}', {{opacity:0}}, {round(t1, 3)});")

    def write(self, proj, total=None, captions=True):
        if captions:
            self.captions()
        total = round(total or self.t, 3)
        os.makedirs(proj, exist_ok=True)
        if not os.path.islink(f"{proj}/assets"):
            os.symlink("../assets", f"{proj}/assets")
        # canvas tree: scenes into #cv or panels
        kids = {}
        order = []
        for par, h_, sid in self.cv:
            if sid:                       # scene opener
                kids.setdefault(par, []).append(("scene", sid, h_))
                kids.setdefault(sid, [])
            else:
                kids.setdefault(par, []).append(("el", None, h_))

        def render(par):
            out = []
            for kind, sid, h_ in kids.get(par, []):
                if kind == "scene":
                    out.append(h_ + "".join(render(sid)) + "</div>")
                else:
                    out.append(h_)
            return out
        cvhtml = "".join(render("cv"))
        ovhtml = "".join(render("ov"))
        extra = []
        for h_ in self.html:
            if h_.startswith('<div id="pn'):
                pid = h_.split('"')[1]
                h_ = h_.replace("></div>", ">" + "".join(render(pid)) + "</div>", 1)
            extra.append(h_)
        doc = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
  <div id="thw">
{chr(10).join('    ' + c for c in self.vclips)}
  </div>
  <div id="ov">{ovhtml}</div>
{chr(10).join('  ' + h_ for h_ in extra)}
  <div id="cv" class="canvasbg">{cvhtml}</div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(self.js)}
tl.set({{}}, {{}}, {total});
window.__timelines["main"] = tl;
</script>
</body></html>
"""
        open(f"{proj}/index.html", "w").write(doc)
        json.dump(dict(total=total, aud=self.aud, sfx=self.sfxl, duck=[], peak=PEAK), open(f"{proj}/audio.json", "w"), indent=1)
        print(proj, "total", total, "sfx", len(self.sfxl))
