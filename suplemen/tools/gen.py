"""Supplement videos (Ddrops vitamin D3, Black Turmeric+ Kidz, Black Turmeric dewasa) - 3 videos in the TikTok Shop reference concept (bright grade, gold titles over the head,
cream canvas scenes with photo / flow cards and stamps, serif subtitles with gold italic keywords, beg-kuning CTA bar,
@khalidkacak end card).  Look + helpers come from tiktokshop/tools/gen_ref.py (single source).
Run: python3 tools/gen.py 1|2|3   -> v1/ (Unboxing & apply), v2/ (Part 2: result), v3/ (Sebelum & selepas)"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import Edit, write_project, ROOT, WORDS, H

VID = sys.argv[1]
E = Edit()
FT = "assets/footage/"
A = E.add
def r3(x): return round(max(x, 0), 3)
def w(seg, text, near): return E.w(text, near, seg["name"])

# ---------------- shared look + helpers
src = open(os.path.join(ROOT, "..", "tiktokshop", "tools", "gen_ref.py")).read()
exec(src[src.index("# ---------------- look"):src.index("# ---------------- HOOK")])
E.css.append(f"""
  #cam video {{ filter: brightness(1.07) saturate(1.2) contrast(1.06); }}
  #vig {{ background:radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 60%, rgba(25,12,0,.18) 100%); }}
  .pcard {{ position:absolute; background:#fff; padding:16px 16px 0; border-radius:22px; box-shadow:0 24px 50px rgba(110,70,10,.28); z-index:3; opacity:0; }}
  .pcard img {{ display:block; width:100%; border-radius:12px; object-fit:cover; }}
  .pcard .cap {{ font-family:'Anton'; font-size:46px; color:{BR}; text-align:center; padding:14px 6px 18px; line-height:1.05; }}
  .pcard .cap small {{ display:block; font-family:'Montserrat'; font-weight:800; font-size:28px; color:{ORG}; letter-spacing:.04em; margin-top:4px; }}
  .glass {{ position:absolute; left:120px; width:840px; padding:26px 34px; border-radius:26px; background:rgba(28,18,10,.82); border:2px solid rgba(247,194,74,.35);
           font-family:'Montserrat'; font-weight:800; font-size:42px; color:#fff; opacity:0; z-index:6; line-height:1.15; }}
  .glass .k {{ display:block; font-size:28px; letter-spacing:.12em; color:#F7C24A; margin-bottom:6px; }}
  .glass b {{ color:#F7C24A; }}
  .tag {{ position:absolute; left:60px; top:110px; z-index:9; padding:12px 26px; border-radius:999px; font-family:'Anton'; font-size:44px; letter-spacing:.04em;
         color:#2A1A0C; background:linear-gradient(180deg,#FFD873,#F2B33D); box-shadow:0 8px 24px rgba(0,0,0,.3); opacity:0; }}
""")

HTML = E.html
n_ = [0]
def uid(p): n_[0] += 1; return f"{p}{n_[0]}"
def gold_t(html, t0, t1, top=200, size=170):
    i = uid("g"); HTML.append(f'      <div id="{i}" class="goldt" style="top:{top}px; font-size:{size}px">{html}</div>'); gold(f"#{i}", t0, t1); return i
def glass_c(k, html, t0, t1, top=1060):
    i = uid("gl"); HTML.append(f'      <div id="{i}" class="glass" style="top:{top}px"><span class="k">{k}</span>{html}</div>')
    rise(f"#{i}", t0, sfx="pop"); A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1)});'); return i
def tag(text, t0, t1):
    i = uid("tg"); HTML.append(f'      <div id="{i}" class="tag">{text}</div>')
    A(f'tl.fromTo("#{i}", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.35, ease:"expo.out"}}, {r3(t0)});'); A(f'tl.to("#{i}", {{opacity:0, duration:.2}}, {r3(t1)});')
def pcard(img, cap, small, left, top, width, imgh, rot, t0, pos="50% 50%"):
    i = uid("pc")
    sm = f"<small>{small}</small>" if small else ""
    cp = f'<div class="cap">{cap}{sm}</div>' if cap else '<div style="height:16px"></div>'
    el = (f'<div id="{i}" class="pcard" style="left:{left}px; top:{top}px; width:{width}px; transform:rotate({rot}deg)">'
          f'<img src="assets/img/{img}.jpg" style="height:{imgh}px; object-position:{pos}"/>{cp}</div>')
    return i, el, t0
def wcard(text, icon, left, top, width, orange=False, t0=0):
    i = uid("wc")
    return i, f'<div id="{i}" class="wcard{" or" if orange else ""}" style="left:{left}px; top:{top}px; width:{width}px; font-size:46px"><span class="ic">{icon}</span>{text}</div>', t0
def canvas(l1, hl, a_, b_, items, stamps=()):
    cid = uid("cv")
    inner = "".join(el for _, el, _ in items)
    st_html = ""
    for k, (txt, left, top, size, t_) in enumerate(stamps):
        st_html += f'<div id="{cid}s{k}" class="stamp2" style="left:{left}px; top:{top}px; font-size:{size}px; transform:rotate(-6deg)">{txt}</div>'
    HTML.append(f'      <div id="{cid}" class="canvas"><div class="hd"><span class="l1">{l1}</span><br><span class="hl">{hl}</span></div>{inner}{st_html}</div>')
    if a_ <= 0.01:
        A(f'tl.set("#{cid}", {{opacity:1}}, 0); tl.to("#{cid}", {{opacity:0, duration:.25, ease:"power2.in"}}, {r3(b_ - .12)});')
        A(f'tl.set("#{cid} .l1, #{cid} .hl", {{opacity:1}}, 0);')
    else:
        show_canvas(cid, a_, b_); head_in(f"#{cid}", a_)
    for i, _, t_ in items:
        if t_ <= .2: A(f'tl.set("#{i}", {{opacity:1}}, 0);')
        else: rise(f"#{i}", t_)
    for k, (_, _, _, _, t_) in enumerate(stamps):
        stamp(f"#{cid}s{k}", t_)
    CANV.append((a_, b_))
CANV = []
def cta_bar(t_in, t_beg, t_click, t_out, title="DAH ADA DI BEG KUNING", btn="CHECKOUT SEKARANG"):
    HTML.append(f'''      <div id="cta" style="position:absolute; left:110px; right:110px; top:1480px; padding:30px 30px 34px; border-radius:30px; background:rgba(28,18,10,.86);
           border:2px solid rgba(247,194,74,.45); opacity:0; z-index:9; text-align:center">
        <div style="font-family:Montserrat; font-weight:800; font-size:38px; color:#fff; letter-spacing:.06em">{title}</div>
        <div id="cta-b" style="margin:20px auto 0; width:fit-content; display:flex; align-items:center; gap:18px; padding:22px 44px; border-radius:999px;
             background:linear-gradient(180deg,#FFD873,#F2B33D); color:#2A1A0C; font-family:Anton; font-size:58px; box-shadow:0 10px 30px rgba(242,179,61,.45)">
          <svg width="64" height="60" viewBox="0 0 74 70"><path d="M6 22 H68 L60 64 H14 Z" fill="#2A1A0C"/><path d="M22 24 C 22 2, 52 2, 52 24" fill="none" stroke="#2A1A0C" stroke-width="7"/></svg>
          {btn}</div></div>''')
    A(f'tl.fromTo("#cta", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:.45, ease:"expo.out"}}, {r3(t_in)});'); E.fx("whoosh-short", t_in + .05, .4)
    A(f'tl.fromTo("#cta-b", {{scale:.6}}, {{scale:1, duration:.35, ease:"back.out(2)"}}, {r3(t_beg - .1)});'); E.fx("impact-bass-1", t_beg, .45)
    A(f'tl.to("#cta-b", {{scale:.93, duration:.09, yoyo:true, repeat:1}}, {r3(t_click)});'); E.fx("click-soft", t_click)
    A(f'tl.to("#cta-b", {{scale:1.06, duration:.35, yoyo:true, repeat:3, ease:"sine.inOut"}}, {r3(t_click + .4)});')
    A(f'tl.to("#cta", {{opacity:0, duration:.25}}, {r3(t_out)});')
def end_card(t0, line="FOLLOW UNTUK REVIEW JUJUR"):
    HTML.append(f'''      <div id="end" style="position:absolute; inset:0; opacity:0; z-index:10; background:radial-gradient(ellipse at 50% 45%, rgba(42,29,18,.92), rgba(14,10,7,.97))">
        <div style="position:absolute; left:0; right:0; top:690px; text-align:center; font-family:Montserrat; font-weight:800; font-size:44px; letter-spacing:.14em; color:#F7C24A">{line}</div>
        <div id="end-sb" style="position:absolute; left:170px; right:170px; top:800px; height:120px; border-radius:24px; background:#fff; display:flex; align-items:center; gap:22px; padding:0 34px;
             box-shadow:-6px 0 0 #25F4EE, 6px 0 0 #FE2C55, 0 20px 50px rgba(0,0,0,.5)">
          <span style="font-size:52px">&#128269;</span><span id="end-tx" style="font-family:Montserrat; font-weight:700; font-size:52px; color:#161616; display:inline-block; overflow:hidden; white-space:nowrap; width:0">@khalidkacak</span></div>
      </div>''')
    A(f'tl.to("#end", {{opacity:1, duration:.4}}, {r3(t0)});'); E.fx("whoosh", t0, .4)
    A(f'tl.fromTo("#end-sb", {{scale:.8, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(1.6)"}}, {r3(t0 + .3)});')
    A(f'tl.to("#end-tx", {{width:"440px", duration:1.0, ease:"steps(12)"}}, {r3(t0 + .8)});'); E.fx("click-soft", t0 + 1.85, .5)
def montage(clips, labels):
    """music-only stretch: list of (clip, ms, dur); labels: big gold-ish lower labels per shot (or None)."""
    t = E.hold(sum(d for _, _, d in clips)) if False else None
    start = E.t
    for (cl, ms, du), lab in zip(clips, labels):
        E.shot(E.t, du, FT + cl + ".mp4", ms)
        E.fx("whoosh-short", E.t, .4)
        E.zoom.append((round(E.t + .02, 3), "slow", 1.12, 0))
        if lab:
            i = uid("ml")
            HTML.append(f'      <div id="{i}" class="goldt" style="top:1340px; font-size:120px">{lab}</div>')
            A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.4, filter:"blur(10px)"}}, {{opacity:1, scale:1, filter:"blur(0px)", duration:.28, ease:"expo.out"}}, {r3(E.t + .1)});')
            A(f'tl.to("#{i}", {{opacity:0, duration:.18}}, {r3(E.t + du - .2)});')
        E.t = round(E.t + du, 3)
    return start, E.t

# Video sections for suplemen/ (spliced into tools/gen.py by tools/build_gen.py).
# 1 = Ddrops vitamin D3, 2 = Black Turmeric+ Kidz (kanak-kanak), 3 = Black Turmeric (dewasa)
D_, B_ = "t175627", "t175234"

# ======================================================================== VIDEO 1: DDROPS VITAMIN D3
if VID == "1":
    h = E.say("h", 199.10, 204.20, clip=D_)      # "Saya rasa jagung eh. Nak lagi? Tak boleh, satu hari satu je"
    s1a = E.say("s1a", 3.80, 9.00, clip=D_)      # Hari tu saya ada tengok video seorang
    s1b = E.say("s1b", 10.45, 20.35, clip=D_)    # Dr Pakar dekat Malaysia yang test/review Ddrops... saya sendiri pernah amalkan
    s2 = E.say("s2", 20.55, 37.95, clip=D_)      # vitamin D3, 1000 IU per drop, 1 drop sehari cukup, 180 drop = 6 bulan, agak lama
    s3 = E.say("s3", 47.25, 58.50, clip=D_)      # bentuk macam ni, 1 drop sehari, satu keluarga, bantu penyerapan kalsium, general health
    s4 = E.say("s4", 103.05, 114.25, clip=D_)    # jerebu tak terkawal, matahari susah, anak-anak tak terdedah
    s5 = E.say("s5", 119.80, 123.05, clip=D_)    # terpaksalah ambil sedikit dalam bentuk supplement
    for s in (h, s1a, s1b, s2, s3, s4, s5): E.synced(s)
    m0, m1 = montage([("t175730", 0.8, 1.6), ("t175719", 1.2, 1.5)], ["1000 IU", "SETITIS SEHARI"])
    s6 = E.say("s6", 123.25, 129.60, clip=D_)    # satu drop, senang, buka, drop dalam mulut direct
    s7 = E.say("s7", 136.50, 140.65, clip=D_)    # satu drop dua drop, tak ada rasa apa, daripada kelapa
    s9 = E.say("s9", 171.10, 177.50, clip=D_)    # anak cuba: senang je, 1 drop, 1000 IU, tak ada rasa... sedap? nak lagi
    s10 = E.say("s10", 191.25, 197.30, clip=D_)  # CTA beg kuning, approved
    for s in (s6, s7, s9, s10): E.synced(s)
    T_END = E.hold(3.0)
    E.shot(T_END, 3.0, FT + "t175745.mp4", 1.0, style="filter:blur(24px) brightness(.75)")
    TOTAL = round(E.t, 3); o = E.o
    # hook
    HTML.append('      <div id="hk-s" class="script" style="top:140px; font-size:62px">Anak saya cakap rasa jagung&hellip;</div>')
    A('tl.set("#hk-s", {opacity:1}, 0);')
    g0 = gold_t("NAK LAGI!", 0, w(h, "tak", 202.0) - .2, top=210, size=210); A(f'tl.set("#{g0}", {{opacity:1}}, 0);')
    E.fx("impact-bass-1", .05, .45)
    A(f'tl.to("#hk-s", {{opacity:0, duration:.2}}, {r3(w(h, "tak", 202.0) - .2)});')
    gold_t("SATU HARI<br>SATU JE!", w(h, "tak", 202.0) - .1, s1a["out"] - .1, top=210, size=180)
    tag("VITAMIN D3 DROPS", .3, s1a["out"] + 2)
    pcard_i, pcard_el, _ = pcard("dd_bottle", "DDROPS", "liquid vitamin D3", 620, 1040, 360, 420, 5, w(h, "nak", 201.3) - .2)
    HTML.append(pcard_el.replace('class="pcard"', 'class="pcard" ').replace('z-index:3', 'z-index:7'))
    rise(f"#{pcard_i}", w(h, "nak", 201.3) - .2); A(f'tl.to("#{pcard_i}", {{opacity:0, duration:.2}}, {r3(s1a["out"] + .2)});')
    # s1 doctor review
    glass_c("DOKTOR PAKAR PUN REVIEW", 'Saya sendiri <b>pernah amalkan</b> Ddrops ni', s1b["out"] + .3, s2["out"] - .2)
    # s2 facts canvas
    canvas("Ddrops vitamin D3", "1000 IU setitis", s2["out"], s3["out"], [
        pcard("dd_box", "DDROPS", "liquid vitamin D3", 90, 420, 420, 560, -3, s2["out"] + .3),
        wcard("1 drop sehari", "&#128167;", 560, 470, 440, False, o(27.7, "s2")),
        wcard("180 drop", "&#129514;", 560, 650, 440, True, o(30.3, "s2")),
        wcard("Tahan 6 bulan", "&#128197;", 560, 830, 440, True, o(35.6, "s2")),
    ], stamps=[("ANAK &amp; DEWASA", 150, 1170, 70, o(26.5, "s2"))])
    # s3 family + calcium
    canvas("Satu keluarga", "boleh amalkan", s3["out"], s4["out"], [
        wcard("Bantu penyerapan kalsium", "&#129463;", 160, 470, 760, True, o(53.4, "s3")),
        wcard("Kesihatan umum", "&#10084;", 160, 650, 760, False, o(57.1, "s3")),
    ])
    # s4 haze
    gold_t("JEREBU,<br>KURANG MATAHARI", o(104.0, "s4"), s5["out"] - .1, top=190, size=118)
    glass_c("ANAK-ANAK", 'Tak <b>terdedah</b> sangat dengan <b>matahari</b>', o(110.4, "s4") - .2, s5["out"] - .2)
    glass_c("JADI&hellip;", 'Ambil sedikit dalam bentuk <b>supplement</b>', s5["out"] + .2, m0 - .1)
    # s6-8 how to
    canvas("Cara guna", "senang je", s6["out"], s9["out"], [
        wcard("Buka penutup", "1", 220, 470, 640, False, o(126.8, "s6")),
        wcard("Titis dalam mulut / sudu", "2", 220, 650, 640, False, o(128.2, "s6")),
        wcard("1 titis sehari", "3", 220, 830, 640, True, s7["out"] + .2),
    ], stamps=[("TAK ADA RASA!", 300, 1060, 76, o(138.7, "s7")), ("SUMBER KELAPA", 330, 1190, 62, o(140.2, "s7"))])
    glass_c("SUMBER KELAPA", 'Tak ada rasa &mdash; <b>anak senang minum</b>', s9["out"] + .1, o(174.9, "s9") - .3)
    gold_t("SEDAP?", o(174.9, "s9") - .2, o(176.2, "s9") - .2, top=200, size=200)
    gold_t("NAK LAGI!", o(176.2, "s9") - .1, s10["out"] - .1, top=200, size=210)
    cta_bar(s10["out"] + .1, o(194.8, "s10") - .2, o(196.8, "s10") - .1, T_END + .3)
    end_card(T_END)
    E.music = [(0, .11), (m0 - .3, .11), (m0 + .2, .5), (m1 - .2, .5), (m1 + .3, .11), (T_END - .3, .11), (T_END + .3, .5), (TOTAL - .4, 0), (TOTAL, 0)]

# ======================================================================== VIDEO 2: BLACK TURMERIC+ KIDZ
if VID == "2":
    h = E.say("h", 34.00, 42.60, clip=B_)       # anak saya tak terkecuali, anak saya ada asma, keluarga kuat sejarah
    s1 = E.say("s1", 20.75, 34.05, clip=B_)     # sepanjang jerebu 2 bulan, ramai datang klinik: susah nafas, batuk, sakit dada
    s2 = E.say("s2", 43.30, 49.35, clip=B_)     # sepanjang jerebu saya utamakan sedikit supplement untuk anak
    s3 = E.say("s3", 53.00, 59.70, clip=B_)     # tapi untuk anak saya nak jaga batuk supaya boleh pergi sekolah
    s4 = E.say("s4", 66.05, 68.80, clip=B_)     # antara yang saya amalkan adalah black turmeric for kids ni
    for s in (h, s1, s2, s3, s4): E.synced(s)
    m0, m1 = montage([("t175803", 0.6, 1.7), ("v012306", 0.6, 1.6), ("v012342", 1.0, 1.7)], ["BLACK TURMERIC+", "KIDZ", "TABLET KUNYAH"])
    s5 = E.say("s5", 98.05, 108.20, clip=B_)    # beli for kids dapat set, set biru dulu, ni oranye, dia suka tak? suka
    s6 = E.say("s6", 110.05, 115.15, clip=B_)   # setiap kali anak ada simptom batuk saya start bagi
    s7 = E.say("s7", 117.95, 126.10, clip=B_)   # saya bukan nak claim, cuma Alhamdulillah membantu sistem pernafasan anak saya
    s8 = E.say("s8", 130.35, 141.90, clip=B_)   # kalau tak batuk tak bagi sangat; nombor satu pemakanan & lifestyle
    s9 = E.say("s9", 142.25, 149.60, clip=B_)   # bila jerebu teruk, ambil sedikit supplement untuk support sistem
    s10 = E.say("s10", 150.05, 154.70, clip=B_) # CTA beg kuning, approve
    for s in (s5, s6, s7, s8, s9, s10): E.synced(s)
    T_END = E.hold(3.0)
    E.shot(T_END, 3.0, FT + "v012306.mp4", 1.0, style="filter:blur(24px) brightness(.75)")
    TOTAL = round(E.t, 3); o = E.o
    HTML.append('      <div id="hk-s" class="script" style="top:140px; font-size:62px">Sepanjang jerebu ni&hellip;</div>')
    A('tl.set("#hk-s", {opacity:1}, 0);')
    g0 = gold_t("ANAK SAYA<br>ADA ASMA", 0, o(38.0, "h"), top=210, size=190); A(f'tl.set("#{g0}", {{opacity:1}}, 0);')
    E.fx("impact-bass-1", .05, .45)
    A(f'tl.to("#hk-s", {{opacity:0, duration:.2}}, {r3(o(38.0, "h"))});')
    glass_c("KELUARGA SAYA", 'Memang <b>kuat sejarah asma</b>', o(38.1, "h"), s1["out"] - .2)
    tag("BLACK TURMERIC+ KIDZ", .3, s1["out"] + 1)
    canvas("Jerebu 2 bulan", "ramai ke klinik", s1["out"] + 1.2, s2["out"], [
        wcard("Susah nafas", "&#128168;", 220, 470, 640, False, o(30.2, "s1")),
        wcard("Batuk berpanjangan", "&#129319;", 220, 650, 640, True, o(31.5, "s1")),
        wcard("Sakit dada", "&#128148;", 220, 830, 640, True, o(33.1, "s1")),
    ])
    glass_c("SEPANJANG JEREBU", 'Saya <b>utamakan sedikit supplement</b> untuk anak', s2["out"] + .2, s3["out"] - .2)
    glass_c("SUPAYA", 'Batuk terjaga &amp; <b>boleh pergi sekolah</b>', s3["out"] + .3, s4["out"] - .2)
    canvas("Yang saya amalkan", "Black Turmeric+ Kidz", s4["out"] - .3, m0 + .05, [
        pcard("bt_kidz_box", "KIDZ", "untuk kanak-kanak", 90, 420, 420, 560, -3, s4["out"] + .05),
        pcard("bt_kidz_bottle", "BOTOL", "tablet kunyah", 560, 460, 420, 520, 3, s4["out"] + .5),
    ])
    canvas("Set baru", "warna oren", s5["out"], o(105.4, "s5"), [
        pcard("bt_both", "SET KIDZ", "dapat sekali set", 300, 430, 480, 520, -3, s5["out"] + .3),
    ])
    gold_t("DIA SUKA?", o(105.4, "s5") - .1, o(108.0, "s5") - .1, top=200, size=200)
    gold_t("SUKA!", o(108.0, "s5") - .1, s6["out"] + 1.2, top=200, size=240)
    glass_c("SETIAP KALI ANAK BATUK", 'Saya <b>start bagi</b> Black Turmeric+ Kidz', s6["out"] + .3, s7["out"] - .2)
    tag("BUKAN CLAIM &mdash; PENGALAMAN SAYA", s7["out"], s8["out"] + .2)
    glass_c("ALHAMDULILLAH", 'Bantu <b>sistem pernafasan</b> anak saya', o(120.3, "s7"), s8["out"] - .2)
    canvas("Nombor 1 tetap", "makan &amp; lifestyle", o(133.0, "s8"), s9["out"] + .1, [
        wcard("Pemakanan", "&#129367;", 220, 470, 640, False, o(137.0, "s8")),
        wcard("Lifestyle", "&#127939;", 220, 650, 640, False, o(138.1, "s8")),
        wcard("Supplement = sokongan", "&#128138;", 220, 830, 640, True, o(141.0, "s8")),
    ], stamps=[("BUKAN NOMBOR 1", 270, 1060, 70, o(135.3, "s8"))])
    glass_c("BILA JEREBU TERUK", 'Sedikit supplement untuk <b>support</b> sistem', s9["out"] + .2, s10["out"] - .2)
    cta_bar(s10["out"] + .05, o(153.4, "s10") - .1, o(154.2, "s10") - .1, T_END + .3)
    end_card(T_END)
    E.music = [(0, .11), (m0 - .3, .11), (m0 + .2, .5), (m1 - .2, .5), (m1 + .3, .11), (T_END - .3, .11), (T_END + .3, .5), (TOTAL - .4, 0), (TOTAL, 0)]

# ======================================================================== VIDEO 3: BLACK TURMERIC DEWASA
if VID == "3":
    h = E.say("h", 22.85, 34.05, clip=B_)       # ramai datang klinik: simptom paru-paru, susah nafas, batuk, sakit dada
    s1 = E.say("s1", 20.75, 22.45, clip=B_)     # sepanjang jerebu dua bulan ni
    s2 = E.say("s2", 66.05, 72.95, clip=B_)     # kids ni dan untuk dewasa black turmeric yang biasa, dos berbeza
    for s in (h, s1, s2): E.synced(s)
    m0, m1 = montage([("t175813", 0.5, 1.8), ("t175813", 2.6, 1.7)], ["BLACK TURMERIC", "DEWASA"])
    s3 = E.say("s3", 73.30, 91.50, clip=B_)     # baru dapat set terbaru, yang lama tinggal sebiji/tiga biji, restock, combo
    s4 = E.say("s4", 91.85, 98.30, clip=B_)     # beli dapat for kids & for adults, nak beli asing pun boleh
    s5 = E.say("s5", 117.95, 119.20, clip=B_)   # saya bukan nak claim apa-apa
    s6 = E.say("s6", 132.95, 141.90, clip=B_)   # tak nak utamakan supplement no.1; no.1 pemakanan, lifestyle
    s7 = E.say("s7", 142.25, 149.60, clip=B_)   # bila jerebu teruk, ambil sedikit supplement untuk support sistem
    s8 = E.say("s8", 150.05, 154.70, clip=B_)   # CTA
    for s in (s3, s4, s5, s6, s7, s8): E.synced(s)
    m2, m3 = montage([("t175813", 1.0, 1.6), ("t175813", 3.2, 1.4), ("t175234", 156.0, 1.8)], ["FARMED &bull; RESEARCHED", "SAFE &bull; TRUSTED", None])
    T_END = E.hold(3.0)
    E.shot(T_END, 3.0, FT + "t175813.mp4", 1.5, style="filter:blur(24px) brightness(.75)")
    TOTAL = round(E.t, 3); o = E.o
    HTML.append('      <div id="hk-s" class="script" style="top:140px; font-size:62px">Musim jerebu ni&hellip;</div>')
    A('tl.set("#hk-s", {opacity:1}, 0);')
    g0 = gold_t("RAMAI DATANG<br>KE KLINIK!", 0, o(28.0, "h"), top=210, size=170); A(f'tl.set("#{g0}", {{opacity:1}}, 0);')
    E.fx("impact-bass-1", .05, .45)
    A(f'tl.to("#hk-s", {{opacity:0, duration:.2}}, {r3(o(28.0, "h"))});')
    canvas("Simptom", "paru-paru", o(28.0, "h"), s1["out"] - .05, [
        wcard("Susah nafas", "&#128168;", 220, 470, 640, False, o(30.2, "h")),
        wcard("Batuk berpanjangan", "&#129319;", 220, 650, 640, True, o(31.5, "h")),
        wcard("Sakit dada", "&#128148;", 220, 830, 640, True, o(33.1, "h")),
    ])
    tag("BLACK TURMERIC DEWASA", .3, o(28.0, "h") - .2)
    gold_t("JEREBU<br>2 BULAN", s1["out"] + .1, s2["out"] - .1, top=200, size=190)
    canvas("Dewasa &amp; kids", "dos berbeza", s2["out"], m0 + .05, [
        pcard("bt_adult_box", "DEWASA", "black turmeric biasa", 90, 420, 420, 560, -3, o(69.0, "s2")),
        pcard("bt_kidz_box", "KANAK-KANAK", "black turmeric+ kidz", 560, 460, 420, 520, 3, s2["out"] + .3),
    ], stamps=[("DOS BERBEZA", 300, 1150, 76, o(72.3, "s2"))])
    canvas("Saya pun", "dah kena restock", s3["out"], s4["out"], [
        pcard("bt_old", "SET LAMA", "tinggal sebiji / 3 biji", 90, 430, 440, 520, -3, s3["out"] + .3),
        pcard("bt_both", "SET BARU", "combo", 560, 460, 430, 500, 3, o(87.0, "s3")),
    ], stamps=[("RESTOCK!", 330, 1150, 86, o(86.6, "s3"))])
    glass_c("SET COMBO", 'Dapat <b>for kids</b> + <b>for adults</b> &mdash; nak asing pun boleh', s4["out"] + .2, s5["out"] - .1)
    tag("BUKAN CLAIM &mdash; PENGALAMAN SAYA", s5["out"], s6["out"] + .35)
    canvas("Nombor 1 tetap", "makan &amp; lifestyle", s6["out"] + .5, s7["out"] + .1, [
        wcard("Pemakanan", "&#129367;", 220, 470, 640, False, o(137.0, "s6")),
        wcard("Lifestyle", "&#127939;", 220, 650, 640, False, o(138.1, "s6")),
        wcard("Supplement = sokongan", "&#128138;", 220, 830, 640, True, o(141.0, "s6")),
    ], stamps=[("BUKAN NOMBOR 1", 270, 1060, 70, o(135.3, "s6"))])
    glass_c("BILA JEREBU TERUK", 'Sedikit supplement untuk <b>support</b> sistem', s7["out"] + .2, s8["out"] - .2)
    cta_bar(s8["out"] + .05, o(153.4, "s8") - .1, o(154.2, "s8") - .1, m3 + .2)
    end_card(T_END)
    E.music = [(0, .11), (m0 - .3, .11), (m0 + .2, .5), (m1 - .2, .5), (m1 + .3, .11), (m2 - .3, .11), (m2 + .2, .5), (TOTAL - .4, 0), (TOTAL, 0)]

# ---------------- camera (talking parts)
o = E.o
for i, c_ in enumerate(E.cuts()):
    E.zoom.append((c_, "set", *[(1.0, 0), (1.06, 10), (1.03, -8)][i % 3]))
for s in E.vo:
    if s["dur"] > 3.5:
        E.zoom.append((round(s["out"] + s["dur"] / 2, 3), "ease", 1.1, 0))

# ---------------- subtitles (all voice segments; stacked whisper words re-timed)
KEY = re.compile(r"(?i)^(ddrops|d-drop|vitamin|d3|drop|1000|seribu|180|6|bulan|kalsium|calcium|jerebu|matahari|supplement|kelapa|rasa|jagung|asma|batuk|nafas|pernafasan|"
                 r"dada|klinik|sekolah|turmeric|kids|dewasa|adults|combo|restock|claim|pemakanan|lifestyle|support|suka|sedap|lagi|kuning|beg|approve|"
                 r"kuning|beg|approved|insecure|okey|review|positif|lelaki|spot|10|sepuluh|tiktok)")
FIX = {"suplimen": "supplement", "supliment": "supplement", "D-drop": "Ddrops", "D-Drop": "Ddrops", "D-drop,": "Ddrops,", "ayat": "IU", "ayu": "IU",
       "penyarapan": "penyerapan", "Dvitamin": "vitamin", "Dingat": "D, ingat", "belakang": "beg", "cekat": "checkout", "penafasan": "pernafasan",
       "asin-asin": "asing-asing", "sesama": "selama", "oranye,": "oren,", "kokonat": "kelapa", "sudut": "sudu", "ati": "hari", "tes": "test", "Sofya,": "Sofia,"}
words = []
for s in E.vo:
    for x in WORDS:
        if x["file"] != s["clip"] or not (s["src_in"] - .05 <= x["start"] < s["src_out"] - .05):
            continue
        txt = x["text"]
        for k_, v_ in FIX.items():
            if txt.startswith(k_): txt = v_ + txt[len(k_):]
        if txt in ("R.", "R", "orang", "") or not txt.strip(".,?!"):
            if txt == "orang" and words and words[-1][1] == "Korang": continue
            if txt in ("R.", "R", ""): continue
        words.append([round(s["out"] + x["start"] - s["src_in"], 3), txt])
words.sort()
i = 0
while i < len(words):
    j = i
    while j + 1 < len(words) and words[j + 1][0] <= words[i][0] + .02: j += 1
    if j > i:
        nxt = words[j + 1][0] if j + 1 < len(words) else words[i][0] + .3 * (j - i + 1)
        step = (nxt - words[i][0]) / (j - i + 1)
        for m in range(i, j + 1): words[m][0] = round(words[i][0] + step * (m - i), 3)
    i = j + 1
seg_end = {round(s["out"] + s["dur"], 3) for s in E.vo}
chunks, cur = [], []
for t0, txt in words:
    if cur and any(cur[-1][0] < e <= t0 for e in seg_end):
        chunks.append(cur); cur = []
    cur.append((t0, txt))
    if txt[-1:] in ".?!," or len(cur) >= 4:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
for i, ch in enumerate(chunks):
    t0 = ch[0][0]; t1 = chunks[i + 1][0][0] if i + 1 < len(chunks) else t0 + 2
    ends = [e for e in seg_end if e > t0]
    t1 = min(t1, t0 + 2.6, min(ends) + .1 if ends else t1)
    t1 = max(t1, t0 + .35)
    dk_win = [y_ for x_, y_ in CANV if x_ - .05 <= t0 < y_]
    if dk_win: t1 = min(t1, dk_win[0] + .05)
    words_ = " ".join(f"<i>{t.strip('.,?!')}</i>{t[len(t.strip('.,?!')):]}" if KEY.match(t) else t for _, t in ch)
    dk = any(x_ - .05 <= t0 < y_ for x_, y_ in CANV)
    sid = f"sb{i}"
    HTML.append(f'      <div id="{sid}" class="sub{" dk" if dk else ""}">{words_}</div>')
    A(f'tl.fromTo("#{sid}", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:.12}}, {r3(t0 - .05)});')
    A(f'tl.to("#{sid}", {{opacity:0, duration:.08}}, {r3(t1 - .06)});')

write_project(E, os.path.join(ROOT, f"v{VID}"), TOTAL, card_lift=False, bg="#000")
p = json.load(open(os.path.join(ROOT, f"v{VID}/edit-plan.json"))); p["music_file"] = "assets/music/inspiration.mp3"
json.dump(p, open(os.path.join(ROOT, f"v{VID}/edit-plan.json"), "w"), indent=1)
