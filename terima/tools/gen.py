"""TERIMA KASIH — ucapan penghargaan selepas pembedahan kaki (Wad Anggerik, KPJ Seremban, 9-11 Dis 2026). Video kenangan /
penghargaan (BUKAN promo): talking head c1211_192843 (dia berdiri bertongkat di wad, hari dibenarkan balik), klip-klip
penginapan diselit sebagai b-roll penuh + b-roll DI BELAKANG dia (cutout), kad kredit nama (doktor), kapsyen BM, SFX,
muzik ORIGINAL lembut (tools/music.py varian 4, tiada dram), penutup kad kertas "Terima kasih" + FOLLOW @khalidkacak.
  python3 tools/mkwords.py && python3 tools/gen.py ;  NOMUSIC= bash tools/fin.sh v1 TERIMAKASIH_KPJSeremban
Brief (2026-12-13): "Buatkan 1 video ucapan terima kasih saya.. Selitkan video video klip di background.. Nama Dr Pakar Bedah:
Assoc. Prof. Dr. Syah Irwan: Foot & Ankle Surgeon, Dr Pakar Bius: Assoc. Prof. Dr. Azizul, Staff Bilik Bedah, Staff Wad Anggerik,
& Seluruh Warga KPJ Seremban. Yang jaga saya kat ward, isteri saya.. Sy guna PRU BSN takaful.."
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
  .cred { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; max-width:960px; z-index:34; opacity:0; background:#fff;
          border-radius:30px; padding:26px 46px 30px 52px; box-shadow:0 30px 70px rgba(0,0,0,.5); text-align:left; }
  .cred::before { content:""; position:absolute; left:0; top:22px; bottom:22px; width:12px; border-radius:0 8px 8px 0; background:#F7C948; }
  .cred .k { font-family:Montserrat; font-weight:800; font-size:28px; letter-spacing:.16em; color:#B07C0A; }
  .cred .n { font-family:'Playfair Display'; font-weight:700; font-size:60px; line-height:1.08; color:#14151b; margin-top:6px; white-space:nowrap; }
  .cred .s { font-family:Montserrat; font-weight:600; font-style:italic; font-size:34px; color:#5a5d66; margin-top:8px; }
  .chk .r i.h { background:#F7C948; color:#7a1020; }
  .paper { position:absolute; left:0; right:0; margin:0 auto; width:900px; background:#FFF8E7; border-radius:16px; opacity:0; z-index:36;
           box-shadow:0 24px 60px rgba(0,0,0,.5); color:#1d1d1f; }
  .paper::before { content:""; position:absolute; left:50%; top:-20px; width:190px; height:42px; margin-left:-95px; background:rgba(255,201,40,.85); border-radius:3px; }
  .hand { position:absolute; font-family:'Caveat',cursive; font-weight:700; color:#1d1d1f; line-height:1.05; white-space:nowrap; clip-path:inset(0 100% 0 0); padding:0 14px 6px 0; }
  .hand.mk { font-family:'Permanent Marker',cursive; font-weight:400; } .hand.r { color:#D9363E; } .hand.g { color:#9A6A00; } .hand.s { color:#555; }
  .ink { fill:none; stroke:#1d1d1f; stroke-width:6; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1; stroke-dashoffset:1; }
  .ink.r { stroke:#E63434; } .ink.y { stroke:#F2B705; } .ink.thick { stroke-width:11; }
"""
_db = {}

T = "c1211_192843"
GAIN = {T: 4.0}          # phone mic far away in the ward (-30 LUFS) -> about -18
FRAME = "transform:scale(1.28); transform-origin:50% 12%;"   # 4K source: tighter, face high, crutches still in
L = {
    "A": (T, 0.05, 16.50),    # Alhamdulillah, saya dah dibenarkan balik pada hari ini guys. So ini adalah ucapan terakhir saya dekat Wad Anggerik ini. Saya nak ucapkan terima kasih kepada seluruh warga Wad Anggerik. Terutamanya kepada Prof dan juga kepada seluruh nurse-nurse dan PPK yang bekerja di sini.
    "B": (T, 16.80, 31.95),   # Terima kasih juga kepada abang juru X-ray (?), abang guard, abang PPK, kepada Prof, kepada doktor bius dan semua (staff) OT, bilik pembedahan yang telah banyak membantu saya daripada mula-mula saya masuk sampai sekarang.
    "C": (T, 32.30, 39.75),   # terima kasih juga yang tak terhingga kepada isteri saya yang sedang rakam ini, yang telah menjaga saya daripada mula-mula sampai sekarang.
    "D": (T, 42.70, 57.25),   # saya rasa sangat-sangat seronok duduk di KPJ Seremban sebab layanan mereka sangat-sangat bagus dan juga mereka layan kita dengan baik, terutamanya saya sendiri. So pengalaman saya di sini sangat-sangat menggembirakan.
    "E": (T, 57.50, 69.15),   # Dan ini adalah kali pertama setelah saya mencarum selama enam tahun dengan Prudential BSN Takaful. So terima kasih juga kepada Prudential BSN Takaful dan juga kepada agen saya kerana telah banyak membantu. Terima kasih.
    "F": (T, 77.16, 82.40),   # dan doakan saya cepat sembuh. Dan juga terima kasih juga kepada semua ahli keluarga saya dan semua kawan-kawan saya.
    "G": (T, 88.42, 90.95),   # Terima kasih banyak semua. Saya doakan yang terbaik juga kepada semua.
    "H": (T, 91.62, 92.75),   # Assalamualaikum.
}
FOOT = "assets/footage/"
from common import WORDS as _W

class V:
    def __init__(self, name, talk=(), text_top=1130):
        self.name = name
        self.E = Edit()
        self.X = Expl(self.E, WORDS, list(talk), text_top=text_top, root=ROOT)
        self.X.cap_fix.update({"KPJ": "KPJ", "PPK": "PPK", "PPK,": "PPK,", "OT,": "OT,", "BSN": "BSN", "Prof": "Prof", "Prof,": "Prof,", "Wad": "Wad", "Anggerik": "Anggerik", "Anggerik.": "Anggerik.", "Seremban": "Seremban", "Prudential": "Prudential", "Takaful": "Takaful", "Takaful.": "Takaful."})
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

    def checklist(self, items, t1, top=1080, icon="&#10003;"):
        i = self.uid("ck")
        items = [it if len(it) == 3 else (*it, "v") for it in items]     # (text, t[, "x" = red cross])
        rows = "".join(f'<div id="{i}_{k}" class="r">' + ('<i class="x">&#10007;</i>' if m == "x" else (f'<i class="h">{icon}</i>' if icon != "&#10003;" else '<i>&#10003;</i>')) + f'{txt}</div>'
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



def cred(v, k, name, sub, t0, t1, top=1180, blur=False):
    """name credit: white card, gold bar, small caps role, Playfair name, italic line."""
    i = v.uid("cr")
    v.H(f'      <div id="{i}" class="cred" style="top:{top}px"><div class="k">{k}</div><div class="n">{name}</div>' + (f'<div class="s">{sub}</div>' if sub else "") + '</div>')
    v.A(f'tl.fromTo("#{i}", {{opacity:0, x:-80, scale:.94}}, {{opacity:1, x:0, scale:1, duration:.45, ease:"expo.out"}}, {r3(t0)});')
    v.A(f'tl.to("#{i}", {{scale:1.03, duration:{r3(max(.3, t1 - t0 - .7))}, ease:"none"}}, {r3(t0 + .45)});')
    v.A(f'tl.to("#{i}", {{opacity:0, x:60, duration:.25, ease:"power2.in"}}, {r3(t1 - .25)});')
    if blur:
        v.A(f'tl.to("#cam", {{filter:"blur(10px) brightness(.7)", duration:.3}}, {r3(t0)});')
        v.A(f'tl.to("#cam", {{filter:"blur(0px) brightness(1)", duration:.35}}, {r3(t1 - .3)});')
    v.X.quiet.append((r3(t0 - .05), r3(t1)))
    v.E.fx("whoosh-short", t0, .3); v.E.fx("pop", t0 + .2, .35)
    return i


def P(d, cls="", extra=""):
    return f'<path class="ink {cls}" pathLength="1" d="{d}" {extra}/>'


def hand(id_, text, x, y, size, cls=""):
    return f'<div class="hand {cls}" id="{id_}" style="left:{x}px; top:{y}px; font-size:{size}px">{text}</div>'


def v1():
    v = V("v1", talk=[T]); X, E = v.X, v.E
    segs = {}
    for k in "ABCDEFGH":
        segs[k] = v.say(k)
        E.shots[-1]["style"] = FRAME
    a, b, c, d, e, f, g, h = (segs[k] for k in "ABCDEFGH")
    v_end = E.t
    t_end = E.hold(9.6); card_end = E.t
    E.hold(2.8); total = r3(E.t)

    # ---- A: dah boleh balik / ucapan terakhir di Wad Anggerik / seluruh warga / Prof / nurse & PPK
    X.title(T_([("Alhamdulillah,", "sr", 96, .02)], [("dah boleh", "sr", 92, v.w(a, "balik") - .3), ("BALIK", "sn gd", 128, v.w(a, "balik"))]),
            0, v.w(a, "ucapan", near=4.1) - .1, sfx="impact-bass-1")
    v.thumb()
    v.behind("c1211_125309", 0, v.w(a, "So", near=3.3), ms=1.2)
    X.leak(v.w(a, "ucapan", near=4.1) - .15)
    v.behind("c1209_213943", v.w(a, "ucapan", near=4.1), v.end(a) if False else v.w(a, "Saya", near=6.9), ms=25.0)
    X.title(T_([("ucapan terakhir di", "sr", 84, v.w(a, "terakhir"))], [("WAD ANGGERIK", "sn gd", 112, v.w(a, "Anggerik", near=6.0))]),
            v.w(a, "terakhir"), v.w(a, "Saya", near=6.9))
    v.behind("c1210_215153", v.w(a, "Saya", near=6.9), v.w(a, "Terutamanya"), ms=6.0)
    X.title(T_([("terima kasih", "sr", 88, v.w(a, "terima", near=7.8))], [("seluruh warga", "sn", 100, v.w(a, "seluruh", near=9.2))]),
            v.w(a, "terima", near=7.8), v.w(a, "Terutamanya"))
    cred(v, "PAKAR BEDAH", "Assoc. Prof. Dr. Syah Irwan", "Foot &amp; Ankle Surgeon", v.w(a, "Prof", near=12.3) - .15, v.w(a, "nurse") - .05, blur=True)
    v.broll("c1210_160655", v.w(a, "nurse") - .05, v.end(a) + .1, ms=.3)
    v.pill("nurse &amp; PPK &middot; Wad Anggerik", v.w(a, "nurse") + .2, v.end(a) + .1, top=1500)

    # ---- B: jururawat / guard / PPK -> Prof + doktor bius -> OT -> dari mula-mula
    v.broll("c1210_160428", b["out"], v.w(b, "Prof", near=22.6) - .1, ms=17.0)
    v.checklist([("abang juru X-ray", v.w(b, "juru")), ("abang guard", v.w(b, "guard")), ("abang PPK", v.w(b, "PPK"))],
                v.w(b, "Prof", near=22.6) - .1, top=1060, icon="&#9829;")
    cred(v, "PAKAR BEDAH", "Assoc. Prof. Dr. Syah Irwan", "Foot &amp; Ankle Surgeon", v.w(b, "Prof", near=22.6) - .1, v.w(b, "OT") - .1, top=880, blur=True)
    cred(v, "PAKAR BIUS", "Assoc. Prof. Dr. Azizul", "", v.w(b, "doktor") - .05, v.w(b, "OT") - .1, top=1200)
    v.broll("c1210_151704", v.w(b, "OT") - .1, v.w(b, "daripada", near=29.6) - .05, ms=1.0)
    X.title(T_([("staff", "sr", 84, v.w(b, "OT"))], [("BILIK BEDAH", "sn gd", 116, v.w(b, "bilik"))]), v.w(b, "OT"), v.w(b, "daripada", near=29.6) - .05)
    v.behind("c1209_201111", v.w(b, "daripada", near=29.6), v.end(b), ms=22.0)
    X.title(T_([("dari mula-mula masuk", "sr", 80, v.w(b, "mula-mula", near=30.1))], [("sampai sekarang", "sn", 96, v.w(b, "sampai", near=31.2))]),
            v.w(b, "mula-mula", near=30.1), v.end(b))

    # ---- C: isteri
    X.leak(c["out"] - .1)
    v.broll("c1210_222513", c["out"], v.w(c, "rakam") - .1, ms=66.0, s0=1.1, push=1.2, style="transform-origin:0% 30%;")       # isteri suapkan dia makan
    X.title(T_([("terima kasih tak terhingga", "sr", 76, v.w(c, "terima"))], [("ISTERI SAYA", "sn gd", 124, v.w(c, "isteri"))]),
            v.w(c, "terima"), v.w(c, "rakam") - .1)
    E.fx("impact-bass-1", v.w(c, "isteri"), .3)
    v.broll("c1210_222513", v.w(c, "rakam") - .1, v.end(c) + .15, ms=98.0, sfx=None, s0=1.1, push=1.2, style="transform-origin:0% 30%;")
    X.title(T_([("yang jaga saya", "sr", 88, v.w(c, "menjaga"))], [("siang &amp; malam", "sn", 100, v.w(c, "menjaga") + .5)]),
            v.w(c, "menjaga"), v.end(c))

    # ---- D: KPJ Seremban
    X.title(T_([("seronok duduk di", "sr", 84, v.w(d, "seronok"))], [("KPJ SEREMBAN", "sn gd", 116, v.w(d, "KPJ"))]), v.w(d, "seronok"), v.w(d, "sebab") - .05)
    v.behind("c1210_215153", d["out"], v.w(d, "sebab") - .05, ms=14.0)
    v.behind("c1209_213734", v.w(d, "sebab"), v.w(d, "dan", near=49.6), ms=12.0)
    X.title(T_([("layanan", "sr", 92, v.w(d, "layanan"))], [("SANGAT BAGUS", "sn gd", 116, v.w(d, "bagus"))]), v.w(d, "layanan"), v.w(d, "dan", near=49.6))
    v.broll("c1209_201529", v.w(d, "dan", near=49.6), v.w(d, "terutamanya"), ms=20.0)
    v.pill("layan kita dengan baik", v.w(d, "layan", near=50.6), v.w(d, "terutamanya"), top=1500)
    v.broll("c1210_151005", v.w(d, "pengalaman") - .05, v.end(d) + .1, ms=2.0)
    X.title(T_([("pengalaman", "sr", 88, v.w(d, "pengalaman"))], [("MENGGEMBIRAKAN", "sn gd", 100, v.w(d, "menggembirakan"))]), v.w(d, "pengalaman"), v.end(d) + .1)

    # ---- E: PRUBSN Takaful
    X.leak(e["out"] - .1)
    X.title(T_([("kali pertama, lepas", "sr", 80, v.w(e, "kali"))], [("6 tahun mencarum", "sn gd", 104, v.w(e, "enam"))]), v.w(e, "kali"), v.w(e, "Prudential", near=61.8) - .05)
    v.behind("c1209_184820", e["out"], v.w(e, "So", near=63.4), ms=1.5)
    cred(v, "TAKAFUL SAYA", "PRUBSN Takaful", "Prudential BSN Takaful", v.w(e, "Prudential", near=61.8) - .05, v.w(e, "agen") - .1, top=1180)
    cred(v, "TERIMA KASIH JUGA", "Agen PRUBSN saya", "sebab banyak membantu", v.w(e, "agen") - .1, v.end(e), top=1180)

    # ---- F/G/H: doakan, keluarga & kawan, terima kasih semua, salam
    v.behind("c1211_062056", f["out"], v.w(f, "Dan", near=78.9), ms=.5)
    X.title(T_([("doakan saya", "sr", 92, v.w(f, "doakan"))], [("cepat sembuh", "sn gd", 112, v.w(f, "sembuh"))]), v.w(f, "doakan"), v.w(f, "Dan", near=78.9))
    v.behind("c1209_214545", v.w(f, "Dan", near=78.9), v.end(f), ms=60.0)
    X.title(T_([("keluarga &amp;", "sr", 92, v.w(f, "keluarga"))], [("kawan-kawan", "sn", 108, v.w(f, "kawan-kawan"))]), v.w(f, "keluarga"), v.end(f))
    X.title(T_([("terima kasih", "sr", 96, g["out"] + .05)], [("BANYAK SEMUA", "sn gd", 116, v.w(g, "banyak"))]), g["out"], v.end(g))
    v.ease(g["out"], 1.12)
    X.punch(v.w(h, "Assalamualaikum"), 1.1)

    # ---- ending: paper thank-you card over a slow, dimmed recap montage (music only)
    dim = "filter:blur(3px) brightness(.55);"
    t = v_end
    for clip, ms, du in (("c1210_160428", 20.0, 2.5), ("c1210_222513", 78.0, 2.5), ("c1211_125309", 4.0, card_end - v_end - 5.0)):
        sid = E.shot(t, du, FOOT + clip + ".mp4", ms, style=dim)
        v.A(f'tl.fromTo("#{sid}", {{scale:1.04}}, {{scale:1.12, duration:{r3(du)}, ease:"none"}}, {r3(t)});')
        t += du
    rows = [("pc1", "Assoc. Prof. Dr. Syah Irwan", 70, ""), ("pc1b", "Pakar Bedah &middot; Foot &amp; Ankle Surgeon", 48, "s"),
            ("pc2", "Assoc. Prof. Dr. Azizul", 70, ""), ("pc2b", "Pakar Bius", 48, "s"),
            ("pc3", "Staff Bilik Bedah", 64, ""), ("pc3b", "Staff Wad Anggerik", 64, ""), ("pc4", "Seluruh warga KPJ Seremban", 64, ""),
            ("pc5", "Isteri saya, yang jaga saya di wad", 64, "r"), ("pc6", "PRUBSN Takaful &amp; agen saya", 64, ""),
            ("pc8", "Keluarga tercinta &amp;", 64, "r"), ("pc8b", "semua yang mendoakan saya", 64, "r")]
    y = 210; html = [hand("pc0", "Terima kasih", 66, 44, 116, "mk r")]
    for id_, txt, sz, cl in rows:
        y += -10 if (cl == "s" or id_ == "pc8b") else 14
        html.append(hand(id_, txt, 74, y, sz, cl))
        if id_ == "pc8": heart_y = y + 64
        y += sz + 6
    html.append(hand("pc7", "Wad Anggerik, KPJ Seremban &middot; 9&ndash;11 Disember 2026", 74, y + 24, 44, "g"))
    H = y + 130
    hy, hx = heart_y, 640       # little heart after "Keluarga tercinta &", its tip at (hx, hy)
    heart = (f"M{hx} {hy} C {hx-50} {hy-35}, {hx-58} {hy-70}, {hx-30} {hy-80} C {hx-12} {hy-86}, {hx} {hy-72}, {hx} {hy-64} "
             f"C {hx} {hy-72}, {hx+12} {hy-86}, {hx+30} {hy-80} C {hx+58} {hy-70}, {hx+50} {hy-35}, {hx} {hy} Z")
    svg = P("M66 176 C 260 160, 520 184, 840 168", "y thick", 'id="pc-ul"') + P(heart, "r thick", 'id="pc-ht"')
    v.H(f'      <div id="pcard" class="paper" style="top:{r3(960 - H / 2)}px; height:{H}px">'
        f'<svg width="900" height="{H}" viewBox="0 0 900 {H}" style="position:absolute;left:0;top:0">{svg}</svg>'
        + "".join(html) + '</div>')
    t0 = v_end + .1
    v.A(f'tl.fromTo("#pcard", {{opacity:0, y:90, rotation:-6, scale:.84}}, {{opacity:1, y:0, rotation:-1.2, scale:.96, duration:.6, ease:"back.out(1.4)"}}, {r3(t0)});')
    E.fx("whoosh-short", t0 + .05, .35)
    def write(sel, t, n=10):
        dd = round(min(max(.03 * n, .25), .55), 2)
        v.A(f'tl.fromTo("{sel}", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:{dd}, ease:"none"}}, {r3(t)});')
        return t + dd
    tt = write("#pc0", t0 + .5, 12)
    v.A(f'tl.fromTo("#pc-ul", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.45}}, {r3(tt)});'); E.fx("pop", tt, .35)
    tt += .35
    for id_, txt, _, _c in rows:
        tt = write("#" + id_, tt, len(txt) // 3) + .05
    tt = write("#pc7", tt + .1, 20)
    v.A(f'tl.fromTo("#pc-ht", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.6}}, {r3(tt + .1)});'); E.fx("pop", tt + .3, .4)
    v.A(f'tl.to("#pcard", {{opacity:0, y:-40, filter:"blur(6px)", duration:.35, ease:"power2.in"}}, {r3(card_end - .35)});')
    v.X.quiet.append((r3(v_end), total))

    finish_memory(v, "original4", v_end, card_end, total, (FOOT + T + ".mp4", 88.0))


def finish_memory(v, music, v_end, card_end, total, follow_bg):
    """like V.finish, no shop card: follow card after the thank-you card; music soft under voice, up on the card."""
    X, E = v.X, v.E
    X.follow(card_end, total, bg=follow_bg)
    X.captions()
    X.camera()
    X.fade_out(total)
    E.music = [(0, .12), (r3(v_end - .2), .12), (r3(v_end + .6), .5), (r3(total - .6), .45), (total, 0)]
    proj = os.path.join(ROOT, v.name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = f"assets/music/{music}.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print(v.name, "voice ends", r3(v_end), "total", total)


T_ = lambda *rows: [list(r) for r in rows]

if __name__ == "__main__":
    v1()
