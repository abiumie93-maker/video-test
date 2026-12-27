"""KINETIC format: the user's reference clip (tech reviewer "5 kekurangan Xiaomi 18 Pro", 2026-12-26:
"Cuba buat video lipokids macam video lagi 1 ni").

Look of the reference, rebuilt for Hyperframes (on top of gen6.W6 = v, which owns E (Edit) and X (Expl)):
  * Talking head, voice all the way, jump cuts.
  * KINETIC CAPTIONS for every phrase, top-left (x 64, y ~150): a small line (Montserrat 700, ~38px), the key word BIG
    (Montserrat 800, ~96px) typed in letter by letter, then a small trailing line. White with a soft shadow on footage,
    near-black on the paper canvas. A phrase block stays until the next phrase starts (hard cut, no fade).
  * Scenes switch between: full-frame talking head; a PAPER canvas (warm off-white) with the footage / b-roll in a big
    rounded card (x 90-990, y ~560-1660); a BLUE blueprint canvas (grid) with a product card or diagram; full-screen b-roll.
  * Blue PIXEL-BLOCK dissolve hides the switch to/from a canvas. Red section TAGS ("CERITA KAMI") above the caption,
    red blueprint LABELS with a leader line pointing at a detail. A red heart pops at the end.
Sound: soft whoosh on each pixel dissolve, pop on cards/tags/labels, a very quiet tap on each big word.
"""
import os, random, re
from expl import r3

CSS = """
  .kc { position:absolute; left:64px; top:150px; width:960px; z-index:30; opacity:0; pointer-events:none; }
  .kc .s { display:block; font-family:Montserrat; font-weight:700; font-size:38px; line-height:1.18; color:#fff; white-space:nowrap;
           text-shadow:0 2px 3px rgba(0,0,0,.35), 0 4px 18px rgba(0,0,0,.35); }
  .kc .b { display:block; font-family:Montserrat; font-weight:800; line-height:1.0; letter-spacing:-.015em; color:#fff;
           white-space:nowrap; margin:2px 0 4px -3px; text-shadow:0 3px 4px rgba(0,0,0,.35), 0 6px 26px rgba(0,0,0,.4); }
  .kc .w { opacity:0; }
  .kc.dk .s, .kc.dk .b { color:#1b1c20; text-shadow:none; }
  .kc .b .y { color:#FFC928; }
  .kc.dk .b .y { color:#2347FF; }
  .ktag { position:absolute; left:64px; top:92px; z-index:31; opacity:0; padding:6px 16px 7px; border-radius:6px; background:#D7262B;
          color:#fff; font-family:Montserrat; font-weight:800; font-size:30px; letter-spacing:.04em; white-space:nowrap; }
  .kcard { border-radius:36px; box-shadow:0 30px 70px rgba(0,0,0,.35); }
  .kpx { position:absolute; inset:0; z-index:45; pointer-events:none; }
  .kpx i { position:absolute; width:108px; height:108px; opacity:0; }
  .klab { position:absolute; z-index:32; opacity:0; padding:8px 20px 10px; border-radius:8px; background:#D7262B; color:#fff;
          font-family:Montserrat; font-weight:800; font-size:38px; letter-spacing:.02em; white-space:nowrap;
          box-shadow:0 0 0 3px rgba(255,255,255,.9); }
  .kln { position:absolute; inset:0; z-index:31; pointer-events:none; }
  .kring { position:absolute; z-index:31; opacity:0; border:6px solid #E52B30; border-radius:22px; box-shadow:0 0 0 3px rgba(255,255,255,.85); }
  .kheart { position:absolute; z-index:44; opacity:0; width:260px; height:240px; }
"""
CARD = dict(x=90, y=560, w=900, h=1100)
PX_COLS = ("#1546C8", "#0E2F8E", "#3F6FF0", "#0A2470", "#2A5BE0")


class Kin:
    def __init__(self, v, talk):
        self.v, self.E, self.X = v, v.E, v.X
        self.A, self.H = v.X.A, v.X.HTML.append
        self.E.css.append(CSS)
        self.talk = talk
        self.n = 0
        self.canv = []      # (t0, t1, kind) paper / blue windows: camera stays at 1.0, captions dark on paper
        self.full = []      # full-screen b-roll windows (camera stays, push on the shot itself)
        self.big = set()    # preferred big words (lowercase, no punctuation)
        self.force = {}     # (clip, src second rounded .1) -> index of the big word in its phrase  / or "split"
        self.cap_fix = {}
        self.pairs = [("lipo", "kids"), ("makanan", "tambahan"), ("gula", "tiruan"), ("5", "kali"), ("sedut", "gas"),
                      ("masuk", "wad"), ("purple", "carrot"), ("mct", "oil"), ("olive", "oil"), ("medical", "healthcare")]
        self.no_cap = []    # output windows without captions

    def uid(self, p):
        self.n += 1
        return f"k{p}{self.n}"

    # ------------------------------------------------------------ scenes
    def _card_style(self, c=None):
        c = c or CARD
        return (f"left:{c['x']}px; top:{c['y']}px; width:{c['w']}px; height:{c['h']}px; object-fit:cover; "
                f"border-radius:36px; box-shadow:0 30px 70px rgba(0,0,0,.35);")

    def canvas(self, kind, t0, t1, src=None, ms=0.0, img=False, card=None, pix=True, fit="cover", pop=True, push=1.04):
        """kind 'paper' | 'blue': canvas over [t0, t1]; src None = the talking head (lip-synced) in the card."""
        E = self.E
        bg = "assets/img/paper.jpg" if kind == "paper" else "assets/img/blueprint.jpg"
        E.shot(t0, t1 - t0, bg, kind="img", layer=1)
        c = card or CARD
        st = self._card_style(c).replace("object-fit:cover", f"object-fit:{fit}")
        ids = []
        if src is None:
            for s in list(E.shots):
                clip = os.path.basename(s["src"])[:-4]
                if s.get("layer", 0) != 0 or clip not in self.talk:
                    continue
                a, b = max(t0, s["start"]), min(t1, s["start"] + s["dur"])
                if b - a < .04:
                    continue
                ids.append(E.shot(a, b - a, s["src"], s["ms"] + (a - s["start"]) + .001, kind="video", layer=2, style=st))
        else:
            ids.append(E.shot(t0, t1 - t0, src, ms, kind="img" if img else "video", layer=2, style=st))
        if pop:
            first = ids[0]
            self.A(f'tl.fromTo("#{first}", {{y:90, scale:.94}}, {{y:0, scale:1, duration:.42, ease:"expo.out", immediateRender:false}}, {r3(t0)});')
            E.fx("pop", t0 + .05, .3)
        if push and src is not None:
            self.A(f'tl.fromTo("#{ids[0]}", {{scale:1}}, {{scale:{push}, duration:{r3(t1 - t0)}, ease:"none", immediateRender:false}}, {r3(t0 + .42)});')
        self.canv.append((r3(t0), r3(t1), kind))
        if pix:
            self.pix(t0)
        return ids

    def paper(self, t0, t1, src=None, **k):
        return self.canvas("paper", t0, t1, src, **k)

    def blue(self, t0, t1, src=None, **k):
        return self.canvas("blue", t0, t1, src, **k)

    def broll(self, t0, t1, src, ms=0.0, img=False, push=1.1, pix=False, style=""):
        sid = self.E.shot(t0, t1 - t0, src, ms, kind="img" if img else "video", layer=1, style=style)
        self.A(f'tl.fromTo("#{sid}", {{scale:1}}, {{scale:{push}, duration:{r3(t1 - t0)}, ease:"none"}}, {r3(t0)});')
        self.full.append((r3(t0), r3(t1)))
        if pix:
            self.pix(t0)
        else:
            self.E.fx("whoosh-short", t0, .22)
        return sid

    # ------------------------------------------------------------ pixel-block dissolve (hides the cut at t)
    def pix(self, t, d=.5, seed=None):
        i = self.uid("px")
        rnd = random.Random(seed if seed is not None else int(t * 1000))
        cells = [(c, r) for c in range(10) for r in range(18)]
        rnd.shuffle(cells)
        sq = "".join(f'<i style="left:{c * 108}px; top:{r * 108}px; background:{PX_COLS[rnd.randrange(len(PX_COLS))]}"></i>'
                     for c, r in cells)
        self.H(f'      <div id="{i}" class="kpx">{sq}</div>')
        half = d / 2
        self.A(f'tl.to("#{i} i", {{opacity:1, duration:.01, stagger:{{each:{r3(half / 180)}}}}}, {r3(t - half)});')
        self.A(f'tl.to("#{i} i", {{opacity:0, duration:.01, stagger:{{each:{r3(half / 180)}, from:"end"}}}}, {r3(t + .02)});')
        self.E.fx("whoosh-short", t - .1, .3)

    # ------------------------------------------------------------ red section tag, labels, rings, heart
    def tag(self, text, t0, t1):
        i = self.uid("tg")
        self.H(f'      <div id="{i}" class="ktag">{text}</div>')
        if t0 < .05:      # frame 0 = thumbnail: tag already there
            self.A(f'tl.set("#{i}", {{opacity:1}}, 0);')
        else:
            self.A(f'tl.fromTo("#{i}", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.25, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.set("#{i}", {{opacity:0}}, {r3(t1)});')
        self.E.fx("pop", t0 + .02, .35)

    def label(self, text, t0, t1, x, y, px, py):
        """red label box at (x, y) (top-left) with a leader line from its nearest edge to the point (px, py) + dot."""
        i = self.uid("lb")
        self.H(f'      <div id="{i}" class="klab" style="left:{x}px; top:{y}px">{text}</div>')
        w, h = 30 + 24 * len(text), 66
        if py < y:                                  # point above the box -> leave from the top edge
            lx, ly = min(max(px, x + 20), x + w - 20), y - 4
        elif py > y + h:
            lx, ly = min(max(px, x + 20), x + w - 20), y + h + 4
        else:
            lx, ly = (x - 4, y + 33) if px < x else (x + w + 4, y + 33)
        self.H(f'      <svg id="{i}l" class="kln" viewBox="0 0 1080 1920"><path d="M{px} {py} L{lx} {ly}" stroke="#fff" stroke-width="4" '
               f'fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{px}" cy="{py}" r="11" fill="#E52B30" '
               f'stroke="#fff" stroke-width="4" opacity="0"/></svg>')
        self.A(f'tl.set("#{i}l", {{opacity:1}}, {r3(t0)}); tl.to("#{i}l path", {{strokeDashoffset:0, duration:.3, ease:"power2.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}l circle", {{opacity:1, duration:.1}}, {r3(t0)});')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.28, ease:"back.out(2)"}}, {r3(t0 + .22)});')
        self.A(f'tl.set("#{i}, #{i}l", {{opacity:0}}, {r3(t1)});')
        self.E.fx("pop", t0 + .25, .35)

    def ring(self, t0, t1, x, y, w, h):
        i = self.uid("rg")
        self.H(f'      <div id="{i}" class="kring" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px"></div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.3}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {r3(t0)});')
        self.A(f'tl.set("#{i}", {{opacity:0}}, {r3(t1)});')
        self.E.fx("tap", t0 + .05, .35)

    def heart(self, t0, t1, x=700, y=1220):
        i = self.uid("ht")
        self.H(f'      <svg id="{i}" class="kheart" style="left:{x}px; top:{y}px" viewBox="0 0 100 92"><path d="M50 90 C20 68 2 50 2 28 '
               f'C2 12 14 2 28 2 C38 2 46 8 50 16 C54 8 62 2 72 2 C86 2 98 12 98 28 C98 50 80 68 50 90 Z" fill="#E8232B"/>'
               f'<ellipse cx="28" cy="24" rx="10" ry="7" fill="#fff" opacity=".35"/></svg>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:0, rotation:-12}}, {{opacity:1, scale:1, rotation:0, duration:.45, ease:"back.out(2.2)"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{scale:1.1, duration:.28, yoyo:true, repeat:{max(1, int((t1 - t0 - .6) / .28))}, ease:"sine.inOut"}}, {r3(t0 + .5)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.E.fx("pop", t0 + .05, .5)

    # ------------------------------------------------------------ kinetic captions
    def _phrases(self):
        """kept words (output times) grouped into phrases: break on punctuation, a pause >= .32 s, a segment change
        with a gap, or 7 words."""
        v = self.v
        ws = []
        import gen
        for s in v.segs:
            for x in gen.WORDS:
                if x["file"] != s["clip"]:
                    continue
                mid = (x["start"] + x["end"]) / 2
                if s["src_in"] - .02 <= mid <= s["src_out"] + .02:
                    t = s["out"] + max(0, x["start"] - s["src_in"])
                    e = s["out"] + min(x["end"], s["src_out"]) - s["src_in"]
                    ws.append(dict(text=x["text"], t=r3(t), e=r3(e), clip=x["file"], src=x["start"]))
        ws.sort(key=lambda x: x["t"])
        out, cur = [], []
        for k, x in enumerate(ws):
            jump = cur and (x["src"] < cur[-1]["src"] or x["src"] - cur[-1]["src"] > 3.0)   # new source region
            if cur and (x["t"] - cur[-1]["e"] >= .32 or len(cur) >= 7 or jump):
                out.append(cur)
                cur = []
            cur.append(x)
            if re.search(r"[.,?!]$", x["text"]) and len(cur) >= 2:
                out.append(cur)
                cur = []
        if cur:
            out.append(cur)
        # merge 1-word phrases into the previous one when close
        m = []
        for p in out:
            if (m and len(p) == 1 and p[0]["t"] - m[-1][-1]["e"] < .3 and len(m[-1]) < 8
                    and 0 <= p[0]["src"] - m[-1][-1]["src"] <= 3.0):
                m[-1].extend(p)
            else:
                m.append(p)
        return m

    def _pick(self, p):
        key = (p[0]["clip"], round(p[0]["src"], 1))
        if key in self.force:
            return self.force[key]
        clean = [re.sub(r"[^\w\-]", "", x["text"]).lower() for x in p]
        pref = [k for k, c in enumerate(clean) if c in self.big]
        k = pref[-1] if pref else max(range(len(p)), key=lambda k: (len(clean[k]), k))
        # keep two-word names together (lipo kids, makanan tambahan ...)
        for a, b in self.pairs:
            if clean[k] == a and k + 1 < len(p) and clean[k + 1] == b:
                return (k, k + 1)
            if clean[k] == b and k > 0 and clean[k - 1] == a:
                return (k - 1, k)
        return k

    def captions(self, until=None):
        E, X = self.E, self.X
        ph = self._phrases()
        quiet = list(X.quiet) + list(self.no_cap)
        for n, p in enumerate(ph):
            t0 = p[0]["t"]
            if until and t0 >= until:
                break
            if any(a <= t0 < b for a, b in quiet):
                continue
            nxt = ph[n + 1][0]["t"] if n + 1 < len(ph) else p[-1]["e"] + .6
            t1 = min(nxt, p[-1]["e"] + 1.3)
            for a, b in quiet:
                if t0 < a < t1:
                    t1 = a
            k = self._pick(p)
            ks = [k]
            if isinstance(k, tuple):
                ks = list(range(k[0], k[1] + 1))
            txt = [self.cap_fix.get(x["text"], x["text"]) for x in p]
            pre, big, post = txt[:ks[0]], txt[ks[0]:ks[-1] + 1], txt[ks[-1] + 1:]
            bigs = " ".join(big).rstrip(",.")
            if not bigs.strip():
                continue
            dk = any(a <= t0 + .01 < b and kd == "paper" for a, b, kd in self.canv)
            i = self.uid("kc")
            size = int(max(64, min(100, 930 / (.62 * max(len(bigs), 1)))))
            pre_h = "".join(f'<span class="w" id="{i}p{j}">{w} </span>' for j, w in enumerate(pre))
            post_h = "".join(f'<span class="w" id="{i}q{j}">{w} </span>' for j, w in enumerate(post))
            letters = "".join(f'<span class="w">{c}</span>' if c != " " else " " for c in bigs)
            yel = ' y' if any(x["clip"] and re.sub(r"[^\w\-]", "", x["text"]).lower() in ("lipo", "kids", "lipo-kids") for x in p[ks[0]:ks[-1] + 1]) else ''
            self.H(f'      <div id="{i}" class="kc{" dk" if dk else ""}">'
                   + (f'<span class="s">{pre_h}</span>' if pre else '')
                   + f'<span class="b" style="font-size:{size}px"><span id="{i}b" class="{yel.strip()}">{letters}</span></span>'
                   + (f'<span class="s">{post_h}</span>' if post else '') + '</div>')
            if t0 < .1:      # frame 0 = thumbnail: whole first phrase already there
                self.A(f'tl.set("#{i}, #{i} .w", {{opacity:1}}, 0); tl.set("#{i}", {{opacity:0}}, {r3(t1)});')
                continue
            self.A(f'tl.set("#{i}", {{opacity:1}}, {r3(t0)}); tl.set("#{i}", {{opacity:0}}, {r3(t1)});')
            # the block outlives a paper canvas edge -> switch dark / light text there
            for ca, cb, kd in self.canv:
                for edge in (ca, cb):
                    if t0 + .01 < edge < t1:
                        d2 = any(a_ <= edge + .01 < b_ and k_ == "paper" for a_, b_, k_ in self.canv)
                        self.A(f'tl.set("#{i}", {{attr:{{class:"kc{" dk" if d2 else ""}"}}}}, {r3(edge)});')
            for j, x in enumerate(p[:ks[0]]):
                self.A(f'tl.to("#{i}p{j}", {{opacity:1, duration:.08}}, {r3(max(t0, x["t"]))});')
            tb = p[ks[0]]["t"]
            dur = min(.32, max(.12, .035 * len(bigs)))
            self.A(f'tl.to("#{i}b .w", {{opacity:1, duration:.01, stagger:{r3(dur / max(1, len(bigs.replace(" ", ""))))}}}, {r3(tb)});')
            for j, x in enumerate(p[ks[-1] + 1:]):
                self.A(f'tl.to("#{i}q{j}", {{opacity:1, duration:.08}}, {r3(x["t"])});')
            E.fx("tap", tb, .12)

    # ------------------------------------------------------------ camera: re-frame on talk cuts, 1.0 on canvases
    def camera(self, punches=()):
        E = self.E
        cyc = [(1.0, 0), (1.08, 0), (1.04, 0), (1.12, 0)]
        k = 0
        hold = [(a, b) for a, b, _ in self.canv] + list(self.full)
        for c in E.cuts():
            if any(a - .01 <= c < b for a, b in hold):
                continue
            E.zoom.append((r3(c), "set", *cyc[k % len(cyc)]))
            k += 1
        for a, b in hold:
            E.zoom.append((r3(a), "set", 1.0, 0))
            E.zoom.append((r3(b), "set", *cyc[k % len(cyc)]))
            k += 1
        for t in punches:
            if not any(a <= t < b for a, b in hold):
                E.zoom.append((r3(t), "punch", 1.2, 0))
