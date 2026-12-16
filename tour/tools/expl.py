"""Explainer format helpers (user's reference clip "Apa yang sebenarnya jadi alasan penurunan rupiah dan IHSG...", 2026-12-10).

Look of the reference, rebuilt for Hyperframes:
  * Talking head the whole way, pauses cut out (jump cuts), each jump cut re-framed 1.0 / 1.07, small punch on key lines.
  * B-roll is NOT full screen: it fills the TOP of the frame BEHIND the speaker (person cutout on top, tools/cutout.py),
    fading out downward into the real background. Screenshots / photos sit there as a white card.
  * Captions: small (54px) sentence-case chunks of 1-3 words, Montserrat 700 white, soft shadow, chest height (y~1130).
  * Key lines: mixed type, words landing on the voice: Playfair Display italic (serif) + Montserrat 800 (sans),
    accent gold #F7C948 or red #E5484D (".sr", ".sn", ".gd", ".rd").
  * Sections: whole frame blurs, big serif "1)" + italic line (red/gold), then B-roll comes in.
  * Light-leak flash (orange) as the transition out of the hook.
  * End: "comment down below" style line, then FOLLOW @khalidkacak (user: keep the follow at the end).
Usage: see tools/gen.py.
"""
import os, subprocess, sys
from common import W, H

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def r3(x):
    return round(x + 0.0, 3)


CSS = """
  @font-face { font-family:'Playfair Display'; font-weight:400 900; src:url('assets/fonts/playfair-display.woff2') format('woff2'); }
  @font-face { font-family:'Playfair Display'; font-style:italic; font-weight:400 900; src:url('assets/fonts/playfair-display-italic.woff2') format('woff2'); }
  .cap { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:900px; top:1130px; text-align:center;
         font-family:Montserrat; font-weight:700; font-size:54px; letter-spacing:-.01em; color:#fff; opacity:0; z-index:30;
         text-shadow:0 2px 3px rgba(0,0,0,.35), 0 4px 18px rgba(0,0,0,.55); white-space:nowrap; }
  .ttl { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; text-align:center; z-index:31; }
  .ttl .l { display:block; white-space:nowrap; line-height:.86; }
  .ttl .p + .p { margin-left:.24em; }
  .ttl .p { display:inline-block; opacity:0; text-shadow:0 3px 6px rgba(0,0,0,.25), 0 8px 30px rgba(0,0,0,.45); }
  .sr { font-family:'Playfair Display'; font-style:italic; font-weight:500; color:#fff; letter-spacing:-.01em; }
  .sn { font-family:Montserrat; font-weight:800; color:#fff; letter-spacing:-.03em; }
  .gd { color:#F7C948 !important; }
  .rd { color:#E5484D !important; }
  .sec { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1000px; text-align:center; z-index:31; }
  .sec .n { display:block; font-family:'Playfair Display'; font-weight:700; font-size:170px; line-height:.9; color:#fff; opacity:0;
            text-shadow:0 6px 30px rgba(0,0,0,.45); }
  .sec .t { display:block; margin-top:14px; font-family:'Playfair Display'; font-style:italic; font-weight:500; font-size:92px; line-height:.92;
            color:#F7C948; opacity:0; white-space:nowrap; text-shadow:0 4px 24px rgba(0,0,0,.5); }
  .sec .t.rd { color:#E5484D; }
  .leak { position:absolute; inset:-10%; z-index:40; opacity:0; mix-blend-mode:screen; pointer-events:none;
          background:radial-gradient(60% 45% at 30% 40%, rgba(255,150,40,.95), rgba(255,90,20,.55) 45%, rgba(255,60,0,0) 75%),
                     radial-gradient(50% 40% at 75% 65%, rgba(255,210,90,.9), rgba(255,140,40,.4) 50%, rgba(255,120,0,0) 80%); }
  .brl { -webkit-mask-image:linear-gradient(180deg,#000 0%,#000 58%,transparent 100%);
         mask-image:linear-gradient(180deg,#000 0%,#000 58%,transparent 100%); }
  .bcard { border-radius:14px; border:8px solid #fff; box-shadow:0 0 0 5px #5BE37D, 0 24px 60px rgba(0,0,0,.5); }
  .endf { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:960px; text-align:center; z-index:32; }
  .endf .p { display:block; opacity:0; white-space:nowrap; text-shadow:0 4px 26px rgba(0,0,0,.55); }
  .fpill { display:inline-flex !important; align-items:center; gap:18px; margin-top:34px; padding:12px 30px 12px 12px; border-radius:999px;
           background:rgba(255,255,255,.16); backdrop-filter:blur(14px); border:2px solid rgba(255,255,255,.45); }
  .fpill i { font-style:normal; width:78px; height:78px; border-radius:50%; background:#FE2C55; color:#fff; display:flex;
             align-items:center; justify-content:center; font-family:Montserrat; font-weight:800; font-size:56px; line-height:1; }
  .fpill b { font-family:Montserrat; font-weight:800; font-size:44px; color:#fff; letter-spacing:-.01em; }
  #dim { position:absolute; inset:0; background:rgba(0,0,0,.42); opacity:0; z-index:25; }
  .shop { position:absolute; left:0; right:0; margin:0 auto; width:900px; top:880px; z-index:33; opacity:0; display:flex; align-items:center;
          gap:30px; padding:24px; border-radius:40px; background:rgba(255,255,255,.9); box-shadow:0 30px 70px rgba(0,0,0,.45); }
  .shop .im { width:250px; height:250px; border-radius:28px; overflow:hidden; flex:none; background:#fff; }
  .shop .im img { width:100%; height:100%; object-fit:cover; }
  .shop .nm { font-family:Montserrat; font-weight:800; font-size:66px; letter-spacing:-.02em; color:#15161c; line-height:1; }
  .shop .nm i { font-family:'Playfair Display'; font-style:italic; font-weight:500; color:#9b2fae; }
  .shop .sb { font-family:Montserrat; font-weight:600; font-size:32px; color:#4a4d57; margin-top:10px; line-height:1.2; }
  .shop .ch { display:inline-block; margin-top:16px; padding:8px 20px; border-radius:999px; background:#F7C948; color:#1a1406;
              font-family:Montserrat; font-weight:800; font-size:28px; }
  .bagb { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1250px; z-index:33; opacity:0; display:flex; align-items:center;
          gap:22px; padding:16px 44px 18px 18px; border-radius:999px; background:#FFC928; box-shadow:0 0 40px rgba(255,201,40,.6), 0 16px 36px rgba(0,0,0,.45); }
  .bagb .bag { width:96px; height:96px; border-radius:50%; background:#fff; display:flex; align-items:center; justify-content:center; }
  .bagb .t { font-family:Montserrat; font-weight:900; font-size:56px; color:#111; letter-spacing:-.01em; }
  .bagar { position:absolute; left:0; right:0; top:1400px; text-align:center; font-family:Montserrat; font-weight:900; font-size:100px;
           color:#FFC928; opacity:0; z-index:33; text-shadow:0 4px 14px rgba(0,0,0,.6); }
"""


BAG_SVG = ('<svg width="58" height="56" viewBox="0 0 74 70"><path d="M6 22 H68 L60 64 H14 Z" fill="#1a1406"/>'
           '<path d="M22 24 C 22 2, 52 2, 52 24" fill="none" stroke="#1a1406" stroke-width="7"/></svg>')


class Expl:
    def __init__(self, E, words, talk, text_top=1000, root=None):
        """text_top: top of key lines/sections (chest, below the chin); captions sit 130px lower."""
        self.E, self.WORDS, self.talk = E, words, talk
        self.top = text_top
        self.root = root or ROOT
        self.HTML, self.A = E.html, E.js.append
        self.quiet = []         # windows without captions (titles / sections / end)
        self.cap_fix = {}
        self.cut_req = []       # (clip, src_a, src_b) for tools/cutout.py
        self.n = 0
        E.css.append(CSS + f"  .cap {{ top:{text_top + 130}px; }}\n  .sec {{ top:{text_top - 40}px; }}\n")
        self.HTML.append('      <div id="dim"></div>')

    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def w(self, seg, text, near=None):
        return self.E.w(text, near, seg["name"])

    def end(self, seg):
        return r3(seg["out"] + seg["dur"])

    # ------------------------------------------------------------ captions (1-3 word chunks)
    def captions(self, max_words=3, max_chars=17):
        E, chunks = self.E, []
        for s in E.vo:
            ws = [x for x in self.WORDS if x["file"] == s["clip"] and s["src_in"] - .05 <= x["start"] < s["src_out"] - .05]
            cur = []
            for x in ws:
                t = r3(s["out"] + x["start"] - s["src_in"])
                txt = self.cap_fix.get(x["text"], x["text"])
                if cur and (len(cur) >= max_words or len(" ".join(c[1] for c in cur) + " " + txt) > max_chars
                            or cur[-1][1].endswith((".", ",", "?", "!"))):
                    chunks.append((cur[0][0], " ".join(c[1] for c in cur), self.end(s)))
                    cur = []
                cur.append((t, txt))
            if cur:
                chunks.append((cur[0][0], " ".join(c[1] for c in cur), self.end(s)))
        chunks.sort()
        for k, (t0, txt, se) in enumerate(chunks):
            nxt = chunks[k + 1][0] if k + 1 < len(chunks) else se
            t1 = max(min(nxt, t0 + 1.4, se), t0 + .25)
            if any(a - .05 <= t0 < b for a, b in self.quiet):
                continue
            for a, b in self.quiet:   # stop before a title starts
                if t0 < a < t1:
                    t1 = a
            shown = txt.rstrip(".,")
            i = self.uid("cp")
            self.HTML.append(f'      <div id="{i}" class="cap">{shown}</div>')
            self.A(f'tl.fromTo("#{i}", {{opacity:0, y:10}}, {{opacity:1, y:0, duration:.08, ease:"power2.out"}}, {r3(t0 - .03)});')
            self.A(f'tl.set("#{i}", {{opacity:0}}, {r3(t1 - .02)});')

    # ------------------------------------------------------------ mixed-type key line
    def title(self, lines, t0, t1, top=None, punch=True, sfx=None):
        """lines = [[(text, "sr|sn [gd|rd]", size, t), ...], ...]: each part lands at its own time t (voice)."""
        i = self.uid("tt")
        top = self.top if top is None else top
        rows = []
        for r, parts in enumerate(lines):
            ps = []
            for k, (txt, cls, size, t) in enumerate(parts):
                ps.append(f'<span id="{i}_{r}_{k}" class="p {cls}" style="font-size:{size}px">{txt}</span>')
                self.A(f'tl.fromTo("#{i}_{r}_{k}", {{opacity:0, y:26, filter:"blur(10px)"}}, '
                       f'{{opacity:1, y:0, filter:"blur(0px)", duration:.28, ease:"power3.out"}}, {r3(t - .04)});')
            rows.append(f'<span class="l">{" ".join(ps)}</span>')
        self.HTML.append(f'      <div id="{i}" class="ttl" style="top:{top}px">{"".join(rows)}</div>')
        self.A(f'tl.to("#{i}", {{opacity:0, y:-10, duration:.2, ease:"power2.in"}}, {r3(t1 - .2)});')
        self.quiet.append((r3(t0 - .05), r3(t1)))
        if punch:
            self.punch(t0)
        if sfx:
            self.E.fx(sfx, t0, .25)

    # ------------------------------------------------------------ numbered section ("1) Faktor Amerika")
    def section(self, num, lines, t0, t1, color="gd", blur=True, top=None):
        i = self.uid("sc")
        st = f' style="top:{top}px"' if top is not None else ""
        ls = "".join(f'<span id="{i}_{k}" class="t {color}">{txt}</span>' for k, (txt, _) in enumerate(lines))
        self.HTML.append(f'      <div id="{i}" class="sec"{st}><span id="{i}_n" class="n">{num if isinstance(num, str) else f"{num})"}</span>{ls}</div>')
        if blur:
            self.A(f'tl.to("#cam", {{filter:"blur(18px) brightness(.85)", duration:.16, ease:"power2.out"}}, {r3(t0 - .1)});')
            self.A(f'tl.to("#cam", {{filter:"blur(0px) brightness(1)", duration:.55, ease:"power2.inOut"}}, {r3(t0 + .45)});')
        self.A(f'tl.fromTo("#{i}_n", {{opacity:0, scale:1.4, filter:"blur(12px)"}}, '
               f'{{opacity:1, scale:1, filter:"blur(0px)", duration:.32, ease:"power3.out"}}, {r3(t0)});')
        for k, (txt, t) in enumerate(lines):
            self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, y:24, filter:"blur(10px)"}}, '
                   f'{{opacity:1, y:0, filter:"blur(0px)", duration:.3, ease:"power3.out"}}, {r3(t - .04)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.22}}, {r3(t1 - .22)});')
        self.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("whoosh", t0, .35)

    def leak(self, t, d=.7):
        i = self.uid("lk")
        self.HTML.append(f'      <div id="{i}" class="leak"></div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, x:-120}}, {{opacity:.95, x:0, duration:{d * .4:.2f}, ease:"power2.out"}}, {r3(t - d * .4)});')
        self.A(f'tl.to("#{i}", {{opacity:0, x:120, duration:{d * .6:.2f}, ease:"power2.in"}}, {r3(t)});')
        self.E.fx("whoosh-short", t - .1, .3)

    # ------------------------------------------------------------ B-roll behind the speaker
    def behind(self, src, t0, t1, kind="video", ms=0.0, height=900, card=False, push=1.08, fade=.3):
        """src fills the top `height` px behind the speaker (cutout on top). card=True: white card (screenshot/photo)."""
        E = self.E
        if card:
            st = (f"left:90px; top:70px; width:900px; height:{height - 240}px; object-fit:cover;")
            sid = E.shot(t0, t1 - t0, src, ms, kind=kind, cls="bcard", style=st, layer=1)
        else:
            st = f"top:0; height:{height}px; object-fit:cover;"
            sid = E.shot(t0, t1 - t0, src, ms, kind=kind, cls="brl", style=st, layer=1)
        if fade:
            self.A(f'tl.fromTo("#{sid}", {{opacity:0}}, {{opacity:1, duration:{fade}, ease:"power1.out"}}, {r3(t0)});')
        self.A(f'tl.fromTo("#{sid}", {{scale:1}}, {{scale:{push}, duration:{r3(t1 - t0)}, ease:"none"}}, {r3(t0)});')
        self.A(f'tl.to("#{sid}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        # the speaker cutout, piece by piece over the talk shots under this window
        talks = [self.talk] if isinstance(self.talk, str) else list(self.talk)
        for s in E.shots:
            clip = os.path.basename(s["src"])[:-4]
            if s.get("layer", 0) != 0 or clip not in talks or not s["src"].endswith(".mp4"):
                continue
            a, b = max(t0, s["start"]), min(t1, s["start"] + s["dur"])
            if b - a < .04:
                continue
            sa = s["ms"] + (a - s["start"])
            ca = round(max(0, sa - .3), 1)
            cb = round(sa + (b - a) + .3, 1)
            self.cut_req.append((clip, ca, cb))
            E.shot(a, b - a, f"assets/footage/{clip}_cut_{ca:g}.webm", sa - ca, kind="video", layer=2, style=s["style"])
        return sid

    def make_cutouts(self):
        for clip, a, b in self.cut_req:
            out = os.path.join(self.root, "assets", "footage", f"{clip}_cut_{a:g}.webm")
            if not os.path.exists(out):
                subprocess.run([sys.executable, os.path.join(HERE, "cutout.py"), f"assets/footage/{clip}.mp4", str(a), str(b)],
                               cwd=self.root, check=True, stderr=subprocess.DEVNULL)

    # ------------------------------------------------------------ end: comment + follow
    def follow(self, t0, t1, handle="@khalidkacak", lines=None, bg=None):
        """bg = (src, media_start) picture under the end card (blurred, dimmed); default: talk footage frozen-ish.
        lines = [(text, cls, size, t)] stacked (e.g. "ada soalan?" / "komen kat bawah"), then the follow pill."""
        i = self.uid("ef")
        if bg:
            self.E.shot(t0, t1 - t0, bg[0], bg[1], kind="video", style="filter:blur(10px) brightness(.8); transform:scale(1.08);")
        lines = lines or [("jangan lupa", "sr", 84, t0), ("follow", "sn", 112, t0 + .25)]
        ps = [f'<span id="{i}_{k}" class="p {c}" style="font-size:{z}px;line-height:.9">{x}</span>' for k, (x, c, z, _) in enumerate(lines)]
        tp = lines[-1][3] + .3
        ps.append(f'<span id="{i}_f" class="p fpill"><i>+</i><b>{handle}</b></span>')
        self.HTML.append(f'      <div id="{i}" class="endf">{"".join(ps)}</div>')
        self.A(f'tl.to("#dim", {{opacity:1, duration:.4}}, {r3(t0 - .1)});')
        for k, (_, _, _, t) in enumerate(lines):
            self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, y:26, filter:"blur(10px)"}}, '
                   f'{{opacity:1, y:0, filter:"blur(0px)", duration:.3, ease:"power3.out"}}, {r3(t)});')
        self.A(f'tl.fromTo("#{i}_f", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(1.8)"}}, {r3(tp)});')
        self.A(f'tl.to("#{i}_f", {{scale:1.07, duration:.3, yoyo:true, repeat:{max(1, int((t1 - tp - .6) / .3))}, ease:"sine.inOut"}}, {r3(tp + .45)});')
        self.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("pop", tp, .4)
        self.E.fx("click-soft", tp + .5, .5)

    def shop(self, img, name_html, sub, chip, t0, t1):
        """Beg kuning promo: product card (white) + pulsing TEKAN BEG KUNING + bouncing arrow, over a dimmed frame."""
        i = self.uid("sh")
        self.HTML.append(f'''      <div id="{i}" class="shop"><div class="im"><img src="{img}"/></div>
        <div><div class="nm">{name_html}</div><div class="sb">{sub}</div><div class="ch">{chip}</div></div></div>
      <div id="{i}b" class="bagb"><div class="bag">{BAG_SVG}</div><div class="t">TEKAN BEG KUNING</div></div>
      <div id="{i}a" class="bagar">&#8595;</div>''')
        self.A(f'tl.to("#dim", {{opacity:1, duration:.3}}, {r3(t0 - .1)});')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:70, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.45, ease:"expo.out"}}, {r3(t0)});')
        tb = t0 + .45
        reps = max(int((t1 - tb - .5) / .32) - 1, 1)
        self.A(f'tl.fromTo("#{i}b", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)"}}, {r3(tb)});')
        self.A(f'tl.to("#{i}b", {{scale:1.06, duration:.32, yoyo:true, repeat:{reps}, ease:"sine.inOut"}}, {r3(tb + .45)});')
        self.A(f'tl.set("#{i}a", {{opacity:1}}, {r3(tb + .3)}); tl.fromTo("#{i}a", {{y:-18}}, {{y:18, duration:.3, yoyo:true, repeat:{reps}, ease:"sine.inOut"}}, {r3(tb + .3)});')
        self.A(f'tl.to("#{i}, #{i}b, #{i}a", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        self.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("notification", t0 + .1, .35)
        self.E.fx("impact-bass-1", tb + .05, .35)
        self.E.fx("click-soft", tb + .5, .55)

    def fade_out(self, total):
        self.HTML.append('      <div id="fade" style="position:absolute;inset:0;background:#000;opacity:0;z-index:60"></div>')
        self.A(f'tl.to("#fade", {{opacity:1, duration:.35}}, {r3(total - .4)});')

    # ------------------------------------------------------------ camera: jump-cut re-frames + small punches
    def punch(self, t, scale=1.13):
        self.E.zoom.append((r3(t), "punch", scale, 0))

    def camera(self):
        cyc = [(1.0, 0), (1.07, 0), (1.03, 0), (1.1, 0)]
        k = 0
        for c in self.E.cuts():
            self.E.zoom.append((r3(c), "set", *cyc[k % len(cyc)]))
            k += 1
