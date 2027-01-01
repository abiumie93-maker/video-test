"""Holiday vlog generator (Monkeys Canopy Resort, New Year 2027). One shot list -> portrait (Reels) or landscape (YouTube).
  python3 tools/vlog.py vlog_p vlog_l short_p      -> <proj>/index.html + <proj>/audio.json (mixed by tools/vmix.py)
Portrait: every shot full frame. Landscape (footage is vertical): "fill" = vertical clip centred over a blurred still of
itself, "crop" = full-width crop (drone-style scenery), photo runs become 3-up strips.
Drone-style shots are simulated camera moves (slow rising push + slight roll) on wide footage / the resort's aerial photo.
"""
import os, sys, json, subprocess, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
FOOT, IMG, BG = "assets/footage/", "assets/img/", "assets/bg/"
BEAT = 60 / 104

PEAK = {"whoosh": .162, "whoosh-short": .162, "pop": .12, "impact-bass-1": .073, "riser": 3.472, "click-soft": .05,
        "tap": .002, "shutter": .142, "flash": .223, "tick": .003, "boom": .04, "sting": .04}
VOL = {"whoosh": .5, "whoosh-short": .4, "pop": .5, "impact-bass-1": .55, "riser": .3, "click-soft": .6, "tap": .3,
       "shutter": .35, "flash": .4, "tick": .45, "boom": .5, "sting": .45}

FONTS = """
  @font-face { font-family:'Caveat'; font-weight:700; src:url('assets/fonts/caveat-700.woff2') format('woff2'); }
  @font-face { font-family:'Montserrat'; font-weight:100 900; src:url('assets/fonts/montserrat.woff2') format('woff2'); }
  @font-face { font-family:'Archivo Black'; src:url('assets/fonts/archivo-black.woff2') format('woff2'); }
  @font-face { font-family:'Fraunces'; font-weight:900; src:url('assets/fonts/fraunces-900.woff2') format('woff2'); }
"""
# ---- cinematic look (reference travel edit, 2027-01-01): teal/orange grade, white-silhouette pops, spin transitions
GRADE = ("eq=contrast=1.08:saturation=0.88:gamma=0.97,colorbalance=rs=-0.07:gs=-0.01:bs=0.08:rm=0.04:bm=-0.03:rh=0.08:gh=0.02:bh=-0.08,"
         "vignette=angle=PI/5")
GR, SIL = "assets/graded/", "assets/sil/"
_seg = None


def segment(rgb):
    """person probability map (MediaPipe selfie_multiclass, same model as explainer/tools/cutout.py)."""
    global _seg
    if _seg is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("cutout", os.path.join(ROOT, "tools", "cutout.py"))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        _seg = m.segmenter()
    return _seg(rgb)



class Vlog:
    def __init__(self, name, land=False):
        self.name, self.land = name, land
        self.W, self.H = (1920, 1080) if land else (1080, 1920)
        self.k = .78 if land else 1.0           # text scale
        self.t = 0.0
        self.clips, self.html, self.js, self.aud, self.sfxl, self.duck = [], [], [], [], [], []
        self.n = 0
        self.trk = 0
        os.makedirs(BG, exist_ok=True)
        os.makedirs(GR, exist_ok=True)
        os.makedirs(SIL, exist_ok=True)
        self.jobs = []          # ffmpeg grade jobs, run in parallel by write()
        self.ncut = 0

    # ---------------------------------------------------------------- helpers
    def uid(self, p="e"):
        self.n += 1
        return f"{p}{self.n}"

    def A(self, s):
        self.js.append(s)

    def sfx(self, name, t, g=None):
        self.sfxl.append([name, round(t, 3), VOL[name] if g is None else g])

    def px(self, v):
        return int(round(v * self.k))

    def _bg(self, src, ms, d, img):
        """blurred dark still behind a clip that does not fill the frame (landscape fill / portrait band)."""
        key = os.path.basename(src).rsplit(".", 1)[0]
        out = f"{BG}{key}_{int(ms * 10)}_{self.W}.jpg"
        if not os.path.exists(out):
            W, H = self.W, self.H
            vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=38:2,eq=brightness=-0.12:saturation=1.15"
            if img:
                cmd = ["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", "1", "-q:v", "4", out]
            else:
                cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(ms + d / 2), "-i", src, "-vf", vf, "-frames:v", "1", "-q:v", "4", out]
            subprocess.run(cmd, check=True)
        return out

    # ---------------------------------------------------------------- shots
    MOVES = {
        "push": ({"scale": 1.0}, {"scale": 1.1}),
        "pull": ({"scale": 1.13}, {"scale": 1.0}),
        "still": ({"scale": 1.02}, {"scale": 1.04}),
        "none": ({"scale": 1.0}, {"scale": 1.0}),
        "panL": ({"scale": 1.16, "xPercent": 5}, {"scale": 1.16, "xPercent": -5}),
        "panR": ({"scale": 1.16, "xPercent": -5}, {"scale": 1.16, "xPercent": 5}),
        "up": ({"scale": 1.16, "yPercent": 5}, {"scale": 1.16, "yPercent": -5}),
        "down": ({"scale": 1.16, "yPercent": -5}, {"scale": 1.16, "yPercent": 5}),
        "drone": ({"scale": 1.06, "yPercent": 4, "rotation": -1.6}, {"scale": 1.34, "yPercent": -3, "rotation": .8}),
        "droneL": ({"scale": 1.22, "xPercent": 6, "rotation": 1.2}, {"scale": 1.3, "xPercent": -6, "rotation": -1.0}),
    }

    def gimg(self, name):
        """graded copy of a photo."""
        out = f"{GR}{name}"
        if not os.path.exists(out):
            self.jobs.append(["ffmpeg", "-v", "error", "-y", "-i", IMG + name, "-vf", GRADE, "-q:v", "2", out])
        return out

    def gvid(self, key, ms, d):
        """graded segment [ms, ms+d] of a clip (media start becomes 0)."""
        out = f"{GR}{key}_{int(ms * 100)}_{int(d * 100)}.mp4"
        if not os.path.exists(out):
            self.jobs.append(["ffmpeg", "-v", "error", "-y", "-ss", str(ms), "-i", f"{FOOT}{key}.mp4", "-t", str(round(d + .4, 3)),
                              "-vf", GRADE, "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-g", "30", "-pix_fmt", "yuv420p", "-an", out])
        return out

    def silhouette(self, src, ms, img):
        """white person silhouette PNG (same size as the source frame) or None when nobody is in frame."""
        import numpy as np, cv2
        key = os.path.basename(src).rsplit(".", 1)[0]
        out = f"{SIL}{key}_{int(ms * 100)}.png"
        if os.path.exists(out):
            return out
        if os.path.exists(out + ".none"):
            return None
        if img:
            fr = cv2.imread(src)
        else:
            tmp = f"/tmp/sil_{key}.png"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ms + .04), "-i", src, "-frames:v", "1", tmp], check=True)
            fr = cv2.imread(tmp)
        h, w = fr.shape[:2]
        sm = cv2.resize(fr, (w // 2, h // 2))
        m = segment(np.ascontiguousarray(cv2.cvtColor(sm, cv2.COLOR_BGR2RGB)))
        m = cv2.resize(m.astype(np.float32), (w, h))
        m = np.clip((m - .45) / .2, 0, 1)
        if m.mean() < .04:
            open(out + ".none", "w").close()
            return None
        m = cv2.GaussianBlur(m, (0, 0), 2)
        rgba = np.dstack([np.full((h, w, 3), 255, np.uint8), (m * 255).astype(np.uint8)])
        cv2.imwrite(out, rgba)
        return out

    def shot(self, key, ms, d, mv="push", vol=.3, lay=None, tr="cut", pos="50% 50%", img=False, speech=False, fw=None, sil=None):
        """key: footage key (assets/footage/<key>.mp4) or image file name (img=True). Returns start time.
        sil: white-silhouette pop on the first frames (None = automatic on every 2nd plain cut with people)."""
        t = round(self.t, 3)
        d = round(d, 3)
        osrc = (IMG + key) if img else f"{FOOT}{key}.mp4"
        assert os.path.exists(osrc), osrc
        src = self.gimg(key) if img else self.gvid(key, ms, d)
        sil_png = None
        if sil is None and tr == "cut" and d >= .5:
            self.ncut += 1
            sil = self.ncut % 2 == 0
        if sil:
            sil_png = self.silhouette(osrc, ms, img)
        sid = self.uid("s")
        self.trk = 3 - self.trk if self.trk in (1, 2) else 1
        tag = "img" if img else "video"
        media = "" if img else ' muted playsinline data-media-start="0"'
        end = "" if img else "></video"
        if lay is None:
            scenery = key in ("c261230_180337", "c261230_191351", "c261230_191359", "c261231_195324", "c261231_102704",
                              "c241223_145026", "IMG_261230_191401.jpg")
            lay = "crop" if (mv.startswith("drone") or scenery or img and key.startswith("fb_")) else "fill"
        wrap_id = sid
        if lay == "band" and not self.land:
            # landscape footage in the portrait frame: full-width band over a blurred still of itself
            bg = self._bg(osrc, ms, d, img)
            bid = self.uid("b")
            self.clips.append(f'<img id="{bid}" class="clip" src="{bg}" data-start="{t}" data-duration="{d}" data-track-index="{self.trk + 10}" '
                              f'style="position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover;" />')
            wrap_id = self.uid("w")
            self.A(f"tl.set('#{wrap_id}', {{visibility:'visible'}}, {t}); tl.set('#{wrap_id}', {{visibility:'hidden'}}, {round(t + d, 3)});")
            self.clips.append(f'<div id="{wrap_id}" class="fgw band" style="left:0; top:600px; width:1080px; height:690px;">'
                              f'<{tag} id="{sid}" class="clip" src="{src}" data-start="{t}" data-duration="{d}" '
                              f'data-track-index="{self.trk + 20}"{media} style="position:absolute; left:0; top:0; width:1080px; height:690px; object-fit:cover; object-position:{pos};" {"/" if img else ""}{end}></div>')
        elif not self.land or lay in ("crop", "band"):
            st = f"position:absolute; left:0; top:0; width:{self.W}px; height:{self.H}px; object-fit:cover; object-position:{pos};"
            self.clips.append(f'<{tag} id="{sid}" class="clip" src="{src}" data-start="{t}" data-duration="{d}" '
                              f'data-track-index="{self.trk}"{media} style="{st}" {"/" if img else ""}{end}>')
            if sil_png:
                self.clips.append(self._silimg(sid, sil_png, t, st, mv))
        else:
            bg = self._bg(osrc, ms, d, img)
            bid = self.uid("b")
            self.clips.append(f'<img id="{bid}" class="clip" src="{bg}" data-start="{t}" data-duration="{d}" data-track-index="{self.trk + 10}" '
                              f'style="position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:cover;" />')
            fw = fw or (810 if img else 608)
            wrap_id = self.uid("w")
            st = f"position:absolute; left:0; top:0; width:{fw}px; height:1080px; object-fit:cover; object-position:{pos};"
            self.A(f"tl.set('#{wrap_id}', {{visibility:'visible'}}, {t}); tl.set('#{wrap_id}', {{visibility:'hidden'}}, {round(t + d, 3)});")
            self.clips.append(f'<div id="{wrap_id}" class="fgw" style="left:{(1920 - fw) // 2}px; width:{fw}px;">'
                              f'<{tag} id="{sid}" class="clip" src="{src}" data-start="{t}" data-duration="{d}" '
                              f'data-track-index="{self.trk + 20}"{media} style="{st}" {"/" if img else ""}{end}>'
                              + (self._silimg(sid, sil_png, t, st, mv) if sil_png else "") + '</div>')
        a, b = self.MOVES[mv]
        self.A(f"tl.fromTo('#{sid}', {json.dumps(a)}, {{...{json.dumps(b)}, duration:{d}, ease:'none'}}, {t});")
        if tr == "whip":
            self.A(f"tl.fromTo('#{wrap_id}', {{filter:'blur(22px)', xPercent:7}}, {{filter:'blur(0px)', xPercent:0, duration:.32, ease:'power3.out'}}, {t});")
            self.sfx("whoosh", t + .05)
        elif tr == "flash":
            self.flash(t)
        elif tr == "spin":
            self.spin(t)
        elif tr == "fade":
            self.A(f"tl.set('#blk', {{opacity:1}}, {t});")
            self.A(f"tl.to('#blk', {{opacity:0, duration:.6, ease:'power1.out'}}, {t});")
        if not img and vol > 0 and os.path.exists(f"assets/a_{key}.wav"):
            self.aud.append(dict(wav=f"assets/a_{key}.wav", ms=ms, t=t, d=d, g=vol))
        if speech:
            self.duck.append([t, t + d])
        self.t = t + d
        return t

    def _silimg(self, sid, png, t, st, mv):
        """white silhouette over the first 3 frames of a shot (pop-in, like the reference edit)."""
        pid = sid + "s"
        a, _ = self.MOVES[mv]
        self.A(f"tl.set('#{pid}', {json.dumps(a)}, {t});")
        self.sfx("pop", t, .35)
        return (f'<img id="{pid}" class="clip" src="{png}" data-start="{t}" data-duration="0.1" data-track-index="{40 + self.trk}" '
                f'style="{st} z-index:5;" />')

    def spin(self, t):
        """whole-picture spin + motion blur across the cut (overlays stay still)."""
        self.A(f"tl.to('#stage', {{rotation:16, scale:1.38, filter:'blur(16px)', duration:.17, ease:'power2.in'}}, {t - .17});")
        self.A(f"tl.fromTo('#stage', {{rotation:-16, scale:1.38, filter:'blur(16px)'}}, {{rotation:0, scale:1, filter:'blur(0px)', "
               f"duration:.36, ease:'power3.out', immediateRender:false}}, {t});")
        self.sfx("whoosh", t - .12, .55)

    def cine(self, t, d, big, small=None, y=None, size=150):
        """cinematic location title: big cream serif + small red spaced caps (reference: "Phu Quoc / VIETNAM")."""
        cid = self.uid("cn")
        y = y if y is not None else (self.H * .40)
        sm = f'<div class="cs">{small}</div>' if small else ""
        self.html.append(f'<div id="{cid}" class="cn" style="top:{int(y)}px;"><div class="cb" style="font-size:{int(size * 1.2) if self.land else size}px">{big}</div>{sm}</div>')
        self.A(f"tl.set('#{cid}', {{opacity:1}}, {t});")
        self.A(f"tl.fromTo('#{cid} .cb', {{opacity:0, scale:1.22, filter:'blur(14px)'}}, "
               f"{{opacity:1, scale:1, filter:'blur(0px)', duration:.55, ease:'expo.out'}}, {t});")
        if small:
            self.A(f"tl.fromTo('#{cid} .cs', {{opacity:0, y:14, scaleX:1.3}}, {{opacity:1, y:0, scaleX:1, duration:.5, ease:'power3.out'}}, {t + .2});")
        self.A(f"tl.to('#{cid}', {{opacity:0, scale:1.06, filter:'blur(10px)', duration:.32, ease:'power2.in'}}, {t + d - .32});")
        self.sfx("impact-bass-1", t, .4)
        self.sfx("whoosh-short", t - .1, .3)

    def drone(self, name, d, ms=0.3, tr="cut"):
        """AI drone-style shot (tools/drone.py: depth + parallax camera move baked into the clip)."""
        t = self.shot(f"dr_{name}_{'l' if self.land else 'p'}", ms, d, "none", vol=0, lay="crop", tr=tr)
        self.sfx("whoosh", t + .05, .3)
        return t

    def photos(self, names, each, mv_cycle=("push", "pull", "panR", "panL")):
        """photo run: portrait = one after another with shutter clicks; landscape = 3-up strips."""
        t0 = self.t
        if not self.land:
            for i, nme in enumerate(names):
                self.shot(nme, 0, each, mv_cycle[i % len(mv_cycle)], img=True, sil=(i == 0))
                self.sfx("shutter", self.t - each + .02)
            return t0
        groups = [names[i:i + 3] for i in range(0, len(names), 3)]
        for g in groups:
            d = round(each * len(g), 3)
            t = round(self.t, 3)
            gid = self.uid("g")
            w = 1920 // len(g)
            inner = []
            for j, nme in enumerate(g):
                pid = self.uid("p")
                inner.append(f'<img id="{pid}" class="clip" src="{self.gimg(nme)}" data-start="{t}" data-duration="{d}" data-track-index="{30 + j}" '
                             f'style="position:absolute; left:{j * w}px; top:0; width:{w - (6 if j < len(g) - 1 else 0)}px; height:1080px; object-fit:cover;" />')
                self.A(f"tl.fromTo('#{pid}', {{yPercent:{100 if j % 2 == 0 else -100}}}, {{yPercent:0, duration:.42, ease:'power3.out'}}, {t + j * .14});")
                self.A(f"tl.fromTo('#{pid}', {{scale:1.0}}, {{scale:1.06, duration:{d}, ease:'none'}}, {t});")
                self.sfx("shutter", t + j * .14 + .05, .25)
            self.clips.append(f'<div id="{gid}" class="strip">' + "".join(inner) + "</div>")
            self.t = t + d
        return t0

    # ---------------------------------------------------------------- overlays
    def flash(self, t):
        self.A(f"tl.fromTo('#wf', {{opacity:0}}, {{opacity:.9, duration:.08, ease:'none'}}, {t - .08});")
        self.A(f"tl.to('#wf', {{opacity:0, duration:.35, ease:'power2.out'}}, {t});")
        self.sfx("flash", t)

    def _out(self, sel, t):
        self.A(f"tl.to('{sel}', {{opacity:0, y:-18, duration:.3, ease:'power2.in'}}, {t - .3});")

    def _grad(self, t, d, top=True):
        gid = self.uid("gr")
        self.html.append(f'<div id="{gid}" class="{"tgr" if top else "bgr"}"></div>')
        self.A(f"tl.fromTo('#{gid}', {{opacity:0}}, {{opacity:1, duration:.3}}, {t});")
        self.A(f"tl.to('#{gid}', {{opacity:0, duration:.3}}, {t + d - .3});")

    def title(self, t, d, script, big, sub=None, top=None, size=118):
        """centred title, top third: handwritten script line + big bold words that pop in one by one."""
        tid = self.uid("ti")
        top = top if top is not None else (110 if self.land else 250)
        words = []
        for line in big.split("|"):
            ws = []
            for w in line.split(" "):
                cls = "y" if w.startswith("*") else ""
                ws.append(f'<span class="w {cls}">{w.lstrip("*")}</span>')
            words.append(" ".join(ws))
        subh = f'<div class="tsub">{sub}</div>' if sub else ""
        self.html.append(f'<div id="{tid}" class="ti" style="top:{top}px;"><div class="sc" style="font-size:{self.px(86)}px">{script}</div>'
                         f'<div class="bg" style="font-size:{self.px(size)}px">{"<br>".join(words)}</div>{subh}</div>')
        self._grad(t, d)
        self.A(f"tl.set('#{tid}', {{opacity:1}}, {t});")
        self.A(f"tl.fromTo('#{tid} .sc', {{opacity:0, y:24, rotation:-2}}, {{opacity:1, y:0, rotation:-2, duration:.45, ease:'power3.out'}}, {t});")
        self.A(f"tl.fromTo('#{tid} .w', {{opacity:0, scale:1.35, filter:'blur(10px)'}}, {{opacity:1, scale:1, filter:'blur(0px)', duration:.32, "
               f"ease:'back.out(1.6)', stagger:.09}}, {t + .2});")
        if sub:
            self.A(f"tl.fromTo('#{tid} .tsub', {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.4, ease:'power3.out'}}, {t + .7});")
        self.sfx("tap", t + .02)
        self.sfx("shutter", t + .22)
        self._out(f"#{tid}", t + d)

    def chapter(self, t, d, tag, big, y=None):
        """section title in the cinematic style: big cream serif + small red caps tag."""
        big = big.replace("<br>", " ")
        n = len(H.unescape(big))
        size = 150 if n <= 10 else int(150 * 10 / n) if not self.land else min(150, int(150 * 18 / n))
        self.cine(t, d, big, H.unescape(tag).upper().replace("&", "&amp;"), size=max(size, 84), y=y)

    def label(self, t, d, text):
        lid = self.uid("lb")
        x, y = (60, 56) if self.land else (60, 230)
        self.html.append(f'<div id="{lid}" class="lb" style="left:{x}px; top:{y}px; font-size:{self.px(40)}px">'
                         f'<svg viewBox="0 0 24 24" width="{self.px(40)}" height="{self.px(40)}"><path d="M12 2C8 2 5 5.1 5 9c0 5.2 7 13 7 13s7-7.8 7-13c0-3.9-3-7-7-7zm0 9.6a2.6 2.6 0 110-5.2 2.6 2.6 0 010 5.2z" fill="#FFC928"/></svg>'
                         f'<span>{text}</span></div>')
        self.A(f"tl.fromTo('#{lid}', {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.4, ease:'back.out(1.5)'}}, {t});")
        self.A(f"tl.to('#{lid}', {{opacity:0, x:-20, duration:.3}}, {t + d - .3});")
        self.sfx("pop", t + .05, .35)

    def info(self, t, d, pct, line, sub):
        iid = self.uid("in")
        if self.land:
            pos = "right:70px; top:250px; width:560px;"
        else:
            pos = "left:0; right:0; margin:0 auto; top:1080px; width:880px;"
        self.html.append(
            f'<div id="{iid}" class="inf" style="{pos}"><div class="it">TIP JIMAT</div>'
            f'<div class="ir"><div class="pc" style="font-size:{self.px(190)}px">{pct}<span>%</span></div><div class="of" style="font-size:{self.px(64)}px">OFF</div></div>'
            f'<div class="il" style="font-size:{self.px(50)}px">{line}</div><div class="is" style="font-size:{self.px(34)}px">{sub}</div></div>')
        self.A(f"tl.fromTo('#{iid}', {{opacity:0, scale:.6, rotation:-4}}, {{opacity:1, scale:1, rotation:0, duration:.5, ease:'back.out(1.7)'}}, {t});")
        self.A(f"tl.fromTo('#{iid} .pc', {{scale:1.6, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:'back.out(2)'}}, {t + .25});")
        self.A(f"tl.fromTo('#{iid} .il, #{iid} .is', {{opacity:0, y:14}}, {{opacity:1, y:0, duration:.35, stagger:.15}}, {t + .55});")
        self.A(f"tl.to('#{iid}', {{opacity:0, scale:.9, duration:.3, ease:'power2.in'}}, {t + d - .3});")
        self.sfx("pop", t + .1)
        self.sfx("impact-bass-1", t + .3, .3)
        self.sfx("tap", t + .6)

    def sub(self, t, d, text):
        sid = self.uid("sb")
        y = 930 if self.land else 1500
        self.html.append(f'<div id="{sid}" class="sb" style="top:{y}px; font-size:{self.px(58)}px">{text}</div>')
        self.A(f"tl.fromTo('#{sid}', {{opacity:0, y:10}}, {{opacity:1, y:0, duration:.18}}, {t});")
        self.A(f"tl.to('#{sid}', {{opacity:0, duration:.15}}, {t + d - .15});")

    def countdown(self, t, nums=("3", "2", "1")):
        for i, nmb in enumerate(nums):
            cid = self.uid("cd")
            self.html.append(f'<div id="{cid}" class="cd" style="font-size:{self.px(420)}px">{nmb}</div>')
            tt = t + i * .8
            self.A(f"tl.fromTo('#{cid}', {{opacity:0, scale:1.8}}, {{opacity:1, scale:1, duration:.25, ease:'power3.out'}}, {tt});")
            self.A(f"tl.to('#{cid}', {{opacity:0, scale:.7, duration:.2}}, {tt + .6});")
            self.sfx("tick", tt + .02, .55)

    def hny(self, t, d):
        hid = self.uid("hn")
        top = 180 if self.land else 430
        self.html.append(f'<div id="{hid}" class="hn" style="top:{top}px;"><div class="h1" style="font-size:{self.px(88)}px">HAPPY NEW YEAR</div>'
                         f'<div class="h2" style="font-size:{self.px(330)}px">2027</div>'
                         f'<div class="h3" style="font-size:{self.px(84)}px">dari kami sekeluarga</div></div>')
        self.A(f"tl.set('#{hid}', {{opacity:1}}, {t});")
        self.A(f"tl.fromTo('#{hid} .h1', {{opacity:0, scaleX:1.25, filter:'blur(12px)'}}, {{opacity:1, scaleX:1, filter:'blur(0px)', duration:.5, ease:'power3.out'}}, {t});")
        self.A(f"tl.fromTo('#{hid} .h2', {{opacity:0, scale:2.2}}, {{opacity:1, scale:1, duration:.55, ease:'expo.out'}}, {t + .35});")
        self.A(f"tl.fromTo('#{hid} .h3', {{opacity:0, y:20, rotation:-3}}, {{opacity:1, y:0, rotation:-3, duration:.5}}, {t + 1.0});")
        self.A(f"tl.to('#{hid} .h2', {{scale:1.06, duration:{d - 1.2}, ease:'none'}}, {t + .9});")
        self._out(f"#{hid}", t + d)
        self.sfx("impact-bass-1", t + .4, .6)
        self.sfx("sting", t + .4, .3)

    def end(self, t, d):
        eid = self.uid("en")
        top = 110 if self.land else 230
        self.html.append(
            f'<div id="{eid}" class="en" style="top:{top}px;"><div class="e1" style="font-size:{self.px(92)}px">terima kasih, Monkeys Canopy!</div>'
            f'<div class="e2" style="font-size:{self.px(66)}px">Jumpa lagi tahun depan</div>'
            f'<div class="e3" style="font-size:{self.px(48)}px">Follow for more</div>'
            f'<div class="pcard"><div class="av"><img src="assets/img/avatar_khalid.jpg"/></div><div><div class="nm">@khalidkacak</div>'
            f'<div class="hd">vlog &middot; review &middot; family</div><div class="bt">Follow</div></div></div></div>')
        self._grad(t, d)
        self.A(f"tl.set('#{eid}', {{opacity:1}}, {t});")
        self.A(f"tl.fromTo('#{eid} .e1', {{opacity:0, y:24, rotation:-2}}, {{opacity:1, y:0, rotation:-2, duration:.5}}, {t});")
        self.A(f"tl.fromTo('#{eid} .e2', {{opacity:0, scale:1.3}}, {{opacity:1, scale:1, duration:.4, ease:'back.out(1.6)'}}, {t + .4});")
        self.A(f"tl.fromTo('#{eid} .e3', {{opacity:0}}, {{opacity:1, duration:.3}}, {t + 1.2});")
        self.A(f"tl.fromTo('#{eid} .pcard', {{opacity:0, y:60, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.5, ease:'back.out(1.5)'}}, {t + 1.4});")
        self.A(f"tl.to('#{eid} .bt', {{scale:1.1, duration:.35, yoyo:true, repeat:5, ease:'sine.inOut'}}, {t + 2.2});")
        self.sfx("tap", t + .05)
        self.sfx("pop", t + 1.45)
        self.sfx("click-soft", t + 2.3)

    # ---------------------------------------------------------------- output
    def css(self):
        k = self.k
        return f"""
{FONTS}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  html, body {{ margin:0; width:{self.W}px; height:{self.H}px; overflow:hidden; background:#000; }}
  body {{ font-family:Montserrat, sans-serif; }}
  .band {{ border-radius:28px; border:6px solid #fff; }}
  .fgw {{ position:absolute; top:0; height:1080px; overflow:hidden; visibility:hidden; box-shadow:0 0 60px rgba(0,0,0,.6); }}
  .strip {{ position:absolute; inset:0; overflow:hidden; }}
  .strip img {{ will-change:transform; }}
  #stage {{ position:absolute; inset:0; overflow:hidden; transform-origin:50% 50%; }}
  .cn {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:{self.W - 60}px; text-align:center; z-index:32; opacity:0; }}
  .cn .cb {{ font-family:Fraunces; font-weight:900; color:#F6E8C6; line-height:1.0; letter-spacing:0; white-space:nowrap;
            text-shadow:0 2px 3px rgba(0,0,0,.35), 0 10px 40px rgba(0,0,0,.45); }}
  .cn .cs {{ font-family:Montserrat; font-weight:800; color:#E5312B; font-size:{int(44 * k)}px; font-weight:900; letter-spacing:.32em; margin-top:{int(6 * k)}px;
            text-shadow:0 2px 10px rgba(0,0,0,.35); padding-left:.32em; }}
  #wf {{ position:absolute; inset:0; background:#fff; opacity:0; z-index:60; pointer-events:none; }}
  #blk {{ position:absolute; inset:0; background:#000; opacity:0; z-index:61; pointer-events:none; }}
  .tgr {{ position:absolute; left:0; right:0; top:0; height:{int(self.H * .5)}px; z-index:20; opacity:0;
          background:linear-gradient(180deg, rgba(0,0,0,.6), rgba(0,0,0,.28) 55%, rgba(0,0,0,0)); }}
  .bgr {{ position:absolute; left:0; right:0; bottom:0; height:{int(self.H * .5)}px; z-index:20; opacity:0;
          background:linear-gradient(0deg, rgba(0,0,0,.62), rgba(0,0,0,.25) 55%, rgba(0,0,0,0)); }}
  .ti, .hn, .en {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:{self.W - 80}px; text-align:center; z-index:30; opacity:0; }}
  .ti .sc, .en .e1, .hn .h3 {{ font-family:Caveat; font-weight:700; color:#fff; line-height:1; text-shadow:0 2px 4px rgba(0,0,0,.5), 0 6px 22px rgba(0,0,0,.5); }}
  .ti .bg {{ font-family:Montserrat; font-weight:800; color:#fff; line-height:1.02; letter-spacing:-.02em; margin-top:{int(10 * k)}px;
             text-shadow:0 3px 6px rgba(0,0,0,.4), 0 10px 30px rgba(0,0,0,.5); }}
  .ti .w {{ display:inline-block; }}
  .ti .w.y {{ color:#FFC928; }}
  .tsub {{ display:inline-block; margin-top:{int(22 * k)}px; padding:{int(12 * k)}px {int(30 * k)}px; border-radius:999px; background:rgba(255,255,255,.94);
           color:#14161c; font-weight:800; font-size:{int(36 * k)}px; }}
  .ch {{ position:absolute; z-index:30; opacity:0; }}
  .ch .tag {{ display:inline-block; padding:{int(10 * k)}px {int(22 * k)}px; border-radius:10px; background:#FFC928; color:#111; font-weight:800;
              font-size:{int(32 * k)}px; letter-spacing:.08em; }}
  .ch .big {{ font-weight:800; color:#fff; line-height:1; margin-top:{int(14 * k)}px; letter-spacing:-.02em; white-space:nowrap;
              text-shadow:0 3px 8px rgba(0,0,0,.45), 0 10px 30px rgba(0,0,0,.5); }}
  .ch .ln {{ height:{int(8 * k)}px; width:{int(220 * k)}px; background:#FFC928; border-radius:4px; margin-top:{int(18 * k)}px; transform-origin:0 50%; }}
  .lb {{ position:absolute; z-index:32; opacity:0; display:flex; align-items:center; gap:{int(12 * k)}px; padding:{int(14 * k)}px {int(28 * k)}px {int(14 * k)}px {int(20 * k)}px;
         border-radius:999px; background:rgba(12,14,20,.62); backdrop-filter:blur(8px); color:#fff; font-weight:700; white-space:nowrap; }}
  .inf {{ position:absolute; z-index:33; opacity:0; padding:{int(40 * k)}px {int(46 * k)}px {int(44 * k)}px; border-radius:{int(40 * k)}px; text-align:center;
          background:rgba(10,14,28,.86); border:3px solid rgba(255,201,40,.85); box-shadow:0 30px 70px rgba(0,0,0,.55); }}
  .inf .it {{ display:inline-block; padding:{int(8 * k)}px {int(22 * k)}px; border-radius:999px; background:#FFC928; color:#111; font-weight:800;
              font-size:{int(30 * k)}px; letter-spacing:.1em; }}
  .inf .ir {{ display:flex; align-items:center; justify-content:center; gap:{int(16 * k)}px; margin-top:{int(6 * k)}px; }}
  .inf .pc {{ font-family:'Archivo Black'; color:#FFC928; line-height:1; text-shadow:0 0 40px rgba(255,201,40,.45); }}
  .inf .pc span {{ font-size:.55em; }}
  .inf .of {{ font-family:'Archivo Black'; color:#fff; line-height:.9; transform:rotate(-8deg); }}
  .inf .il {{ color:#fff; font-weight:800; line-height:1.15; margin-top:{int(8 * k)}px; }}
  .inf .is {{ color:#c9cdd8; font-weight:600; line-height:1.25; margin-top:{int(12 * k)}px; }}
  .sb {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:{int(self.W * .84)}px; text-align:center; z-index:31; opacity:0;
         color:#fff; font-weight:800; line-height:1.18; padding:{int(8 * k)}px {int(20 * k)}px; border-radius:14px; background:rgba(0,0,0,.38);
         text-shadow:0 2px 6px rgba(0,0,0,.6); }}
  .cd {{ position:absolute; left:0; right:0; top:{int(self.H * .5 - 240 * k)}px; margin:0 auto; width:fit-content; z-index:34; opacity:0;
         font-family:'Archivo Black'; color:#fff; line-height:1; text-shadow:0 0 60px rgba(255,201,40,.8), 0 10px 40px rgba(0,0,0,.6); }}
  .hn .h1 {{ font-family:Montserrat; font-weight:800; color:#fff; letter-spacing:.03em; white-space:nowrap; line-height:1; text-shadow:0 4px 30px rgba(0,0,0,.6); }}
  .hn .h2 {{ font-family:'Archivo Black'; line-height:1; color:#FFE27A;
             background:linear-gradient(180deg,#FFF6C8 0%,#FFD34D 45%,#E9A300 100%); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent;
             filter:drop-shadow(0 0 30px rgba(255,200,60,.55)) drop-shadow(0 10px 30px rgba(0,0,0,.5)); }}
  .hn .h3 {{ margin-top:{int(6 * k)}px; }}
  .en .e2 {{ font-weight:800; color:#fff; margin-top:{int(14 * k)}px; text-shadow:0 3px 20px rgba(0,0,0,.6); }}
  .en .e3 {{ font-weight:700; color:#fff; margin-top:{int(60 * k)}px; text-shadow:0 3px 14px rgba(0,0,0,.6); }}
  .pcard {{ display:flex; align-items:center; gap:{int(26 * k)}px; margin:{int(20 * k)}px auto 0; width:fit-content; padding:{int(26 * k)}px {int(34 * k)}px;
            border-radius:{int(30 * k)}px; background:rgba(18,18,22,.92); box-shadow:0 24px 60px rgba(0,0,0,.55); text-align:left; }}
  .pcard .av {{ width:{int(150 * k)}px; height:{int(150 * k)}px; border-radius:50%; overflow:hidden; flex:none; border:5px solid #FE2C55; }}
  .pcard .av img {{ width:100%; height:100%; object-fit:cover; }}
  .pcard .nm {{ font-weight:800; font-size:{int(44 * k)}px; color:#fff; }}
  .pcard .hd {{ font-weight:600; font-size:{int(28 * k)}px; color:#b9bcc6; margin-top:4px; }}
  .pcard .bt {{ display:inline-block; margin-top:{int(16 * k)}px; padding:{int(12 * k)}px {int(54 * k)}px; border-radius:12px; background:#FE2C55; color:#fff;
                font-weight:800; font-size:{int(34 * k)}px; }}
"""

    def write(self, proj):
        total = round(self.t, 3)
        os.makedirs(proj, exist_ok=True)
        if not os.path.islink(f"{proj}/assets"):
            os.symlink("../assets", f"{proj}/assets")
        doc = f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={self.W}, height={self.H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{self.css()}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{self.W}" data-height="{self.H}">
      <div id="stage">
{chr(10).join('      ' + c for c in self.clips)}
      </div>
{chr(10).join('      ' + h for h in self.html)}
      <div id="wf"></div><div id="blk"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + l for l in self.js)}
      tl.set({{}}, {{}}, {total});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
        if self.jobs:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(4) as ex:
                list(ex.map(lambda c: subprocess.run(c, check=True), self.jobs))
            self.jobs = []
        open(f"{proj}/index.html", "w").write(doc)
        json.dump(dict(total=total, aud=self.aud, sfx=self.sfxl, duck=self.duck, peak=PEAK), open(f"{proj}/audio.json", "w"), indent=1)
        print(proj, "total", total, "clips", len(self.clips), "sfx", len(self.sfxl))


# ============================================================================ edits
FW = "s270101_000952"          # fireworks (2027-01-01 00:09 upload; 0-3 s has a clock sticker, use >= 16 s)


def hook(v, short=False):
    d = .55 if short else .6
    t0 = v.shot(FW, 28.0, 2.3, "push", vol=.7, lay="crop")
    for k, ms in [("c261231_204008", 16.0), ("c261231_211711", 21.0), ("c261231_114209", 9.0),
                  ("c261230_202311", 7.0), ("c261230_191351", 3.0), ("c261231_211859", 4.0)]:
        v.shot(k, ms, d, "push", vol=.35, sil=False if k == "c261231_211711" else None)
        v.sfx("shutter", v.t - d + .02, .25)
    v.cine(t0 + .1, v.t - t0 - .1, "New Year 2027", "CUTI KELUARGA KAMI", size=112)
    t = v.shot("fb_54482.jpg", 0, 3.0 if short else 4.0, "pull", img=True, tr="spin", sil=False)
    v.cine(t + .15, (2.8 if short else 3.8), "Monkeys Canopy", "MALAYSIA", size=104)


def vlog(v):
    hook(v)
    # ---- DAY 1: check-in
    t = v.shot("c241223_145026", 0, 2.2, "push", vol=.2, tr="spin")
    v.chapter(t + .1, 3.6, "DAY 1 &middot; 30 DIS", "Check-in", y=v.H * (.74 if v.land else .66))
    v.shot("c261230_171126", 0.3, 2.8, "push", vol=.5)
    v.shot("c261230_171126", 12.3, 2.8, "pull", vol=.4)
    t = v.shot("c261230_171304", 0.0, 3.0, "push", vol=.6)
    v.label(t + .2, 2.6, "bilik kami")
    v.shot("c261230_171304", 7.2, 2.4, "panR", vol=.3)
    v.shot("c261230_171304", 16.5, 2.6, "push", vol=.3)
    # ---- resort walk
    t = v.shot("c261230_181455", 0.2, 7.5, "still", vol=1.0, speech=True, tr="whip")
    v.label(t + .3, 3.0, "jalan-jalan petang")
    SUBS.get("181455", lambda v, t: None)(v, t)
    v.shot("c261230_180337", 0.0, 4.5, "push", vol=.2)
    v.shot("c261230_180802", 0.5, 4.0, "push", vol=.8)
    v.photos(["IMG_261230_180314.jpg", "IMG_261230_180546.jpg", "IMG_261230_180648.jpg",
              "IMG_261230_181022.jpg", "IMG_261230_181342.jpg", "IMG_261230_180734.jpg"], .75)
    v.shot("c261230_181455", 14.0, 4.0, "pull", vol=.5)
    v.photos(["IMG_261230_190231.jpg", "IMG_261230_190257.jpg", "IMG_261230_180433.jpg"], .8)
    # ---- Neverland shop
    t = v.shot("c261230_184139", 14.6, 2.0, "push", vol=.3, tr="whip")
    v.label(t + .1, 1.9, "kedai Neverland")
    v.shot("c261230_184139", 1.5, 4.5, "push", vol=.7)
    v.photos(["IMG_261230_184114.jpg", "IMG_261230_184153.jpg"], .9)
    # ---- infinity pool (drone-style)
    t = v.shot("c261230_191351", 0.0, 5.0, "push", vol=.25, tr="spin")
    v.chapter(t + .2, 3.8, "WAKTU SENJA", "Infinity Pool")
    v.shot("c261230_191359", 0.0, 3.5, "panR", vol=.2)
    v.shot("IMG_261230_191401.jpg", 0, 2.5, "push", img=True)
    t = v.shot("c261230_193404", 2.0, 2.5, "push", vol=.35)
    v.label(t + .1, 2.3, "mandi kolam malam")
    v.shot("c261230_194403", 9.5, 2.4, "pull", vol=.35)
    # ---- dinner: A'HAN THAI SEAFOOD
    t = v.shot("c261231_195324", 0.0, 5.0, "push", vol=.25, tr="spin")
    v.chapter(t + .2, 4.2, "CAFE ATAS AIR &middot; SEAFOOD", "A'han Thai")
    t = v.shot("c261230_202104", 2.0, 3.6, "push", vol=.35)
    v.label(t + .1, 3.3, "cafe atas air")
    t = v.shot("c261230_202311", 0.0, 6.0, "still", vol=1.0, speech=True)
    SUBS.get("202311", lambda v, t: None)(v, t)
    t = v.shot("c261230_204107", 0.0, 3.6, "push", vol=.5)
    v.info(t + .2, 6.2, "10", "makan kat A'HAN THAI SEAFOOD", "untuk tetamu yang stay kat resort")
    v.shot("c261230_204303", 12.0, 3.0, "pull", vol=.6)
    t = v.shot("tl_211433_x2", 0.0, 4.0, "push", vol=0, lay="band")
    v.label(t + .1, 3.8, "time-lapse: makan sekeluarga")
    t = v.shot("c261230_203856", 0.0, 6.0, "still", vol=1.0, speech=True)
    SUBS.get("203856", lambda v, t: None)(v, t)
    v.shot("tl_211433_x2", 20.0, 3.0, "push", vol=0, lay="band")
    v.photos(["IMG_261230_203713.jpg", "IMG_261230_213426.jpg", "IMG_261230_213455.jpg",
              "IMG_261230_213541.jpg", "IMG_261230_215234.jpg", "IMG_261230_215315.jpg"], .6)
    # ---- DAY 2: morning + activities
    t = v.shot("c261231_102704", 0.0, 5.0, "push", vol=.25, tr="spin")
    v.chapter(t + .2, 3.8, "DAY 2 &middot; 31 DIS", "Selamat Pagi")
    t = v.shot("c241223_174927", 0.0, 2.4, "push", vol=0)
    v.info(t + 1.3, 6.2, "15", "SEMUA aktiviti berbayar", "untuk tetamu yang stay kat resort")
    v.shot("c261231_114209", 3.0, 3.6, "push", vol=.5)
    v.shot("c261231_114102", 2.0, 3.0, "up", vol=.5)
    v.shot("c261231_114209", 12.0, 3.2, "push", vol=.5)
    v.shot("c261231_114401", 14.0, 3.8, "pull", vol=.6)
    v.photos(["IMG_261231_151956.jpg", "IMG_261231_152208.jpg", "IMG_261231_094139.jpg"], .85)
    # ---- NEW YEAR'S EVE
    t = v.photos(["IMG_261231_200337.jpg", "IMG_261231_200658.jpg", "IMG_261231_203812.jpg",
                  "IMG_261231_212526.jpg"], .9)
    v.chapter(t + .1, 3.4, "31 DIS &middot; MALAM", "Malam Tahun Baru")
    t = v.shot("IMG_261231_211417.jpg", 0, 2.2, "push", img=True, tr="spin")
    v.label(t + .1, 2.0, "Wonder Hills Year-End Festival")
    v.shot("c261231_204008", 15.5, 4.5, "push", vol=.55)
    v.shot("c261231_204333", 0.0, 3.0, "panR", vol=.45)
    v.shot("c261231_211711", 20.5, 4.0, "push", vol=.65)
    v.photos(["IMG_261231_212525.jpg", "IMG_261231_212527.jpg", "IMG_261231_211701.jpg"], .7)
    t = v.shot("c261231_211859", 1.0, 4.2, "push", vol=.55)
    v.sfx("riser", t + 4.2 - 3.0, .3)
    v.countdown(t + 4.2 - 2.4)
    t = v.shot(FW, 16.0, 10.5, "pull", vol=1.0, tr="flash", lay="crop")
    v.hny(t + .15, 7.5)
    # ---- end
    t = v.shot("IMG_261230_180648.jpg", 0, 6.5, "push", img=True, tr="fade")
    v.end(t + .2, 6.3)


def short(v):
    """1:30 highlight: only happy / lively moments, AI drone shots, family dinner time-lapse."""
    t0 = v.shot(FW, 28.0, 2.0, "push", vol=.7, lay="crop")
    for k, ms in [("c261231_204008", 16.0), ("c261230_181455", 30.3), ("c261231_211711", 21.0),
                  ("c261231_114209", 9.0), ("c261230_202311", 7.0), ("c261230_180802", 1.0)]:
        v.shot(k, ms, .55, "push", vol=.35, sil=False if k == "c261231_211711" else None)
        v.sfx("shutter", v.t - .53, .25)
    v.cine(t0 + .1, v.t - t0 - .1, "New Year 2027", "CUTI KELUARGA KAMI", size=112)
    t = v.shot("fb_54482.jpg", 0, 3.4, "pull", img=True, tr="spin", sil=False)
    v.cine(t + .15, 3.2, "Monkeys Canopy", "MALAYSIA", size=104)
    t = v.shot("c241223_145026", 0, 1.6, "push", vol=.2, tr="spin")
    v.chapter(t + .05, 2.6, "30 DIS &ndash; 1 JAN", "Cuti New Year", y=v.H * .66)
    v.shot("c261230_171126", 0.3, 1.5, "push", vol=.4)
    v.shot("c261230_171126", 12.3, 1.5, "pull", vol=.4)
    v.shot("c261230_171304", 0.0, 1.8, "push", vol=.5)
    v.shot("c261230_180337", 0.0, 3.0, "push", vol=.2, tr="whip")
    v.shot("c261230_181455", 29.0, 3.2, "push", vol=.7)
    v.photos(["IMG_261230_180314.jpg", "IMG_261230_180648.jpg", "IMG_261230_190257.jpg",
              "IMG_261230_180734.jpg", "IMG_261230_190231.jpg", "IMG_261230_181342.jpg"], .5)
    v.shot("c261230_180802", 0.5, 2.2, "push", vol=.7)
    v.shot("c261230_184139", 1.5, 2.3, "push", vol=.6)
    t = v.shot("c261230_191351", 0.0, 2.9, "push", vol=.25, tr="spin")
    v.label(t + .2, 2.6, "kolam infinity")
    v.shot("c261230_191359", 0.0, 2.3, "panR", vol=.2)
    v.photos(["IMG_261230_203713.jpg"], 2.0)
    t = v.shot("c261231_195324", 0.0, 3.0, "push", vol=.25, tr="spin")
    v.chapter(t + .15, 2.8, "CAFE ATAS AIR &middot; SEAFOOD", "A'han Thai")
    v.shot("c261230_202104", 2.0, 1.6, "push", vol=.3)
    v.shot("c261230_202311", 6.5, 2.6, "still", vol=.8)
    t = v.shot("tl_211433_x2", 0.0, 3.2, "push", vol=0, lay="band")
    v.label(t + .1, 3.0, "time-lapse: makan sekeluarga")
    t = v.shot("c261230_204107", 0.0, 2.2, "push", vol=.4)
    v.info(t + .1, 3.0, "10", "makan kat A'HAN THAI SEAFOOD", "untuk tetamu yang stay kat resort")
    v.shot("tl_211433_x2", 20.0, 3.0, "push", vol=0, lay="band")
    t = v.shot("c261231_102704", 0.0, 3.0, "push", vol=.25, tr="spin")
    v.label(t + .2, 2.6, "pagi hari kedua")
    t = v.shot("c241223_174927", 0.0, 1.8, "push", vol=0)
    v.info(t + 1.0, 4.6, "15", "SEMUA aktiviti berbayar", "untuk tetamu yang stay kat resort")
    v.shot("c261231_114209", 3.0, 2.0, "push", vol=.4)
    v.shot("c261231_114209", 12.0, 1.8, "push", vol=.4)
    v.shot("c261231_114401", 14.0, 2.4, "pull", vol=.5)
    t = v.shot("IMG_261231_211417.jpg", 0, 2.4, "push", img=True, tr="spin")
    v.chapter(t + .05, 2.6, "31 DIS", "Malam Tahun Baru")
    v.photos(["IMG_261231_200658.jpg", "IMG_261231_212526.jpg"], .55)
    v.shot("c261231_211317", 8.5, 2.0, "push", vol=.5)
    v.shot("c261231_204008", 15.5, 3.0, "push", vol=.5)
    v.shot("c261231_211711", 20.5, 2.4, "push", vol=.6)
    v.photos(["IMG_261231_212525.jpg", "IMG_261231_212527.jpg"], .45)
    t = v.shot("c261231_211859", 1.0, 3.2, "push", vol=.5)
    v.sfx("riser", t + 3.2 - 3.0, .3)
    v.countdown(t + 3.2 - 2.4)
    t = v.shot(FW, 16.0, 7.2, "pull", vol=1.0, tr="flash", lay="crop")
    v.hny(t + .15, 6.0)
    t = v.shot("IMG_261230_180648.jpg", 0, 4.8, "push", img=True, tr="fade")
    v.end(t + .15, 4.6)


# speech subtitles, filled in from the transcripts (see tools/subs.py output) ------------------------------------------
SUBS = {}
try:
    from subs import SUBS  # noqa
except ImportError:
    pass

if __name__ == "__main__":
    for proj in sys.argv[1:]:
        v = Vlog(proj, land=proj.endswith("_l"))
        (short if proj.startswith("short") else vlog)(v)
        v.write(proj)
