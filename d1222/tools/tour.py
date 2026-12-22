"""TOUR format helpers: the user's reference clip (walk-and-talk property tour "Cari rumah landed di tengah Bandar
Shah Alam?", 2026-12-16: "Lepas ni utk video aku.. cuba ikut konsep video ni.. dengan sound effect yang dia pakai").

Look of the reference, rebuilt for Hyperframes (works on top of explainer/tools/expl.py `Expl` = X):
  * Selfie walk-and-talk, voice all the way; B-roll (drone / product / screenshot) cut in FULL SCREEN with a slow push.
    Hook: the speaker cut out over a product picture behind him, then a brush-wipe to the real footage.
  * Titles in the TOP third (y ~200-480) over a soft dark top gradient: a small handwritten script line (Caveat,
    slightly rotated) + a big bold line (Montserrat 800, white, shadow) that pops in on its word; big numbers
    ("RM800K") get a small script tail ("ke atas"). Lists ("Seksyen 7 / i-City Mall / Sekolah / Masjid") pop line by line.
  * Captions: ONE word at a time, Montserrat 800 white, mid-frame (y ~1230), no box; hidden while a title is up.
  * Yellow light-leak FLASH between sections; drawn yellow dimension arrows with a label ("24 ft / 80 ft").
  * End: "Follow for more @khalidkacak" + profile card (avatar, name, Follow button) while he finishes talking.
Sound (our own synthesised SFX, tools/sfx3.py -> promo/assets/sfx): `tap` on every text line that pops in,
`shutter` (double click) on every scene cut / new big title, `flash` on each light leak. Music bed very low
(reference: ~16 dB under the voice) or none (beg kuning: NOMUSIC default).
"""
from expl import r3

CSS = """
  .t3 { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:1000px; text-align:center; z-index:31; }
  .t3 .sc { display:block; font-family:Caveat; font-weight:700; color:#fff; line-height:1; opacity:0; white-space:nowrap;
            text-shadow:0 2px 4px rgba(0,0,0,.5), 0 6px 22px rgba(0,0,0,.45); }
  .t3 .bd { display:block; font-family:Montserrat; font-weight:800; color:#fff; line-height:1.02; letter-spacing:-.02em; opacity:0;
            white-space:nowrap; text-shadow:0 3px 6px rgba(0,0,0,.4), 0 10px 30px rgba(0,0,0,.5); }
  .t3 .bd.y { color:#FFC928; }
  .t3 .tl { display:block; text-align:right; margin-top:-14px; font-family:Caveat; font-weight:700; color:#fff; opacity:0;
            text-shadow:0 2px 4px rgba(0,0,0,.5), 0 6px 22px rgba(0,0,0,.45); }
  #tg { position:absolute; left:0; right:0; top:0; height:900px; z-index:29; opacity:0; pointer-events:none;
        background:linear-gradient(180deg, rgba(0,0,0,.62) 0%, rgba(0,0,0,.34) 45%, rgba(0,0,0,0) 100%); }
  .c1 { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1290px; text-align:center; z-index:30; opacity:0;
        font-family:Montserrat; font-weight:800; font-size:74px; letter-spacing:-.01em; color:#fff; white-space:nowrap;
        text-shadow:0 2px 4px rgba(0,0,0,.45), 0 6px 22px rgba(0,0,0,.55); }
  .fl3 { position:absolute; inset:-12%; z-index:41; opacity:0; pointer-events:none; mix-blend-mode:screen;
         background:radial-gradient(65% 50% at 45% 42%, rgba(255,246,190,1), rgba(255,214,70,.95) 38%, rgba(255,140,30,.75) 66%, rgba(255,80,0,.15) 100%); }
  .arw { position:absolute; inset:0; z-index:31; pointer-events:none; }
  .arl { position:absolute; z-index:32; opacity:0; font-family:Montserrat; font-weight:800; color:#fff; font-size:46px; white-space:nowrap;
         text-shadow:0 2px 4px rgba(0,0,0,.6), 0 6px 18px rgba(0,0,0,.5); }
  .fol { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:250px; z-index:33; text-align:center; }
  .fol .h { display:block; opacity:0; font-family:Montserrat; font-weight:800; font-size:50px; color:#fff; line-height:1.15;
            text-shadow:0 3px 14px rgba(0,0,0,.6); }
  .pcard { display:flex !important; align-items:center; gap:26px; margin-top:26px; padding:26px 34px; border-radius:30px; opacity:0;
           background:rgba(18,18,22,.92); box-shadow:0 24px 60px rgba(0,0,0,.55); text-align:left; }
  .pcard .av { width:150px; height:150px; border-radius:50%; overflow:hidden; flex:none; border:5px solid #FE2C55; }
  .pcard .av img { width:100%; height:100%; object-fit:cover; }
  .pcard .nm { font-family:Montserrat; font-weight:800; font-size:44px; color:#fff; }
  .pcard .hd { font-family:Montserrat; font-weight:600; font-size:30px; color:#b9bcc6; margin-top:4px; }
  .pcard .bt { display:inline-block; margin-top:16px; padding:12px 54px; border-radius:12px; background:#FE2C55; color:#fff;
               font-family:Montserrat; font-weight:800; font-size:34px; }
"""


class Tour:
    def __init__(self, X):
        self.X, self.E = X, X.E
        self.A, self.H = X.A, X.HTML.append
        self.E.css.append(CSS)
        self.H('      <div id="tg"></div>')
        self.n = 0
        self.tg = []          # top-gradient windows

    def uid(self, p):
        self.n += 1
        return f"t{p}{self.n}"

    # ------------------------------------------------------------ title: script line + bold line(s), top third
    def title(self, script, bolds, t1, top=200, tail=None, cut_sfx=True, sc_size=76):
        """script = (text, t) or None; bolds = [(text, t, size[, "y"])]; tail = (text, t) small script under the
        last bold line (e.g. "ke atas"). First bold line: `shutter` (cut_sfx) else `tap`; other lines `tap`."""
        i = self.uid("tt")
        parts, times = [], []
        if script:
            parts.append(f'<span id="{i}_s" class="sc" style="font-size:{sc_size}px;transform:rotate(-2deg)">{script[0]}</span>')
            times.append(("s", script[1]))
        for k, b in enumerate(bolds):
            txt, t, size = b[:3]
            y = " y" if len(b) > 3 and b[3] == "y" else ""
            parts.append(f'<span id="{i}_{k}" class="bd{y}" style="font-size:{size}px">{txt}</span>')
            times.append((k, t))
        if tail:
            parts.append(f'<span id="{i}_t" class="tl" style="font-size:{int(sc_size * .82)}px">{tail[0]}</span>')
            times.append(("t", tail[1]))
        self.H(f'      <div id="{i}" class="t3" style="top:{top}px">{"".join(parts)}</div>')
        t0 = min(t for _, t in times)
        for key, t in times:
            if t < .05:                       # frame 0 (thumbnail): already on screen
                self.A(f'tl.set("#{i}_{key}", {{opacity:1}}, 0);')
            elif key in ("s", "t"):
                self.A(f'tl.fromTo("#{i}_{key}", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:.22, ease:"power2.out"}}, {r3(t)});')
                self.E.fx("tap", t, .3)
            else:
                self.A(f'tl.fromTo("#{i}_{key}", {{opacity:0, scale:1.28, filter:"blur(8px)"}}, '
                       f'{{opacity:1, scale:1, filter:"blur(0px)", duration:.24, ease:"back.out(1.6)"}}, {r3(t)});')
                self.E.fx("shutter" if (key == 0 and cut_sfx) else "tap", t, .4 if key == 0 else .32)
        self.A(f'tl.to("#{i}", {{opacity:0, y:-10, duration:.2}}, {r3(t1 - .2)});')
        self.grad(t0 - .1, t1)
        self.X.quiet.append((r3(t0 - .05), r3(t1)))

    def grad(self, t0, t1):
        if t0 < .05:
            self.A('tl.set("#tg", {opacity:1}, 0);')
        else:
            self.A(f'tl.to("#tg", {{opacity:1, duration:.2}}, {r3(t0)});')
        self.A(f'tl.to("#tg", {{opacity:0, duration:.25}}, {r3(t1 - .2)});')

    # ------------------------------------------------------------ one-word captions
    def captions(self, fix=None):
        X, E = self.X, self.E
        fix = fix or {}
        words = []
        for s in E.vo:
            for x in X.WORDS:
                if x["file"] == s["clip"] and s["src_in"] - .05 <= x["start"] < s["src_out"] - .05:
                    words.append((r3(s["out"] + x["start"] - s["src_in"]), fix.get(x["text"], x["text"]), X.end(s)))
        words.sort()
        for k, (t0, txt, se) in enumerate(words):
            nxt = words[k + 1][0] if k + 1 < len(words) else se
            t1 = max(min(nxt, t0 + .9, se), t0 + .18)
            if any(a - .05 <= t0 < b for a, b in X.quiet):
                continue
            for a, b in X.quiet:
                if t0 < a < t1:
                    t1 = a
            txt = txt.strip(".,?!")
            if not txt:
                continue
            i = self.uid("c")
            self.H(f'      <div id="{i}" class="c1">{txt}</div>')
            self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:.86}}, {{opacity:1, scale:1, duration:.07, ease:"power2.out"}}, {r3(t0 - .02)});')
            self.A(f'tl.set("#{i}", {{opacity:0}}, {r3(t1 - .02)});')

    # ------------------------------------------------------------ transitions
    def flash(self, t, d=.55):
        """yellow light-leak flash peaking at t (+ `flash` SFX)."""
        i = self.uid("fl")
        self.H(f'      <div id="{i}" class="fl3"></div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.15, x:-80}}, {{opacity:1, scale:1, x:0, duration:{r3(d * .35)}, ease:"power2.in"}}, {r3(t - d * .35)});')
        self.A(f'tl.to("#{i}", {{opacity:0, x:90, duration:{r3(d * .65)}, ease:"power2.out"}}, {r3(t + .04)});')
        self.E.fx("flash", t, .45)

    def wipe(self, sid, t, d=.45, rev=False):
        """brush/ink wipe: shot `sid` is revealed left->right with a ragged edge (rev: hidden right->left)."""
        ys = [0, 8, 17, 25, 33, 42, 50, 58, 67, 75, 83, 92, 100]
        jag = [0, 6, -4, 8, -2, 5, -6, 3, 7, -3, 4, -5, 0]

        def poly(x):
            pts = ["0% 0%"] + [f"{x + j}% {y}%" for y, j in zip(ys, jag)] + ["0% 100%"]
            return "polygon(" + ", ".join(pts) + ")"
        a, b = (poly(-12), poly(118)) if not rev else (poly(118), poly(-12))
        self.A(f'tl.fromTo("#{sid}", {{clipPath:"{a}"}}, {{clipPath:"{b}", duration:{d}, ease:"power2.inOut"}}, {r3(t)});')
        if not rev:
            self.A(f'tl.set("#{sid}", {{clipPath:"none"}}, {r3(t + d + .01)});')
        self.E.fx("whoosh-short", t, .3)

    def cut(self, src, t0, t1, ms=0.0, push=1.12, style="", sfx=True, wipe=False):
        """full-screen B-roll over the voice: quick in, slow push; `shutter` on the cut."""
        E = self.E
        sid = E.shot(t0, t1 - t0, src, ms, layer=1, style=style)
        if wipe:
            self.wipe(sid, t0)
            self.A(f'tl.fromTo("#{sid}", {{scale:1}}, {{scale:{push}, duration:{r3(t1 - t0)}, ease:"none"}}, {r3(t0)});')
        else:
            self.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.05}}, {{opacity:1, scale:1, duration:.12, ease:"power2.out"}}, {r3(t0)});')
            self.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .12)}, ease:"none"}}, {r3(t0 + .12)});')
            if sfx:
                E.fx("shutter", t0, .35)
        return sid

    # ------------------------------------------------------------ annotation: drawn yellow arrow with label
    def arrow(self, x1, y1, x2, y2, label, t, t1, both=False, lx=None, ly=None, rot=0):
        """yellow line drawn from (x1,y1) to (x2,y2) (stroke reveal), then arrow head(s) + label (`tap`)."""
        import math
        i = self.uid("ar")
        ln = math.hypot(x2 - x1, y2 - y1)

        def head(xa, ya, xb, yb):     # triangle at (xb, yb) pointing away from (xa, ya)
            ang = math.atan2(yb - ya, xb - xa); L, Wd = 46, 26
            bx, by = xb - L * math.cos(ang), yb - L * math.sin(ang)
            px, py = -math.sin(ang) * Wd, math.cos(ang) * Wd
            return f"M{xb:.0f},{yb:.0f} L{bx + px:.0f},{by + py:.0f} L{bx - px:.0f},{by - py:.0f} Z"
        heads = head(x1, y1, x2, y2) + (" " + head(x2, y2, x1, y1) if both else "")
        self.H(f'      <svg id="{i}" class="arw" viewBox="0 0 1080 1920" style="opacity:0;filter:drop-shadow(0 3px 6px rgba(0,0,0,.6))">'
               f'<line id="{i}l" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#FFC928" stroke-width="9" stroke-linecap="round" '
               f'stroke-dasharray="{ln:.0f}" stroke-dashoffset="{ln:.0f}"/><path id="{i}h" d="{heads}" fill="#FFC928" opacity="0"/></svg>')
        lx = (x1 + x2) / 2 if lx is None else lx
        ly = (y1 + y2) / 2 - 70 if ly is None else ly
        self.H(f'      <div id="{i}t" class="arl" style="left:{lx - 120:.0f}px;top:{ly:.0f}px;width:240px;text-align:center;transform:rotate({rot}deg)">{label}</div>')
        self.A(f'tl.set("#{i}", {{opacity:1}}, {r3(t)});')
        self.A(f'tl.to("#{i}l", {{strokeDashoffset:0, duration:.4, ease:"power2.out"}}, {r3(t)});')
        self.A(f'tl.to("#{i}h", {{opacity:1, duration:.08}}, {r3(t + .36)});')
        self.A(f'tl.fromTo("#{i}t", {{opacity:0, y:10}}, {{opacity:1, y:0, duration:.2}}, {r3(t + .3)});')
        self.A(f'tl.to("#{i}, #{i}t", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.X.quiet.append((r3(t), r3(t1)))
        self.E.fx("tap", t + .3, .3)

    # ------------------------------------------------------------ end: "Follow for more" + profile card
    def follow(self, t0, t1, avatar, name="Khalid Kacak", handle="@khalidkacak"):
        i = self.uid("fo")
        self.H(f'      <div id="{i}" class="fol"><span id="{i}a" class="h">Follow for more</span><span id="{i}b" class="h">{handle}</span>'
               f'<div id="{i}c" class="pcard"><div class="av"><img src="{avatar}"/></div><div><div class="nm">{name}</div>'
               f'<div class="hd">{handle}</div><div class="bt">Follow</div></div></div></div>')
        self.A(f'tl.fromTo("#{i}a", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:.22}}, {r3(t0)});')
        self.A(f'tl.fromTo("#{i}b", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:.22}}, {r3(t0 + .25)});')
        self.A(f'tl.fromTo("#{i}c", {{opacity:0, scale:.8, y:30}}, {{opacity:1, scale:1, y:0, duration:.35, ease:"back.out(1.7)"}}, {r3(t0 + .5)});')
        self.A(f'tl.to("#{i}c .bt", {{scale:1.08, duration:.3, yoyo:true, repeat:{max(1, int((t1 - t0 - 1.2) / .3))}, ease:"sine.inOut"}}, {r3(t0 + 1.0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        self.grad(t0 - .1, t1)
        self.X.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("tap", t0, .3)
        self.E.fx("tap", t0 + .25, .3)
        self.E.fx("shutter", t0 + .5, .4)
        self.E.fx("click-soft", t0 + 1.1, .45)
