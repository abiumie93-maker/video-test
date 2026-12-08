"""Powerbank-reference motion graphics (user's reference clip, 2026-12-07) on top of pika/tools/fastcut.py.

Product-tracked pieces (dial, brackets, dotted ring, dimension arrows) go in E.cam_html so they zoom WITH the footage.
Labels / widgets stay in E.html (fixed to the screen). All times are OUTPUT seconds.
"""
import math
from fastcut import r3

CSS = """
  .wd { font-size:40px !important; top:1400px !important; letter-spacing:.04em !important; }
  .pb { position:absolute; opacity:0; pointer-events:none; }
  .pb text { font-family:'Archivo Black'; filter:drop-shadow(0 4px 8px rgba(0,0,0,.75)); }
  .lbl { position:absolute; background:#fff; color:#111; font-family:Montserrat; font-weight:700; font-size:44px; padding:2px 20px 6px;
         white-space:nowrap; box-shadow:0 8px 20px rgba(0,0,0,.35); }
  .shield { position:absolute; display:flex; align-items:center; gap:10px; background:#fff; color:#111; padding:4px 26px 8px 8px; border-radius:16px;
            font-family:Montserrat; font-weight:800; font-size:50px; white-space:nowrap; box-shadow:0 8px 22px rgba(0,0,0,.4); }
  .shield i { width:62px; height:68px; display:flex; align-items:center; justify-content:center; font-style:normal; color:#fff; font-size:34px;
              background:#111; clip-path:polygon(50% 0, 100% 16%, 100% 58%, 50% 100%, 0 58%, 0 16%); }
  .shield.g i { background:#22B565; }
  .batt { position:absolute; width:400px; height:330px; border-radius:46px; background:linear-gradient(150deg,rgba(20,24,22,.92),rgba(8,10,9,.92));
          border:3px solid #3DDC84; box-shadow:0 0 40px rgba(61,220,132,.7), inset 0 0 30px rgba(61,220,132,.25); overflow:hidden; }
  .batt .bolt { position:absolute; right:-10px; bottom:-20px; width:260px; height:330px; opacity:.95; }
  .batt .pc { position:absolute; left:36px; top:40px; font-family:'Archivo Black'; color:#fff; font-size:88px; line-height:1; }
  .batt .pc span { position:absolute; left:0; top:0; opacity:0; white-space:nowrap; }
  .batt .pc small { font-size:44px; vertical-align:top; margin-left:6px; }
  .batt .nt { position:absolute; left:38px; top:150px; color:#fff; font-family:Montserrat; font-weight:800; font-size:34px; line-height:1.05; opacity:0; }
  .batt .nt small { display:block; font-weight:600; font-size:24px; opacity:.8; }
  .bigc { position:absolute; left:0; right:0; text-align:center; font-family:'Archivo Black'; color:#fff; line-height:.9;
          text-shadow:0 0 30px rgba(255,255,255,.55), 0 6px 14px rgba(0,0,0,.6); }
  .bigc small { display:block; font-family:Montserrat; font-weight:800; font-size:.22em; color:#3DDC84; letter-spacing:.04em;
                text-shadow:0 0 14px rgba(61,220,132,.9); margin-top:8px; }
  .flash { position:absolute; inset:0; z-index:11; pointer-events:none; opacity:0; mix-blend-mode:multiply; }
  .spd { position:absolute; left:60px; top:150px; display:flex; align-items:center; gap:14px; padding:10px 26px 12px 14px; border-radius:999px;
         background:rgba(15,15,18,.6); backdrop-filter:blur(10px); border:2px solid rgba(255,255,255,.35); color:#fff; font-family:'Archivo Black'; font-size:54px; }
  .spd b { width:76px; height:76px; border-radius:50%; background:#E5383B; display:flex; align-items:center; justify-content:center; font-size:36px; }
  .clock { position:absolute; right:60px; top:140px; width:260px; height:260px; }
  .clock .tm { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-family:'Archivo Black'; color:#fff; font-size:64px;
               text-shadow:0 3px 10px rgba(0,0,0,.6); }
  .clock .tm span { position:absolute; opacity:0; }
"""

BOLT = ('<svg class="bolt" viewBox="0 0 100 130"><defs><linearGradient id="bg_" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C8FF2E"/>'
        '<stop offset="1" stop-color="#1FA34A"/></linearGradient></defs><path d="M62 0 L14 74 H46 L34 130 L88 50 H56 Z" fill="url(#bg_)"/></svg>')


class PB:
    def __init__(self, F):
        self.F, self.E = F, F.E
        self.A = F.A
        self.E.css.append(CSS)

    def _el(self, markup, track):
        (self.E.cam_html if track else self.E.html).append("      " + markup)

    # ---------------------------------------------------------------- radial dial with counting numbers
    def dial(self, cx, cy, r, steps, t0, t1, unit="", icon=True, color="#3DDC84", track=True, size=96, num_dx=0, num_dy=0):
        """Dashed arc around the product + a big number that counts through steps = [(t, text)]; a green arc fills up."""
        self.F._chk("dial", t0, t1)
        i_ = self.F.uid("dl")
        S = int(r * 2 + 260)
        ticks = "".join(
            f'<line x1="{math.cos(a) * (r + 18):.1f}" y1="{math.sin(a) * (r + 18):.1f}" x2="{math.cos(a) * (r + 40):.1f}" y2="{math.sin(a) * (r + 40):.1f}" '
            f'stroke="{color}" stroke-width="7" stroke-linecap="round" class="tk" opacity=".18"/>'
            for a in [math.radians(135 + k * 270 / 36) for k in range(37)])
        nums = "".join(f'<text id="{i_}n{k}" x="{num_dx}" y="{int(size * .35) + num_dy}" text-anchor="middle" font-size="{size}" fill="#fff" opacity="0">{tx}'
                       f'<tspan font-size="{int(size * .42)}" fill="{color}" dx="8">{unit}</tspan></text>' for k, (_, tx) in enumerate(steps))
        bolt = (f'<path d="M6 -{r - 30} L-12 -{r - 62} H0 L-6 -{r - 86} L14 -{r - 54} H2 Z" fill="#fff" transform="scale(1.6) translate(0 {r * .35:.0f})"/>' if icon else "")
        arc_len = 2 * math.pi * r * .75
        self._el(f'''<div id="{i_}" class="pb" style="left:{cx - S // 2}px; top:{cy - S // 2}px; width:{S}px; height:{S}px; z-index:12">
        <svg width="{S}" height="{S}" viewBox="{-S // 2} {-S // 2} {S} {S}" style="overflow:visible"><defs><filter id="{i_}b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter></defs>
        <circle r="{r}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 14" opacity=".55" transform="rotate(135)" pathLength="400" style="stroke-dasharray:6 14"/>
        <circle id="{i_}a" r="{r}" fill="none" stroke="{color}" stroke-width="14" stroke-linecap="round" transform="rotate(135)" stroke-dasharray="0 {2 * math.pi * r:.0f}" filter="url(#{i_}b)"/>
        <circle id="{i_}c" r="{r}" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" transform="rotate(135)" stroke-dasharray="0 {2 * math.pi * r:.0f}"/>
        <g class="tks">{ticks}</g>{bolt}{nums}</svg></div>''', track)
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:.7, rotation:-25}}, {{opacity:1, scale:1, rotation:0, duration:.4, ease:"expo.out"}}, {r3(t0)});')
        n = len(steps)
        for k, (tt, _) in enumerate(steps):
            if k: self.A(f'tl.set("#{i_}n{k - 1}", {{opacity:0}}, {r3(tt)});')
            self.A(f'tl.fromTo("#{i_}n{k}", {{opacity:0, scale:1.4, svgOrigin:"0 0"}}, {{opacity:1, scale:1, duration:.18, ease:"power2.out"}}, {r3(tt)});')
            frac = (k + 1) / n
            for el in ("a", "c"):
                self.A(f'tl.to("#{i_}{el}", {{attr:{{"stroke-dasharray":"{arc_len * frac:.0f} {2 * math.pi * r:.0f}"}}, duration:.35, ease:"power2.out"}}, {r3(tt)});')
            ntk = int(37 * frac)
            self.A(f'tl.to("#{i_} .tk:nth-child(-n+{ntk})", {{opacity:1, duration:.2, stagger:.01}}, {r3(tt)});')
            if k: self.E.fx("click-soft", tt, .35)
        self.A(f'tl.to("#{i_}", {{opacity:0, scale:1.12, duration:.22}}, {r3(t1)});')
        self.E.fx("whoosh", t0, .35)
        return i_

    # ---------------------------------------------------------------- corner focus brackets + label box
    def brackets(self, x, y, w, h, label, t0, t1, track=True, lbl_at=None, lbl_y=.72):
        self.F._chk("brackets", t0, t1)
        i_ = self.F.uid("bk")
        L = min(w, h) * .22
        p = (f'M0 {L} V0 H{L} M{w - L} 0 H{w} V{L} M{w} {h - L} V{h} H{w - L} M{L} {h} H0 V{h - L}')
        lbl = f'<div id="{i_}l" class="lbl" style="left:{w * .12:.0f}px; top:{h * lbl_y:.0f}px">{label}</div>' if label else ""
        self._el(f'''<div id="{i_}" class="pb" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px; z-index:13">
        <svg width="{w}" height="{h}" style="overflow:visible"><path d="{p}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="square"
        style="filter:drop-shadow(0 0 8px rgba(0,0,0,.5))"/></svg>{lbl}</div>''', track)
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:1.35}}, {{opacity:1, scale:1, duration:.3, ease:"expo.out"}}, {r3(t0)});')
        if label:
            la = t0 + .2 if lbl_at is None else lbl_at
            self.A(f'tl.fromTo("#{i_}l", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.3, ease:"power3.out"}}, {r3(la)});')
            self.E.fx("pop", la + .05, .4)
        self.A(f'tl.to("#{i_}", {{scale:.96, duration:.5, yoyo:true, repeat:{max(int((t1 - t0 - .3) / .5) - 1, 0)}, ease:"sine.inOut"}}, {r3(t0 + .3)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, duration:.15}}, {r3(t1)});')
        self.E.fx("click-soft", t0, .4)
        return i_

    # ---------------------------------------------------------------- dotted circle + shield label
    def dotring(self, cx, cy, r, icon, label, t0, t1, track=True, good=True, lbl_dy=None):
        self.F._chk("dotring", t0, t1)
        i_ = self.F.uid("dr")
        S = int(r * 2 + 40)
        dy = -r - 90 if lbl_dy is None else lbl_dy
        self._el(f'''<div id="{i_}" class="pb" style="left:{cx - S // 2}px; top:{cy - S // 2}px; width:{S}px; height:{S}px; z-index:13">
        <svg width="{S}" height="{S}" viewBox="{-S // 2} {-S // 2} {S} {S}"><circle id="{i_}c" r="{r}" fill="none" stroke="#fff" stroke-width="8"
        stroke-linecap="round" stroke-dasharray="2 22" style="filter:drop-shadow(0 0 6px rgba(0,0,0,.5))"/></svg></div>''', track)
        self._el(f'<div id="{i_}s" class="pb shield {"g" if good else ""}" style="left:0; right:0; margin:0 auto; width:fit-content; top:{cy + dy}px; z-index:14">'
                 f'<i>{icon}</i>{label}</div>', track)
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:.6, rotation:-60}}, {{opacity:1, scale:1, rotation:0, duration:.4, ease:"back.out(1.6)"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_} svg", {{rotation:90, duration:{round(t1 - t0, 2)}, ease:"none"}}, {r3(t0)});')
        self.A(f'tl.fromTo("#{i_}s", {{opacity:0, y:30, scale:.8}}, {{opacity:1, y:0, scale:1, duration:.3, ease:"back.out(2)"}}, {r3(t0 + .25)});')
        self.A(f'tl.to("#{i_}, #{i_}s", {{opacity:0, duration:.18}}, {r3(t1)});')
        self.E.fx("whoosh-short", t0, .35); self.E.fx("pop", t0 + .3, .45)
        return i_

    # ---------------------------------------------------------------- dimension arrows
    def dim(self, x1, y1, x2, y2, text, t0, t1, track=True, off=40):
        """Arrowed line from (x1,y1) to (x2,y2) with a dashed body and a rotated label; draws on."""
        self.F._chk("dim", t0, t1)
        i_ = self.F.uid("dm")
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        ln = math.hypot(x2 - x1, y2 - y1)
        self._el(f'''<div id="{i_}" class="pb" style="left:{x1}px; top:{y1}px; width:{ln:.0f}px; height:0; transform-origin:0 0; transform:rotate({ang:.1f}deg); z-index:13">
        <svg width="{ln:.0f}" height="60" style="position:absolute; left:0; top:-30px; overflow:visible">
        <line id="{i_}l" x1="0" y1="30" x2="{ln:.0f}" y2="30" stroke="#fff" stroke-width="5" stroke-dasharray="10 9" pathLength="1"/>
        <path d="M14 18 L0 30 L14 42 M{ln - 14:.0f} 18 L{ln:.0f} 30 L{ln - 14:.0f} 42" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>
        <div id="{i_}t" style="position:absolute; left:0; width:{ln:.0f}px; top:{-off - 50}px; text-align:center; color:#fff; font-family:'Archivo Black'; font-size:46px;
        text-shadow:0 3px 10px rgba(0,0,0,.7); opacity:0">{text}</div></div>''', track)
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, clipPath:"inset(-80px 100% -80px 0)"}}, {{opacity:1, clipPath:"inset(-80px 0% -80px 0)", duration:.4, ease:"power2.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}t", {{opacity:1, duration:.2}}, {r3(t0 + .3)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, duration:.15}}, {r3(t1)});')
        self.E.fx("whoosh-short", t0, .3)
        return i_

    # ---------------------------------------------------------------- battery % card with lightning
    def battery(self, values, times, t0, t1, note="", sub="", left=600, top=330, track=False):
        self.F._chk("battery", t0, t1)
        i_ = self.F.uid("bt")
        spans = "".join(f'<span id="{i_}n{k}">{v}<small>%</small></span>' for k, v in enumerate(values))
        nt = f'<div id="{i_}nt" class="nt">{note}<small>{sub}</small></div>' if note else ""
        self._el(f'<div id="{i_}" class="pb batt" style="left:{left}px; top:{top}px; z-index:16; transform:rotate(-6deg)">{BOLT}<div class="pc">{spans}</div>{nt}</div>', track)
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, x:120, rotation:6}}, {{opacity:1, x:0, rotation:-6, duration:.4, ease:"expo.out"}}, {r3(t0)});')
        for k, tt in enumerate(times):
            if k: self.A(f'tl.set("#{i_}n{k - 1}", {{opacity:0}}, {r3(tt)});')
            self.A(f'tl.set("#{i_}n{k}", {{opacity:1}}, {r3(tt)});')
        if note: self.A(f'tl.fromTo("#{i_}nt", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.25}}, {r3(times[-1] + .1)});')
        self.A(f'tl.to("#{i_} .bolt", {{opacity:.55, duration:.25, yoyo:true, repeat:{max(int((t1 - t0) / .25) - 1, 1)}}}, {r3(t0 + .4)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, x:80, duration:.22}}, {r3(t1)});')
        self.E.fx("whoosh", t0, .35); self.E.fx("notification", times[-1] + .05, .35)
        return i_

    # ---------------------------------------------------------------- big counter ("5 MOD")
    def bigc(self, big, small, t0, t1, top=300, size=260, track=False):
        self.F._chk("bigc", t0, t1)
        i_ = self.F.uid("bc")
        self._el(f'<div id="{i_}" class="pb bigc" style="top:{top}px; font-size:{size}px; z-index:15">{big}<small>{small}</small></div>', track)
        self.A(f'tl.fromTo("#{i_}", {{opacity:0, scale:1.6, filter:"blur(16px)"}}, {{opacity:1, scale:1, filter:"blur(0px)", duration:.35, ease:"expo.out", clearProps:"filter"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}", {{opacity:0, y:-30, duration:.2}}, {r3(t1)});')
        self.E.fx("impact-bass-1", t0 + .05, .4)
        return i_

    # ---------------------------------------------------------------- full-frame colour flash
    def flash(self, t, color="229,30,40", dur=.9):
        i_ = self.F.uid("fl")
        self._el(f'<div id="{i_}" class="flash" style="background:radial-gradient(ellipse at 50% 50%, rgba({color},.55), rgba({color},.95))"></div>', False)
        self.A(f'tl.set("#{i_}", {{opacity:1}}, {r3(t)}); tl.to("#{i_}", {{opacity:0, duration:{dur}, ease:"power2.in"}}, {r3(t + .12)});')
        self.E.fx("impact-bass-1", t + .03, .5)
        return i_

    # ---------------------------------------------------------------- speed badge + fast timer (sped-up brushing)
    def speed(self, label, t0, t1, src_secs, factor):
        """Badge 'xN' + a ring clock that shows the REAL elapsed time (0:00 -> mm:ss) while the footage runs N times faster."""
        self.F._chk("speed", t0, t1)
        i_ = self.F.uid("sp")
        n = max(int((t1 - t0) / .2), 2)
        spans = "".join(f'<span id="{i_}t{k}">{int(src_secs * k / n) // 60}:{int(src_secs * k / n) % 60:02d}</span>' for k in range(n + 1))
        C = 2 * math.pi * 110
        self._el(f'<div id="{i_}" class="pb spd" style="z-index:19"><b>&#9654;&#9654;</b>{label}</div>', False)
        self._el(f'''<div id="{i_}c" class="pb clock" style="z-index:19"><svg width="260" height="260" viewBox="-130 -130 260 260">
        <circle r="110" fill="rgba(15,15,18,.55)" stroke="rgba(255,255,255,.25)" stroke-width="14"/>
        <circle id="{i_}a" r="110" fill="none" stroke="#3DDC84" stroke-width="14" stroke-linecap="round" transform="rotate(-90)" stroke-dasharray="0 {C:.0f}"
        style="filter:drop-shadow(0 0 10px rgba(61,220,132,.9))"/></svg><div class="tm">{spans}</div></div>''', False)
        self.A(f'tl.fromTo("#{i_}, #{i_}c", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {r3(t0)});')
        self.A(f'tl.to("#{i_}a", {{attr:{{"stroke-dasharray":"{C:.0f} {C:.0f}"}}, duration:{round(t1 - t0, 2)}, ease:"none"}}, {r3(t0)});')
        for k in range(n + 1):
            tt = t0 + (t1 - t0) * k / n
            if k: self.A(f'tl.set("#{i_}t{k - 1}", {{opacity:0}}, {r3(tt)});')
            self.A(f'tl.set("#{i_}t{k}", {{opacity:1}}, {r3(tt)});')
        self.A(f'tl.to("#{i_} b", {{scale:1.15, duration:.25, yoyo:true, repeat:{max(int((t1 - t0) / .25) - 1, 1)}}}, {r3(t0 + .3)});')
        self.A(f'tl.to("#{i_}, #{i_}c", {{opacity:0, duration:.2}}, {r3(t1)});')
        self.E.fx("riser", t0, .2)
        return i_
