"""Lipo-Kids batch 2 (user 2026-12-11: "semua video sama... mana ciri-ciri / apa yang ada dalam Lipo-Kids... buat lagi
3 video, 1 minit, tak nak rasa / cara makan, angle cerita lain"; user picked 4 angles -> 4 videos, ~1 min each):
  v11 Baca label dengan aku   v12 Gula? Cuma 0.3 g   v13 5 benda check sebelum beli   v14 Kenapa aku pilih (cerita bapak)
His real voice lines only (no AI voice); the rest is told with on-screen text over B-roll, facts copied from the box label
(250mg vitamin C, 24 nutrients, ingredients, nutrition facts per 15 ml sachet, MeSTI on the sachet). No health claims.
  python3 tools/gen2.py [v11 ..]  then  bash tools/fin.sh v11 LIPOKIDS_11_BacaLabel
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen
from gen import V, L, say
from expl import r3
from tts import say_tts

L.update({
    "OP": ("t14", 0.25, 1.55, False),      # Okay, parents.
    "BG": ("t14", 20.80, 24.98),            # Lipo Kids ni bagus untuk anak-anak, yang paling penting.
    "B2a": ("t10", 4.62, 9.62),             # Lipo Kids ni untuk anak-anak. So dia pun dalam bentuk sachet juga.
    "BR": ("t10", 15.62, 18.05),            # Dia ada buah brokoli.
    "BR2": ("t11", 2.85, 7.25, False),      # Ia ada buah-buahan, brokoli, oren, semuanya
})

CSS = """
  .shd { position:absolute; inset:0; z-index:20; opacity:0; pointer-events:none;
         background:linear-gradient(180deg, rgba(0,0,0,.15) 0%, rgba(0,0,0,.35) 40%, rgba(0,0,0,.7) 100%); }
  .fcard { position:absolute; left:0; right:0; margin:0 auto; z-index:29; opacity:0; border-radius:22px; border:8px solid #fff;
           box-shadow:0 0 0 5px #5BE37D, 0 24px 60px rgba(0,0,0,.55); overflow:hidden; background:#fff; }
  .fcard img { display:block; width:100%; }
  .hl { position:absolute; z-index:30; border:7px solid #F7C948; border-radius:14px; opacity:0;
        box-shadow:0 0 26px rgba(247,201,72,.85), inset 0 0 0 2000px rgba(247,201,72,.12); }
  .chipg { position:absolute; left:50px; right:50px; display:flex; flex-wrap:wrap; justify-content:center; gap:20px; z-index:31; }
  .nut { width:148px; height:148px; border-radius:50%; display:flex; align-items:center; justify-content:center; opacity:0;
         font-family:Montserrat; font-weight:800; font-size:50px; color:#fff; letter-spacing:-.02em;
         box-shadow:inset 0 -12px 22px rgba(0,0,0,.28), inset 0 8px 16px rgba(255,255,255,.35), 0 12px 26px rgba(0,0,0,.45); }
  .nut.s { font-size:30px; }
  .pw { display:inline-block; padding:14px 30px 16px; border-radius:999px; background:#fff; color:#15161c; opacity:0;
        font-family:Montserrat; font-weight:800; font-size:44px; box-shadow:0 12px 30px rgba(0,0,0,.45); white-space:nowrap; }
  .pw b { color:#9b2fae; }
  .ckl { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; z-index:31; }
  .ck { display:flex; align-items:center; gap:24px; margin:0 0 22px; opacity:0; font-family:Montserrat; font-weight:800;
        font-size:56px; color:#fff; letter-spacing:-.02em; text-shadow:0 4px 18px rgba(0,0,0,.6); white-space:nowrap; }
  .ck i { flex:none; width:76px; height:76px; border-radius:50%; background:#3DDC84; color:#fff; display:flex; align-items:center;
          justify-content:center; font-style:normal; font-size:46px; box-shadow:0 6px 18px rgba(0,0,0,.4); }
  .ck em { font-style:italic; font-family:'Playfair Display'; font-weight:500; color:#F7C948; }
"""

NUT = [("A", "#E5484D"), ("C", "#F59E0B"), ("D3", "#C9A227"), ("E", "#F472B6"), ("K", "#F97316"), ("B9", "#14B8A6"),
       ("B12", "#EC4899"), ("Zink", "#22A06B"), ("Iron", "#7C3AED"), ("DHA", "#D4A373"), ("Probiotik", "#4F46E5"),
       ("Fiber", "#16A34A")]

NUTRI = (880, 500)   # assets/img/label_nutri.jpg (crop of the box's nutrition facts)
ROWS = {"energy": 318, "fat": 416, "sugar": 446}   # row centre y in the crop


class F(V):
    def __init__(self, name, text_top=1120):
        super().__init__(name, text_top)
        self.E.css.append(CSS)

    # ---------------------------------------------------------------- picture
    def narrate(self, n, t0):
        """n = [(offset, text)]: AI narrator lines (tools/tts.py) from t0+offset, never overlapping. Returns end offset."""
        end = 0.0
        for off, text in n:
            rel, d = say_tts(text)
            off = max(off, end + .15)
            self.E.vo.append(dict(name=f"n{len(self.E.vo)}", src_in=0.0, src_out=d, out=r3(t0 + off), dur=d, clip="tts",
                                  audio=rel, video="", gain=1.0))
            end = off + d
        return end

    def beat(self, d, src, ms=0.0, style="", push=1.1, shade=True, s0=1.0, n=None):
        """d seconds without his voice: full-frame B-roll, text (and the AI narrator n) tells the story."""
        E, A = self.E, self.X.A
        if n:
            need = 0.0
            for off, text in n:
                need = max(off, need + .15) + say_tts(text)[1]
            d = max(d, round(need + .35, 2))
            self.narrate(n, E.t)
        t0 = E.hold(d)
        sid = E.shot(t0, d, src, ms, style=style)
        A(f'tl.fromTo("#{sid}", {{scale:{s0}}}, {{scale:{push}, duration:{d}, ease:"none"}}, {r3(t0)});')
        if shade:
            i = self.X.uid("sd")
            self.X.HTML.append(f'      <div id="{i}" class="shd"></div>')
            A(f'tl.set("#{i}", {{opacity:1}}, {r3(t0)}); tl.set("#{i}", {{opacity:0}}, {r3(t0 + d)});')
        return t0, r3(t0 + d)

    def card(self, img, t0, t1, top=260, width=900, rot=0, sfx="notification"):
        i = self.X.uid("cd")
        self.X.HTML.append(f'      <div id="{i}" class="fcard" style="top:{top}px;width:{width}px;transform:rotate({rot}deg)"><img src="{img}"/></div>')
        self.X.A(f'tl.fromTo("#{i}", {{opacity:0, y:60, scale:.88}}, {{opacity:1, y:0, scale:1, duration:.45, ease:"back.out(1.5)"}}, {r3(t0)});')
        self.X.A(f'tl.to("#{i}", {{opacity:0, y:-30, duration:.25}}, {r3(t1 - .25)});')
        if sfx:
            self.E.fx(sfx, t0 + .05, .3)
        return i

    def hl(self, row, t0, t1, top=260, width=900):
        """Highlight a row of the nutrition-facts card (placed with card(..., top, width))."""
        k = (width - 16) / NUTRI[0]
        y = top + 8 + ROWS[row] * k
        i = self.X.uid("hl")
        self.X.HTML.append(f'      <div id="{i}" class="hl" style="left:{(1080 - width) / 2 + 14:.0f}px;width:{width - 28}px;'
                           f'top:{y - 26 * k:.0f}px;height:{52 * k:.0f}px"></div>')
        self.X.A(f'tl.fromTo("#{i}", {{opacity:0, scaleX:.2}}, {{opacity:1, scaleX:1, duration:.3, ease:"power3.out"}}, {r3(t0)});')
        self.X.A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1 - .2)});')
        self.E.fx("click-soft", t0 + .05, .5)

    def chips(self, items, t0, t1, top=300, step=.22, sfx_every=3):
        i = self.X.uid("cg")
        h = []
        for k, (txt, col) in enumerate(items):
            cls = "nut s" if len(txt) > 3 else "nut"
            h.append(f'<div id="{i}_{k}" class="{cls}" style="background:{col}">{txt}</div>')
            tk = t0 + k * step
            self.X.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2.2)"}}, {r3(tk)});')
            if k % sfx_every == 0:
                self.E.fx("pop", tk, .35)
        self.X.HTML.append(f'      <div id="{i}" class="chipg" style="top:{top}px">{"".join(h)}</div>')
        self.X.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')

    def pills(self, items, t0, t1, top=300, step=.35, gap=18, size=44):
        """White pills (word chips) landing one by one; items = [html, ...]."""
        i = self.X.uid("pl")
        h = [f'<span id="{i}_{k}" class="pw" style="font-size:{size}px">{x}</span>' for k, x in enumerate(items)]
        self.X.HTML.append(f'      <div id="{i}" class="chipg" style="top:{top}px;gap:{gap}px">{"".join(h)}</div>')
        for k in range(len(items)):
            tk = t0 + k * step
            self.X.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, y:30, scale:.8}}, {{opacity:1, y:0, scale:1, duration:.3, ease:"back.out(1.8)"}}, {r3(tk)});')
            if k % 2 == 0:
                self.E.fx("pop", tk, .3)
        self.X.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        self.X.quiet.append((r3(t0 - .05), r3(t1)))

    def checklist(self, rows, t0, t1, top=520, step=.55):
        i = self.X.uid("ck")
        h = [f'<div id="{i}_{k}" class="ck"><i>&#10003;</i><span>{x}</span></div>' for k, x in enumerate(rows)]
        self.X.HTML.append(f'      <div id="{i}" class="ckl" style="top:{top}px">{"".join(h)}</div>')
        for k in range(len(rows)):
            tk = t0 + k * step
            self.X.A(f'tl.fromTo("#{i}_{k}", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.35, ease:"power3.out"}}, {r3(tk)});')
            self.E.fx("click-soft", tk + .05, .5)
        self.X.A(f'tl.to("#{i}", {{opacity:0, duration:.25}}, {r3(t1 - .25)});')
        self.X.quiet.append((r3(t0 - .05), r3(t1)))


BUB = dict(style="transform-origin:50% 92%;", s0=1.6, push=1.7)
T12 = dict(style="transform-origin:100% 100%;", s0=1.5, push=1.58)


# small helpers for title rows
def T1(a, b, t, ca="sr", cb="sn gd", za=92, zb=116, dt=.35):
    return [[(a, ca, za, t)], [(b, cb, zb, t + dt)]]


# ============================================================== v11 Baca label dengan aku
def v11():
    v = F("v11"); X = v.X
    op = say(v, "OP")
    t0, t1 = v.beat(3.0, "assets/footage/b6.mp4", 0.2, n=[(0.15, 'Jom baca label belakang kotak Lipo Kids.')])
    X.title([[("parents,", "sr", 92, .05)], [("pernah baca", "sn", 110, .45)], [("belakang kotak ni?", "sr gd", 100, t0 + .1)]],
            0, t1)
    X.leak(t1)
    t0, t1 = v.beat(4.6, "assets/footage/s7.mp4", 2.0, n=[(0.2, 'Satu, dua ratus lima puluh miligram vitamin C, liposomal.')])
    X.section(1, [("250mg Vitamin C", t0 + .5), ("liposomal", t0 + 1.4)], t0 + .1, t1)
    t0, t1 = v.beat(6.4, "assets/footage/b18.mp4", 0.3, n=[(0.2, 'Dua, dua puluh empat vitamin, mineral dan nutrien lain.')])
    X.section(2, [("24 nutrien", t0 + .4)], t0 + .1, t0 + 1.8, blur=False)
    v.chips(NUT, t0 + 1.2, t1, top=300)
    X.title(T1("vitamin, mineral", "&amp; nutrien lain", t0 + 2.4), t0 + 2.3, t1, top=1180, punch=False)
    a11 = say(v, "A11")
    X.title(T1("dalam ni ada", "multivitamin &amp; multimineral", v.w(a11, "ada"), zb=84), a11["out"], v.end(a11))
    t0, t1 = v.beat(6.6, "assets/footage/b6.mp4", 2.4, n=[(0.2, 'Tiga, bahan dia. Mix berries, madu, kunyit, lobak ungu, brokoli, elderberry.')])
    v.card("assets/img/label_ingr.jpg", t0 + .1, t1, top=330)
    X.section(3, [("bahan dia", t0 + .3)], t0 + .1, t0 + 1.6, blur=False)
    v.pills(["mix berries", "honey", "turmeric", "purple carrot", "brokoli", "elderberry", "minyak kelapa dara", "minyak zaitun"],
            t0 + 1.6, t1, top=820, step=.4)
    br = say(v, "BR2")
    X.behind("assets/img/sachet_bahan.png", br["out"], v.end(br), kind="img", card=True)
    X.title(T1("ada", "brokoli, oren", v.w(br, "brokoli") - .3), br["out"] + .3, v.end(br))
    t0, t1 = v.beat(4.6, "assets/footage/b18.mp4", 3.0, n=[(0.2, 'Empat, tiga puluh sa-shey, lima belas mililiter setiap satu.')])
    X.section(4, [("30 sachet", t0 + .4), ("15 ml setiap satu", t0 + 1.3)], t0 + .1, t1)
    t0, t1 = v.beat(4.8, "assets/footage/s7.mp4", 12.0, n=[(0.2, 'Lima, ada logo MeSTI pada sa-shey.')])
    v.card("assets/img/mesti.jpg", t0 + .6, t1, top=330, width=860)
    X.section(5, [("ada logo MeSTI", t0 + .4)], t0 + .1, t1, blur=False)
    X.title([[("Makanan Selamat", "sn", 64, t0 + 1.5)], [("Tanggungjawab Industri", "sr gd", 64, t0 + 1.8)]], t0 + 1.4, t1, top=1430,
            punch=False)
    b8 = say(v, "B8")
    v.finish(b8)


# ============================================================== v12 Gula? Cuma 0.3 g
def v12():
    v = F("v12"); X = v.X
    t0, t1 = v.beat(3.4, "assets/footage/k8.mp4", 0.2, n=[(0.1, 'Supplement anak ni penuh gula ke?')])
    X.title([[("supplement anak", "sr", 96, .05)], [("penuh", "sn", 124, .4), ("GULA?", "sn rd", 124, .75)]], 0, t1, sfx="error")
    X.leak(t1)
    t0, t1 = v.beat(13.0, "assets/footage/b6.mp4", 0.6, push=1.04, n=[(0.25, 'Jom check label belakang.'), (3.7, 'Gula, kosong perpuluhan tiga gram satu sa-shey.'), (7.9, 'Lemak pula, kosong gram.'), (10.7, 'Tenaga, empat puluh dua kilokalori.')])
    top = 300
    v.card("assets/img/label_nutri.jpg", t0 + .2, t1, top=top)
    X.title(T1("jom check", "label belakang", t0 + .3), t0 + .2, t0 + 3.4, top=1000, punch=False)
    v.hl("sugar", t0 + 3.6, t0 + 7.6, top)
    X.title([[("gula", "sr", 96, t0 + 3.8), ("0.3 g", "sn gd", 150, t0 + 4.1)], [("satu sachet (15 ml)", "sr", 74, t0 + 4.6)]],
            t0 + 3.7, t0 + 7.6, top=1000)
    v.hl("fat", t0 + 7.8, t0 + 10.4, top)
    X.title([[("lemak", "sr", 96, t0 + 8.0), ("0 g", "sn gd", 150, t0 + 8.3)]], t0 + 7.9, t0 + 10.4, top=1000)
    v.hl("energy", t0 + 10.6, t1, top)
    X.title([[("tenaga", "sr", 96, t0 + 10.8), ("42 kcal", "sn gd", 130, t0 + 11.1)]], t0 + 10.7, t1, top=1000)
    t0, t1 = v.beat(5.0, "assets/footage/s7.mp4", 18.0, n=[(0.2, 'Manis dia dari mana? Stevia dan madu.')])
    X.section("?", [("manis dia dari mana", t0 + .4)], t0 + .1, t0 + 2.2)
    v.pills(["<b>stevia</b>", "+", "<b>honey</b>"], t0 + 2.2, t1, top=1220, step=.45, size=72)
    br = say(v, "BR")
    X.title(T1("dia ada", "brokoli", v.w(br, "ada")), br["out"], v.end(br))
    t0, t1 = v.beat(6.0, "assets/footage/b6.mp4", 2.6, push=1.04, n=[(0.2, 'Bahan dari buah dan sayur. Mix berries, lobak ungu, brokoli, elderberry, kunyit.')])
    v.card("assets/img/label_ingr.jpg", t0 + .1, t1, top=330)
    X.title(T1("bahan dari", "buah &amp; sayur", t0 + .3), t0 + .2, t0 + 2.2, top=760, punch=False)
    v.pills(["mix berries", "purple carrot", "brokoli", "elderberry", "turmeric"], t0 + 2.2, t1, top=820, step=.45)
    t0, t1 = v.beat(4.6, "assets/footage/s7.mp4", 9.0, n=[(0.2, 'Minyak pun pilihan. Minyak kelapa dara, minyak zaitun, M C T oil.')])
    X.title([[("minyak dia pun", "sr", 90, t0 + .2)]], t0 + .1, t1, top=760, punch=False)
    v.pills(["minyak kelapa dara", "minyak zaitun", "MCT oil"], t0 + .9, t1, top=920, step=.45)
    bg = say(v, "BG")
    X.behind("assets/footage/k8.mp4", bg["out"], v.end(bg), ms=.3)
    X.title(T1("Lipo-Kids ni", "untuk anak-anak", v.w(bg, "Lipo")), bg["out"], v.end(bg))
    t0, t1 = v.beat(5.2, "assets/footage/t13.mp4", 3.0, n=[(0.2, 'Rumusannya. Gula kosong perpuluhan tiga gram, lemak kosong, manis dari stevia dan madu.')])
    X.title([[("rumusan", "sr gd", 100, t0 + .15)]], t0 + .1, t1, top=420, punch=False)
    v.checklist(["gula <em>0.3 g</em> satu sachet", "lemak <em>0 g</em>", "manis dari <em>stevia + honey</em>"], t0 + .7, t1, top=640)
    c11 = say(v, "C11")
    v.finish(c11)


# ============================================================== v13 5 benda check sebelum beli
def v13():
    v = F("v13"); X = v.X
    op = say(v, "OP")
    t0, t1 = v.beat(2.8, "assets/footage/t13.mp4", 0.6, style="transform-origin:50% 40%;", n=[(0.1, 'Sebelum beli supplement anak, check lima benda ni.')])
    X.title([[("sebelum beli", "sr", 92, .05)], [("supplement anak,", "sn", 100, .45)], [("check 5 benda ni", "sr gd", 104, t0 + .1)]],
            0, t1)
    X.leak(t1)
    t0, t1 = v.beat(5.0, "assets/footage/s7.mp4", 12.0, n=[(0.2, 'Satu, logo MeSTI. Makanan Selamat Tanggungjawab Industri.')])
    v.card("assets/img/mesti.jpg", t0 + .6, t1, top=330, width=860)
    X.section(1, [("logo MeSTI", t0 + .4)], t0 + .1, t1, blur=False)
    X.title([[("Makanan Selamat", "sn", 64, t0 + 1.5)], [("Tanggungjawab Industri", "sr gd", 64, t0 + 1.8)]], t0 + 1.4, t1, top=1430,
            punch=False)
    t0, t1 = v.beat(5.4, "assets/footage/b6.mp4", 2.0, push=1.04, n=[(0.2, 'Dua, label dan bahan yang jelas.')])
    v.card("assets/img/label_ingr.jpg", t0 + .8, t1, top=380)
    X.section(2, [("label &amp; bahan jelas", t0 + .4)], t0 + .1, t1, blur=False)
    a11 = say(v, "A11")
    X.title(T1("dalam ni ada", "multivitamin &amp; multimineral", v.w(a11, "ada"), zb=84), a11["out"], v.end(a11))
    t0, t1 = v.beat(5.2, "assets/footage/b6.mp4", 0.6, push=1.04, n=[(0.2, 'Tiga, berapa gula? Cuma kosong perpuluhan tiga gram satu sa-shey.')])
    top = 300
    v.card("assets/img/label_nutri.jpg", t0 + .2, t1, top=top, sfx=None)
    v.hl("sugar", t0 + 1.4, t1, top)
    X.section(3, [("berapa gula?", t0 + .4)], t0 + .1, t0 + 1.9, blur=False)
    X.title([[("0.3 g", "sn gd", 150, t0 + 2.0)], [("satu sachet", "sr", 80, t0 + 2.4)]], t0 + 1.95, t1, top=1000, punch=False)
    t0, t1 = v.beat(5.0, "assets/footage/t12.mp4", 1.0, **T12, n=[(0.2, 'Empat, senang bawa. Sa-shey, tiga puluh satu kotak, masuk beg.')])
    X.section(4, [("senang bawa", t0 + .4)], t0 + .1, t0 + 2.2, blur=False, top=420)
    v.pills(["sachet", "30 dalam kotak", "masuk beg"], t0 + 2.2, t1, top=520, step=.4)
    b2 = say(v, "B2a")
    X.behind("assets/footage/s7.mp4", b2["out"], v.end(b2), ms=4.0)
    X.title([[("dalam bentuk", "sr", 86, v.w(b2, "bentuk") - .3)], [("sachet", "sn gd", 120, v.w(b2, "sachet"))]],
            v.w(b2, "bentuk") - .3, v.end(b2))
    t0, t1 = v.beat(2.0, "assets/footage/b17.mp4", 0.5, n=[(0.2, 'Lima, kos sehari.')])
    X.section(5, [("kos sehari", t0 + .4)], t0 + .1, t1)
    a5 = say(v, "A5")
    X.title([[("cuma", "sr", 92, v.w(a5, "3") - .3), ("RM3", "sn gd", 140, v.w(a5, "3"))], [("sehari", "sr", 92, v.w(a5, "sehari"))]],
            v.w(a5, "3") - .35, v.w(a5, "untuk", near=14.5))
    t0, t1 = v.beat(5.6, "assets/footage/t13.mp4", 4.0, n=[(0.2, 'Lipo Kids lepas kelima-lima benda ni.')])
    X.title([[("5 benda tadi", "sr gd", 96, t0 + .15)]], t0 + .1, t1, top=330, punch=False)
    v.checklist(["logo MeSTI", "label &amp; bahan jelas", "gula <em>0.3 g</em>", "senang bawa", "<em>RM3</em> sehari"],
                t0 + .6, t1, top=520, step=.5)
    a12 = say(v, "A12")
    v.finish(a12)


# ============================================================== v14 Kenapa aku pilih (cerita bapak)
def v14():
    v = F("v14"); X = v.X
    t0, t1 = v.beat(3.2, "assets/footage/t12.mp4", 1.0, **T12, n=[(0.1, 'Kenapa ayah ni pilih Lipo Kids?')])
    X.title([[("kenapa aku", "sr", 100, .05)], [("pilih", "sn", 120, .45), ("Lipo-Kids?", "sn gd", 120, .8)]], 0, t1, top=520)
    X.leak(t1)
    a9 = say(v, "A9")
    X.behind("assets/footage/k8.mp4", a9["out"], v.end(a9), ms=.3)
    X.section("?", [("masalah parents", a9["out"] + .3)], a9["out"], a9["out"] + 1.6, color="rd", blur=False)
    X.title([[("susah makan", "sr", 88, v.w(a9, "susah", near=35.8))], [("sayur", "sn", 104, v.w(a9, "sayur")),
             ("buah", "sn", 104, v.w(a9, "buah"))]], a9["out"] + 1.65, v.end(a9))
    t0, t1 = v.beat(3.4, "assets/footage/k8.mp4", 0.4, n=[(0.15, 'Jadi dia cari tiga benda.')])
    X.title([[("jadi aku cari", "sr", 92, t0 + .15)], [("yang ada", "sn", 104, t0 + .6), ("3 benda", "sn gd", 120, t0 + .95)]], t0 + .1, t1)
    t0, t1 = v.beat(4.4, "assets/footage/k3.mp4", 0.6, n=[(0.2, 'Satu, anak nak makan sendiri.')])
    X.section(1, [("anak nak makan sendiri", t0 + .4)], t0 + .1, t1, blur=False)
    t0, t1 = v.beat(5.2, "assets/footage/b6.mp4", 2.0, push=1.04, n=[(0.2, 'Dua, bahan yang boleh dibaca.')])
    v.card("assets/img/label_ingr.jpg", t0 + .8, t1, top=380)
    X.section(2, [("bahan aku boleh baca", t0 + .4)], t0 + .1, t1, blur=False)
    a11 = say(v, "A11")
    X.title(T1("dalam ni ada", "multivitamin &amp; multimineral", v.w(a11, "ada"), zb=84), a11["out"], v.end(a11))
    t0, t1 = v.beat(1.8, "assets/footage/b17.mp4", 0.3, n=[(0.15, 'Tiga, harga masuk akal.')])
    X.section(3, [("harga masuk akal", t0 + .4)], t0 + .1, t1)
    a5 = say(v, "A5")
    X.title([[("cuma", "sr", 92, v.w(a5, "3") - .3), ("RM3", "sn gd", 140, v.w(a5, "3"))], [("sehari", "sr", 92, v.w(a5, "sehari"))]],
            v.w(a5, "3") - .35, v.w(a5, "untuk", near=14.5))
    t0, t1 = v.beat(2.6, "assets/footage/b18.mp4", 2.0, n=[(0.15, 'Dan dia jumpa Lipo Kids.')])
    X.title(T1("dan aku jumpa", "Lipo-Kids", t0 + .15, zb=130), t0 + .1, t1, sfx="impact-bass-1")
    b1 = say(v, "B1")
    X.title([[("it's time for", "sr", 88, b1["out"] + .05)], [("Lipo-Kids", "sn gd", 124, v.w(b1, "Lipo"))]], b1["out"], v.end(b1))
    br = say(v, "BR2")
    X.behind("assets/img/sachet_bahan.png", br["out"], v.end(br), kind="img", card=True)
    X.title(T1("ada", "brokoli, oren", v.w(br, "brokoli") - .3), br["out"] + .3, v.end(br))
    b9 = say(v, "B9")
    X.title([[("pada saya", "sr", 92, b9["out"] + .05)], [("ini satu", "sr", 88, v.w(b9, "ini")), ("investment", "sn gd", 112, v.w(b9, "investment"))]],
            b9["out"], v.end(b9))
    b8 = say(v, "B8")
    v.finish(b8)


ALL = dict(v11=v11, v12=v12, v13=v13, v14=v14)
if __name__ == "__main__":
    for n in sys.argv[1:] or list(ALL):
        ALL[n]()
