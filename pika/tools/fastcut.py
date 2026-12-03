"""Shared look + helpers for the "affiliate fast-cut" format (DEFAULT for new videos, approved 2026-12-03).

Extracted from pika/tools/gen.py so several videos can share one source. Usage in a project generator:

    sys.path.insert(0, HERE)                                   # project's own common.py first
    sys.path.insert(1, os.path.join(ROOT_REPO, "pika/tools"))  # then this module
    from common import Edit, write_project, ROOT, WORDS
    from fastcut import FastCut
    E = Edit(); F = FastCut(E, WORDS)
    ... E.say(...), F.chrome(...), F.wbox(...), F.ftag(...), F.ring(...), F.pcard(...), F.cta(...)
    F.captions(); F.camera(); F.finish(os.path.join(ROOT, "v1"), TOTAL)

All times are OUTPUT seconds. Every element enters on its word (F.w(seg, "word")).
Sound: voice + SFX only (TikTok mutes non-library music on beg-kuning posts) -> NOMUSIC=1 python3 tools/mix.py vN ...
"""
import sys
import json, os

CSS = """
  #cam video { filter: contrast(1.08) saturate(1.12) brightness(1.02); }
  .wd { position:absolute; left:0; right:0; top:1440px; text-align:center; font-family:Montserrat; font-weight:900; font-size:52px;
        letter-spacing:.02em; color:#fff; text-transform:uppercase; opacity:0; z-index:30;
        text-shadow:0 3px 12px rgba(0,0,0,.8), 0 0 3px rgba(0,0,0,.9); }
  .chrome span { white-space:nowrap; }
  .chrome { position:absolute; left:0; right:0; text-align:center; font-family:'Archivo Black'; line-height:.92; text-transform:uppercase;
        background:linear-gradient(180deg,#ffffff 0%,#eef2f6 36%,#7f8a96 50%,#f7f9fb 64%,#aeb8c2 100%);
        -webkit-background-clip:text; background-clip:text; color:transparent; opacity:0; z-index:15;
        filter:drop-shadow(0 0 20px rgba(40,160,255,.95)) drop-shadow(0 6px 8px rgba(0,0,0,.6)); }
  .chrome.hot { filter:drop-shadow(0 0 24px rgba(255,50,40,.95)) drop-shadow(0 6px 8px rgba(0,0,0,.6)); }
  .chrome.pink { filter:drop-shadow(0 0 24px rgba(255,80,170,.95)) drop-shadow(0 6px 8px rgba(0,0,0,.6)); }
  .chrome.green { filter:drop-shadow(0 0 24px rgba(60,220,120,.95)) drop-shadow(0 6px 8px rgba(0,0,0,.6)); }
  .wbox { position:absolute; background:#fff; color:#111; font-family:Montserrat; font-weight:600; font-size:58px; padding:4px 24px 9px;
          box-shadow:0 10px 26px rgba(0,0,0,.35); opacity:0; z-index:18; white-space:nowrap; }
  .wbox.c { left:0; right:0; margin:0 auto; width:fit-content; }
  .wbox.red { background:#E5383B; color:#fff; }
  .wbox.yel { background:#FFD23F; color:#1a1406; }
  .ftag { position:absolute; display:flex; align-items:center; opacity:0; z-index:17; }
  .ftag .ic { width:108px; height:108px; border-radius:50%; background:#111; border:4px solid #fff; display:flex; align-items:center;
              justify-content:center; color:#fff; font-family:'Archivo Black'; font-size:46px; position:relative; z-index:2; box-shadow:0 6px 18px rgba(0,0,0,.45); }
  .ftag .tx { margin-left:-28px; padding:10px 28px 13px 46px; background:rgba(255,255,255,.95); color:#151515; font-family:Montserrat; font-weight:700;
              font-size:46px; transform:skewX(-8deg); box-shadow:0 6px 18px rgba(0,0,0,.3); white-space:nowrap; }
  .ftag.bad .ic { background:#E5383B; }
  .ftag.good .ic { background:#22B565; }
  .ring { position:absolute; width:620px; height:620px; opacity:0; z-index:12; pointer-events:none; }
  .glassw { position:absolute; padding:22px 30px 26px; border-radius:38px; background:rgba(18,22,30,.55); backdrop-filter:blur(14px);
            border:2px solid rgba(255,255,255,.28); box-shadow:0 18px 40px rgba(0,0,0,.35); opacity:0; z-index:16; color:#fff; font-family:Montserrat; }
  .glassw .row { display:flex; align-items:center; gap:18px; font-weight:700; font-size:40px; }
  .glassw .num { margin-left:auto; font-family:'Archivo Black'; font-size:52px; position:relative; width:260px; height:60px; text-align:right; }
  .glassw .num span { position:absolute; right:0; top:0; opacity:0; }
  .glassw .track { margin-top:16px; height:26px; border-radius:13px; background:rgba(255,255,255,.22); overflow:hidden; }
  .glassw .fill { height:100%; width:4%; border-radius:13px; background:#3DDC84; box-shadow:0 0 18px rgba(255,255,255,.4); }
  .glassw .li { display:flex; align-items:center; gap:18px; font-weight:700; font-size:42px; margin:8px 0; opacity:.35; }
  .glassw .li b { width:52px; height:52px; border-radius:50%; border:3px solid rgba(255,255,255,.6); display:flex; align-items:center;
                  justify-content:center; font-size:32px; color:transparent; flex:none; }
  .glassw .hd { font-family:'Archivo Black'; font-size:40px; letter-spacing:.06em; margin-bottom:10px; color:#FFD23F; }
  #vig { position:absolute; inset:0; opacity:0; z-index:10; pointer-events:none; }
  .icard { position:absolute; left:90px; top:300px; width:900px; height:900px; border-radius:42px; overflow:hidden; opacity:0; z-index:14;
           border:6px solid rgba(255,255,255,.9); box-shadow:0 30px 60px rgba(0,0,0,.55); }
  .icard img, .icard video { width:100%; height:100%; object-fit:cover; display:block; }
  .chips { position:absolute; left:0; right:0; display:flex; justify-content:center; gap:22px; z-index:17; }
  .chip { min-width:300px; padding:14px 22px 16px; border-radius:22px; text-align:center; color:#fff; font-family:'Archivo Black'; font-size:54px; opacity:0;
          box-shadow:0 10px 24px rgba(0,0,0,.4); line-height:1.05; }
  .chip small { display:block; font-family:Montserrat; font-weight:800; font-size:28px; letter-spacing:.08em; }
  .step { position:absolute; left:60px; top:150px; display:flex; align-items:center; gap:16px; opacity:0; z-index:19; }
  .step .n { width:118px; height:118px; border-radius:30px; background:#1E9BFF; color:#fff; font-family:'Archivo Black'; font-size:66px;
             display:flex; align-items:center; justify-content:center; box-shadow:0 0 26px rgba(30,155,255,.8), 0 8px 18px rgba(0,0,0,.4); }
  .step .l { font-family:Montserrat; font-weight:800; font-size:44px; color:#fff; text-shadow:0 3px 10px rgba(0,0,0,.8); line-height:1.05; }
  .step .l small { display:block; font-size:28px; letter-spacing:.14em; opacity:.85; }
  .pcard { position:absolute; left:0; right:0; margin:0 auto; top:1050px; width:900px; display:flex; align-items:center; gap:28px; padding:22px;
           border-radius:36px; background:rgba(25,25,28,.6); backdrop-filter:blur(14px); border:2px solid rgba(255,255,255,.3);
           box-shadow:0 20px 44px rgba(0,0,0,.4); opacity:0; z-index:16; color:#fff; }
  .pcard .im { width:210px; height:210px; border-radius:26px; background:#eaf3f8; overflow:hidden; flex:none; }
  .pcard .im img { width:100%; height:100%; object-fit:cover; }
  .pcard .nm { font-family:'Archivo Black'; font-size:60px; letter-spacing:.06em; line-height:1; }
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
"""

BAG_SVG = ('<svg width="58" height="56" viewBox="0 0 74 70"><path d="M6 22 H68 L60 64 H14 Z" fill="#1a1406"/>'
           '<path d="M22 24 C 22 2, 52 2, 52 24" fill="none" stroke="#1a1406" stroke-width="7"/></svg>')


def r3(x):
    return round(max(x, 0), 3)


class FastCut:
    def __init__(self, E, words):
        self.E, self.WORDS = E, words
        self.A, self.HTML = E.add, E.html
        self.n = 0
        self.no_reframe = set()   # segment names that keep a still frame (image / b-roll inserts)
        self.punches = []         # output times of punch-ins
        self.no_caption = set()   # segment names without one-word captions (ambient sound)
        self.cap_fix = {}         # transcript word -> shown text (spelling fixes)
        E.css.append(CSS)

    def _chk(self, kind, t0, t1):
        if t1 - t0 < .3:
            print(f"WARNING {kind}: t0={t0:.2f} t1={t1:.2f} (too short / reversed)", file=sys.stderr)

    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def w(self, seg, text, near=None):
        return self.E.w(text, near, seg["name"])

    def end(self, seg):
        return round(seg["out"] + seg["dur"], 3)

    # ------------------------------------------------------------ titles / labels
    def chrome(self, lines, t0, t1, top, size, tone="", sfx=True):
        self._chk("chrome", t0, t1)
        i_ = self.uid("ch")
        self.HTML.append(f'      <div id="{i_}" class="chrome {tone}" style="top:{top}px; font-size:{size}px">{lines}</div>')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:1.25, scaleX:1.5, filter:"blur(14px)"}}, '
               f'{{opacity:1, scale:1, scaleX:1, filter:"blur(0px)", duration:.4, ease:"expo.out", clearProps:"filter"}}, {r3(t0)});')
        if t1 - t0 > .8:   # flicker only when it can finish before the exit (else it would leave the title half-visible)
            self.A(f'tl.to("#{i_}", {{opacity:.55, duration:.05, yoyo:true, repeat:3}}, {r3(t0 + .45)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, scale:.94, duration:.2}}, {r3(max(t1, t0 + .42))});')
        if sfx: self.E.fx("impact-bass-1", t0 + .05, .45)
        return i_

    def wbox(self, text, t0, t1, left=None, top=200, size=58, sfx="pop", instant=False, cls=""):
        self._chk("wbox", t0, t1)
        i_ = self.uid("wb")
        pos = f"left:{left}px; " if left is not None else ""
        self.HTML.append(f'      <div id="{i_}" class="wbox{"" if left is not None else " c"} {cls}" style="{pos}top:{top}px; font-size:{size}px">{text}</div>')
        if instant: self.A(f'tl.set("#{i_}", {{opacity:1}}, 0);')
        else: self.A(f'tl.fromTo("#{i_}", {{opacity:0, clipPath:"inset(0 100% 0 0)", scale:1.12}}, {{opacity:1, clipPath:"inset(0 0% 0 0)", scale:1, duration:.28, ease:"power3.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, duration:.15}}, {r3(t1)});')
        if sfx: self.E.fx(sfx, t0 + .05)
        return i_

    def ftag(self, icon, text, t0, t1, left, top, from_x=-90, cls="", sfx="whoosh-short"):
        self._chk("ftag", t0, t1)
        i_ = self.uid("ft")
        self.HTML.append(f'      <div id="{i_}" class="ftag {cls}" style="left:{left}px; top:{top}px"><div class="ic">{icon}</div><div class="tx">{text}</div></div>')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, x:{from_x}, filter:"blur(8px)"}}, {{opacity:1, x:0, filter:"blur(0px)", duration:.32, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{y:-10, duration:.6, yoyo:true, repeat:{max(int((t1 - t0) / .6) - 1, 0)}, ease:"sine.inOut"}}, {r3(t0 + .35)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, x:{-from_x // 2}, duration:.18}}, {r3(t1)});')
        if sfx: self.E.fx(sfx, t0, .3)
        return i_

    def step(self, num, label, sub, t0, t1):
        self._chk("step", t0, t1)
        i_ = self.uid("st")
        self.HTML.append(f'      <div id="{i_}" class="step"><div class="n">{num}</div><div class="l"><small>{sub}</small>{label}</div></div>')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.3, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, duration:.15}}, {r3(t1)});')
        self.E.fx("click-soft", t0 + .05, .5)
        return i_

    def ring(self, cx, cy, t0, t1, color="#1E9BFF", size=620, light="#A8E2FF"):
        self._chk("ring", t0, t1)
        i_ = self.uid("rg")
        r_ = size * .37
        self.HTML.append(f'''      <div id="{i_}" class="ring" style="left:{cx - size // 2}px; top:{cy - size // 2}px; width:{size}px; height:{size}px">
        <svg width="{size}" height="{size}" viewBox="{-size // 2} {-size // 2} {size} {size}"><defs><filter id="{i_}b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
        <radialGradient id="{i_}g"><stop offset="55%" stop-color="{color}" stop-opacity="0"/><stop offset="100%" stop-color="{color}" stop-opacity=".25"/></radialGradient></defs>
        <circle r="{r_ * 1.25:.0f}" fill="url(#{i_}g)"/>
        <circle r="{r_:.0f}" fill="none" stroke="{color}" stroke-width="30" opacity=".6" filter="url(#{i_}b)"/>
        <circle class="r1" r="{r_:.0f}" fill="none" stroke="{light}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{r_ * 1.6:.0f} {r_ * .5:.0f} {r_ * .4:.0f} {r_ * .6:.0f}"/>
        <circle class="r2" r="{r_ * 1.13:.0f}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="40 26" opacity=".85"/></svg></div>''')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:.55}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(1.8)"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_} .r1", {{rotation:360, svgOrigin:"0 0", duration:{round(t1 - t0, 2)}, ease:"none"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_} .r2", {{rotation:-200, svgOrigin:"0 0", duration:{round(t1 - t0, 2)}, ease:"none"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{scale:1.06, duration:.3, yoyo:true, repeat:{max(int((t1 - t0) / .3) - 1, 0)}, ease:"sine.inOut"}}, {r3(t0 + .35)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, scale:1.2, duration:.2}}, {r3(t1)});')
        self.E.fx("whoosh", t0, .35)
        return i_

    def vignette(self, color, t0, t1, pulses=True):
        self._chk("vignette", t0, t1)
        i_ = self.uid("vg")
        self.HTML.append(f'      <div id="{i_}" class="vig" style="position:absolute; inset:0; opacity:0; z-index:10; pointer-events:none; '
                         f'background:radial-gradient(ellipse at 50% 45%, rgba({color},0) 42%, rgba({color},.55) 100%)"></div>')
        self.A(f'tl.set("#{i_}", {{opacity:.55}}, {r3(t0)});')
        if pulses:
            self.A(f'tl.to("#{i_}", {{opacity:1, duration:.45, yoyo:true, repeat:{max(int((t1 - t0) / .45) - 1, 1)}, ease:"sine.inOut"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, duration:.35}}, {r3(t1)});')
        return i_

    # ------------------------------------------------------------ glass widgets
    def meter(self, label, icon_svg, values, times, fills, t0, t1, top=990, width=720, shake=True):
        """Glass widget with a stepping number + bar. values[k] shows from times[k]; fills = [(t, width%, color)]."""
        self._chk("meter", t0, t1)
        i_ = self.uid("mw")
        spans = "".join(f'<span id="{i_}n{k}">{v}</span>' for k, v in enumerate(values))
        self.HTML.append(f'''      <div id="{i_}" class="glassw" style="left:0; right:0; margin:0 auto; top:{top}px; width:{width}px">
        <div class="row">{icon_svg}<span>{label}</span><div class="num">{spans}</div></div>
        <div class="track"><div id="{i_}f" class="fill"></div></div></div>''')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.3, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.set("#{i_}n0", {{opacity:1}}, {r3(t0)});')
        for k in range(1, len(values)):
            self.A(f'tl.set("#{i_}n{k - 1}", {{opacity:0}}, {r3(times[k])}); tl.set("#{i_}n{k}", {{opacity:1}}, {r3(times[k])});')
        prev = t0
        for (tf, wd, col) in fills:
            d = max(min(.45, tf - prev if tf > prev else .45), .2)
            self.A(f'tl.to("#{i_}f", {{width:"{wd}%", backgroundColor:"{col}", duration:.4, ease:"power2.out"}}, {r3(tf)});')
            prev = tf
        if shake: self.A(f'tl.to("#{i_}", {{x:8, duration:.05, yoyo:true, repeat:5}}, {r3(times[-1] + .05)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, y:-30, duration:.25}}, {r3(t1)});')
        return i_

    def checklist(self, head, items, t0, t1, top=1000, left=None, width=720):
        """Glass list; items = [(text, tick_time)] - each row lights up with a green tick on its word."""
        self._chk("checklist", t0, t1)
        i_ = self.uid("cl")
        rows = "".join(f'<div id="{i_}r{k}" class="li"><b id="{i_}b{k}">&#10003;</b><span>{t}</span></div>' for k, (t, _) in enumerate(items))
        pos = f"left:{left}px;" if left is not None else "left:0; right:0; margin:0 auto;"
        self.HTML.append(f'      <div id="{i_}" class="glassw" style="{pos} top:{top}px; width:{width}px"><div class="hd">{head}</div>{rows}</div>')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, x:-50}}, {{opacity:1, x:0, duration:.32, ease:"expo.out"}}, {r3(t0)});')
        for k, (_, tt) in enumerate(items):
            self.A(f'tl.to("#{i_}r{k}", {{opacity:1, duration:.15}}, {r3(tt)});')
            self.A(f'tl.to("#{i_}b{k}", {{backgroundColor:"#22B565", borderColor:"#22B565", color:"#fff", duration:.15}}, {r3(tt)});')
            self.A(f'tl.fromTo("#{i_}b{k}", {{scale:1.6}}, {{scale:1, duration:.3, ease:"back.out(2)"}}, {r3(tt)});')
            self.E.fx("pop", tt + .03, .4)
        self.A(f'tl.to("#{i_}", {{opacity:0, x:-40, duration:.2}}, {r3(t1)});')
        return i_

    def chips(self, items, t0, t1, top=1240, gap=.2):
        """items = [(big, small, color)] popping in one by one."""
        self._chk("chips", t0, t1)
        i_ = self.uid("cp")
        inner = "".join(f'<div id="{i_}c{k}" class="chip" style="background:{c}">{b}<small>{s}</small></div>' for k, (b, s, c) in enumerate(items))
        self.HTML.append(f'      <div id="{i_}" class="chips" style="top:{top}px">{inner}</div>')
        for k in range(len(items)):
            self.A(f'tl.fromTo("#{i_}c{k}", {{opacity:0, y:40, scale:.8}}, {{opacity:1, y:0, scale:1, duration:.25, ease:"back.out(2)"}}, {r3(t0 + k * gap)});')
            self.E.fx("pop", t0 + .03 + k * gap, .45)
        self.A(f'tl.to("#{i_} .chip", {{opacity:0, duration:.15}}, {r3(t1)});')
        return i_

    def icard(self, src, t0, t1, top=300, size=900, sfx=True):
        """Sharp rounded image card over a blurred backdrop."""
        self._chk("icard", t0, t1)
        i_ = self.uid("ic")
        inner = f'<img src="{src}"/>'
        self.HTML.append(f'      <div id="{i_}" class="icard" style="left:{(1080 - size) // 2}px; top:{top}px; width:{size}px; height:{size}px">{inner}</div>')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:1.1, filter:"blur(10px)"}}, {{opacity:1, scale:1, filter:"blur(0px)", duration:.28, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{scale:1.035, duration:{round(max(t1 - t0 - .3, .1), 2)}, ease:"none"}}, {r3(t0 + .3)});')
        self.A(f'tl.set("#{i_}", {{opacity:0}}, {r3(t1)});')
        if sfx: self.E.fx("whoosh-short", t0, .45)
        return i_

    # ------------------------------------------------------------ product card + beg kuning CTA
    def pcard(self, img, name, sub, chip, t0, t1, top=1050):
        self._chk("pcard", t0, t1)
        i_ = self.uid("pc")
        self.HTML.append(f'''      <div id="{i_}" class="pcard" style="top:{top}px"><div class="im"><img src="{img}"/></div>
        <div><div class="nm">{name}</div><div class="sb">{sub}</div><div class="ch">{chip}</div></div></div>''')
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, y:60, scale:.92}}, {{opacity:1, y:0, scale:1, duration:.4, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, duration:.2}}, {r3(t1)});')
        self.E.fx("notification", t0 + .1, .4)
        return i_

    def cta(self, t0, t1):
        self._chk("cta", t0, t1)
        self.HTML.append(f'''      <div id="cta"><div class="bag">{BAG_SVG}</div><div class="t">TEKAN BEG KUNING</div></div>
      <div id="cta-ar">&#8595;</div>''')
        reps = max(int((t1 - t0 - .7) / .32) - 1, 1)
        self.A(f'tl.fromTo("#cta", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)"}}, {r3(t0)});')
        self.A(f'tl.to("#cta", {{scale:.94, duration:.09, yoyo:true, repeat:1}}, {r3(t0 + .45)});')
        self.A(f'tl.to("#cta", {{scale:1.05, duration:.32, yoyo:true, repeat:{reps}, ease:"sine.inOut"}}, {r3(t0 + .7)});')
        self.A(f'tl.set("#cta-ar", {{opacity:1}}, {r3(t0 + .3)}); tl.fromTo("#cta-ar", {{y:-20}}, {{y:20, duration:.3, yoyo:true, repeat:{max(int((t1 - t0 - .3) / .3) - 1, 1)}, ease:"sine.inOut"}}, {r3(t0 + .3)});')
        self.A(f'tl.to("#cta, #cta-ar", {{opacity:0, duration:.25}}, {r3(t1)});')
        self.E.fx("impact-bass-1", t0 + .05, .4)
        self.E.fx("click-soft", t0 + .45)

    def fade_out(self, total):
        self.HTML.append('      <div id="fade"></div>')
        self.A(f'tl.to("#fade", {{opacity:1, duration:.35}}, {r3(total - .4)});')

    # ------------------------------------------------------------ one-word captions
    def captions(self):
        E, words = self.E, []
        for s in E.vo:
            if s["name"] in self.no_caption:
                continue
            for x in self.WORDS:
                if x["file"] == s["clip"] and s["src_in"] - .05 <= x["start"] < s["src_out"] - .05:
                    words.append((round(s["out"] + x["start"] - s["src_in"], 3), x["text"], round(s["out"] + s["dur"], 3)))
        words.sort()
        merged = []   # words < .14 s apart share one caption (else two would overlap)
        for t0, txt, se in words:
            if merged and t0 - merged[-1][0] < .14 and merged[-1][2] == se:
                merged[-1] = (merged[-1][0], merged[-1][1].rstrip(".,") + " " + txt, se)
            else:
                merged.append((t0, txt, se))
        words = merged
        for k, (t0, txt, seg_end) in enumerate(words):
            nxt = words[k + 1][0] if k + 1 < len(words) else seg_end
            t1 = max(min(nxt, t0 + .75, seg_end), t0 + .16)
            shown = txt.rstrip(".,") if not txt.endswith(("?", "!")) else txt
            shown = self.cap_fix.get(shown, shown)
            if not shown.strip():
                continue
            self.HTML.append(f'      <div id="wd{k}" class="wd">{shown}</div>')
            self.A(f'tl.fromTo("#wd{k}", {{opacity:0, scale:1.18}}, {{opacity:1, scale:1, duration:.1, ease:"power2.out"}}, {r3(t0 - .02)});')
            self.A(f'tl.set("#wd{k}", {{opacity:0}}, {r3(t1 - .02)});')

    # ------------------------------------------------------------ camera
    def punch(self, t, scale=1.24, back=1.08):
        self.punches.append(t)
        self.E.zoom.append((round(t, 3), "punch", scale, 0))
        self.E.zoom.append((round(t + .5, 3), "ease", back, 0))

    def camera(self, every=1.1, whoosh=True):
        """Hard re-frame every ~1.1 s inside each voice segment (fast-cut feel); still segments stay at 1.0 + slow push."""
        cycle = [(1.0, 0), (1.12, 30), (1.05, -20), (1.16, -40), (1.08, 20)]
        k = 0
        for s in self.E.vo:
            if s["name"] in self.no_reframe:
                self.E.zoom.append((s["out"], "set", 1.0, 0))
                self.E.zoom.append((round(s["out"] + .02, 3), "slow", 1.08, 0))
                continue
            t = s["out"]
            while t < s["out"] + s["dur"] - .5:
                if not any(abs(t - p) < .55 for p in self.punches):
                    self.E.zoom.append((round(t, 3), "set", *cycle[k % len(cycle)]))
                    if whoosh and t > s["out"] + .1: self.E.fx("whoosh-short", t, .18)
                k += 1
                t += every

    def finish(self, proj, total, write_project):
        self.E.music = [(0, 0), (total, 0)]
        write_project(self.E, proj, total, card_lift=False, bg="#000")
        p = json.load(open(os.path.join(proj, "edit-plan.json")))
        p["music_file"] = "assets/music/be-chillin.mp3"
        json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
        link = os.path.join(proj, "assets")
        if not os.path.lexists(link):
            os.symlink("../assets", link)
