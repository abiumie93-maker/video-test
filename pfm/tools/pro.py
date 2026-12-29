"""PRO (perfumer) look, user 2026-12-29: "Buat lagi 2 video perfume gaya ni.. review letak macam berderet ke bawah..
gaya perfumer profesional". Works on top of Tour/Expl (X): same voice-led TOUR edit, flashes, one-word captions,
SFX (tap / shutter / flash), beg kuning + follow; only the graphic language changes:
  * Titles: small gold letter-spaced kicker between hairlines + big Playfair Display line (italic gold accent),
    gold hairline drawn under it. `P.title(kicker, [(html, t, size)], t1)`.
  * Dark "studio" stage (bottle photo fading to black, `P.stage`) under fragrance cards: spec sheet (`P.sheet`),
    notes pyramid (`P.pyramid`), main-accords bars (`P.accords`), performance meters (`P.perf`), scent timeline
    (`P.timeline`), verdict (`P.verdict`).
  * Buyer reviews STACKED in a column that grows and scrolls like a feed (`P.feed`), newest card lit, older dimmed.
"""
from PIL import Image
from expl import r3

GOLD = "#E6C77E"
CSS = """
  .pt { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:1010px; text-align:center; z-index:31; }
  .pt .pk { display:flex; align-items:center; justify-content:center; gap:20px; opacity:0; margin-bottom:10px; }
  .pt .pkt, .pc .pkt { font-family:Montserrat; font-weight:600; font-size:29px; letter-spacing:.32em; padding-left:.32em; color:#E6C77E;
             white-space:nowrap; text-shadow:0 2px 10px rgba(0,0,0,.6); }
  .pt .pln { width:64px; height:2px; background:#E6C77E; box-shadow:0 1px 6px rgba(0,0,0,.5); }
  .pt .pm { display:block; font-family:'Playfair Display'; font-weight:700; color:#fff; line-height:1.04; white-space:nowrap; opacity:0;
           text-shadow:0 3px 8px rgba(0,0,0,.45), 0 12px 34px rgba(0,0,0,.55); }
  .pt .pm i, .pc i { font-style:italic; font-weight:500; color:#EDCF8A; }
  .pt .pu { height:2px; width:0; margin:20px auto 0; background:linear-gradient(90deg, rgba(230,199,126,0), #E6C77E, rgba(230,199,126,0)); }
  .pc { position:absolute; left:64px; right:64px; z-index:31; opacity:0; border-radius:10px; padding:44px 52px;
        background:linear-gradient(180deg, rgba(20,19,18,.9), rgba(10,10,11,.92)); border:1.5px solid rgba(230,199,126,.5);
        box-shadow:0 30px 80px rgba(0,0,0,.6), inset 0 1px 0 rgba(255,255,255,.06); }
  .pc .phd { display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; }
  .pc .phd .pno { font-family:'Playfair Display'; font-style:italic; font-size:30px; color:#8d8a84; }
  .pc .pr { display:flex; justify-content:space-between; align-items:baseline; gap:30px; padding:22px 0 20px; opacity:0;
           border-top:1px solid rgba(230,199,126,.24); }
  .pc .pl { font-family:Montserrat; font-weight:600; font-size:25px; letter-spacing:.22em; color:#9b988f; white-space:nowrap; }
  .pc .pv { font-family:'Playfair Display'; font-weight:600; font-size:52px; color:#fff; text-align:right; line-height:1.1; }
  .pc .pbar { height:12px; border-radius:6px; background:rgba(255,255,255,.1); margin:6px 0 4px; overflow:hidden; opacity:0; }
  .pc .pbar b { display:block; height:100%; width:0; border-radius:6px; background:linear-gradient(90deg, #a8843f, #E6C77E 70%, #fff3cf); }
  .pc .pac { height:76px; border-radius:8px; margin:16px 0 0; width:0; display:flex; align-items:center; padding-left:30px; overflow:hidden;
            font-family:Montserrat; font-weight:700; font-size:30px; letter-spacing:.16em; color:#111; white-space:nowrap; }
  .pc .pck { display:flex; align-items:center; gap:26px; padding:18px 0; opacity:0; font-family:'Playfair Display'; font-weight:600;
            font-size:50px; color:#fff; border-top:1px solid rgba(230,199,126,.2); }
  .pc .pck s { text-decoration:none; flex:none; width:60px; height:60px; border-radius:50%; border:2px solid #E6C77E; color:#E6C77E;
              display:flex; align-items:center; justify-content:center; font-family:Montserrat; font-weight:800; font-size:32px; }
  .pc .pbig { font-family:'Playfair Display'; font-weight:700; font-size:76px; line-height:1.05; color:#fff; margin:8px 0 18px; opacity:0; }
  .pc .plab { position:absolute; opacity:0; }
  .pc .plab .pkt { font-size:24px; letter-spacing:.26em; color:#9b988f; }
  .pc .plab .pnt { font-family:'Playfair Display'; font-weight:600; font-size:56px; color:#fff; line-height:1.08; margin-top:6px; }
  .pc .plab .pnt i { color:#EDCF8A; }
  .pc svg { position:absolute; left:0; top:0; overflow:visible; }
  .pc .pst { display:flex; align-items:center; gap:34px; opacity:0; }
  .pc .pst .pbn { font-family:'Playfair Display'; font-weight:700; font-size:170px; line-height:.9; color:#fff; }
  .pc .pst .pstar { font-size:46px; letter-spacing:.12em; color:#E6C77E; }
  .pc .pst .psub { font-family:Montserrat; font-weight:600; font-size:30px; letter-spacing:.2em; color:#9b988f; margin-top:10px; }
  .pc .pchips { display:flex; flex-wrap:wrap; gap:16px; margin-top:30px; }
  .pc .pchip { opacity:0; padding:14px 26px; border-radius:40px; border:1.5px solid rgba(230,199,126,.6); font-family:'Playfair Display';
               font-style:italic; font-size:36px; color:#EDCF8A; background:rgba(230,199,126,.08); }
  .pc .pgr { display:grid; grid-template-columns:1fr 1fr; gap:22px; margin-top:8px; }
  .pc .ptile { opacity:0; border:1.5px solid rgba(230,199,126,.45); border-radius:10px; padding:30px 30px 26px; min-height:190px;
               background:linear-gradient(160deg, rgba(230,199,126,.1), rgba(230,199,126,0) 60%); }
  .pc .ptile .pti { font-family:'Playfair Display'; font-style:italic; font-size:30px; color:#8d8a84; }
  .pc .ptile .ptt { font-family:'Playfair Display'; font-weight:700; font-size:56px; color:#fff; line-height:1.05; margin-top:10px; }
  .pc .ptile .pts { font-family:Montserrat; font-weight:500; font-size:27px; color:#b9b5aa; margin-top:10px; line-height:1.25; }
  .pf { position:absolute; left:70px; right:70px; z-index:31; overflow:hidden; opacity:0;
        -webkit-mask-image:linear-gradient(180deg, transparent 0, #000 40px, #000 calc(100% - 90px), transparent 100%);
                mask-image:linear-gradient(180deg, transparent 0, #000 40px, #000 calc(100% - 90px), transparent 100%); }
  .pf .pin { position:absolute; left:0; right:0; top:40px; }
  .pf img { display:block; width:100%; border-radius:18px; margin-bottom:26px; opacity:0; border:2px solid rgba(230,199,126,.25);
            box-shadow:0 20px 50px rgba(0,0,0,.55); }
"""


class Pro:
    def __init__(self, T):
        self.T, self.X, self.E = T, T.X, T.E
        self.A, self.H = T.A, T.H
        self.E.css.append(CSS)

    def _q(self, t0, t1):
        self.X.quiet.append((r3(t0 - .05), r3(t1)))

    def _out(self, i, t1, d=.25):
        self.A(f'tl.to("#{i}", {{opacity:0, y:-12, duration:{d}}}, {r3(t1 - d)});')

    # ------------------------------------------------------------ title: gold kicker + Playfair line(s)
    def title(self, kicker, mains, t1, top=180, kt=None):
        """kicker = text (appears at kt or the first main's time); mains = [(html, t, size)]; t < .05 = on frame 0."""
        i = self.T.uid("pt")
        kt = mains[0][1] if kt is None else kt
        ms = "".join(f'<span id="{i}_{k}" class="pm" style="font-size:{m[2]}px">{m[0]}</span>' for k, m in enumerate(mains))
        self.H(f'      <div id="{i}" class="pt" style="top:{top}px"><div id="{i}k" class="pk"><span class="pln"></span>'
               f'<span class="pkt">{kicker}</span><span class="pln"></span></div>{ms}<div id="{i}u" class="pu"></div></div>')
        if kt < .05:
            self.A(f'tl.set("#{i}k", {{opacity:1}}, 0);')
        else:
            self.A(f'tl.fromTo("#{i}k", {{opacity:0, y:10}}, {{opacity:1, y:0, duration:.25, ease:"power2.out"}}, {r3(kt)});')
            self.E.fx("tap", kt, .3)
        for k, (_, t, _s) in enumerate(mains):
            if t < .05:
                self.A(f'tl.set("#{i}_{k}", {{opacity:1}}, 0);')
            else:
                self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, y:28, scaleX:1.08, filter:"blur(7px)"}}, '
                       f'{{opacity:1, y:0, scaleX:1, filter:"blur(0px)", duration:.45, ease:"power3.out"}}, {r3(t)});')
                self.E.fx("shutter" if k == 0 else "tap", t, .4)
        tu = mains[-1][1]
        if tu < .05:
            self.A(f'tl.set("#{i}u", {{width:560}}, 0);')
        else:
            self.A(f'tl.to("#{i}u", {{width:560, duration:.5, ease:"power2.out"}}, {r3(tu + .2)});')
        self._out(i, t1)
        t0 = min([kt] + [m[1] for m in mains])
        self.T.grad(t0 - .1, t1)
        self._q(t0, t1)

    # ------------------------------------------------------------ dark studio stage (photo -> black)
    def stage(self, img, t0, t1, push=1.06, style=""):
        sid = self.E.shot(r3(t0), r3(t1 - t0), img, 0, kind="img", layer=1, style=style)
        self.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.04}}, {{opacity:1, scale:1, duration:.25, ease:"power2.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .25)}, ease:"none"}}, {r3(t0 + .25)});')
        self.E.fx("shutter", t0, .35)
        self._q(t0, t1)
        return sid

    def _card(self, inner, t0, t1, top, kicker, no="", h=None):
        i = self.T.uid("pc")
        hh = f"height:{h}px;" if h else ""
        self.H(f'      <div id="{i}" class="pc" style="top:{top}px;{hh}"><div class="phd"><span class="pkt" style="padding-left:0">{kicker}</span>'
               f'<span class="pno">{no}</span></div>{inner}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:50, scale:.97}}, {{opacity:1, y:0, scale:1, duration:.45, ease:"power3.out"}}, {r3(t0)});')
        self._out(i, t1)
        self.E.fx("pop", t0 + .05, .3)
        self._q(t0, t1)
        return i

    def _rows_in(self, i, times, sel="r"):
        for k, t in enumerate(times):
            self.A(f'tl.fromTo("#{i}{sel}{k}", {{opacity:0, x:-24}}, {{opacity:1, x:0, duration:.3, ease:"power2.out"}}, {r3(t)});')
            self.E.fx("tap", t, .3)

    # ------------------------------------------------------------ spec sheet: label / value rows
    def sheet(self, t0, t1, kicker, rows, top=720, no=""):
        """rows = [(LABEL, value_html, t)]"""
        inner = "".join(f'<div id="{{ID}}r{k}" class="pr"><span class="pl">{l}</span><span class="pv">{v}</span></div>'
                        for k, (l, v, _) in enumerate(rows))
        c = self._card(inner, t0, t1, top, kicker, no)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        self._rows_in(c, [r[2] for r in rows])
        return c

    # ------------------------------------------------------------ performance: label / value + gold meter
    def perf(self, t0, t1, rows, top=700, kicker="PERFORMANCE", no=""):
        """rows = [(LABEL, value_html, frac or None, t)]"""
        inner = ""
        for k, (l, v, f, _) in enumerate(rows):
            bar = f'<div class="pbar" id="{{ID}}b{k}"><b id="{{ID}}f{k}"></b></div>' if f is not None else ""
            inner += f'<div id="{{ID}}r{k}" class="pr" style="flex-wrap:wrap"><span class="pl">{l}</span><span class="pv">{v}</span></div>{bar}'
        c = self._card(inner, t0, t1, top, kicker, no)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        self._rows_in(c, [r[3] for r in rows])
        for k, (_, _, f, t) in enumerate(rows):
            if f is not None:
                self.A(f'tl.set("#{c}b{k}", {{opacity:1}}, {r3(t + .1)});')
                self.A(f'tl.to("#{c}f{k}", {{width:"{f * 100:.0f}%", duration:.8, ease:"power2.out"}}, {r3(t + .15)});')
        return c

    # ------------------------------------------------------------ main accords: coloured bars growing
    def accords(self, t0, t1, items, top=700, kicker="MAIN ACCORDS", no=""):
        """items = [(NAME, frac, colour, t)]"""
        inner = "".join(f'<div id="{{ID}}a{k}" class="pac" style="background:{col}">{n}</div>' for k, (n, f, col, _) in enumerate(items))
        c = self._card(inner, t0, t1, top, kicker, no)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        for k, (_, f, _c, t) in enumerate(items):
            self.A(f'tl.to("#{c}a{k}", {{width:"{f * 100:.0f}%", duration:.6, ease:"power3.out"}}, {r3(t)});')
            self.E.fx("tap", t, .3)
        return c

    # ------------------------------------------------------------ verdict: big line + gold check rows
    def verdict(self, t0, t1, big, checks, top=720, kicker="VERDICT", no=""):
        """big = (html, t); checks = [(html, t)]"""
        inner = f'<div id="{{ID}}g" class="pbig">{big[0]}</div>' + "".join(
            f'<div id="{{ID}}r{k}" class="pck"><s>&#10003;</s>{h}</div>' for k, (h, _) in enumerate(checks))
        c = self._card(inner, t0, t1, top, kicker, no)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        self.A(f'tl.fromTo("#{c}g", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, {r3(big[1])});')
        self.E.fx("shutter", big[1], .35)
        self._rows_in(c, [t for _, t in checks])
        return c

    # ------------------------------------------------------------ notes pyramid (2 tiers) + character line
    def pyramid(self, t0, t1, tiers, footer=None, top=640, kicker="NOTES PYRAMID", no=""):
        """tiers = [(LABEL, notes_html, t)] top -> base; footer = (LABEL, html, t)."""
        W, H = 952, 900
        ax, ay, by, hb = 230, 150, 640, 190          # apex, base y, half base
        n = len(tiers)
        ys = [ay + (by - ay) * k / n for k in range(n + 1)]
        ys[1:-1] = [ay + (by - ay) * (.42 if n == 2 else k / n) for k in range(1, n)]
        hx = lambda y: hb * (y - ay) / (by - ay)
        cols = ["#EDCF8A", "#8a6a45", "#5a4632"]
        svg, labs = "", ""
        for k, (lab, notes, _) in enumerate(tiers):
            y0, y1 = ys[k] + (8 if k else 0), ys[k + 1]
            pts = f"{ax - hx(y0):.0f},{y0:.0f} {ax + hx(y0):.0f},{y0:.0f} {ax + hx(y1):.0f},{y1:.0f} {ax - hx(y1):.0f},{y1:.0f}"
            svg += (f'<polygon id="{{ID}}p{k}" points="{pts}" fill="{cols[k]}" opacity="0" stroke="#E6C77E" stroke-width="2"/>')
            ym = (y0 + y1) / 2
            svg += (f'<line id="{{ID}}l{k}" x1="{ax + hx(ym) + 14:.0f}" y1="{ym:.0f}" x2="470" y2="{ym:.0f}" stroke="#E6C77E" '
                    f'stroke-width="2" stroke-dasharray="6 8" opacity="0"/>')
            labs += (f'<div id="{{ID}}t{k}" class="plab" style="left:{490 + 52}px;top:{ym - 56:.0f}px;width:400px">'
                     f'<span class="pkt">{lab}</span><div class="pnt">{notes}</div></div>')
        foot = ""
        if footer:
            foot = (f'<div id="{{ID}}ft" class="plab" style="left:52px;right:52px;top:{by + 70}px;text-align:center;'
                    f'border-top:1px solid rgba(230,199,126,.3);padding-top:34px"><span class="pkt">{footer[0]}</span>'
                    f'<div class="pnt" style="font-size:54px"><i>{footer[1]}</i></div></div>')
        inner = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="left:52px">{svg}</svg>{labs}{foot}'
        c = self._card(inner, t0, t1, top, kicker, no, h=H)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        for k, (_, _, t) in enumerate(tiers):
            self.A(f'tl.fromTo("#{c}p{k}", {{opacity:0, scale:.85, transformOrigin:"50% 100%"}}, {{opacity:.95, scale:1, duration:.4, ease:"back.out(1.6)"}}, {r3(t)});')
            self.A(f'tl.to("#{c}l{k}", {{opacity:1, duration:.25}}, {r3(t + .2)});')
            self.A(f'tl.fromTo("#{c}t{k}", {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:.35, ease:"power2.out"}}, {r3(t + .25)});')
            self.E.fx("tap", t, .3)
        if footer:
            self.A(f'tl.fromTo("#{c}ft", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.35}}, {r3(footer[2])});')
            self.E.fx("tap", footer[2], .3)
        return c

    # ------------------------------------------------------------ scent timeline: gold line growing through stops
    def timeline(self, t0, t1, stops, top=700, kicker="SCENT JOURNEY", no=""):
        """stops = [(TIME_LABEL, notes_html, sub, t)]"""
        step, H = 215, 150 + 215 * len(stops)
        x = 60
        labs, dots = "", ""
        for k, (tl_, notes, sub, _) in enumerate(stops):
            y = 40 + k * step
            dots += f'<circle id="{{ID}}d{k}" cx="{x}" cy="{y + 30}" r="16" fill="#E6C77E" stroke="#1a1916" stroke-width="5" opacity="0"/>'
            labs += (f'<div id="{{ID}}t{k}" class="plab" style="left:{52 + x + 56}px;top:{y + 64}px;right:40px"><span class="pkt" style="color:#E6C77E">{tl_}</span>'
                     f'<div class="pnt">{notes}</div><div style="font-family:Montserrat;font-weight:500;font-size:30px;color:#9b988f;margin-top:4px">{sub}</div></div>')
        ln = (len(stops) - 1) * step
        svg = (f'<svg width="200" height="{H}" style="left:52px;top:64px"><line x1="{x}" y1="70" x2="{x}" y2="{70 + ln}" stroke="rgba(230,199,126,.22)" stroke-width="4"/>'
               f'<line id="{{ID}}ln" x1="{x}" y1="70" x2="{x}" y2="{70 + ln}" stroke="#E6C77E" stroke-width="4" stroke-dasharray="{ln}" stroke-dashoffset="{ln}"/>{dots}</svg>')
        c = self._card(svg + labs, t0, t1, top, kicker, no, h=H)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        for k, (_, _, _, t) in enumerate(stops):
            if k:
                self.A(f'tl.to("#{c}ln", {{strokeDashoffset:{ln - k * step}, duration:.45, ease:"power2.inOut"}}, {r3(t - .35)});')
            self.A(f'tl.fromTo("#{c}d{k}", {{opacity:0, scale:0, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2.5)"}}, {r3(t)});')
            self.A(f'tl.fromTo("#{c}t{k}", {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:.35, ease:"power2.out"}}, {r3(t + .05)});')
            self.E.fx("tap", t, .3)
        return c

    # ------------------------------------------------------------ rating: big number + stars + quote chips
    def stat(self, t0, t1, big, sub, chips, top=460, kicker="RATING PEMBELI", no=""):
        """big = (text, t); chips = [(html, t)]"""
        inner = (f'<div id="{{ID}}s" class="pst"><span class="pbn">{big[0]}</span><div><div class="pstar">&#9733;&#9733;&#9733;&#9733;&#9733;</div>'
                 f'<div class="psub">{sub}</div></div></div><div class="pchips">'
                 + "".join(f'<span id="{{ID}}c{k}" class="pchip">{h}</span>' for k, (h, _) in enumerate(chips)) + '</div>')
        c = self._card(inner, t0, t1, top, kicker, no)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        self.A(f'tl.fromTo("#{c}s", {{opacity:0, scale:.9}}, {{opacity:1, scale:1, duration:.45, ease:"back.out(1.6)"}}, {r3(big[1])});')
        self.E.fx("shutter", big[1], .35)
        for k, (_, t) in enumerate(chips):
            self.A(f'tl.fromTo("#{c}c{k}", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.3, ease:"power2.out"}}, {r3(t)});')
            self.E.fx("tap", t, .3)
        return c

    # ------------------------------------------------------------ 2-column tiles (occasions etc.)
    def grid(self, t0, t1, tiles, top=640, kicker="SESUAI UNTUK", no=""):
        """tiles = [(title_html, sub, t)]"""
        inner = '<div class="pgr">' + "".join(
            f'<div id="{{ID}}g{k}" class="ptile"><div class="pti">{k + 1:02d}</div><div class="ptt">{h}</div><div class="pts">{sb}</div></div>'
            for k, (h, sb, _) in enumerate(tiles)) + '</div>'
        c = self._card(inner, t0, t1, top, kicker, no)
        self.X.HTML[-1] = self.X.HTML[-1].replace("{ID}", c)
        for k, (_, _, t) in enumerate(tiles):
            self.A(f'tl.fromTo("#{c}g{k}", {{opacity:0, y:24, scale:.94}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(1.5)"}}, {r3(t)});')
            self.E.fx("tap", t, .3)
        return c

    # ------------------------------------------------------------ reviews stacked in a scrolling column
    def feed(self, t0, t1, imgs, top=560, bottom=1800, times=None):
        """imgs = review card images (same width); each slides in under the last, the column scrolls up to keep the
        newest in view; newest lit, older dimmed. times default: spread over t0+.25 .. t1-1.0."""
        i = self.T.uid("pf")
        Wd = 1080 - 140
        hs = []
        for p in imgs:
            w, h = Image.open(p).size
            hs.append(h * Wd / w)
        Hv = bottom - top
        n = len(imgs)
        if times is None:
            span = max(t1 - 1.0 - (t0 + .25), .5)
            times = [t0 + .25 + span * k / max(n - 1, 1) for k in range(n)]
        cards = "".join(f'<img id="{i}c{k}" src="{p}"/>' for k, p in enumerate(imgs))
        self.H(f'      <div id="{i}" class="pf" style="top:{top}px;height:{Hv}px"><div id="{i}in" class="pin">{cards}</div></div>')
        self.A(f'tl.set("#{i}", {{opacity:1}}, {r3(t0)});')
        y = 40
        for k, t in enumerate(times):
            bot = y + hs[k] + 26
            off = max(0, bot - (Hv - 70))
            if off:
                self.A(f'tl.to("#{i}in", {{y:{-off:.0f}, duration:.55, ease:"power3.inOut"}}, {r3(t)});')
            self.A(f'tl.fromTo("#{i}c{k}", {{opacity:0, y:90, scale:.95}}, {{opacity:1, y:0, scale:1, duration:.5, ease:"power3.out"}}, {r3(t + .05)});')
            if k:
                self.A(f'tl.to("#{i}c{k - 1}", {{opacity:.45, duration:.4}}, {r3(t + .1)});')
            self.E.fx("pop" if k == 0 else "tap", t + .08, .3)
            y = bot
        self._out(i, t1)
        self._q(t0, t1)
        return i
