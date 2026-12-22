"""Dark looks on top of the TOUR helpers for the Lipo-C FAKE videos ("buat versi macam suspense / marah", 2026-12-22).
  Dark(T, mood="suspense"|"marah")
    .grade(t0, t1)        vignette + tint layer over the footage (under titles); suspense = cold teal, marah = red
    .casefile(lines, t0, t1, top)   typewriter lines (Montserrat 700, wide tracking) + `tick` per character burst
    .evidence(n, label, t0, t1)     red "BUKTI #n" tag with a label, slams in (`stamp`)
    .stamp(text, t, t1, top)        huge rotated rubber stamp (red border + text), `stamp` + `boom`
    .glitch(t)            0.3 s RGB-split / scanline burst + `glitch`
    .shake(t, amp)        camera shake (xPercent/yPercent jitter of #cam, independent of the camera's x/y)
    .redflash(t)          red frame flash (marah)
    .heartbeat(t0, t1, bpm)   `heartbeat` SFX every beat + faint red pulse of the vignette
    .drone(total, gain)   synthesised dark drone bed (an SFX, not music: tools/sfx_dark.py)
"""
from expl import r3

CSS = """
  .dk-grade { position:absolute; inset:0; z-index:28; pointer-events:none; opacity:0; }
  .dk-grade.suspense { background:radial-gradient(120% 85% at 50% 42%, rgba(0,0,0,0) 38%, rgba(0,8,14,.72) 100%),
                        linear-gradient(180deg, rgba(10,30,40,.28), rgba(10,20,30,.28)); mix-blend-mode:normal; }
  .dk-grade.marah { background:radial-gradient(120% 85% at 50% 42%, rgba(0,0,0,0) 36%, rgba(40,0,0,.78) 100%),
                     linear-gradient(180deg, rgba(120,0,0,.16), rgba(60,0,0,.2)); }
  .dk-pulse { position:absolute; inset:0; z-index:28; pointer-events:none; opacity:0;
              background:radial-gradient(120% 85% at 50% 45%, rgba(0,0,0,0) 45%, rgba(170,0,0,.55) 100%); }
  .dk-tw { position:absolute; left:70px; right:70px; z-index:34; text-align:left; }
  .dk-tw .ln { display:block; font-family:Montserrat; font-weight:700; color:#E9ECEF; letter-spacing:.14em; font-size:44px;
               line-height:1.35; white-space:nowrap; text-shadow:0 2px 10px rgba(0,0,0,.8); }
  .dk-tw .ln.r { color:#FF3B3B; font-weight:800; font-size:64px; letter-spacing:.06em; }
  .dk-tw .ch { opacity:0; }
  .dk-ev { position:absolute; left:60px; z-index:34; opacity:0; display:flex; align-items:center; gap:18px; }
  .dk-ev .n { background:#E5383B; color:#fff; font-family:Montserrat; font-weight:900; font-size:44px; padding:10px 22px;
              letter-spacing:.06em; transform:rotate(-3deg); box-shadow:0 8px 24px rgba(0,0,0,.5); }
  .dk-ev .l { color:#fff; font-family:Montserrat; font-weight:800; font-size:44px; letter-spacing:.04em;
              text-shadow:0 3px 12px rgba(0,0,0,.8); }
  .dk-st { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:36; opacity:0;
           border:14px solid #E5383B; border-radius:22px; padding:6px 46px; color:#E5383B; font-family:Montserrat; font-weight:900;
           font-size:190px; letter-spacing:.08em; line-height:1.05; background:rgba(255,255,255,.06);
           text-shadow:0 0 1px #E5383B; box-shadow:0 0 0 4px rgba(229,56,59,.25) inset; }
  .dk-gl { position:absolute; inset:0; z-index:40; pointer-events:none; opacity:0;
           background:repeating-linear-gradient(0deg, rgba(255,255,255,.10) 0 2px, rgba(0,0,0,0) 2px 6px),
                      linear-gradient(90deg, rgba(255,0,60,.35), rgba(0,0,0,0) 30%, rgba(0,0,0,0) 70%, rgba(0,220,255,.35)); }
  .dk-gb { position:absolute; left:0; right:0; z-index:40; pointer-events:none; opacity:0; height:60px; background:rgba(255,255,255,.75);
           mix-blend-mode:difference; }
  .dk-rf { position:absolute; inset:0; z-index:39; pointer-events:none; opacity:0; background:#C00000; mix-blend-mode:multiply; }
"""


class Dark:
    def __init__(self, T, mood="suspense"):
        self.T, self.X, self.E = T, T.X, T.E
        self.A, self.H = T.A, T.H
        self.mood = mood
        self.n = 0
        self.E.css.append(CSS)
        self.H('      <div id="dkp" class="dk-pulse"></div>')

    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def grade(self, t0, t1, k=1.0):
        i = self.uid("dg")
        self.H(f'      <div id="{i}" class="dk-grade {self.mood}"></div>')
        if t0 < .05:
            self.A(f'tl.set("#{i}", {{opacity:{k}}}, 0);')
        else:
            self.A(f'tl.to("#{i}", {{opacity:{k}, duration:.4}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.4}}, {r3(t1 - .4)});')

    def casefile(self, lines, t0, t1, top=520, cps=22):
        """lines = [(text, red?)]: typed out one character at a time from t0."""
        i = self.uid("tw")
        html, t = [], t0
        for k, (txt, red) in enumerate(lines):
            chars = "".join(f'<span class="ch" id="{i}_{k}_{j}">{c if c != " " else "&nbsp;"}</span>' for j, c in enumerate(txt))
            html.append(f'<span class="ln{" r" if red else ""}">{chars}</span>')
            for j, c in enumerate(txt):
                tt = r3(t + j / cps)
                self.A(f'tl.set("#{i}_{k}_{j}", {{opacity:1}}, {tt});')
                if j % 3 == 0 and c != " ":
                    self.E.fx("tick", tt, .22)
            t += len(txt) / cps + .25
        self.H(f'      <div id="{i}" class="dk-tw" style="top:{top}px">{"".join(html)}</div>')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.X.quiet.append((r3(t0 - .05), r3(t1)))
        self.T.grad(t0 - .1, t1)
        return r3(t)

    def evidence(self, n, label, t0, t1, top=1500):
        i = self.uid("ev")
        self.H(f'      <div id="{i}" class="dk-ev" style="top:{top}px"><span class="n">BUKTI #{n}</span><span class="l">{label}</span></div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.6, x:-40}}, {{opacity:1, scale:1, x:0, duration:.18, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.E.fx("stamp", t0 + .05, .5)

    def stamp(self, text, t, t1, top=760, rot=-12):
        i = self.uid("st")
        self.H(f'      <div id="{i}" class="dk-st" style="top:{top}px">{text}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:2.6, rotation:{rot - 8}}}, {{opacity:.95, scale:1, rotation:{rot}, duration:.16, ease:"power4.in"}}, {r3(t - .16)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        self.E.fx("stamp", t, .7)
        self.E.fx("boom", t, .5)
        self.shake(t, 26)
        self.X.quiet.append((r3(t - .2), r3(t1)))

    def glitch(self, t, d=.3, sfx=True):
        i, j = self.uid("gl"), self.uid("gb")
        self.H(f'      <div id="{i}" class="dk-gl"></div><div id="{j}" class="dk-gb"></div>')
        steps = [(0, 1, 380), (.05, 0, 1220), (.09, .9, 760), (.15, 0, 140), (.19, .8, 1500), (.25, 0, 900)]
        for dt, op, y in steps:
            self.A(f'tl.set("#{i}", {{opacity:{op}, x:{(-1) ** int(dt * 100) * 14}}}, {r3(t + dt)});')
            self.A(f'tl.set("#{j}", {{opacity:{op}, top:{y}}}, {r3(t + dt)});')
        self.A(f'tl.set("#{i}", {{opacity:0}}, {r3(t + d)}); tl.set("#{j}", {{opacity:0}}, {r3(t + d)});')
        if sfx:
            self.E.fx("glitch", t, .38)

    def shake(self, t, amp=18, d=.35):
        n = 7
        for k in range(n):
            a = amp * (1 - k / n)
            self.A(f'tl.set("#cam", {{xPercent:{r3(a / 10.8 * (-1) ** k)}, yPercent:{r3(a * .6 / 19.2 * (-1) ** (k + 1))}}}, {r3(t + k * d / n)});')
        self.A(f'tl.set("#cam", {{xPercent:0, yPercent:0}}, {r3(t + d)});')

    def redflash(self, t, k=.55):
        i = self.uid("rf")
        self.H(f'      <div id="{i}" class="dk-rf"></div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:{k}}}, {{opacity:0, duration:.35, ease:"power2.out", immediateRender:false}}, {r3(t)});')

    def heartbeat(self, t0, t1, bpm=72, gain=.6):
        step = 60 / bpm
        t = t0
        while t < t1 - .2:
            self.E.fx("heartbeat", t, gain)
            self.A(f'tl.fromTo("#dkp", {{opacity:.85}}, {{opacity:0, duration:{r3(step * .8)}, ease:"power2.out", immediateRender:false}}, {r3(t + .04)});')
            t += step

    def drone(self, total, gain=.1):
        t = 0.0
        while t < total:
            self.E.fx("drone", t, gain)
            t += 148
