"""Tekanan darah (Dr.Beat BP monitor) - 3-part series, "affiliate fast-cut" + pbfx graphics, voice + SFX only (NOMUSIC=1).
  python3 tools/gen.py 1  -> v1  PART 1: kenapa nurse suruh rehat 5-10 minit dulu? -> teaser naik turun tangga
  python3 tools/gen.py 2  -> v2  PART 2: bacaan masa duduk (135/84, bacaan ke-2) + tangga x10 (berjalan x8 laju, kiraan 1-10 suara asal)
  python3 tools/gen.py 3  -> v3  PART 3: 164/92 lepas tangga vs 135/84 relax + sebab kena rehat dulu + CTA
Every part ends with beg kuning + "follow @khalidkacak".
Clips: A=c111125 (talk + sitting reading), S=c111546 (stairs, counting), B=c111834 (reading after stairs + explanation).
c125fast / c546fast = A / S at x8 (ffmpeg setpts=PTS/8, audio atempo x8)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut, r3
from pbfx import PB

V = int(sys.argv[1]) if len(sys.argv) > 1 else 1
E = Edit()
F = FastCut(E, WORDS)
P = PB(F)
w, end = F.w, F.end
A, S, B, AF, SF = "c111125", "c111546", "c111834", "c125fast", "c546fast"
X = 8
HANDLE = "@khalidkacak"
FT = lambda c: f"assets/footage/{c}.mp4"
F.cap_fix.update({"tes": "test", "cek": "check", "relax": "RELAX", "MA": "MA", "135/84": "135/84", "164/92": "164/92", "Dr.Beat": "DR.BEAT"})
PROD = ("assets/img/drbeat.jpg", "DR.BEAT", "Blood Pressure Monitor", "&#10003; COMBO + SINOCARE GA-3")

E.css.append("""
  .follow { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1330px; display:flex; align-items:center; gap:20px;
            padding:14px 16px 14px 14px; border-radius:999px; background:rgba(15,15,18,.62); backdrop-filter:blur(12px);
            border:2px solid rgba(255,255,255,.35); box-shadow:0 14px 34px rgba(0,0,0,.45); opacity:0; z-index:19; }
  .follow .av { width:96px; height:96px; border-radius:50%; background:linear-gradient(135deg,#25F4EE,#FE2C55); display:flex; align-items:center;
                justify-content:center; font-family:'Archivo Black'; font-size:52px; color:#fff; border:3px solid #fff; }
  .follow .nm { font-family:Montserrat; font-weight:800; font-size:46px; color:#fff; }
  .follow .nm small { display:block; font-weight:600; font-size:26px; color:#d8dbe0; letter-spacing:.04em; }
  .follow .bt { margin-left:6px; padding:14px 28px 16px; border-radius:16px; background:#FE2C55; color:#fff; font-family:'Archivo Black'; font-size:40px; }
  .shade { position:absolute; inset:0; background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.6)); opacity:0; z-index:9; }
  .bpr { position:absolute; width:430px; padding:22px 10px 24px; border-radius:40px; background:rgba(12,14,20,.74); backdrop-filter:blur(14px);
         border:4px solid #3DDC84; box-shadow:0 0 34px rgba(61,220,132,.55), 0 20px 40px rgba(0,0,0,.45); color:#fff; text-align:center; opacity:0; z-index:16; }
  .bpr.hot { border-color:#FF3B3B; box-shadow:0 0 40px rgba(255,59,59,.7), 0 20px 40px rgba(0,0,0,.45); }
  .bpr .hd { font-family:Montserrat; font-weight:800; font-size:34px; letter-spacing:.08em; color:#3DDC84; }
  .bpr.hot .hd { color:#FF5A5A; }
  .bpr .sub { font-family:Montserrat; font-weight:600; font-size:27px; color:#cfd4dc; margin-top:2px; }
  .bpr .v { font-family:'Archivo Black'; font-size:104px; line-height:1; margin-top:10px; }
  .bpr .u { font-family:Montserrat; font-weight:700; font-size:28px; color:#cfd4dc; }
  .bpr .p { display:inline-block; margin-top:14px; padding:8px 22px; border-radius:999px; background:rgba(255,255,255,.14); font-family:Montserrat;
            font-weight:800; font-size:34px; }
  .bpr .p b { color:#3DDC84; } .bpr.hot .p b { color:#FF5A5A; }
  .vsx { position:absolute; left:0; right:0; text-align:center; font-family:'Archivo Black'; font-size:76px; color:#FFD23F; opacity:0; z-index:17;
         text-shadow:0 0 30px rgba(255,210,63,.8), 0 6px 10px rgba(0,0,0,.7); }
  .dots { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1690px; display:flex; align-items:center; gap:14px; padding:16px 26px;
          border-radius:999px; background:rgba(12,14,20,.6); backdrop-filter:blur(10px); border:2px solid rgba(255,255,255,.3); opacity:0; z-index:17; }
  .dots span { font-family:Montserrat; font-weight:800; font-size:30px; color:#fff; letter-spacing:.08em; margin-right:6px; }
  .dots i { width:38px; height:38px; border-radius:50%; border:3px solid rgba(255,255,255,.7); display:block; }
  .rclk { position:absolute; right:50px; top:150px; padding:10px 24px 12px; border-radius:24px; background:rgba(12,14,20,.62); backdrop-filter:blur(10px);
          border:2px solid rgba(255,255,255,.3); color:#fff; font-family:'Archivo Black'; font-size:52px; opacity:0; z-index:19; min-width:250px; height:76px; }
  .rclk small { display:block; font-family:Montserrat; font-weight:800; font-size:22px; letter-spacing:.12em; color:#FFD23F; }
  .rclk b { position:absolute; left:24px; top:36px; font-weight:400; opacity:0; }
  .xbadge { position:absolute; left:60px; top:150px; display:flex; align-items:center; gap:14px; padding:10px 28px 12px 14px; border-radius:999px;
            background:rgba(12,14,20,.62); backdrop-filter:blur(10px); border:2px solid rgba(255,255,255,.3); color:#fff; font-family:'Archivo Black';
            font-size:48px; opacity:0; z-index:19; }
  .xbadge b { width:72px; height:72px; border-radius:50%; background:#E5383B; display:flex; align-items:center; justify-content:center; font-size:32px; }
  .bigc small { display:table; margin:14px auto 0; padding:6px 22px 9px; border-radius:16px; background:rgba(10,12,18,.72); color:#3DDC84; }
  .part { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:105px; padding:8px 26px 10px; border-radius:999px; background:#FFD23F;
          color:#1a1406; font-family:'Archivo Black'; font-size:40px; letter-spacing:.06em; z-index:21; box-shadow:0 8px 20px rgba(0,0,0,.35); }
""")


# ------------------------------------------------------------------ edit helpers
def seg(name, clip, a, b, sync=True, cap=True, gain=None):
    s = E.say(name, a, b, clip=clip)
    if gain is not None:
        s["gain"] = gain
    if sync:
        E.synced(s)
    if not cap:
        F.no_caption.add(name)
    return s


def fast(name, clip, a, b, gain=.3):
    """Sped-up stretch (a, b = ORIGINAL source seconds), footage + footsteps at x8; no captions, slow push."""
    s = seg(name, {A: AF, S: SF}[clip], round(a / X, 3), round(b / X, 3), cap=False, gain=gain)
    F.no_reframe.add(name)
    return s


def cover(s, ins):
    """Talk segment s (said with sync=False) with b-roll inserts ins = [(src_a, src_b, clip, media_start)]; talk footage elsewhere."""
    t = s["src_in"]
    for a, b, clip, ms in sorted(ins):
        if a > t + .05:
            E.synced(s, a=t, b=a)
        E.shot(E.o(a, s["name"]), b - a, FT(clip), ms)
        t = b
    if t < s["src_out"] - .05:
        E.synced(s, a=t)


def part_badge(n, t1):
    E.html.append(f'      <div id="part" class="part">PART {n} / 3</div>')
    E.add(f'tl.to("#part", {{opacity:0, duration:.2}}, {r3(t1)});')


def bpr(head, sub, val, pul, t0, t1, left, top, hot=False, sfx=True):
    i_ = F.uid("bp")
    E.html.append(f'      <div id="{i_}" class="bpr{" hot" if hot else ""}" style="left:{left}px; top:{top}px"><div class="hd">{head}</div>'
                  f'<div class="sub">{sub}</div><div class="v">{val}</div><div class="u">mmHg (SYS/DIA)</div><div class="p">NADI <b>{pul}</b>/min</div></div>')
    E.add(f'tl.fromTo("#{i_}", {{opacity:0, y:60, scale:.85}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(1.8)"}}, {r3(t0)});')
    E.add(f'tl.to("#{i_}", {{opacity:0, y:-30, duration:.2}}, {r3(t1)});')
    if sfx:
        E.fx("pop", t0 + .05, .5)
    return i_


def vs(t0, t1, top=560):
    bpr("SEBELUM", "duduk relax", "135/84", 82, t0, t1, 40, top)
    bpr("SELEPAS", "naik turun tangga 10x", "164/92", 117, t0 + .45, t1, 610, top, hot=True)
    i_ = F.uid("vs")
    E.html.append(f'      <div id="{i_}" class="vsx" style="top:{top + 170}px">VS</div>')
    E.add(f'tl.fromTo("#{i_}", {{opacity:0, scale:2.4}}, {{opacity:1, scale:1, duration:.3, ease:"expo.out"}}, {r3(t0 + .3)});')
    E.add(f'tl.to("#{i_}", {{opacity:0, duration:.2}}, {r3(t1)});')
    E.fx("impact-bass-1", t0 + .35, .45)
    F.chips([("+29", "SYS", "#E5383B"), ("+8", "DIA", "#E5383B"), ("+35", "NADI", "#E5383B")], t0 + 1.0, t1, top=top + 500, gap=.25)


def end_card(t0, total, title, follow_note, prod=True):
    E.html.append('      <div id="shade" class="shade"></div>')
    E.add(f'tl.to("#shade", {{opacity:1, duration:.4}}, {r3(t0)});')
    F.chrome(title, t0 + .05, total - .45, top=300, size=104, tone="green")
    if prod:
        F.pcard(*PROD, t0 + .45, total - .45, top=700)
    E.html.append(f'''      <div id="follow" class="follow"><div class="av">K</div><div class="nm"><small>{follow_note}</small>{HANDLE}</div>
        <div class="bt">+ FOLLOW</div></div>''')
    t = t0 + 1.0
    E.add(f'tl.fromTo("#follow", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(2)"}}, {r3(t)});')
    E.add(f'tl.to("#follow .bt", {{scale:1.08, duration:.3, yoyo:true, repeat:{max(int((total - t - .9) / .3), 1)}, ease:"sine.inOut"}}, {r3(t + .5)});')
    E.fx("pop", t + .05, .5)
    if prod:
        F.cta(t0 + 1.6, total - .45)
    F.fade_out(total)


def tail(title, follow_note, hold=4.6, bg=(B, 124.4)):
    """Silent end card (parts 1 & 2): product, beg kuning, follow."""
    t0 = E.t
    E.hold(hold)
    total = round(E.t, 3)
    E.shot(t0, hold, FT(bg[0]), bg[1])
    E.zoom.append((r3(t0), "set", 1.0, 0)); E.zoom.append((r3(t0 + .02), "slow", 1.08, 0))
    end_card(t0, total, title, follow_note)
    return total


if V == 1:
    # ------------------------------------------------------------ PART 1: kenapa kena rehat dulu?
    q = seg("q", A, 5.25, 12.98)        # Korang perasan tak, kenapa setiap kali korang datang klinik ataupun hospital ... cek tekanan darah
    n = seg("n", A, 13.09, 20.24)       # Nurse ataupun MA akan pesan, "Cik duduk dulu ya, lagi 5 minit atau 10 minit kita cek"
    k = seg("k", A, 24.75, 25.45)       # Kenapa?
    j = seg("j", A, 25.52, 27.97)       # Jom, hari ni saya nak test terus.  (repeats "depan korang sendiri, saya nak test. Hari ni saya sendiri nak test tekanan, tekanan," 28.0-35.0 cut)
    t = seg("t", A, 35.04, 48.35, sync=False)   # bacaan tekanan darah saya ketika saya duduk, naik turun tangga 10 kali, terus cek, tengok perbezaan. Let's go!
    cover(t, [(35.04, 37.25, A, 150.0), (38.7, 41.4, SF, 15.25)])
    z = fast("z", S, 139.0, 160.0, gain=.35)    # teaser: one lap of the stairs at x8
    TOTAL = tail("NAK CHECK SENDIRI<br>DI RUMAH?", "FOLLOW UNTUK PART 2 &amp; 3")

    part_badge(1, w(n, "Nurse") - .05)
    F.wbox("Kenapa kena <b>REHAT 5-10 MINIT</b>", 0, end(q) - .05, top=190, size=52, sfx=None, instant=True)
    F.wbox("sebelum check tekanan darah? &#129300;", 0, end(q) - .05, top=280, size=52, sfx=None, instant=True)
    F.ftag("&#127973;", "KLINIK / HOSPITAL", w(q, "klinik"), w(q, "cek") - .05, 40, 1180)
    F.ftag("&#129657;", "CHECK TEKANAN DARAH", w(q, "cek"), end(q) - .05, 40, 1180, cls="good")
    F.wbox("&#8220;Cik, duduk dulu ya&#8230;&#8221;", w(n, "Cik"), end(n) - .05, top=200, size=60, cls="yel")
    F.ftag("&#129489;&#8205;&#9877;&#65039;", "NURSE / MA PESAN", w(n, "Nurse"), w(n, "Cik") - .05, 40, 1180)
    P.bigc("5-10", "MINIT REHAT DULU", w(n, "lima"), end(n) - .05, top=330, size=250)
    P.flash(k["out"] - .02, "229,30,40", .5)
    F.chrome("KENAPA?", k["out"], end(k) + .9, top=1040, size=220, tone="hot")
    F.wbox("JOM TEST TERUS! &#129514;", w(j, "Jom"), end(j) - .05, top=200, size=60)
    F.ftag("&#129657;", "TEST TEKANAN DARAH", w(j, "hari"), end(j) - .05, 40, 1180)
    F.checklist("EKSPERIMEN HARI NI", [("1. Check masa duduk (relax)", w(t, "duduk")), ("2. Naik turun tangga 10x", w(t, "naik")),
                                       ("3. Terus check semula", w(t, "datang"))], t["out"] + .1, w(t, "perbezaan") - .1, top=300)
    F.ftag("&#129681;", "BACAAN MASA DUDUK", w(t, "bacaan"), w(t, "dan", 37.4) - .05, 40, 1180)
    F.chrome("10 KALI", w(t, "sebanyak"), w(t, "lepas", 41.4) - .05, top=1040, size=200)
    F.chips([("RELAX", "duduk", "#22B565"), ("VS", "", "#111"), ("BERJALAN", "lepas tangga", "#E5383B")], w(t, "sewaktu"), w(t, "Let's") - .05, top=1150, gap=.45)
    F.wbox("BEZA BERAPA? &#129300;", w(t, "perbezaan"), w(t, "Let's") - .05, top=200, size=62, cls="yel")
    F.chrome("LET'S GO!", w(t, "Let's"), end(t) - .02, top=1040, size=190, tone="green")
    # teaser of part 2
    F.wbox("PART 2 &#10140;", z["out"], end(z) - .05, top=200, size=62, cls="yel", sfx="whoosh")
    F.chrome("NAIK TURUN<br>TANGGA 10X", z["out"] + .1, end(z) - .05, top=880, size=150, tone="hot")
    F.wbox("TEKANAN DARAH NAIK BERAPA? &#128064;", z["out"] + .9, end(z) - .05, top=1240, size=48)
    E.fx("riser", z["out"], .22)
    for word in [(q, "klinik"), (n, "lima"), (j, "tes"), (t, "sebanyak"), (t, "perbezaan")]:
        F.punch(w(*word))
    F.punch(k["out"] + .05, 1.3)

if V == 2:
    # ------------------------------------------------------------ PART 2: bacaan masa duduk + tangga x10
    h = seg("h", A, 37.21, 41.33, sync=False)      # Dan sekejap lagi saya akan naik tangga dan turun tangga sebanyak 10 kali.
    cover(h, [(37.21, 41.33, SF, 12.6)])
    F.no_reframe.add("h")
    c = fast("c", A, 48.8, 100.0, gain=.25)        # sits down, cuff on, measuring (x8)
    r = seg("r", A, 175.90, 184.25)                # Okay, bacaan saya sekarang ini 135/84. Jom kita jalan-jalan, lepas itu kita cek semula.
    # (src in, src out, src second of the spoken count). After 6, 7 and 9 the talk is kept (user: don't cut the "tekan like" bits):
    # 6 "korang tak like video ni, siap korang!"  7 "dah like dulu? like sekarang!"  9 "guys satu lagi. Tolong like ... khas untuk korang. Tolong like."
    counts = [(28.48, 29.36, 28.57), (47.40, 48.26, 47.66), (67.38, 68.19, 67.50), (87.46, 88.29, 87.51), (108.24, 109.24, 108.35),
              (128.40, 132.79, 128.47), (152.15, 155.44, 152.25), (175.13, 175.86, 175.17), (199.55, 207.03, 199.65), (228.39, 238.95, 228.64)]
    TALK = {5, 6, 8, 9}
    st, prev, fs, cs = E.t, 3.0, [], []
    for i, (a, b, _) in enumerate(counts):
        fs.append(fast(f"f{i}", S, prev, a, gain=.3))
        cs.append(seg(f"n{i}", S, a, b, cap=i in TALK))
        F.no_reframe.add(f"n{i}")
        prev = b
    ten = cs[9]
    g = seg("g", B, 14.93, 17.19)                  # Korang rasa berapa tekanan darah saya?
    TOTAL = tail("NAK CHECK SENDIRI<br>DI RUMAH?", "FOLLOW UNTUK PART 3")

    part_badge(2, end(h) - .05)
    F.chrome("NAIK TURUN<br>TANGGA 10X", .1, end(h) - .05, top=900, size=148, tone="hot")
    F.wbox("tekanan darah naik berapa? &#128064;", 0, end(h) - .05, top=190, size=52, sfx=None, instant=True)
    F.step("1", "DUDUK &amp; PASANG CUFF", "LANGKAH", c["out"], end(c) - .05)
    F.wbox("x8 LAJU &#9193;", c["out"] + .1, end(c) - .05, top=1560, size=52, sfx=None)
    F.step("2", "BACAAN MASA DUDUK", "LANGKAH", r["out"], end(r) - .05)
    F.icard("assets/img/bp_135.jpg", w(r, "bacaan") - .05, w(r, "Jom") - .05, top=330, size=620)
    bpr("RELAX", "duduk, sebelum tangga", "135/84", 82, w(r, "135"), w(r, "Jom") - .05, 320, 1000, sfx=True)
    F.wbox("JOM NAIK TANGGA! &#127939;", w(r, "Jom"), end(r) - .05, top=330, size=60, cls="yel")
    F.wbox("LANGKAH 3: TANGGA 10X &#127939;", st + .1, end(fs[0]) - .05, top=300, size=50, cls="yel")
    # stairs: running real-time clock (x8 in the fast parts), x8 badge in fast parts, 10-dot tracker, giant count on each count
    t_end = end(ten)
    E.html.append('      <div id="dots" class="dots"><span>PUSINGAN</span>' + "".join(f'<i id="d{k}"></i>' for k in range(10)) + '</div>')
    E.add(f'tl.fromTo("#dots", {{opacity:0, y:-30}}, {{opacity:1, y:0, duration:.3, ease:"expo.out"}}, {r3(st + .1)});')
    E.add(f'tl.to("#dots", {{opacity:0, duration:.2}}, {r3(w(ten, "Jom") - .1)});')
    marks = []    # (output t, real source second)
    for f_, c_ in zip(fs, cs):
        marks += [(f_["out"], f_["src_in"] * X), (end(f_), f_["src_out"] * X), (c_["out"], c_["src_in"]), (end(c_), c_["src_out"])]
    spans, k_, tt = [], 0, st
    E.html.append('      <div id="rclk" class="rclk"><small>MASA SEBENAR</small><span id="rclkn"></span></div>')
    while tt < w(ten, "Jom") - .1:
        for (o0, s0), (o1, s1) in zip(marks, marks[1:]):
            if o0 <= tt <= o1:
                real = s0 + (s1 - s0) * (tt - o0) / max(o1 - o0, 1e-3) - 3.0
                break
        sec = int(max(real, 0))
        spans.append((tt, f"{sec // 60}:{sec % 60:02d}"))
        tt = round(tt + .25, 3)
    E.html[-1] = E.html[-1].replace('<span id="rclkn"></span>', "".join(f'<b id="rk{q}">{s}</b>' for q, (_, s) in enumerate(spans)))
    E.add(f'tl.fromTo("#rclk", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {r3(st)});')
    for q, (tq, _) in enumerate(spans):
        if q:
            E.add(f'tl.set("#rk{q - 1}", {{opacity:0}}, {r3(tq)});')
        E.add(f'tl.set("#rk{q}", {{opacity:1}}, {r3(tq)});')
    E.add(f'tl.set("#rk{len(spans) - 1}", {{opacity:0}}, {r3(w(ten, "Jom") - .1)}); tl.to("#rclk", {{opacity:0, duration:.2}}, {r3(w(ten, "Jom") - .1)});')
    WORD = ["SATU", "DUA", "TIGA", "EMPAT", "LIMA", "ENAM", "TUJUH", "LAPAN", "SEMBILAN", "SEPULUH"]
    NOTE = ["NAIK &#11014; TURUN &#11015;", "OK LAGI &#128170;", "MULA PENAT &#128517;", "NAFAS LAJU &#128168;", "SEPARUH JALAN!",
            "JANTUNG BERDEGUP &#128147;", "PELUH DAH &#128166;", "LAGI 3!", "SATU LAGI!", "SIAP!"]
    for i, (f_, c_) in enumerate(zip(fs, cs)):
        i_ = F.uid("xb")
        E.html.append(f'      <div id="{i_}" class="xbadge"><b>&#9654;&#9654;</b>x{X} LAJU</div>')
        E.add(f'tl.fromTo("#{i_}", {{opacity:0, scale:.7}}, {{opacity:1, scale:1, duration:.2}}, {r3(f_["out"])}); tl.to("#{i_}", {{opacity:0, duration:.12}}, {r3(end(f_) - .05)});')
        E.zoom.append((r3(f_["out"]), "set", 1.12, 0)); E.zoom.append((r3(f_["out"] + .02), "slow", 1.2, 0))
        if i == 0:
            F.wbox(NOTE[0], f_["out"] + .3, end(f_) - .05, top=1560, size=54, sfx=None)
        else:
            F.wbox(NOTE[i], f_["out"] + .25, end(f_) - .05, top=1560, size=54, sfx=None, cls="yel" if i in (4, 7, 8) else "")
        cw = E.o(counts[i][2], c_["name"])
        ce = end(c_) - .03 if i not in TALK else (w(c_, "ibarat") + .9 if i == 9 else min(cw + 1.1, end(c_) - .03))
        if i in (5, 6, 8):
            F.ftag("&#10084;&#65039;", "TEKAN LIKE", w(c_, "like"), end(c_) - .05, 40, 1180, cls="bad")
        P.bigc(f"{i + 1}", WORD[i], cw - .03, ce, top=650, size=330)
        E.add(f'tl.to("#d{i}", {{backgroundColor:"#3DDC84", borderColor:"#3DDC84", scale:1.25, duration:.15}}, {r3(cw)});'
              f' tl.to("#d{i}", {{scale:1, duration:.2}}, {r3(cw + .2)});')
        E.zoom.append((r3(c_["out"]), "set", 1.0, 0))
        F.punch(cw + .02, 1.2, 1.06)
    F.chrome("10 TINGKAT!", w(ten, "naik"), w(ten, "Jom") - .05, top=1040, size=170, tone="hot")
    F.wbox("TERUS CHECK &#10140; TAK REHAT", w(ten, "Jom"), end(ten) - .05, top=200, size=56, cls="red")
    F.ftag("&#9201;", "0 MINIT REHAT", w(ten, "terus"), end(ten) - .05, 40, 1180, cls="bad")
    F.wbox("PART 3: KEPUTUSAN &#128064;", g["out"], end(g) - .05, top=200, size=60, cls="yel")
    F.chrome("1??/??", g["out"] + .1, end(g) + .6, top=900, size=200, tone="hot")
    F.wbox("KOMEN TEKAAN KORANG &#128071;", w(g, "berapa"), end(g) + .6, top=1240, size=52)
    for word in [(r, "135")]:
        F.punch(w(*word))
    F.punch(g["out"] + .05, 1.22)

if V == 3:
    # ------------------------------------------------------------ PART 3: sebelum vs selepas + sebab kena rehat
    rv = seg("rv", B, 70.33, 80.86)     # Guys nampak tak? 164/92 selepas berjalan 10 tingkat dan terus cek.
    bf = seg("bf", A, 175.90, 180.81)   # Okay, bacaan saya sekarang ini 135/84.
    vh0 = E.t
    E.hold(2.2)                         # VS card
    E.shot(vh0, 2.2, FT(B), 74.0, style="filter:blur(18px) brightness(.55);")
    E.zoom.append((r3(vh0), "set", 1.1, 0))
    x1 = seg("x1", B, 81.14, 90.51)     # Jadi korang dah tahu kan, lepas ni ingat ... relax dulu 5 minit ke 10 minit, barulah cek tekanan darah.
    x2 = seg("x2", B, 90.64, 102.35)    # Kalau korang terus berjalan ... akan dapat tekanan darah macam ni ... risau ... darah tinggi? Sedangkan baru je berjalan.
    fm = seg("fm", B, 109.16, 116.66)   # Kalau korang ada mak ayah ataupun atuk nenek ... send video ni ...
    pr = seg("pr", B, 117.24, 131.11)   # set combo Dr.Beat + Sinocare GA-3, glucometer + BP set, lagi jimat
    sp = seg("sp", B, 131.11, 136.21)   # kalau korang percayakan video saya ... boleh beli daripada video ni
    km = seg("km", B, 140.00, 144.23)   # ada soalan, tanya dekat bahagian komen
    ap = seg("ap", B, 144.23, 145.58)   # Approved!
    t0 = E.t
    E.hold(3.8)
    TOTAL = round(E.t, 3)
    E.shot(t0, 3.8, FT(B), 124.4)
    F.cap_fix.update({"dia": "dia"})

    part_badge(3, w(rv, "nampak") - .05)
    F.wbox("LEPAS NAIK TURUN TANGGA 10X &#127939;", 0, w(rv, "164") - .05, top=190, size=48, sfx=None, instant=True)
    F.wbox("terus check tekanan darah&#8230;", 0, w(rv, "164") - .05, top=275, size=48, sfx=None, instant=True)
    P.flash(w(rv, "164") - .04)
    F.icard("assets/img/bp_164.jpg", w(rv, "164"), w(rv, "selepas") + .4, top=300, size=620)
    F.chrome("164/92", w(rv, "164") + .1, end(rv) - .05, top=1000, size=200, tone="hot")
    F.ftag("&#128147;", "NADI 117", w(rv, "selepas") + .4, end(rv) - .05, 40, 1250, cls="bad")
    F.wbox("&#128561; NAIK MENDADAK!", w(rv, "selepas") + .4, end(rv) - .05, top=200, size=60, cls="red")
    F.wbox("SEBELUM NAIK TANGGA:", bf["out"], end(bf) - .05, top=200, size=56)
    F.icard("assets/img/bp_135.jpg", w(bf, "bacaan"), end(bf) - .05, top=300, size=620)
    F.chrome("135/84", w(bf, "135") + .1, end(bf) - .05, top=1000, size=200, tone="green")
    vs(vh0, w(x1, "ingat") - .05)
    F.wbox("JADI, LEPAS NI INGAT &#9757;&#65039;", w(x1, "Jadi"), w(x1, "sampai") - .05, top=200, size=56, cls="yel")
    F.ftag("&#127973;", "SAMPAI KLINIK / HOSPITAL", w(x1, "sampai"), w(x1, "relax") - .05, 30, 1180)
    P.bigc("5-10", "MINIT RELAX DULU", w(x1, "relax"), w(x1, "barulah") - .05, top=330, size=250)
    F.ftag("&#10003;", "BARULAH CHECK", w(x1, "barulah"), end(x1) - .05, 40, 1180, cls="good")
    F.ftag("&#10007;", "TERUS CHECK LEPAS BERJALAN", w(x2, "kalau"), w(x2, "dapat") - .05, 20, 1180, cls="bad")
    F.icard("assets/img/bp_164.jpg", w(x2, "macam"), w(x2, "risau") - .05, top=300, size=560)
    F.wbox("&#8220;Aku ada darah tinggi ke?&#8221; &#128560;", w(x2, "risau"), w(x2, "sedangkan") - .05, top=200, size=56, cls="red")
    F.chrome("BARU JE<br>BERJALAN!", w(x2, "sedangkan"), end(x2) - .05, top=1020, size=140)
    F.wbox("SHARE KAT MAK AYAH &#128106;", w(fm, "mak"), end(fm) - .05, top=200, size=58, cls="yel")
    F.ftag("&#128116;", "ATUK NENEK DI KAMPUNG", w(fm, "atuk"), w(fm, "send") - .05, 30, 1180)
    F.ftag("&#10145;", "SEND VIDEO NI", w(fm, "send"), end(fm) - .05, 40, 1180, cls="good")
    F.wbox("SET COMBO &#128230;", pr["out"] + .2, end(pr) - .05, top=200, size=60)
    F.chips([("BP", "DR.BEAT", "#2347FF"), ("GULA", "SINOCARE GA-3", "#E5383B")], w(pr, "Dr.Beat"), w(pr, "glucometer") - .05, top=1180, gap=.5)
    F.ftag("&#129656;", "GLUCOMETER (GULA)", w(pr, "glucometer"), w(pr, "BP") - .05, 30, 1180)
    F.ftag("&#129657;", "BP SET (TEKANAN DARAH)", w(pr, "BP"), w(pr, "dapatkan") - .05, 30, 1180)
    F.chrome("LAGI JIMAT", w(pr, "jimat") - .3, end(pr) - .05, top=1000, size=170, tone="green")
    # ending kept tidy: talk = one top label + the beg kuning button (stays on to the end); end card from "Approved" (no caption under it)
    F.wbox("NAK SUPPORT? &#128591;", w(sp, "percayakan"), end(sp) - .05, top=200, size=58, cls="yel")
    F.cta(w(sp, "daripada"), TOTAL - .45)
    F.wbox("ADA SOALAN? KOMEN &#128071;", w(km, "soalan"), end(km) - .05, top=200, size=58, cls="yel")
    F.no_caption.add("ap")
    end_card(ap["out"], TOTAL, "APPROVED &#128077;", "FOLLOW UNTUK TIPS KESIHATAN", prod=False)
    F.pcard(*PROD, ap["out"] + .45, TOTAL - .45, top=700)
    for word in [(rv, "164"), (bf, "135"), (x1, "relax"), (x2, "risau"), (fm, "send"), (pr, "jimat"), (sp, "daripada")]:
        F.punch(w(*word))

F.captions()
F.camera()
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
