"""Outdoor floor deck (BH Home Life splicing flooring 30x30 cm, coffee + edge trim) — 4 storytelling videos, EXPLAINER look
(sikat concept: talking head + b-roll / b-roll BEHIND him, captions, SFX, ORIGINAL music), beg kuning + FOLLOW @khalidkacak.
  python3 tools/mkwords.py && python3 tools/gen.py [v1 v2 v3 v4]   -> vN/ (Hyperframes project + edit-plan.json)
  NOMUSIC= bash tools/fin.sh vN DECK_N_Name   -> render + mix (original music assets/music/original{0..3}.wav, ducked)

User brief (2026-12-13): "Buatkan 4 video pasal outdoor floor deck ni.. Guna konsep yang sama (sikat).. Bercerita dan letak
video/klip gambar sebagai b-roll & background."
  v1  120 KEPING        — "berapa keping saya pakai?" count-along (e1108 selfie), 11 keping / m2, cantik, lepak
  v2  TRANSFORMASI      — porch story: "rumah auto nampak cantik", night install timelapse (e0917), hias pokok, eksklusif
  v3  HUJAN & BASUH     — rain on the deck, mop/cuci, dicipta khas untuk luar, kaki ayam
  v4  PENUTUP HUJUNG    — edge trim: gigi-gigi tak cantik -> komen -> penutup -> beli 20 -> cara pasang -> kemas/cantik/premium
Voice clips: e1108_122437 (outdoor selfie, counting), c0916_173454 / c0916_173541 (POV mopping, talking),
c1213_125340 (indoor talking head, trim), c1213_125502 / c1213_125554 (trim close-ups, talking).
e0917_002816 / e1107_211849 are his old edits: their audio is MUSIC (not used), burned captions cropped / avoided.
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
"""
_db = {}

E8, S54, S41, C40, C02, C54 = "e1108_122437", "c0916_173454", "c0916_173541", "c1213_125340", "c1213_125502", "c1213_125554"
# loudness match per clip (integrated LUFS of each source -> about -17.5)
GAIN = {E8: 1.06, S54: .70, S41: .56, C40: .97, C02: 1.09, C54: 1.01}

# voice pieces: key -> (clip, src_a, src_b); every one re-transcribed on its own to check the cut
L = {
    # ---- v1 120 keping (e1108)
    "1H":  (E8, 76.80, 78.80),    # Saya pakai 120 keping.
    "1I":  (E8, 0.10, 9.98),      # Guys, ada yang tanya saya berapa yang saya pakai untuk kawasan luar rumah saya. So saya tak nak kira seorang-seorang, saya nak ajak korang kira sama-sama dengan saya.
    "1G":  (E8, 10.00, 10.95),    # Let's go!
    "1K1": (E8, 12.40, 15.45),    # 1 2 3 ... 8   (transcript word times drift ~1 s in the counting: onsets from energy + whisper)
    "1K2": (E8, 34.30, 36.30),    # 50 51 52 53 54
    "1K3": (E8, 69.02, 74.15),    # 115 116 117 118 119 120
    "1A1": (E8, 74.20, 76.76),    # So dah terjawab dah soalan korang.
    "1A2": (E8, 78.80, 83.16),    # Sebab saya beli bukan sekali saja, saya beli empat ataupun lima kali.
    "1C1": (E8, 94.00, 97.78),    # Memang sangat-sangat cantik, sangat-sangat lawa.
    "1C2": (E8, 97.78, 100.96),   # Lagi-lagi kalau korang buat jenis bentuk batu-batu macam ni.
    "1L":  (E8, 108.95, 111.55),  # Kalau korang nak lepak sini pun kan.
    "1CTA": (E8, 113.88, 115.97),  # So korang boleh dapatkan terus dekat beg kuning kan.
    # ---- v2 transformasi porch
    "2H":  (S41, 15.05, 18.52),   # So kalau korang pakai ni memang rumah auto nampak cantik
    "2I":  (C40, 0.05, 11.36),    # Guys korang ingat tak dekat luar rumah saya ni ada outdoor floor deck yang warna coffee yang memang cantik yang saya selalu promote dekat korang.
    "2D":  (S41, 26.88, 32.07),   # So kalau korang hias dengan pokok ke, dengan apa-apa ke, insyaAllah dia akan nampak lagi cantik.
    "2E":  (S41, 32.05, 40.30),   # So kalau korang nak dapatkan desain yang macam ni, bentuk yang macam ni dan nampak eksklusif cantik korang boleh dapatkan terus dekat beg kuning.
    # ---- v3 hujan & basuh
    "3H":  (E8, 88.50, 90.06),    # Sekarang ni tengok tengah hujan kan.
    "3H2": (E8, 92.40, 94.04),    # Panas hujan tak ada masalah.
    "3A":  (S54, 0.15, 4.98),     # Satu benda yang best pakai outdoor floor ni guys adalah korang boleh basuh sebab dia plastik
    "3B":  (S41, 19.20, 23.13),   # korang boleh pijak. Boleh cuci juga. Tak ada masalah.
    "3C":  (S41, 23.18, 26.92),   # Ni saya letak dekat luar je ni. Memang dia dicipta khas untuk letak dekat luar.
    "3D":  (E8, 84.85, 88.53),    # So kalau korang nak dapatkan yang jenis macam ni boleh kena panas hujan.
    "3E":  (E8, 100.92, 106.42),  # So korang boleh jalan kat luar, tak payah pakai kasut dan korang boleh rasa best lah.
    "3CTA": (C54, 41.05, 45.32),  # korang dapatkan terus dekat beg kuning sementara tengah ada stok
    # ---- v4 penutup hujung (edge trim)
    "4H":  (C54, 0.05, 6.06),     # korang mesti geram kan, bila korang dah pasang outdoor floor deck hujung tu nampak tak cantik sebab ada gigi-gigi ni
    "4K":  (C40, 12.25, 18.88),   # Dan ada yang komen dekat hujung-hujung ... floor deck tu, dia tak ada penutup.
    "4K2": (C40, 20.45, 25.08),   # Saya memang baca komen korang. So apa lagi? Saya dapatkan dia punya penutup guys.
    "4P":  (C40, 25.12, 34.42),   # Yang ini adalah dia punya penutup hujung dia yang mana kalau korang beli, korang akan nampak dia akan jauh jadi lagi kemas.
    "4B":  (C02, 0.10, 4.70),     # Saya tak beli satu, saya tak beli dua, saya tak beli tiga. Tapi saya beli dua puluh guys.
    "4B2": (C02, 11.45, 14.30),   # Selepas ni rumah saya akan dapat jauh lebih kemas.
    "4HOW": (C40, 40.85, 48.98),  # bila korang letak benda ni, dia akan tutup dekat hujung tu dan dekat hujung bucu sini, korang boleh tutup dengan macam ni guys.
    "4R":  (C54, 23.00, 30.32),   # bila korang dah pasang nanti, dia akan nampak sangat kemas, sangat cantik dan sangat premium rumah korang
    "4CTA": (C40, 114.25, 120.05),  # So kalau korang nak beli yang ni, tengah ada sekarang. Korang beli cepat-cepat, terus checkout dekat beg kuning.
}
# caption / timing fixes where the transcript is off
EXTRA = [(E8, "tanpa", 102.68, 103.11)]          # whisper word list had "sama tu"; re-transcribed: "tanpa pakai kasut"
DROP = [(E8, 102.68), (E8, 102.97), (C40, 15.36), (C40, 15.82)]   # "sama tu" (above), "penama tu" (unclear word: left out of captions)
WORDS[:] = [x for x in WORDS if not any(x["file"] == f and abs(x["start"] - t) < .005 for f, t in DROP)]
WORDS.extend(dict(text=t, start=a, end=b, file=f) for f, t, a, b in EXTRA)
WORDS.sort(key=lambda x: (x["file"], x["start"]))
FOOT = "assets/footage/"


class V:
    def __init__(self, name, talk=(), text_top=1130):
        self.name = name
        self.E = Edit()
        self.X = Expl(self.E, WORDS, list(talk), text_top=text_top, root=ROOT)
        self.X.cap_fix.update({"Kuning.": "kuning.", "seorang-seorang,": "seorang-seorang,"})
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
        rows = "".join(f'<div id="{i}_{k}" class="r"><i>&#10003;</i>{txt}</div>' for k, (txt, _) in enumerate(items))
        self.H(f'      <div id="{i}" class="chk" style="top:{top}px">{rows}</div>')
        for k, (_, t) in enumerate(items):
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


T = lambda *rows: [list(r) for r in rows]
DECK = ("assets/img/deck.jpg", "Outdoor<br><i>Floor Deck</i>", "30&times;30 cm &middot; pasang sendiri<br>untuk luar rumah",
        "&#10003; ada di beg kuning")
TRIM = ("assets/img/trim.jpg", "Penutup<br><i>Hujung Deck</i>", "edge trim + bucu<br>warna coffee", "&#10003; ada di beg kuning")


# =========================================================================================== v1: 120 KEPING
def v1():
    v = V("v1"); X, E = v.X, v.E
    h = v.say("1H"); i = v.say("1I"); g = v.say("1G")
    k1 = v.say("1K1"); k2 = v.say("1K2"); k3 = v.say("1K3")
    a1 = v.say("1A1"); a2 = v.say("1A2")
    info = v.hold(3.0)
    c1 = v.say("1C1"); c2 = v.say("1C2"); l1 = v.say("1L"); cta = v.say("1CTA")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    # HOOK: the answer first — "Saya pakai 120 keping."
    X.title(T([("saya pakai", "sr", 92, .02)], [("120 keping", "sn gd", 150, v.w(h, "120"))]), 0, v.end(h), sfx="impact-bass-1")
    v.thumb()
    X.punch(v.w(h, "120"), 1.16)
    # the question
    X.leak(i["out"])
    X.title(T([("berapa keping", "sr", 88, v.w(i, "berapa"))], [("untuk luar rumah?", "sn", 104, v.w(i, "kawasan"))]),
            v.w(i, "berapa"), v.w(i, "So,", near=6.8))
    v.broll("c1012_205428", v.w(i, "kawasan"), v.w(i, "So,", near=6.8), ms=3.5)
    v.ease(v.w(i, "So,", near=6.8), 1.1)
    X.title(T([("jom", "sr", 92, v.w(i, "ajak")), ("kira", "sn gd", 128, v.w(i, "kira", near=8.9))], [("sama-sama", "sn", 110, v.w(i, "sama-sama"))]),
            v.w(i, "ajak"), v.end(i))
    X.title(T([("LET'S GO!", "sn gd", 140, v.w(g, "Let's"))]), v.w(g, "Let's"), v.end(g), sfx="whoosh")
    X.punch(v.w(g, "go"), 1.18)
    # count-along with a big counter; fast-forward pills between the jumps
    lin = lambda a, b, t0, t1: [(n, t0 + (t1 - t0) * k / (b - a)) for k, n in enumerate(range(a, b + 1))]
    v.counter([(k1, lin(1, 8, 12.48, 15.10)), (k2, lin(50, 54, 34.40, 35.95)),
               (k3, [(115, 69.12), (116, 70.24), (117, 70.86), (118, 71.59), (119, 72.32), (120, 73.18)])], v.end(k3), top=860)
    for s in (k2, k3):
        v.pill("&#9193; laju sikit", s["out"], s["out"] + .9, top=1180)
        E.fx("whoosh-short", s["out"], .4)
    E.fx("impact-bass-1", r3(k3["out"] + 73.18 - 69.02), .4)
    X.punch(r3(k3["out"] + 73.18 - 69.02), 1.18)
    # answer
    X.title(T([("dah", "sr", 92, v.w(a1, "dah")), ("terjawab!", "sn gd", 124, v.w(a1, "terjawab"))]), v.w(a1, "dah"), v.end(a1))
    X.section(1, [("beli sikit-sikit", v.w(a2, "bukan"))], v.w(a2, "Sebab"), v.w(a2, "saya", near=81.1))
    v.broll("h0917", v.w(a2, "saya", near=81.1), v.end(a2), ms=7)
    X.title(T([("beli", "sr", 92, v.w(a2, "beli", near=81.4)), ("4-5 kali", "sn gd", 128, v.w(a2, "empat"))]),
            v.w(a2, "beli", near=81.4), v.end(a2))
    # info card (shop page: 11 pieces per square meter)
    sid = v.broll("c0916_230225", info, info + 3.0, ms=0, push=1.1)
    X.title(T([("1 m&sup2;", "sn", 120, info + .15), ("=", "sr", 100, info + .35), ("11 keping", "sn gd", 120, info + .5)],
              [("120 keping", "sr", 96, info + 1.3), ("&asymp; 11 m&sup2;", "sn gd", 120, info + 1.6)]), info + .1, info + 3.0, sfx="pop")
    E.fx("pop", info + 1.6, .45)
    # cantik, batu-batu, lepak
    X.leak(c1["out"])
    v.broll("c0916_230142", c1["out"], v.end(c1), ms=0)
    X.title(T([("sangat-sangat", "sr", 88, v.w(c1, "sangat"))], [("cantik", "sn gd", 136, v.w(c1, "cantik"))]),
            v.w(c1, "sangat"), v.w(c1, "sangat", near=96.0))
    X.title(T([("lawa!", "sn gd", 150, v.w(c1, "lawa"))]), v.w(c1, "lawa") - .3, v.end(c1))
    v.broll("c0917_183342", c2["out"] + .4, v.end(c2), ms=.5)
    X.title(T([("tambah", "sr", 92, v.w(c2, "buat")), ("batu-batu", "sn gd", 124, v.w(c2, "batu"))]), v.w(c2, "buat"), v.end(c2))
    v.broll("c1007_230739", l1["out"], v.end(l1), ms=9)
    X.title(T([("nak", "sr", 92, v.w(l1, "nak")), ("lepak", "sn gd", 136, v.w(l1, "lepak"))], [("pun best", "sr", 92, v.w(l1, "sini"))]),
            v.w(l1, "nak"), v.end(l1))
    X.punch(v.w(cta, "beg"))
    v.finish("original0", v_end, total, (FOOT + "c0916_230142.mp4", 2.0), (*DECK, v.w(cta, "beg"), shop_end))


# =========================================================================================== v2: TRANSFORMASI
def v2():
    v = V("v2", talk=[C40]); X, E = v.X, v.E
    h = v.say("2H", picture=False); i = v.say("2I")
    mt = v.hold(7.2)
    d = v.say("2D"); e = v.say("2E")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    # HOOK over the finished porch (end of his old edit, no captions there)
    E.shot(0, h["dur"], FOOT + "e0917_002816.mp4", 81.0)
    E.shot(r3(h["dur"] * .5), r3(h["dur"] * .5), FOOT + "c0916_230142.mp4", 1.0)
    X.title(T([("rumah", "sr", 96, .02), ("auto", "sn", 130, .02)], [("nampak cantik", "sn gd", 124, v.w(h, "nampak"))]),
            0, v.end(h), sfx="impact-bass-1")
    v.thumb(2)
    X.punch(v.w(h, "nampak"), 1.15)
    # intro: him indoors, the deck BEHIND him (cutout)
    X.leak(i["out"])
    v.behind("c0916_230142", v.w(i, "luar"), v.w(i, "warna"), ms=0)
    v.behind("c1007_230638", v.w(i, "warna"), v.end(i), ms=1)
    X.title(T([("outdoor", "sr", 92, v.w(i, "outdoor"))], [("floor deck", "sn", 124, v.w(i, "floor"))]), v.w(i, "outdoor"), v.w(i, "warna"))
    X.title(T([("warna", "sr", 92, v.w(i, "warna")), ("coffee", "sn gd", 128, v.w(i, "coffee"))]), v.w(i, "warna"), v.w(i, "yang", near=9.3))
    v.ease(v.w(i, "yang", near=9.3), 1.08)
    # story montage (music up): the night we laid it, piece by piece -> SIAP
    a = mt
    v.old(a, a + 1.9, 6.0)
    X.title(T([("malam tu,", "sr", 92, a + .15)], [("pasang sendiri", "sn", 110, a + .45)]), a + .1, a + 1.9, punch=False, sfx="whoosh")
    v.old(a + 1.9, a + 3.7, 44.0)
    X.title(T([("petak", "sr", 92, a + 2.0), ("demi petak", "sn gd", 110, a + 2.25)]), a + 1.95, a + 3.7, punch=False)
    E.fx("whoosh-short", a + 1.9, .35)
    v.broll("h0917", a + 3.7, a + 5.4, ms=10, sfx="whoosh-short")
    X.title(T([("dengan", "sr", 92, a + 3.8), ("anak-anak", "sn", 110, a + 4.0)]), a + 3.75, a + 5.4, punch=False)
    v.broll("e0917_002816", a + 5.4, a + 7.2, ms=84.5, push=1.1, sfx=None)
    E.fx("riser", a + 5.4, .25)
    v.bignum("siap!", a + 5.55, a + 7.2, top=1040, color="#F7C948")
    E.fx("impact-bass-1", a + 5.55, .45)
    # decor
    v.broll("c0917_183331", d["out"] + .3, d["out"] + 2.5, ms=.3)
    v.broll("c0917_183342", d["out"] + 2.5, v.end(d), ms=1.5, sfx=None)
    X.title(T([("hias", "sr", 92, v.w(d, "hias")), ("dengan pokok", "sn gd", 116, v.w(d, "pokok"))]), v.w(d, "hias"), v.w(d, "insyaAllah"))
    X.title(T([("lagi", "sr", 92, v.w(d, "lagi")), ("cantik", "sn gd", 130, v.w(d, "cantik"))]), v.w(d, "insyaAllah") + .2, v.end(d))
    v.broll("c1012_205450", v.w(e, "desain"), v.w(e, "nampak"), ms=6)
    v.broll("c1007_230638", v.w(e, "nampak"), v.w(e, "korang", near=37.9), ms=4, sfx=None)
    X.title(T([("nampak", "sr", 92, v.w(e, "nampak")), ("eksklusif", "sn gd", 124, v.w(e, "eksklusif"))]), v.w(e, "nampak"), v.w(e, "korang", near=37.9))
    X.punch(v.w(e, "eksklusif"), 1.15)
    X.punch(v.w(e, "beg"))
    v.finish("original1", v_end, total, (FOOT + "c1007_230638.mp4", 3.0), (*DECK, v.w(e, "beg"), shop_end))


# =========================================================================================== v3: HUJAN & BASUH
def v3():
    v = V("v3"); X, E = v.X, v.E
    h = v.say("3H", picture=False); h2 = v.say("3H2", picture=False); a = v.say("3A"); b = v.say("3B")
    E.shot(0, h2["out"] + h2["dur"], FOOT + E8 + ".mp4", 90.4)      # POV: the wet deck in the rain (not the whip-pan at 88.5)
    mt = v.hold(3.4)
    c = v.say("3C"); d = v.say("3D"); e = v.say("3E"); cta = v.say("3CTA")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    # HOOK: it's raining on the deck right now
    X.title(T([("tengah", "sr", 96, .02)], [("HUJAN!", "sn rd", 150, v.w(h, "hujan"))]), 0, v.end(h), sfx="impact-bass-1")
    v.thumb()
    X.punch(v.w(h, "hujan"), 1.16)
    X.title(T([("panas", "sn gd", 120, v.w(h2, "Panas")), ("hujan", "sn", 120, v.w(h2, "hujan"))], [("tak ada masalah", "sr", 92, v.w(h2, "tak"))]),
            h2["out"], v.end(h2))
    # 1) boleh basuh
    X.leak(a["out"])
    X.section(1, [("boleh basuh", v.w(a, "basuh"))], v.w(a, "korang"), v.end(a))
    v.broll("c0916_230103", b["out"], b["out"] + 1.6, ms=1.5)
    X.title(T([("boleh", "sr", 92, v.w(b, "pijak") - .25), ("pijak", "sn", 124, v.w(b, "pijak"))]), b["out"], v.w(b, "Boleh", near=20.7))
    X.title(T([("boleh", "sr", 92, v.w(b, "Boleh", near=20.7)), ("cuci", "sn gd", 124, v.w(b, "cuci"))]), v.w(b, "Boleh", near=20.7), v.end(b))
    X.punch(v.w(b, "cuci"))
    # mop montage (music up)
    v.broll("c1012_205413", mt, mt + 1.7, ms=13.5)
    X.title(T([("mop", "sn", 124, mt + .1), ("je", "sr", 92, mt + .3)]), mt + .05, mt + 1.7, punch=False)
    v.broll("c1012_205450", mt + 1.7, mt + 3.4, ms=2.0)
    X.title(T([("berkilat", "sn gd", 124, mt + 1.8)], [("balik", "sr", 92, mt + 2.0)]), mt + 1.75, mt + 3.4, punch=False)
    E.fx("pop", mt + 1.8, .4)
    # 2) dicipta untuk luar
    X.section(2, [("khas untuk luar", v.w(c, "khas"))], v.w(c, "Memang"), v.end(c), color="gd")
    v.broll("e1107_211849", c["out"] + .1, v.w(c, "Memang"), ms=14)
    v.broll("c0916_224318", d["out"], v.w(d, "boleh"), ms=2)
    X.title(T([("kena", "sr", 92, v.w(d, "kena")), ("panas", "sn gd", 120, v.w(d, "panas"))], [("&amp; hujan", "sn", 120, v.w(d, "hujan"))]),
            v.w(d, "kena"), v.end(d))
    # 3) kaki ayam
    X.section(3, [("jalan kaki ayam", v.w(e, "jalan"))], v.w(e, "jalan") - .2, v.w(e, "dan"), color="gd")
    v.broll("c1007_230739", v.w(e, "dan"), v.end(e), ms=1.0)
    X.title(T([("rasa", "sr", 92, v.w(e, "rasa")), ("best!", "sn gd", 136, v.w(e, "best"))]), v.w(e, "rasa"), v.end(e))
    v.broll("c1012_205428", cta["out"], v.end(cta), ms=1.0, push=1.18)
    X.punch(v.w(cta, "beg"))
    v.finish("original2", v_end, total, (FOOT + "c0916_224318.mp4", 4.0), (*DECK, v.w(cta, "beg"), shop_end))


# =========================================================================================== v4: PENUTUP HUJUNG
def v4():
    v = V("v4", talk=[C40]); X, E = v.X, v.E
    h = v.say("4H", picture=False); k = v.say("4K"); k2 = v.say("4K2"); p = v.say("4P")
    b = v.say("4B"); b2 = v.say("4B2"); how = v.say("4HOW"); r = v.say("4R"); cta = v.say("4CTA")
    v_end = E.t
    E.hold(1.5); shop_end = E.t
    E.hold(2.6); total = r3(E.t)

    # HOOK: the jagged edge
    gg = v.w(h, "gigi")
    E.shot(0, gg, FOOT + "c0917_185414.mp4", 0.3)
    E.shot(gg, v.end(h) - gg, FOOT + C54 + ".mp4", 5.0)
    X.title(T([("geram", "sn gd", 136, .02), ("kan?", "sr", 100, v.w(h, "kan"))]), 0, v.w(h, "hujung") - .05, sfx="impact-bass-1")
    v.thumb()
    X.title(T([("hujung", "sr", 92, v.w(h, "hujung"))], [("tak cantik", "sn rd", 128, v.w(h, "tak"))]), v.w(h, "hujung"), gg, sfx="error")
    X.title(T([("gigi-gigi", "sn", 124, gg)]), gg, v.end(h))
    X.punch(gg, 1.16)
    # the comments
    X.leak(k["out"])
    v.behind("c0917_185414", v.w(k, "hujung"), v.end(k), ms=1.0)
    X.title(T([("tak ada", "sr", 92, v.w(k, "tak")), ("penutup", "sn rd", 124, v.w(k, "penutup"))]), v.w(k, "tak") - .1, v.end(k), sfx="error")
    X.title(T([("saya", "sr", 92, v.w(k2, "baca")), ("baca komen", "sn", 112, v.w(k2, "komen"))]), v.w(k2, "baca"), v.w(k2, "apa"))
    v.ease(v.w(k2, "apa"), 1.1)
    X.punch(v.w(k2, "penutup"), 1.15)
    # 1) penutup hujung
    X.section(1, [("penutup hujung", v.w(p, "penutup"))], v.w(p, "adalah"), v.w(p, "kalau"))
    v.broll("c1213_125406", v.w(p, "kalau"), v.w(p, "akan", near=32.3), ms=2.4)
    X.title(T([("jauh lagi", "sr", 92, v.w(p, "jauh")), ("kemas", "sn gd", 136, v.w(p, "kemas"))]), v.w(p, "jauh"), v.end(p))
    X.punch(v.w(p, "kemas"))
    # beli 20
    for n, t in (("1", v.w(b, "satu")), ("2", v.w(b, "dua")), ("3", v.w(b, "tiga"))):
        v.bignum(f'<s style="text-decoration-thickness:12px;text-decoration-color:#E5484D">{n}</s>', t - .05, t + .45, top=1080, size=280)
    v.bignum("20", v.w(b, "dua", near=4.0) - .05, v.end(b), top=1040, color="#F7C948", size=340)
    E.fx("impact-bass-1", v.w(b, "dua", near=4.0), .4)
    X.title(T([("lebih", "sr", 92, v.w(b2, "lebih")), ("kemas", "sn gd", 130, v.w(b2, "kemas"))]), v.w(b2, "jauh"), v.end(b2))
    # 2) cara pasang
    X.section(2, [("cara pasang", v.w(how, "letak"))], how["out"], v.w(how, "dia"), color="gd")
    v.broll(C54, v.w(how, "dia"), v.w(how, "korang", near=46.2), ms=13.0, sfx=None)
    X.title(T([("tutup", "sr", 92, v.w(how, "tutup")), ("hujung", "sn", 116, v.w(how, "hujung"))], [("&amp; bucu", "sn gd", 116, v.w(how, "bucu"))]),
            v.w(how, "tutup"), v.w(how, "korang", near=46.2))
    v.broll(C02, v.w(how, "korang", near=46.2), v.end(how), ms=9.5)
    # result
    v.checklist([("kemas", v.w(r, "kemas")), ("cantik", v.w(r, "cantik")), ("premium", v.w(r, "premium"))], v.end(r), top=1040)
    # CTA
    X.title(T([("tengah", "sr", 92, v.w(cta, "tengah")), ("ada stok", "sn gd", 120, v.w(cta, "ada"))]), v.w(cta, "tengah"), v.w(cta, "checkout"))
    X.punch(v.w(cta, "checkout"))
    v.finish("original3", v_end, total, (FOOT + C40 + ".mp4", 121.0), (*TRIM, v.w(cta, "checkout"), shop_end))


if __name__ == "__main__":
    want = sys.argv[1:] or ["v1", "v2", "v3", "v4"]
    for name in want:
        globals()[name]()
