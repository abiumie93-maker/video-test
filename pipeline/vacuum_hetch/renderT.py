#!/usr/bin/env python3
"""ALOOMA towel reels: bright grade, hook title, animated subtitles (white + aqua keywords, navy outline),
punch zooms, B-roll cutaways, infographic cards, SFX.   usage: renderT.py KEY   [env TEST=t1,t2]"""
import sys, os, json, math, subprocess, wave, re
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ROOT)
import importlib
TV = importlib.import_module(os.environ.get("CFGMOD", "t_videos"))
KEY = sys.argv[1]; CFG = TV.V[KEY]
P = f"{ROOT}/" + getattr(TV, "PDIR", "p5"); SRC = f"{P}/src"; WORK = f"{P}/work/{KEY}"
W, H, FPS = 1080, 1920, 30
AQUA = (62, 200, 255); NAVY = (14, 32, 78); YEL = (255, 222, 60)
FD = f"{ROOT}/fontsD"
_fc = {}
def F(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype({"anton": f"{FD}/Anton.ttf", "archivo": f"{FD}/ArchivoBlack.ttf",
                                     "inter": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"}[name], size)
    return _fc[k]

ED = json.load(open(f"{WORK}/edit.json")); SEGS = ED["segs"]
DUR = SEGS[-1]["t"] + SEGS[-1]["n"] / FPS
def m(clip, t):
    best = None
    for sg in SEGS:
        if sg["clip"] != clip: continue
        if sg["a"] <= t < sg["b"]: return sg["t"] + (t - sg["a"])
        if t < sg["a"] and (best is None or sg["a"] < best["a"]): best = sg
    return best["t"] if best else None
def seg_at(t):
    i = 0
    for k, sg in enumerate(SEGS):
        if sg["t"] <= t + 1e-3: i = k
        else: break
    return i

# ---------------------------------------------------------------- words -> subtitle chunks
def kept(clip, s, e):
    for sg in SEGS:
        if sg["clip"] == clip and sg["a"] <= s + 0.03 < sg["b"]: return sg["t"] + max(0, s - sg["a"])
    for sg in SEGS:
        if sg["clip"] == clip and min(sg["b"], e) - max(sg["a"], s) >= 0.2: return sg["t"]
    return None
WORDS = []
FIXD = dict(TV.FIX); FIXD.update(CFG.get("fix", {}))
for clip in sorted({sg["clip"] for sg in SEGS}):
    if not os.path.exists(f"{SRC}/{clip}.json"): continue     # silent clip (no audio track)
    T = json.load(open(f"{SRC}/{clip}.json")); raw = []
    for sg in T:
        for w in sg["words"]:
            tx = w["w"].strip()
            if tx.startswith("-") and raw: raw[-1]["w"] += tx; raw[-1]["e"] = w["e"]; continue
            raw.append({"w": tx, "s": w["s"], "e": w["e"]})
    for w in raw:
        t = kept(clip, w["s"], w["e"])
        if t is None: continue
        core = w["w"].strip(",.?!").lower(); txt = w["w"]
        if core in FIXD: txt = re.sub(re.escape(core), FIXD[core], txt, flags=re.I)
        if not re.sub(r"[^\w]", "", txt): continue
        WORDS.append({"w": txt, "t": t, "end": t + (w["e"] - w["s"])})
WORDS.sort(key=lambda x: x["t"])
KW = set(k.lower() for k in TV.KEYWORDS)
def is_kw(w): return re.sub(r"[^\w\-]", "", w.lower()) in KW or any(ch.isdigit() for ch in w)
CH = []; cur = []
for i, w in enumerate(WORDS):
    cur.append(w)
    gap = WORDS[i + 1]["t"] - w["end"] if i + 1 < len(WORDS) else 9
    if len(cur) >= 3 or sum(len(x["w"]) for x in cur) > 15 or w["w"][-1:] in ".?!," or gap > 0.4:
        CH.append(cur); cur = []
if cur: CH.append(cur)
CHUNKS = []
for i, c in enumerate(CH):
    nxt = CH[i + 1][0]["t"] if i + 1 < len(CH) else c[-1]["end"] + 0.5
    CHUNKS.append({"t0": c[0]["t"] - 0.04, "t1": min(nxt - 0.02, c[-1]["end"] + 0.6), "words": c})

SUBF = F("archivo", 76)
def word_img(txt, color, size=76, stroke=9):
    f = F("archivo", size); tw = int(f.getlength(txt)); asc, desc = f.getmetrics(); pad = 30
    m_ = Image.new("L", (tw + pad * 2, asc + desc + pad * 2), 0); ImageDraw.Draw(m_).text((pad, pad), txt, font=f, fill=255)
    ms = Image.new("L", m_.size, 0); ImageDraw.Draw(ms).text((pad, pad), txt, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    out = Image.new("RGBA", m_.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", m_.size, (0, 0, 0, 0)); sh.putalpha(ms.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * .45))); out.alpha_composite(sh, (0, 6))
    ol = Image.new("RGBA", m_.size, NAVY + (0,)); ol.putalpha(ms); out.alpha_composite(ol)
    body = Image.new("RGBA", m_.size, color + (0,)); body.putalpha(m_); out.alpha_composite(body)
    return out, pad, f
_wcache = {}
def chunk_layer(t, ybase):
    c = next((c for c in CHUNKS if c["t0"] <= t < c["t1"]), None)
    if c is None: return None
    items = []
    for w in c["words"]:
        txt = w["w"].strip(",.?").upper()
        col = AQUA if is_kw(w["w"]) else (255, 255, 255)
        k = (txt, col)
        if k not in _wcache: _wcache[k] = word_img(txt, col)
        items.append((w, _wcache[k]))
    sp = SUBF.getlength(" ") + 12   # outline eats into the gap
    tot = sum(f.getlength(w["w"].strip(",.?").upper()) for w, (im, pad, f) in items) + sp * (len(items) - 1)
    LW = int(max(W, tot + 240)); L = Image.new("RGBA", (LW, 300), (0, 0, 0, 0)); x = (LW - tot) / 2
    for w, (im, pad, f) in items:
        wt = w["w"].strip(",.?").upper(); u = (t - w["t"] + 0.06) / 0.16
        e = min(1, max(0, u)); act = w["t"] - 0.03 <= t < w["end"] + 0.05
        sc = (0.7 + 0.3 * (1 - (1 - e) ** 3)) * (1.08 if act else 1.0)
        if e > 0:
            jm = im.resize((int(im.size[0] * sc), int(im.size[1] * sc)), Image.BILINEAR) if sc != 1 else im
            if e < 1: jm = jm.copy(); jm.putalpha(jm.getchannel("A").point(lambda v, e=e: int(v * e)))
            L.alpha_composite(jm, (int(x - pad - (jm.size[0] - im.size[0]) / 2), int(150 - jm.size[1] / 2)))
        x += f.getlength(wt) + sp
    if tot > 960:   # long chunk: shrink to fit the safe width
        k = 960 / tot; L = L.resize((int(LW * k), int(300 * k)), Image.LANCZOS)
        out = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); out.alpha_composite(L, ((W - L.size[0]) // 2, (300 - L.size[1]) // 2)); L = out
    elif LW > W: L = L.crop(((LW - W) // 2, 0, (LW - W) // 2 + W, 300))
    return L, ybase - 150

# ---------------------------------------------------------------- hook title (first segment)
_r0 = CFG["ranges"][0]; HOOK_T1 = 3.0
for sg in SEGS:
    if sg["clip"] != _r0[0] or not (_r0[1] - 0.3 <= sg["a"] < _r0[2]): break
    HOOK_T1 = sg["t"] + sg["n"] / FPS
HOOK_T1 = CFG.get("hook_dur", HOOK_T1)
def hook_layer(t):
    if t >= HOOK_T1 + 0.2: return None
    l1, l2 = CFG["hook"]
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = np.zeros((H, W, 4), np.uint8); a = np.clip(1 - np.linspace(0, 1, 620), 0, 1) ** 1.3 * 190
    g[:620, :, 3] = a[:, None].astype(np.uint8); L.alpha_composite(Image.fromarray(g, "RGBA"))
    y = CFG.get("hook_y", 170)
    for j, (txt, col, fs) in enumerate(((l1, (255, 255, 255), 118), (l2, YEL, 180))):
        f = F("anton", fs)
        while f.getlength(txt) > W - 120: fs -= 6; f = F("anton", fs)
        im, pad, _ = word_img(txt, col, fs, stroke=max(6, fs // 14)) if False else (None, 0, None)
        m_ = Image.new("L", (int(f.getlength(txt)) + 80, fs + 120), 0); ImageDraw.Draw(m_).text((40, 30), txt, font=f, fill=255)
        ms = Image.new("L", m_.size, 0); ImageDraw.Draw(ms).text((40, 30), txt, font=f, fill=255, stroke_width=max(6, fs // 14), stroke_fill=255)
        im = Image.new("RGBA", m_.size, (0, 0, 0, 0))
        ol = Image.new("RGBA", m_.size, NAVY + (0,)); ol.putalpha(ms); im.alpha_composite(ol)
        if j == 1:
            gl = Image.new("RGBA", m_.size, YEL + (0,)); gl.putalpha(m_.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .5))); im.alpha_composite(gl)
        body = Image.new("RGBA", m_.size, col + (0,)); body.putalpha(m_); im.alpha_composite(body)
        u = (t - 0.05 - j * 0.15) / 0.3
        if u <= 0: y += fs + 10; continue
        c1 = 1.70158; e = 1 + (c1 + 1) * (min(1, u) - 1) ** 3 + c1 * (min(1, u) - 1) ** 2
        sc = 0.6 + 0.4 * e
        im = im.resize((max(1, int(im.size[0] * sc)), max(1, int(im.size[1] * sc))), Image.BILINEAR).rotate(-3, resample=Image.BICUBIC, expand=True)
        out = min(1, (HOOK_T1 + 0.2 - t) / 0.2)
        if out < 1: im.putalpha(im.getchannel("A").point(lambda v, o=out: int(v * o)))
        L.alpha_composite(im, (int(W / 2 - im.size[0] / 2), int(y - (im.size[1] - m_.size[1]) / 2)))
        y += int(fs * 1.05)
    return L

# ---------------------------------------------------------------- cards
def status_icon(kind, d=46):
    s_ = 4; D = d * s_; im = Image.new("RGBA", (D, D), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    col = {"ok": (34, 197, 94), "bad": (239, 68, 68), "up": (239, 68, 68), "info": AQUA}[kind]
    g.ellipse((0, 0, D - 1, D - 1), fill=col + (255,)); c = D / 2; w_ = 5 * s_
    if kind == "ok": g.line([(c - 9 * s_, c), (c - 2.5 * s_, c + 7 * s_), (c + 10 * s_, c - 7 * s_)], fill="white", width=w_, joint="curve")
    elif kind == "bad":
        g.line([(c - 8 * s_, c - 8 * s_), (c + 8 * s_, c + 8 * s_)], fill="white", width=w_); g.line([(c + 8 * s_, c - 8 * s_), (c - 8 * s_, c + 8 * s_)], fill="white", width=w_)
    else: g.ellipse((c - 5 * s_, c - 5 * s_, c + 5 * s_, c + 5 * s_), fill="white")
    return im.resize((d, d), Image.LANCZOS)
class InfoCard:
    ROWH, HEAD, WD = 82, 92, 840
    def __init__(self, title, t0, t1, rows, ypos=980):
        self.t0, self.t1, self.rows, self.ypos = t0, t1, rows, ypos
        self.head = Image.new("RGBA", (self.WD, self.HEAD), (0, 0, 0, 0)); d = ImageDraw.Draw(self.head)
        d.rounded_rectangle((30, 32, 40, 62), 4, fill=AQUA + (255,)); d.text((58, 24), title, font=F("archivo", 36), fill=(255, 255, 255))
        self.rimgs = []
        for txt, kind, tr in rows:
            r = Image.new("RGBA", (self.WD - 44, self.ROWH - 12), (0, 0, 0, 0)); rd = ImageDraw.Draw(r)
            rd.rounded_rectangle((0, 0, r.size[0] - 1, r.size[1] - 1), 18, fill=(255, 255, 255, 18))
            rd.text((26, (r.size[1] - 36) // 2 - 4), txt, font=F("inter", 34), fill=(240, 244, 250))
            self.rimgs.append((r, status_icon(kind)))
    def render(self, t):
        if not (self.t0 <= t < self.t1): return None
        vis = sum(1 - (1 - min(1, max(0, (t - tr + 0.05) / 0.3))) ** 3 for _, _, tr in self.rows)
        h = int(self.HEAD + max(vis, 0.4) * self.ROWH + 14)
        im = Image.new("RGBA", (self.WD, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, self.WD - 1, h - 1), 30, fill=(12, 26, 56, 225), outline=(120, 200, 255, 60), width=2)
        im.alpha_composite(self.head)
        for i, ((txt, kind, tr), (r, ic)) in enumerate(zip(self.rows, self.rimgs)):
            k = 1 - (1 - min(1, max(0, (t - tr) / 0.28))) ** 3
            if k <= 0: continue
            rr = r.copy(); kb = min(1, max(0, (t - tr - 0.1) / 0.25))
            if kb > 0: sz = max(2, int(46 * (0.6 + 0.4 * kb))); rr.alpha_composite(ic.resize((sz, sz)), (rr.size[0] - 49 - sz // 2, (rr.size[1] - sz) // 2))
            rr.putalpha(rr.getchannel("A").point(lambda v, k=k: int(v * k)))
            y = self.HEAD + i * self.ROWH
            if y + rr.size[1] <= h: im.alpha_composite(rr, (22 + int((1 - k) * 40), y))
        a_in = 1 - (1 - min(1, (t - self.t0) / 0.3)) ** 3; a = min(a_in, min(1, (self.t1 - t) / 0.25))
        im.putalpha(im.getchannel("A").point(lambda v, a=a: int(v * a)))
        return im, int((W - self.WD) / 2), int(self.ypos + (1 - a_in) * 60)
CARDS = []
for cd_ in CFG.get("cards", []):
    title, c, a, b, rows = cd_[:5]; ypos = {"top": 230, "mid": 980}.get(cd_[5] if len(cd_) > 5 else "mid", 980)
    t0, t1 = m(c, a), m(c, b - 0.02)
    rr = [(txt, kind, m(cc, tr)) for txt, kind, cc, tr in rows if m(cc, tr) is not None]
    if t0 is not None and t1 is not None and rr: CARDS.append(InfoCard(title, t0, t1 + 0.02, rr, ypos))

# ---------------------------------------------------------------- B-roll
BROLL = []
for c, a, d, kind, asset in CFG.get("broll", []):
    t0 = m(c, a)
    if t0 is not None and t0 > HOOK_T1 + 0.3: BROLL.append({"t0": t0, "t1": min(DUR, t0 + d), "asset": asset})
_clip_cache = {}
def clip_frame(asset, u, dur):
    name, off = asset.split("@"); off = float(off)
    k = (name, off)
    if k not in _clip_cache:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(off), "-t", f"{dur + 0.2:.2f}", "-i", f"{SRC}/{name}", "-vf",
                              f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        _clip_cache[k] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    fr = _clip_cache[k]; return fr[min(len(fr) - 1, int(u * FPS))]
_img_cache = {}
def img_layers(name):
    """landscape photo: blurred full-bleed background + rounded photo card with shadow"""
    if name not in _img_cache:
        im = Image.open(f"{SRC}/{name}").convert("RGB")
        r = max(W / im.width, H / im.height); bg = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.BICUBIC)
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(28))
        bg = Image.fromarray((np.array(bg).astype(np.float32) * 0.75).astype(np.uint8))
        cw = 980; ch = int(im.height * cw / im.width); card = im.resize((cw, ch), Image.LANCZOS)
        card = Image.fromarray(grade_bright(np.array(card))).convert("RGBA")
        mk = Image.new("L", (cw, ch), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, cw - 1, ch - 1), 36, fill=255); card.putalpha(mk)
        sh = Image.new("RGBA", (cw + 120, ch + 120), (0, 0, 0, 0)); sm = Image.new("L", sh.size, 0)
        ImageDraw.Draw(sm).rounded_rectangle((60, 75, 60 + cw, 75 + ch), 36, fill=150); sh.putalpha(sm.filter(ImageFilter.GaussianBlur(24)))
        sh.alpha_composite(card, (60, 60)); _img_cache[name] = (bg, sh)
    return _img_cache[name]

# ---------------------------------------------------------------- grade (bright & clear) + camera
def grade_bright(rgb):
    x = rgb.astype(np.float32) / 255.0
    x = np.power(np.clip(x, 0, 1), 0.88)                     # brighten mids
    x = np.clip((x - 0.5) * 1.06 + 0.5 + 0.015, 0, 1)        # clean contrast + a touch of exposure
    l = (0.299 * x[..., 0] + 0.587 * x[..., 1] + 0.114 * x[..., 2])[..., None]
    x = np.clip(l + (x - l) * 1.12, 0, 1)                    # saturation
    x[..., 2] = np.clip(x[..., 2] + 0.012, 0, 1)             # neutral-clean whites (tiny cool)
    out = (x * 255).astype(np.uint8)
    bl = cv2.GaussianBlur(out, (0, 0), 1.6)
    return cv2.addWeighted(out, 1.35, bl, -0.35, 0)          # light sharpening for a "clear" look
FACES = json.load(open(f"{WORK}/faces.json")) if os.path.exists(f"{WORK}/faces.json") else None
FRAW = json.load(open(f"{WORK}/faces_raw.json")) if os.path.exists(f"{WORK}/faces_raw.json") else None
FACECLIPS = set(CFG.get("facecam", [getattr(TV, "L", "")]))
STRONG = CFG.get("zoom") == "strong"
KWT = [w["t"] for w in WORDS if is_kw(w["w"])]
def kw_punch(t):
    """quick punch-in on keywords (strong mode): +7% over 0.12 s, eases back over 0.5 s"""
    v = 0.0
    for k in KWT:
        d = t - k
        if -0.12 < d < 0.6: v = max(v, (1 + d / 0.12) if d < 0 else max(0, 1 - d / 0.6) ** 2)
    return 1 + 0.07 * v
def cam(t):
    i = seg_at(t); sg = SEGS[i]; u = t - sg["t"]; ln = max(0.5, sg["n"] / FPS); p = min(1, max(0, u) / ln)
    if STRONG:   # zoom-in / zoom-out alternation across cuts + punch-ins on keywords
        lvs = CFG.get("zoomlv", (1.0, 1.16, 1.06, 1.24)); lv = lvs[i % len(lvs)]
        push = (1 + 0.06 * p) if i % 2 == 0 else (1.07 - 0.07 * p)
        par = lv * kw_punch(t)
    else:
        par = 1.0 if i % 2 == 0 else 1.08
        push = 1 + 0.03 * p
    fc = FRAW[i] if FRAW else (FACES[i] if FACES else None)
    if any(c == sg["clip"] and a <= sg["a"] + 0.05 and sg["b"] - 0.05 <= b for c, a, b in CFG.get("calm", [])):
        z = (1.0 + 0.05 * p) * kw_punch(t) ** 0.5; w, h = W / z, H / z     # product close-up: keep whole frame, gentle push
        return ((W - w) / 2, (H - h) * 0.6, (W - w) / 2 + w, (H - h) * 0.6 + h)
    if sg["clip"] in FACECLIPS and fc:                       # wide shot: frame on the speaker
        cx, cy, fh = fc; zb = min(CFG.get("facezoom", 1.7), max(1.0 if STRONG else 1.2, 0.22 * H / max(fh, 80)))
        z = zb * par * push; w, h = W / z, H / z
        x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - 0.40 * h, 0), H - h)
        return (x0, y0, x0 + w, y0 + h)
    z = par * push; w, h = W / z, H / z; ay = CFG.get("anchor", {}).get(sg["clip"], 0.4)
    return ((W - w) / 2, (H - h) * ay, (W - w) / 2 + w, (H - h) * ay + h)

def compose(rgb, t):
    br = next((b for b in BROLL if b["t0"] <= t < b["t1"]), None)
    if br is not None:
        u = t - br["t0"]; z = 1.0 + 0.06 * u + 0.12 * (1 - min(1, u / 0.2)); w, h = W / z, H / z
        if "@" in br["asset"]:
            base = Image.fromarray(grade_bright(clip_frame(br["asset"], u, br["t1"] - br["t0"]))).resize((W, H), Image.BICUBIC, box=((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2))
        else:
            bg, card = img_layers(br["asset"]); base = bg.copy().convert("RGBA")
            e = 1 - (1 - min(1, u / 0.3)) ** 3; sc = (0.85 + 0.15 * e) * (1 + 0.04 * u)
            cd = card.resize((int(card.width * sc), int(card.height * sc)), Image.BICUBIC)
            if e < 1: cd.putalpha(cd.getchannel("A").point(lambda v, e=e: int(v * e)))
            base.alpha_composite(cd, ((W - cd.width) // 2, int(H * 0.42 - cd.height / 2)))
            base = base.convert("RGB")
    else:
        base = Image.fromarray(rgb).resize((W, H), Image.BICUBIC, box=cam(t))
        i = seg_at(t); u = t - SEGS[i]["t"]
        if i > 0 and u < 0.1:   # zoom-blur punch on cuts
            k = 1 - u / 0.1; s = 1 + 0.08 * k
            big = base.resize((int(W * s), int(H * s)), Image.BILINEAR).crop((int((W * s - W) / 2), int((H * s - H) / 2), int((W * s - W) / 2) + W, int((H * s - H) / 2) + H))
            base = Image.blend(base, big.filter(ImageFilter.GaussianBlur(5 * k)), 0.55 * k)
        base = Image.fromarray(grade_bright(np.array(base)))
    fr = base.convert("RGBA")
    # soft bottom gradient for subtitle legibility
    fr.alpha_composite(BOTTOM)
    hk = hook_layer(t)
    if hk is not None: fr.alpha_composite(hk)
    for cd_ in CARDS:
        r_ = cd_.render(t)
        if r_ and br is None: fr.alpha_composite(r_[0], (r_[1], r_[2]))
    cl = chunk_layer(t, 1500 if any(cd.t0 <= t < cd.t1 for cd in CARDS) else 1440)
    if cl is not None: fr.alpha_composite(cl[0], (0, cl[1]))
    return fr.convert("RGB")
_g = np.zeros((H, W, 4), np.uint8); _a = np.clip((np.linspace(0, 1, H) - 0.62) / 0.38, 0, 1) ** 1.5 * 130
_g[..., 3] = _a[:, None].astype(np.uint8); BOTTOM = Image.fromarray(_g, "RGBA")

# ---------------------------------------------------------------- audio
def build_sfx_mixkit():
    """real recorded SFX (Mixkit Sound Effects Free License), placed per scene"""
    sr = 48000; n = int((DUR + 1) * sr); fx = np.zeros(n, np.float32)
    lib = {}; info = json.load(open(f"{ROOT}/sfx_mk/info.json"))
    def snd(i):
        if i not in lib:
            w = wave.open(f"{ROOT}/sfx_mk/{i}.wav"); lib[i] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return lib[i]
    def add(i, t, g=1.0, align="start", maxdur=None):
        x = snd(str(i)) * g
        if maxdur: k = int(maxdur * sr); x = x[:k].copy(); f = min(len(x), int(0.08 * sr)); x[-f:] *= np.linspace(1, 0, f)
        if align == "peak": t -= info[str(i)]["peak"]
        j = int(max(0, t) * sr); e = min(n, j + len(x)); fx[j:e] += x[:e - j]
    S = CFG.get("sfxmap", {})
    # hook: cinematic intro hit + light pops on the title lines + whoosh into the story
    add(S.get("hook", 2902), 0.0, 0.55, maxdur=2.2); add(3005, 0.05, 0.5); add(3005, 0.22, 0.5)
    add(1492, HOOK_T1, 0.55, "peak")
    # scene changes (new clip or big time jump): soft swoosh on the cut
    for k in range(1, len(SEGS)):
        a, b = SEGS[k - 1], SEGS[k]
        if b["t"] <= HOOK_T1 + 0.05: continue
        if a["clip"] != b["clip"] or abs(b["a"] - a["b"]) > 4: add(166, b["t"], 0.45, "peak")
    for br in BROLL: add(1464, br["t0"], 0.5, "peak")
    for cd in CARDS:
        add(2357, cd.t0 + 0.02, 0.45)
        for txt, kind, tr in cd.rows: add({"ok": 2867, "bad": 946, "up": 2867, "info": 2364}[kind], tr + 0.1, {"ok": 0.32, "bad": 0.22, "up": 0.32, "info": 0.35}[kind], maxdur=0.7)
    # word-triggered scene sounds (per video), e.g. liquid, suction, click, sparkle, coins
    used = []
    for w in WORDS:
        core = re.sub(r"[^\w]", "", w["w"].lower())
        if core in S.get("words", {}):
            i, g = S["words"][core]
            if all(abs(w["t"] - u) > 1.2 for u in used): add(i, w["t"], g, maxdur=1.6); used.append(w["t"])
    for c, t, i, g, *rest in CFG.get("cues", []):   # explicit cues at source times
        tt = m(c, t)
        if tt is not None: add(i, tt, g, rest[0] if rest else "start", rest[1] if len(rest) > 1 else None)
    return fx

def build_audio(out):
    sr = 48000; n = int((DUR + 1) * sr); fx = np.zeros(n, np.float32); r = np.random.default_rng(6)
    def pop():
        t = np.arange(int(0.08 * sr)) / sr; f = 1000 * np.exp(-t * 20) + 420; return 0.4 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 50)
    def whoosh(L=0.3):
        N = int(L * sr); x = r.normal(0, 1, N); y = np.convolve(x, np.ones(14) / 14, "same"); return 0.45 * y * np.sin(np.pi * np.arange(N) / N) ** 2
    def water():   # bubbly "bloop" for water moments
        t = np.arange(int(0.25 * sr)) / sr; f = 300 + 900 * t / 0.25; return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 14)
    def ding():
        t = np.arange(int(0.6 * sr)) / sr; return 0.3 * (np.sin(2 * np.pi * 1318 * t) + 0.6 * np.sin(2 * np.pi * 1976 * t)) * np.exp(-t * 6)
    def tick():
        t = np.arange(int(0.03 * sr)) / sr; return 0.3 * np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 90)
    def riser():
        N = int(0.7 * sr); t = np.arange(N) / sr; f = 200 + 1400 * (t / 0.7) ** 2
        return 0.22 * np.sin(2 * np.pi * np.cumsum(f) / sr) * (t / 0.7) + 0.15 * r.normal(0, 1, N) * (t / 0.7) ** 2
    def boom():
        t = np.arange(int(0.6 * sr)) / sr; return 0.9 * np.sin(2 * np.pi * (50 + 70 * np.exp(-t * 18)) * t) * np.exp(-t * 6)
    def spray():   # aerosol "psssht"
        N = int(0.55 * sr); x = r.normal(0, 1, N); y = x - np.concatenate([[0], x[:-1]]) * 0.6
        env = np.minimum(1, np.arange(N) / (0.03 * sr)) * np.exp(-np.arange(N) / (0.28 * sr)); return 0.16 * y * env
    def sparkle():
        out = np.zeros(int(0.7 * sr))
        for j, f in enumerate((2093, 2637, 3136, 4186)):
            t = np.arange(int(0.45 * sr)) / sr; o = int(j * 0.06 * sr); out[o:o + len(t)] += 0.12 * np.sin(2 * np.pi * f * t) * np.exp(-t * 9)
        return out
    def click():
        t = np.arange(int(0.025 * sr)) / sr; return 0.45 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 160) + 0.2 * r.normal(0, 1, len(t)) * np.exp(-t * 300)
    def zoomin():
        N = int(0.18 * sr); t = np.arange(N) / sr; f = 300 + 2200 * (t / 0.18) ** 2
        return 0.10 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * t / 0.18) + 0.12 * np.convolve(r.normal(0, 1, N), np.ones(6) / 6, "same") * np.sin(np.pi * t / 0.18)
    lib = {"spray": spray(), "sparkle": sparkle(), "click": click(), "zoomin": zoomin(), "pop": pop(), "whoosh": whoosh(), "swish": whoosh(0.22) * 0.6, "water": water(), "ding": ding(), "tick": tick(), "riser": riser(), "boom": boom()}
    def add(k, t, g=1.0):
        s = lib[k] * g; i = int(max(0, t) * sr)
        if i < n - len(s): fx[i:i + len(s)] += s
    add("boom", 0.03); add("pop", 0.08); add("pop", 0.25)
    add("riser", HOOK_T1 - 0.6, 0.8); add("whoosh", HOOK_T1 - 0.05)
    for w in WORDS:
        core = re.sub(r"[^\w]", "", w["w"].lower())
        if core in getattr(TV, "WATER", ("serap", "diserap", "serapan", "air", "licin", "basah", "perah", "penuh")): add("water", w["t"] + 0.02, 0.8)
        elif is_kw(w["w"]): add("pop", w["t"], 0.55)
        if core in ("kuning", "approved"): add("ding", w["t"] + 0.08)
        if STRONG:
            if core in TV.SPRAY: add("spray", w["t"] + 0.05, 0.9)
            if core in TV.SPARKLE: add("sparkle", w["t"] + 0.05, 1.0)
            if core in TV.CLICK: add("click", w["t"], 1.0)
            if is_kw(w["w"]): add("zoomin", w["t"] - 0.12, 0.8)
    for i, sg in enumerate(SEGS[1:], 1):
        if STRONG or i % 2 == 0: add("swish", sg["t"] - 0.08, 0.6)
    for b in BROLL: add("whoosh", b["t0"] - 0.1)
    for cd in CARDS:
        add("swish", cd.t0 - 0.05, 0.9)
        for _, _, tr in cd.rows: add("tick", tr + 0.1, 1.4)
    if CFG.get("sfx") == "mixkit": fx = build_sfx_mixkit()
    with wave.open(f"{WORK}/sfx.wav", "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes((np.clip(fx, -1, 1) * 32767).astype(np.int16).tobytes())
    voice = "highpass=f=80,afftdn=nr=10:nf=-35,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,deesser=i=0.3,acompressor=threshold=-20dB:ratio=2.8:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000"
    fc = (f"[0:a]{voice},apad,atrim=end={DUR},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo[v];"
          f"[1:a]volume={CFG.get('sfxvol', 0.4)},aformat=channel_layouts=stereo[f];[v][f]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]")
    ins = ["-i", f"{WORK}/speaker.mov", "-i", f"{WORK}/sfx.wav"]
    if CFG.get("music"):   # optional low music bed (CC0), looped, faded out at the end
        mp, mv = CFG["music"]; ins += ["-stream_loop", "-1", "-i", f"{ROOT}/{mp}"]
        fc = fc.replace("[v][f]amix=inputs=2", f"[2:a]volume={mv},atrim=end={DUR},afade=t=in:d=0.8,afade=t=out:st={max(0, DUR - 1.5):.2f}:d=1.5,aformat=channel_layouts=stereo[m];[v][f][m]amix=inputs=3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[a]", "-c:a", "pcm_s16le", out], check=True)

if __name__ == "__main__":
    test = [float(x) for x in os.environ.get("TEST", "").split(",") if x]
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{WORK}/speaker.mov", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    FB = W * H * 3
    if test:
        tiles = []; i = 0; want = sorted(test)
        while want:
            t = i / FPS; buf = dec.stdout.read(FB)
            if len(buf) < FB: break
            if abs(t - want[0]) < 0.5 / FPS: tiles.append(compose(np.frombuffer(buf, np.uint8).reshape(H, W, 3), t).resize((540, 960))); want.pop(0)
            i += 1
        cols = 4; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (540 * cols, 960 * rows))
        for k, im in enumerate(tiles): sh.paste(im, ((k % cols) * 540, (k // cols) * 960))
        sh.save(f"{WORK}/test.jpg", quality=85); dec.kill(); sys.exit()
    aud = f"{WORK}/audio.wav"; build_audio(aud)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{DUR:.3f}", f"{WORK}/final.mp4"], stdin=subprocess.PIPE)
    nf = int(round(DUR * FPS))
    for i in range(nf):
        buf = dec.stdout.read(FB)
        if len(buf) < FB: break
        enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(H, W, 3), i / FPS).tobytes())
    enc.stdin.close(); enc.wait(); dec.kill(); print("done", KEY, DUR)
