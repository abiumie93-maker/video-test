"""GOKOCO Smart Massage Comb — talking-head promo (~1 min), EXPLAINER look, beg kuning + FOLLOW @khalidkacak.
  python3 tools/mkwords.py && python3 tools/gen.py   -> v1/ (Hyperframes project + edit-plan.json)
  bash tools/fin.sh v1 SIKAT_GokocoSmartComb   -> render + mix (ORIGINAL music from tools/music.py, ducked) -> renders/

User brief (2026-12-13): hook 3 s up front; his talking clip is the main track with zoom in/out on stressed words;
product clips as B-roll when a feature is named; Malay captions following his words; SFX + ORIGINAL music that TikTok
won't mute (synthesized from scratch by tools/music.py, nothing to fingerprint); new cover with his face.
Footage: m = 3-min selfie review (voice), p<HHMMSS> = silent-ish product close-ups (box, comb, oil bullet, pins, lights).
raw/snaptik_* is someone else's TikTok (watermark "Dilarang Reupload"): reference only, NOT used.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(os.path.dirname(HERE)), "explainer", "tools"))
from common import Edit, write_project, ROOT, WORDS
from expl import Expl, r3

CSS = """
  .ttl, .sec { padding:22px 44px 30px; border-radius:38px; }
  .cap { background:rgba(12,14,22,.5); padding:6px 22px 10px; border-radius:20px; }
  .chk { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:33; display:flex; flex-direction:column;
         align-items:flex-start; gap:18px; }
  .chk .r { opacity:0; display:flex; align-items:center; gap:18px; padding:14px 36px 16px 16px; border-radius:999px; background:#fff;
            font-family:Montserrat; font-weight:800; font-size:52px; color:#15161c; box-shadow:0 14px 34px rgba(0,0,0,.35); white-space:nowrap; }
  .chk .r i { font-style:normal; width:64px; height:64px; border-radius:50%; background:#3DDC84; color:#06210f; display:flex;
              align-items:center; justify-content:center; font-size:40px; font-weight:900; }
  .big { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:33; opacity:0; font-family:'Playfair Display';
         font-weight:700; font-size:230px; line-height:1; color:#fff; text-shadow:0 8px 40px rgba(0,0,0,.55); }
"""
_db = {}

# voice (source seconds of m), checked by re-transcribing each piece
L = {
    "H1": (106.95, 108.85),   # Allah sedapnya.
    "H2": (108.90, 111.45),   # Sambil urut, sambil sikat rambut.
    "I1": (3.35, 8.90),       # Guys, dah tahun 2027 dah. Takkan korang masih sikat rambut guna cara lama lagi.
    "I3": (11.48, 13.80),     # Kita dah pakai smart comb.
    "P1a": (18.05, 20.83),    # So yang ni adalah Gokoco smart comb yang mana
    "P1b": (21.28, 24.72),    # dia ada tempat letak minyak rambut guys.
    "P2": (24.76, 28.65),     # Korang boleh letak minyak rambut, ... toner, ... hair serum.
    "P3": (30.62, 33.12),     # Korang masukkan peluru ni dalam ni.
    "P4": (33.12, 35.45),     # So dekat depan ni, ada tempat tekan-tekan.
    "P5a": (35.50, 39.33),    # So bila korang sikat rambut tu, korang tekan-tekan tu
    "P5b": (42.30, 45.75),    # dia akan diserap oleh korang punya akar-akar rambut.
    "S1": (47.58, 50.20),     # So mestilah dia ada feature smart.
    "CL0": (50.25, 51.75),    # So dekat sini ada 3 color
    "CL1": (153.10, 153.90),  # satu
    "CL2": (155.30, 156.00),  # dua
    "CL3": (157.20, 157.90),  # tiga
    "IR1": (77.05, 78.95),    # Yang ni adalah infrared light.
    "IR2": (79.22, 82.85),    # So yang ni dia memang membantu untuk penyerapan yang lebih baik
    "M1": (162.90, 164.52),   # Sekejap slow, sekejap laju. (said twice in the source; first take only)
    "R2": (124.20, 129.00),   # Sambil sikat rambut, sambil urut kepala guys. Sedap ni layan.
    "C1": (170.45, 176.20),   # So guys, kat mana korang nak dapatkan? Macam biasa, korang checkout terus kat beg kuning bawah tu. Harga tengah berbaloi sekarang.
}
# words for captions / timing in the two clipped "satu dua tiga" bits (the transcript has them smeared over 153-162)
EXTRA = [("Guys,", 3.37, 3.66), ("dah", 3.67, 3.86), ("tahun", 3.87, 4.20), ("2027", 4.22, 4.98), ("dah.", 5.00, 5.32),
         ("satu", 153.30, 153.70), ("dua", 155.50, 155.85), ("tiga", 157.40, 157.80),
         ("Sekejap", 162.95, 163.30), ("slow,", 163.32, 163.76), ("sekejap", 163.86, 164.06), ("laju.", 164.06, 164.48),
         ("Yang", 77.15, 77.36), ("ni", 77.36, 77.48), ("adalah", 77.48, 77.76), ("infrared", 77.76, 78.37), ("light.", 78.37, 78.88)]
WORDS[:] = [x for x in WORDS if not (x["file"] == "m" and (152.5 < x["start"] < 170 or 70 < x["start"] < 79.2 or x["start"] < 5.4))]
WORDS.extend(dict(text=t, start=a, end=b, file="m") for t, a, b in EXTRA)
WORDS.sort(key=lambda x: (x["file"], x["start"]))


class V:
    def __init__(self, name, text_top=1130):
        self.name = name
        self.E = Edit()
        self.X = Expl(self.E, WORDS, ["m"], text_top=text_top, root=ROOT)
        self.X.cap_fix.update({"Gokoco": "Gokoco", "2027": "2027"})
        self.E.css.append(CSS)
        self.A, self.H = self.E.js.append, self.E.html.append
        self.n = 0
        # dark glass backing behind key lines / section labels (white text sits on his busy shirt print otherwise)
        for meth, pre in (("title", "tt"), ("section", "sc")):
            orig = getattr(self.X, meth)
            def wrap(*a, _o=orig, _p=pre, **k):
                _o(*a, **k)
                t0 = a[1] if _p == "tt" else a[2]
                i = f"{_p}{self.X.n}"
                self.A(f'tl.fromTo("#{i}", {{backgroundColor:"rgba(12,14,22,0)"}}, {{backgroundColor:"rgba(12,14,22,.5)", duration:.2}}, {r3(max(0, t0 - .05))});')
            setattr(self.X, meth, wrap)

    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def say(self, key):
        a, b = L[key]
        s = self.E.say(key, a, b, clip="m")
        s["gain"] = 1.0
        self.E.synced(s)
        return s

    def w(self, s, word, near=None):
        return self.X.w(s, word, near)

    def end(self, s):
        return self.X.end(s)

    def broll(self, src, t0, t1, ms=0.0, push=1.12, s0=1.0, sfx="whoosh-short"):
        """full-frame product clip over the talk (his voice continues), slow push, quick fade in."""
        sid = self.E.shot(t0, t1 - t0, src, ms, layer=1)
        self.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:{s0 * 1.06}}}, {{opacity:1, scale:{s0}, duration:.18, ease:"power2.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .18)}, ease:"none"}}, {r3(t0 + .18)});')
        if sfx:
            self.E.fx(sfx, t0, .35)
        return sid

    def checklist(self, items, t1, top=1080):
        i = self.uid("ck")
        rows = "".join(f'<div id="{i}_{k}" class="r"><i>&#10003;</i>{txt}</div>' for k, (txt, _) in enumerate(items))
        self.H(f'      <div id="{i}" class="chk" style="top:{top}px">{rows}</div>')
        for k, (_, t) in enumerate(items):
            self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, x:-60, scale:.9}}, {{opacity:1, x:0, scale:1, duration:.3, ease:"back.out(1.6)"}}, {r3(t)});')
            self.E.fx("pop", t, .4)
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.X.quiet.append((r3(items[0][1] - .05), r3(t1)))

    def bignum(self, txt, t0, t1, top=1050, color="#fff"):
        i = self.uid("bn")
        self.H(f'      <div id="{i}" class="big" style="top:{top}px;color:{color}">{txt}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.6, filter:"blur(14px)"}}, {{opacity:1, scale:1, filter:"blur(0px)", duration:.22, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.12}}, {r3(t1 - .12)});')
        self.X.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("pop", t0, .5)

    def ease(self, t, s=1.12, x=0):
        """smooth zoom in/out on a new sentence (camera)."""
        self.E.zoom.append((r3(t), "ease", s, x))


def build():
    v = V("v1"); X, E = v.X, v.E
    T = lambda *rows: [list(r) for r in rows]
    h1 = v.say("H1"); h2 = v.say("H2"); i1 = v.say("I1"); i3 = v.say("I3")
    p1a = v.say("P1a"); p1b = v.say("P1b"); p2 = v.say("P2"); p3 = v.say("P3"); p4 = v.say("P4")
    p5a = v.say("P5a"); p5b = v.say("P5b"); s1 = v.say("S1"); cl0 = v.say("CL0")
    c1_ = v.say("CL1"); c2_ = v.say("CL2"); c3_ = v.say("CL3"); ir1 = v.say("IR1"); ir2 = v.say("IR2")
    m1 = v.say("M1"); r2 = v.say("R2"); c1 = v.say("C1")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    # ------------------------------------------------ HOOK (0-3.8 s): eyes closed, combing — "Allah sedapnya"
    X.title(T([("Allah", "sr", 96, .02)], [("sedapnya!", "sn gd", 136, v.w(h1, "sedapnya"))]), 0, v.end(h1), sfx="impact-bass-1")
    # frame 0 = thumbnail: "Allah" already on screen with its backing
    E.js[:] = [l for l in E.js if not (l.startswith('tl.fromTo("#tt1_0_0"') or (l.startswith('tl.fromTo("#tt1",') and "backgroundColor" in l))]
    E.js.append('tl.set("#tt1_0_0", {opacity:1, y:0, filter:"blur(0px)"}, 0); tl.set("#tt1", {backgroundColor:"rgba(12,14,22,.5)"}, 0);')
    X.title(T([("sambil", "sr", 92, v.w(h2, "Sambil")), ("urut", "sn gd", 128, v.w(h2, "urut"))],
              [("sambil", "sr", 92, v.w(h2, "sambil", near=109.9)), ("sikat", "sn", 128, v.w(h2, "sikat"))]), h2["out"], v.end(h2))
    X.punch(v.w(h2, "sikat"), 1.16)

    # ------------------------------------------------ problem: 2027, still the old comb?
    X.leak(i1["out"])
    X.title(T([("dah tahun", "sr", 92, v.w(i1, "tahun"))], [("2027", "sn gd", 150, v.w(i1, "2027"))]), v.w(i1, "tahun"), v.w(i1, "Takkan"))
    X.title(T([("masih sikat", "sr", 92, v.w(i1, "sikat"))], [("cara lama?", "sn rd", 124, v.w(i1, "lama"))]),
            v.w(i1, "sikat"), v.end(i1), sfx="error")
    v.ease(v.w(i1, "Takkan"), 1.12)
    v.broll("assets/footage/p123257.mp4", i3["out"], v.end(i3), ms=.2)
    X.title(T([("kita dah pakai", "sr", 88, v.w(i3, "pakai"))], [("smart comb", "sn gd", 128, v.w(i3, "smart"))]), i3["out"], v.end(i3))

    # ------------------------------------------------ 1) oil / serum chamber
    v.broll("assets/footage/p123627.mp4", p1a["out"] + .9, v.end(p1a), ms=.3)            # box: "Gokoco smart comb"
    X.title(T([("GOKOCO", "sn", 124, v.w(p1a, "Gokoco"))], [("smart comb", "sr gd", 100, v.w(p1a, "smart"))]),
            v.w(p1a, "Gokoco"), v.end(p1a))
    v.broll("assets/footage/p123433.mp4", p1b["out"], v.end(p1b), ms=.2)                   # the oil bullet
    X.section(1, [("tempat letak minyak", v.w(p1b, "letak"))], p1b["out"] + .1, v.end(p1b))
    v.broll("assets/footage/p123448.mp4", p2["out"], v.end(p2), ms=0, sfx=None)
    v.checklist([("minyak rambut", v.w(p2, "minyak")), ("toner", v.w(p2, "toner")), ("hair serum", v.w(p2, "serum"))], v.end(p2))
    v.broll("assets/footage/p123502.mp4", p3["out"], v.end(p3), ms=.2)                     # bullet into the comb
    X.punch(v.w(p3, "peluru"))
    v.broll("assets/footage/p123514.mp4", p4["out"] + .3, v.end(p4), ms=0)                 # finger on the pins
    X.title(T([("tempat", "sr", 92, v.w(p4, "tempat"))], [("tekan-tekan", "sn gd", 124, v.w(p4, "tekan"))]), v.w(p4, "tempat"), v.end(p4))
    v.ease(p5a["out"] + .3, 1.1)
    X.punch(v.w(p5a, "tekan"))
    X.title(T([("terus ke", "sr", 90, v.w(p5b, "diserap"))], [("akar rambut", "sn gd", 124, v.w(p5b, "akar"))]), v.w(p5b, "diserap"), v.end(p5b))

    # ------------------------------------------------ 2) smart: 3 colours + infrared
    X.section(2, [("feature smart", v.w(s1, "feature"))], v.w(s1, "mestilah"), v.end(s1), color="gd")
    v.broll("assets/footage/p123411.mp4", s1["out"], v.end(s1), ms=3.2, sfx=None)          # lights switching on
    X.title(T([("ada", "sr", 92, v.w(cl0, "ada")), ("3 warna", "sn gd", 124, v.w(cl0, "3"))]), v.w(cl0, "ada"), v.end(cl0))
    X.punch(v.w(cl0, "3"))
    for s, n in ((c1_, "1"), (c2_, "2"), (c3_, "3")):
        v.bignum(n, v.w(s, {"1": "satu", "2": "dua", "3": "tiga"}[n]) - .05, v.end(s), top=1180)
    X.title(T([("lampu", "sr", 92, v.w(ir1, "Yang")), ("infrared", "sn rd", 124, v.w(ir1, "infrared"))]), ir1["out"], v.end(ir1))
    X.punch(v.w(ir1, "infrared"))
    v.broll("assets/footage/p123411.mp4", ir2["out"] + .2, v.end(ir2), ms=3.4, sfx=None)

    # ------------------------------------------------ massage modes
    X.title(T([("sekejap", "sr", 90, v.w(m1, "Sekejap")), ("slow", "sn", 120, v.w(m1, "slow"))],
              [("sekejap", "sr", 90, v.w(m1, "sekejap", near=163.9)), ("laju", "sn gd", 120, v.w(m1, "laju"))]), m1["out"], v.end(m1) + .35)
    X.punch(v.w(m1, "laju"))
    v.ease(r2["out"] + .2, 1.1)
    X.title(T([("sedap", "sn gd", 136, v.w(r2, "Sedap"))], [("ni layan!", "sr", 96, v.w(r2, "layan"))]), v.w(r2, "Sedap"), v.end(r2))
    X.punch(v.w(r2, "Sedap"), 1.16)

    # ------------------------------------------------ CTA: beg kuning, then follow
    v.broll("assets/footage/p123545.mp4", c1["out"], v.w(c1, "Macam"), ms=0)
    X.punch(v.w(c1, "beg"))
    E.shot(v_end, total - v_end, "assets/footage/m.mp4", 178.3, style="filter:blur(6px) brightness(.9);")
    X.shop("assets/img/sikat.jpg", "GOKOCO<br><i>Smart Comb</i>", "sikat + urut kepala<br>3 warna lampu &middot; mod urut",
           "&#10003; ada di beg kuning", v.w(c1, "checkout"), shop_end)
    X.follow(shop_end, total, bg=("assets/footage/m.mp4", 178.6))

    X.captions()
    X.camera()
    X.fade_out(total)
    # music: original track, low under the voice (he talks the whole way), up on the end card
    E.music = [(0, .13), (v_end - .1, .13), (v_end + .5, .4), (total - .5, .4), (total, 0)]
    proj = os.path.join(ROOT, v.name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/original.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    print("voice ends", r3(v_end), "total", total)


if __name__ == "__main__":
    build()
