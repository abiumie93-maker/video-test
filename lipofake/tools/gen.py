"""shared V helper (copied from lipo6/tools/gen.py; videos live in gen_c.py)."""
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
  .cnt { position:absolute; left:0; right:0; z-index:33; text-align:center; pointer-events:none; }
  .cnt .d { position:absolute; left:0; right:0; top:0; opacity:0; font-family:'Playfair Display'; font-weight:700; font-size:250px;
            line-height:1; color:#fff; text-shadow:0 8px 40px rgba(0,0,0,.6); }
  .cnt .k { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:262px; opacity:0; padding:8px 30px 12px;
            border-radius:999px; background:#F7C948; color:#1a1406; font-family:Montserrat; font-weight:900; font-size:52px; }
  .ff { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:34; opacity:0; padding:10px 30px 14px;
        border-radius:999px; background:rgba(12,14,22,.62); color:#fff; font-family:Montserrat; font-weight:800; font-size:46px; }
  .chk .r i.x { background:#E5484D; color:#fff; }
  .proof { position:absolute; left:0; right:0; margin:0 auto; z-index:34; opacity:0; background:#fff; padding:18px; border-radius:22px;
           box-shadow:0 0 0 6px #5BE37D, 0 30px 70px rgba(0,0,0,.55); }
  .proof img { display:block; width:100%; border-radius:8px; }
  .proof .src { font-family:Montserrat; font-weight:700; font-size:24px; color:#5a5d66; margin-top:10px; }
  .disc { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:35; opacity:0; padding:6px 18px 8px;
          border-radius:12px; background:rgba(12,14,22,.6); color:#e9e9ee; font-family:Montserrat; font-weight:600; font-size:26px; }
"""
_db = {}

GAIN = {}
L = {}
EXTRA = []
DROP = []
WORDS[:] = [x for x in WORDS if not any(x["file"] == f and abs(x["start"] - t) < .005 for f, t in DROP)]
WORDS.extend(dict(text=t, start=a, end=b, file=f) for f, t, a, b in EXTRA)
WORDS.sort(key=lambda x: (x["file"], x["start"]))
FOOT = "assets/footage/"


class V:
    def __init__(self, name, talk=(), text_top=1130):
        self.name = name
        self.E = Edit()
        self.X = Expl(self.E, WORDS, list(talk), text_top=text_top, root=ROOT)
        self.X.cap_fix.update({"Kuning.": "kuning.", "39%": "39%", "52%": "52%"})
        self.E.css.append(CSS)
        self.A, self.H = self.E.js.append, self.E.html.append
        self.n = 0
        self.holds = []
        # dark glass backing behind key lines / section labels
        for meth, pre in (("title", "tt"), ("section", "sc")):
            orig = getattr(self.X, meth)
            def wrap(*a, _o=orig, _p=pre, **k):
                _o(*a, **k)
                t0 = min(q[3] for row in a[0] for q in row) if _p == "tt" else a[2]   # backing appears with the first word
                i = f"{_p}{self.X.n}"
                self.A(f'tl.fromTo("#{i}", {{backgroundColor:"rgba(12,14,22,0)"}}, {{backgroundColor:"rgba(12,14,22,.5)", duration:.2}}, {r3(max(0, t0 - .05))});')
                return i
            setattr(self.X, meth, wrap)

    def uid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def say(self, key, picture=True):
        clip, a, b = L[key]
        s = self.E.say(key, a, b, clip=clip)
        s["gain"] = GAIN[clip]
        if picture:
            self.E.synced(s)
        return s

    def hold(self, d):
        a = self.E.hold(d)
        self.holds.append((a, self.E.t))
        return a

    def w(self, s, word, near=None):
        return self.X.w(s, word, near)

    def end(self, s):
        return self.X.end(s)

    def thumb(self, n=1):
        """frame 0 = thumbnail: first n parts of the first title already on screen, with its backing."""
        E = self.E
        ids = [f"#tt1_0_{k}" for k in range(n)]
        E.js[:] = [l for l in E.js if not (any(l.startswith(f'tl.fromTo("{i}"') for i in ids) or (l.startswith('tl.fromTo("#tt1",') and "backgroundColor" in l))]
        E.js.append(f'tl.set("{", ".join(ids)}", {{opacity:1, y:0, filter:"blur(0px)"}}, 0); tl.set("#tt1", {{backgroundColor:"rgba(12,14,22,.5)"}}, 0);')

    def broll(self, src, t0, t1, ms=0.0, push=1.12, s0=1.0, sfx="whoosh-short", style="", layer=1):
        """full-frame clip over the talk (his voice continues), slow push, quick fade in."""
        sid = self.E.shot(t0, t1 - t0, FOOT + src + ".mp4", ms, layer=layer, style=style)
        self.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:{r3(s0 * 1.06)}}}, {{opacity:1, scale:{s0}, duration:.18, ease:"power2.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .18)}, ease:"none"}}, {r3(t0 + .18)});')
        if sfx:
            self.E.fx(sfx, t0, .35)
        return sid

    def old(self, t0, t1, ms, push=1.9):
        """his old night-install edit (e0917): crop the burned captions away (zoom from the bottom)."""
        return self.broll("e0917_002816", t0, t1, ms, s0=1.78, push=push, style="transform-origin:50% 100%;", sfx=None)

    def behind(self, src, t0, t1, ms=0.0, **k):
        return self.X.behind(FOOT + src + ".mp4", t0, t1, ms=ms, **k)

    def checklist(self, items, t1, top=1080):
        i = self.uid("ck")
        items = [it if len(it) == 3 else (*it, "v") for it in items]     # (text, t[, "x" = red cross])
        rows = "".join(f'<div id="{i}_{k}" class="r">' + ('<i class="x">&#10007;</i>' if m == "x" else '<i>&#10003;</i>') + f'{txt}</div>'
                       for k, (txt, _, m) in enumerate(items))
        self.H(f'      <div id="{i}" class="chk" style="top:{top}px">{rows}</div>')
        for k, (_, t, _m) in enumerate(items):
            self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, x:-60, scale:.9}}, {{opacity:1, x:0, scale:1, duration:.3, ease:"back.out(1.6)"}}, {r3(t)});')
            self.E.fx("pop", t, .4)
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.X.quiet.append((r3(items[0][1] - .05), r3(t1)))

    def bignum(self, txt, t0, t1, top=1050, color="#fff", size=230):
        i = self.uid("bn")
        self.H(f'      <div id="{i}" class="big" style="top:{top}px;color:{color};font-size:{size}px">{txt}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.6, filter:"blur(14px)"}}, {{opacity:1, scale:1, filter:"blur(0px)", duration:.22, ease:"expo.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.12}}, {r3(t1 - .12)});')
        self.X.quiet.append((r3(t0 - .05), r3(t1)))
        self.E.fx("pop", t0, .5)

    def counter(self, segs, t1, top=900, final_word="keping"):
        """count-along: each spoken number flips in big (Playfair), gold 'keping' pill under the last one.
        segs = [(seg, [(number, src_second), ...])]"""
        i = self.uid("cn")
        nums = [(str(n), r3(s["out"] + t - s["src_in"])) for s, lst in segs for n, t in lst]
        ds = "".join(f'<div id="{i}_{k}" class="d">{n}</div>' for k, (n, _) in enumerate(nums))
        self.H(f'      <div id="{i}" class="cnt" style="top:{top}px">{ds}<div id="{i}_k" class="k">{final_word}</div></div>')
        for k, (n, t) in enumerate(nums):
            nxt = nums[k + 1][1] if k + 1 < len(nums) else t1
            self.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, scale:1.35, y:-20}}, {{opacity:1, scale:1, y:0, duration:.12, ease:"expo.out"}}, {r3(t - .02)});')
            if k + 1 < len(nums):
                self.A(f'tl.set("#{i}_{k}", {{opacity:0}}, {r3(nxt - .02)});')
            else:
                self.A(f'tl.to("#{i}_{k}", {{opacity:0, duration:.15}}, {r3(t1 - .15)});')
            self.E.fx("click-soft", t, .22)
        tl_ = nums[-1][1]
        self.A(f'tl.fromTo("#{i}_k", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {r3(tl_ + .1)});')
        self.A(f'tl.to("#{i}_k", {{opacity:0, duration:.15}}, {r3(t1 - .15)});')
        self.X.quiet.append((r3(nums[0][1] - .1), r3(t1)))
        return nums

    def pill(self, txt, t0, t1, top=1500):
        i = self.uid("ff")
        self.H(f'      <div id="{i}" class="ff" style="top:{top}px">{txt}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:16}}, {{opacity:1, y:0, duration:.18, ease:"power2.out"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{opacity:0, duration:.15}}, {r3(t1 - .15)});')

    def proof(self, img, t0, t1, top=150, w=860, src=None, rot=-2, blur=True):
        """article screenshot as a white card (green outline); his voice continues. His face sits high in these
        clips, so by default the talking head behind the card is blurred + dimmed (the card is the subject)."""
        i = self.uid("pf")
        if blur:
            self.A(f'tl.to("#cam", {{filter:"blur(16px) brightness(.62)", duration:.25, ease:"power2.out"}}, {r3(t0)});')
            self.A(f'tl.to("#cam", {{filter:"blur(0px) brightness(1)", duration:.35, ease:"power2.inOut"}}, {r3(t1 - .3)});')
        s = f'<div class="src">{src}</div>' if src else ""
        self.H(f'      <div id="{i}" class="proof" style="top:{top}px;width:{w}px"><img src="{img}"/>{s}</div>')
        self.A(f'tl.fromTo("#{i}", {{opacity:0, y:70, rotation:{rot * 2}, scale:.92}}, {{opacity:1, y:0, rotation:{rot}, scale:1, duration:.4, ease:"back.out(1.5)"}}, {r3(t0)});')
        self.A(f'tl.to("#{i}", {{scale:1.04, duration:{r3(max(.3, t1 - t0 - .65))}, ease:"none"}}, {r3(t0 + .4)});')
        self.A(f'tl.to("#{i}", {{opacity:0, y:-30, duration:.22}}, {r3(t1 - .22)});')
        self.E.fx("pop", t0 + .05, .45)
        return i

    def disc(self, txt, t0, t1, top=1840):
        i = self.uid("dc")
        self.H(f'      <div id="{i}" class="disc" style="top:{top}px">{txt}</div>')
        self.A(f'tl.to("#{i}", {{opacity:1, duration:.3}}, {r3(t0)}); tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')

    def ease(self, t, s=1.12, x=0):
        self.E.zoom.append((r3(t), "ease", s, x))

    def finish(self, music, v_end, total, follow_bg, shop):
        X, E = self.X, self.E
        # picture under the shop card once his voice ends (blurred), then the follow card's own background
        E.shot(v_end, r3(shop[-1] - v_end), follow_bg[0], max(0, follow_bg[1] - 1.5), style="filter:blur(8px) brightness(.85); transform:scale(1.08);")
        X.shop(*shop)
        X.follow(shop[-1], total, bg=follow_bg)
        X.captions()
        X.camera()
        X.fade_out(total)
        # music: original track, low under the voice, up in the voiceless montage holds and on the end cards
        m = [(0, .13)]
        for a, b in self.holds:
            m += [(r3(a - .05), .13), (r3(a + .3), .42), (r3(b - .3), .42), (r3(b + .05), .13)]
        m += [(r3(v_end - .1), .13), (r3(v_end + .5), .4), (r3(total - .5), .4), (total, 0)]
        E.music = m
        proj = os.path.join(ROOT, self.name)
        write_project(E, proj, total, card_lift=False, bg="#000")
        p = json.load(open(os.path.join(proj, "edit-plan.json")))
        p["music_file"] = f"assets/music/{music}.wav"
        json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
        if not os.path.lexists(os.path.join(proj, "assets")):
            os.symlink("../assets", os.path.join(proj, "assets"))
        X.make_cutouts()
        print(self.name, "voice ends", r3(v_end), "total", total)


#__VIDEOS__
T = lambda *rows: [list(r) for r in rows]
LIPO = ("assets/img/lipoc.jpg", "LIPO-C<br><i>Narinar</i>", "liposomal vitamin C<br>improved formula &middot; 10 sachet", "&#10003; ada di beg kuning")
DISC = "supplement &middot; bukan pengganti rawatan doktor"


# =========================================================================================== v1: LEPAS OPERASI
