"""Narinar LIPO-C (liposomal vitamin C, improved formula, 10 sachets) — 3 videos, EXPLAINER look, same concept as deck/sikat:
talking head + b-roll / b-roll BEHIND him (cutout), article proof cards, captions, SFX, ORIGINAL music, beg kuning + FOLLOW.
  python3 tools/mkwords.py && python3 tools/gen.py [v1 v2 v3]
  NOMUSIC= bash tools/fin.sh vN VITC_N_Name
User brief (2026-12-13): "Buatkan 3 video narinar liposomal Vitamin C.. Guna konsep yang sama".
  v1  LEPAS OPERASI  — 3 hari lepas operasi kaki: luka, collagen perlu vitamin C, kenapa liposomal, cara ambil,
                       "supplement untuk membantu sahaja, penjagaan utama: luka, rehat, ubat, fizio"
  v2  PACKAGING BARU — improved formula, 10 sachet, ambil selang satu hari (hari ni / esok / lusa), liposomal
  v3  KAJIAN         — meta-analisis: vitamin C dalam darah turun lepas pembedahan (39%, 52% ortopedik), collagen,
                       badan tak boleh hasilkan sendiri, kenapa pilih liposomal
HEALTH CLAIMS: on screen only what he says that is safe + what the article he screenshotted actually reports. Left out:
"penyerapan sehingga 90%", "2x lebih baik daripada tablet", "mesra perut / gastrik" (not supported by his source).
His "39% orang ... kekurangan vitamin C" misreads the study (39% = average FALL in plasma vitamin C, first week after
surgery; 52% after orthopaedic surgery): v3 keeps his "mendapati 39%" / "52% ... pembedahan ortopedik" and the screen
states the correct meaning with the article card.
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
"""
_db = {}

A, B, K, H = "c1213_181542", "c1213_181641", "c1213_181826", "c1210_214735"
# loudness match per clip (integrated LUFS -> about -17.5); H = phone on the hospital bed, quiet
GAIN = {A: 1.16, B: 1.06, K: 1.05, H: 2.4}

# voice pieces: key -> (clip, src_a, src_b); every one re-transcribed on its own to check the cut
L = {
    # ---- v1 lepas operasi (A, hospital H)
    "1H":  (H, 0.15, 2.30),       # Dah keluar dah OT.
    "1A":  (A, 0.05, 5.50),       # Seperti yang korang tahu, saya baru je lepas operasi kaki, dah tiga hari lepas.
    "1B":  (A, 6.10, 11.55),      # So antara benda yang kita kena jaga selepas operasi adalah kawasan luka itu sendiri.
    "1C":  (A, 11.85, 17.45),     # Dan luka yang paling kita takut adalah berlaku infeksi ataupun jangkitan kuman pada kawasan luka.
    "1D":  (A, 21.70, 31.12),     # Dan luka ini dia boleh ditutup dengan adanya collagen. Dan macam kita tahu, collagen dalam badan ini tercipta dengan bantuan vitamin C.
    "1E":  (A, 31.15, 38.95),     # So vitamin C badan kita memang tak mampu untuk buat sendiri. Jadi sebabkan itu jugalah saya ambil sedikit supplement vitamin C yang berbentuk liposomal.
    "1F":  (A, 39.30, 40.45),     # Seperti Lipo-C ini.
    "1G":  (A, 40.60, 45.35),     # So dalam Lipo-C ini yang senangnya dia satu sachet untuk dua hari sekali.
    "1J":  (A, 70.05, 75.45),     # tapi dalam masa yang sama, macam mana sekalipun penjagaan luka adalah yang paling utama.
    "1K":  (A, 75.50, 79.55),     # Macam mana sekalipun supplement ini ajalah untuk membantu sahaja.
    "1L":  (A, 79.90, 86.75),     # Penjagaan yang paling utama adalah penjagaan luka, rehat, makan ubat yang doktor bagi dan juga fizio yang doktor pesan.
    "1M":  (A, 86.95, 90.35),     # So kalau korang nak dapatkan Lipo-C yang original
    "1N":  (A, 95.50, 98.15),     # korang boleh dapatkan Lipo-C ini dekat beg kuning.
    "1O":  (A, 98.18, 99.75),     # Doakan saya cepat sihat ya.
    # ---- v2 packaging baru (B + K)
    "2H":  (B, 0.05, 3.98),       # Guys, korang tahu tak? Sekarang ni Lipo-C dia dah dalam packaging yang baru tahu.
    "2A":  (B, 4.20, 9.55),       # Satu package macam ni korang dapat 10 sachet dan sekarang korang dah tak perlu amalkan setiap hari.
    "2B":  (B, 9.70, 15.55),      # Korang just ambik satu sachet ni selang satu hari. Hari ni ambik, esok tak payah ambik, lusa baru ambik lagi satu.
    "2C":  (B, 15.85, 21.55),     # Dan Lipo-C ni dia tingkatkan lagi dia punya penyerapan dengan liposomal vitamin C.
    "2D":  (B, 29.15, 32.80),     # So liposomal ni membantu penyerapan tu dengan lebih baik dekat bahagian usus
    "2E":  (K, 77.10, 79.42),     # dan Lipo-C ini adalah improved formula
    "2CTA": (B, 35.20, 39.90),    # So kalau korang nak dapatkan Lipo-C dengan improved formula ni, korang boleh dapatkan dekat beg kuning.
    # ---- v3 kajian (K)
    "3H":  (K, 0.05, 2.90),       # korang tahu tak dalam satu kajian meta analisis
    "3A":  (K, 6.95, 10.92),      # orang yang melakukan pembedahan, selepas pembedahan
    "3B":  (K, 11.10, 13.40),     # mendapati 39%
    "3C":  (K, 20.64, 26.95),     # 52% adalah orang yang melakukan pembedahan ortopedik berkaitan dengan tulang
    "3D":  (K, 27.10, 34.30),     # so kalau korang memang lepas pembedahan antara benda yang korang kena consider adalah pengambilan sedikit supplement vitamin C
    "3E":  (K, 42.55, 46.65),     # so vitamin C memang bagus untuk penghasilan collagen dan juga imuniti badan
    "3F":  (K, 46.70, 49.40),     # dan juga vitamin C ni badan kita tak mampu bina sendiri
    "3G":  (K, 51.40, 56.98),     # sebab tu jugalah kita perlu ambil sedikit daripada makanan ataupun daripada dalam bentuk supplement macam ni
    "3I1": (K, 57.05, 58.48),     # dan saya suka vitamin C yang ini
    "3I2": (K, 60.65, 63.95),     # sebab dia menggunakan teknologi liposomal
    "3CTA": (K, 89.75, 93.60),    # kau nak dapatkan terus dekat beg kuning. Terbaik!
}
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
def v1():
    v = V("v1", talk=[A]); X, E = v.X, v.E
    h = v.say("1H"); a = v.say("1A"); b = v.say("1B"); c = v.say("1C"); d = v.say("1D"); e = v.say("1E")
    f = v.say("1F"); g = v.say("1G"); j = v.say("1J"); k = v.say("1K"); l = v.say("1L")
    m = v.say("1M"); n = v.say("1N"); o = v.say("1O")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    # HOOK: just out of the operating theatre
    X.title(T([("baru keluar", "sr", 96, .02)], [("dewan bedah", "sn gd", 124, v.w(h, "OT"))]), 0, v.end(h), sfx="impact-bass-1")
    v.thumb()
    # 3 days later: crutches behind him
    X.leak(a["out"])
    v.behind("c1211_125309", a["out"] + .2, v.end(a), ms=1.0)
    X.title(T([("lepas operasi kaki", "sr", 88, v.w(a, "operasi"))], [("3 hari", "sn gd", 136, v.w(a, "tiga"))]), v.w(a, "operasi"), v.end(a))
    X.punch(v.w(a, "tiga"))
    v.behind("c1211_062056", b["out"], v.end(b), ms=.5)
    X.title(T([("jaga", "sr", 92, v.w(b, "jaga")), ("kawasan luka", "sn", 110, v.w(b, "luka"))]), v.w(b, "jaga"), v.end(b))
    v.broll("c1211_000425", c["out"], v.end(c), ms=.2)
    X.title(T([("takut", "sr", 92, v.w(c, "takut")), ("infeksi", "sn rd", 124, v.w(c, "infeksi"))],
              [("jangkitan kuman", "sn rd", 104, v.w(c, "jangkitan"))]), v.w(c, "takut"), v.end(c), sfx="error")
    # 1) collagen needs vitamin C
    X.section(1, [("luka ditutup collagen", v.w(d, "collagen"))], d["out"] + .3, v.w(d, "Dan", near=26.6))
    v.proof("assets/img/art_collagen.jpg", v.w(d, "collagen", near=27.7), v.end(d), top=300)
    X.title(T([("dengan bantuan", "sr", 88, v.w(d, "bantuan"))], [("vitamin C", "sn gd", 136, v.w(d, "vitamin"))]), v.w(d, "bantuan"), v.end(d))
    X.title(T([("badan tak boleh", "sr", 88, v.w(e, "tak"))], [("buat sendiri", "sn", 116, v.w(e, "buat"))]), v.w(e, "tak"), v.w(e, "Jadi"))
    X.title(T([("supplement", "sr", 88, v.w(e, "supplement"))], [("liposomal", "sn gd", 132, v.w(e, "liposomal"))]), v.w(e, "supplement"), v.end(e))
    X.punch(v.w(e, "liposomal"))
    # the product, how to take it
    v.broll("c1213_182353", f["out"], g["out"] + 1.3, ms=.3)
    v.broll("c1213_182408", g["out"] + 1.3, v.end(g), ms=1.2, sfx=None)
    X.title(T([("1 sachet", "sn gd", 124, v.w(g, "satu"))], [("2 hari sekali", "sr", 96, v.w(g, "dua"))]), v.w(g, "satu"), v.end(g))
    v.disc(DISC, f["out"], v.end(g))
    # 2) the main thing is still wound care
    X.leak(j["out"])
    X.section(2, [("yang paling utama", v.w(j, "penjagaan"))], v.w(j, "macam"), v.end(j), color="gd")
    X.title(T([("supplement", "sr", 88, v.w(k, "supplement"))], [("untuk membantu je", "sn", 100, v.w(k, "membantu"))]), v.w(k, "supplement"), v.end(k))
    v.behind(H, l["out"], v.end(l), ms=6.0)
    v.checklist([("jaga luka", v.w(l, "luka")), ("rehat", v.w(l, "rehat")), ("ubat doktor", v.w(l, "ubat")), ("fizio", v.w(l, "fizio"))],
                v.end(l), top=960)
    # CTA
    v.broll("c1213_182428", m["out"], v.end(m), ms=.2)
    X.title(T([("Lipo-C", "sn gd", 128, v.w(m, "Lipo-C"))], [("yang original", "sr", 92, v.w(m, "original"))]), v.w(m, "Lipo-C"), v.end(m))
    X.punch(v.w(n, "beg"))
    v.disc(DISC, v.w(n, "beg"), shop_end)
    v.finish("original0", v_end, total, (FOOT + A + ".mp4", 100.0), (*LIPO, v.w(n, "beg"), shop_end))


# =========================================================================================== v2: PACKAGING BARU
def v2():
    v = V("v2"); X, E = v.X, v.E
    h = v.say("2H"); a = v.say("2A"); b = v.say("2B")
    mt = v.hold(2.6)
    c = v.say("2C"); d = v.say("2D"); e = v.say("2E"); cta = v.say("2CTA")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    X.title(T([("packaging", "sr", 100, .02)], [("BARU!", "sn gd", 160, v.w(h, "baru"))]), 0, v.end(h), sfx="impact-bass-1")
    v.thumb()
    X.punch(v.w(h, "baru"), 1.16)
    X.leak(a["out"])
    X.title(T([("10", "sn gd", 160, v.w(a, "10")), ("sachet", "sr", 110, v.w(a, "sachet"))]), v.w(a, "10"), v.w(a, "sekarang"), sfx="pop")
    X.title(T([("tak perlu", "sr", 92, v.w(a, "tak"))], [("setiap hari", "sn", 116, v.w(a, "setiap"))]), v.w(a, "tak"), v.end(a))
    v.broll("c1213_181556", b["out"], v.w(b, "Hari"), ms=0)
    X.title(T([("selang", "sr", 92, v.w(b, "selang"))], [("satu hari", "sn gd", 128, v.w(b, "satu"))]), v.w(b, "selang"), v.w(b, "Hari"))
    v.checklist([("hari ni", v.w(b, "Hari")), ("esok", v.w(b, "esok"), "x"), ("lusa", v.w(b, "lusa"))], v.end(b), top=980)
    # 10 sachet, every other day (music up)
    v.broll("c1213_182408", mt, mt + 2.6, ms=.5, push=1.1)
    X.title(T([("10 sachet", "sn", 116, mt + .1)], [("&asymp; 20 hari", "sn gd", 132, mt + .6)]), mt + .05, mt + 2.6, punch=False, sfx="whoosh")
    E.fx("pop", mt + .6, .45)
    # liposomal
    v.broll("c1213_182401", c["out"], v.w(c, "penyerapan"), ms=.3)
    X.title(T([("penyerapan", "sr", 92, v.w(c, "penyerapan"))], [("liposomal", "sn gd", 132, v.w(c, "liposomal"))]), v.w(c, "penyerapan"), v.end(c))
    X.punch(v.w(c, "liposomal"))
    X.title(T([("serap lebih baik", "sn", 100, v.w(d, "lebih"))], [("di usus", "sr gd", 96, v.w(d, "usus"))]), v.w(d, "lebih"), v.end(d))
    v.broll("c1213_182353", e["out"], v.end(e), ms=.6)
    X.title(T([("IMPROVED", "sn gd", 124, v.w(e, "improved"))], [("formula", "sr", 100, v.w(e, "formula"))]), v.w(e, "improved"), v.end(e))
    X.punch(v.w(cta, "beg"))
    v.disc(DISC, v.w(cta, "beg"), shop_end)
    v.finish("original1", v_end, total, (FOOT + B + ".mp4", 40.5), (*LIPO, v.w(cta, "beg"), shop_end))


# =========================================================================================== v3: KAJIAN
def v3():
    v = V("v3", talk=[K]); X, E = v.X, v.E
    h = v.say("3H"); a = v.say("3A"); b = v.say("3B"); c1 = c2 = v.say("3C"); d = v.say("3D")
    e = v.say("3E"); f = v.say("3F"); g = v.say("3G"); i1 = v.say("3I1"); i2 = v.say("3I2"); cta = v.say("3CTA")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    X.title(T([("kajian", "sr", 100, .02)], [("meta-analisis", "sn gd", 120, v.w(h, "meta"))]), 0, v.end(h), sfx="impact-bass-1")
    v.thumb()
    X.leak(a["out"])
    v.proof("assets/img/art_ref.jpg", a["out"], v.w(a, "selepas"), top=260, w=820)
    v.behind(H, v.w(a, "selepas"), v.end(a), ms=8.0)
    X.title(T([("selepas", "sr", 92, v.w(a, "selepas")), ("pembedahan", "sn", 110, v.w(a, "pembedahan", near=10.1))]),
            v.w(a, "selepas"), v.end(a))
    # the numbers (as the article states them)
    v.proof("assets/img/art_keys.jpg", b["out"], v.end(c2), top=280)
    X.title(T([("vitamin C dalam darah", "sr", 78, v.w(b, "mendapati"))], [("turun 39%", "sn rd", 132, v.w(b, "39%"))]),
            v.w(b, "mendapati"), v.end(b), sfx="error")
    X.punch(v.w(b, "39%"), 1.15)
    X.title(T([("sampai", "sr", 92, c1["out"]), ("52%", "sn rd", 140, c1["out"] + .05)], [("lepas bedah tulang", "sr", 88, v.w(c2, "ortopedik"))]),
            c1["out"], v.end(c2))
    E.fx("impact-bass-1", c1["out"], .35)
    v.disc("sumber: British Journal of Nutrition (2022), meta-analisis 23 kajian", b["out"], v.end(c2))
    # so after surgery: consider vitamin C
    X.leak(d["out"])
    v.behind("c1211_125309", d["out"], v.end(d), ms=4.0)
    X.title(T([("lepas pembedahan,", "sr", 88, v.w(d, "lepas"))], [("consider vitamin C", "sn gd", 100, v.w(d, "supplement"))]), v.w(d, "lepas"), v.end(d))
    X.section(1, [("collagen &amp; imuniti", v.w(e, "collagen"))], v.w(e, "bagus"), v.end(e))
    X.title(T([("badan tak boleh", "sr", 88, v.w(f, "tak"))], [("hasilkan sendiri", "sn", 112, v.w(f, "bina"))]), v.w(f, "tak"), v.end(f))
    v.checklist([("makanan", v.w(g, "makanan")), ("supplement", v.w(g, "supplement"))], v.end(g), top=1000)
    v.broll("c1213_182401", i1["out"], i2["out"] + .4, ms=.2)
    X.title(T([("teknologi", "sr", 92, v.w(i2, "teknologi"))], [("liposomal", "sn gd", 132, v.w(i2, "liposomal"))]), v.w(i2, "teknologi"), v.end(i2))
    X.punch(v.w(i2, "liposomal"))
    X.punch(v.w(cta, "beg"))
    v.disc(DISC, v.w(cta, "beg"), shop_end)
    v.finish("original2", v_end, total, (FOOT + K + ".mp4", 93.0), (*LIPO, v.w(cta, "beg"), shop_end))


if __name__ == "__main__":
    want = sys.argv[1:] or ["v1", "v2", "v3"]
    for name in want:
        globals()[name]()
