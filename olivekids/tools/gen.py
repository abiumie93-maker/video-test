"""Sihaté Olive Oil For Kids - amalan sebelum tidur, 1 video in the TikTok Shop reference concept (bright grade, gold titles, cream canvas
with photo / flow cards and stamps, serif subtitles with gold italic keywords, beg-kuning CTA bar, @khalidkacak end card).
Run: python3 tools/gen.py 1  -> v1/.  Video section lives in tools/videos.py."""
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

# Video section for olivekids/ (spliced into tools/gen.py, same helpers as blackhead/suplemen/harga).
# Sihaté Organic Extra Virgin Olive Oil For Kids: amalan sebelum tidur (ayah + anak), label facts from the bottle photos.
M_ = "main"

if VID == "1":
    h = E.say("h", 39.85, 44.60, clip=M_)        # "Let's go, bismillah" + ayah minum 15ml + reaksi
    s1a = E.say("s1a", 6.35, 8.62, clip=M_)      # Jom, sebelum tidur kita amalkan
    s1b = E.say("s1b", 9.42, 16.66, clip=M_)     # minyak zaitun, olive oil. Ini untuk anak-anak ke untuk dewasa lah? Untuk kanak-kanak.
    s3 = E.say("s3", 18.95, 20.20, clip=M_)      # Bismillah (anak minum); cut false start "So minyak..." at 20.3
    s4 = E.say("s4", 26.45, 27.30, clip=M_)      # MashaAllah!
    s5 = E.say("s5", 32.15, 38.90, clip=M_)      # Jadi minyak zaitun ni juga boleh untuk dewasa, tak ada masalah pun. Dan saya ambil 15ml.
    for s in (h, s1a, s1b, s3, s4, s5): E.synced(s)
    m0, m1 = montage([("bottle", 0.4, 1.7), ("1021_224438", 1.0, 1.6), ("1021_224454", 0.8, 1.6)],
                     ["EXTRA VIRGIN", "ORGANIC", "2X LAB TEST"])
    T_CV = E.hold(5.6)
    E.shot(T_CV, 5.6, FT + "bottle.mp4", 1.5, style="filter:blur(26px) brightness(.8)")
    s7 = E.say("s7", 56.30, 59.75, clip=M_)      # Jangan lupa dapatkan Sihaté Olive Oil Kids ni
    E.synced(s7)
    T_FAM = E.hold(4.2)
    E.shot(T_FAM, 4.2, FT + "main.mp4", 60.4)
    T_END = E.hold(3.0)
    E.shot(T_END, 3.0, FT + "main.mp4", 64.6, style="filter:blur(24px) brightness(.7)")
    TOTAL = round(E.t, 3); o = E.o

    # ---------------- hook: ayah minum olive oil kanak-kanak
    HTML.append('      <div id="hk-s" class="script" style="top:140px; font-size:62px">Olive oil untuk anak&hellip;</div>')
    A('tl.set("#hk-s", {opacity:1}, 0);')
    g0 = gold_t("AYAH PUN<br>MINUM?!", 0, h["dur"] - .1, top=210, size=180); A(f'tl.set("#{g0}", {{opacity:1}}, 0);')
    E.fx("impact-bass-1", .05, .45)
    pc_i, pc_el, _ = pcard("front", "SIHAT&Eacute;", "olive oil for kids", 640, 1010, 340, 400, 5, .9)
    HTML.append(pc_el.replace('z-index:3', 'z-index:7')); rise(f"#{pc_i}", .9)
    HTML.append('''      <div id="hk-st" class="stamp2" style="left:70px; top:1180px; font-size:70px; transform:rotate(-6deg); z-index:7">15ML SEBELUM TIDUR</div>''')
    stamp("#hk-st", o(42.9, "h"))
    A(f'tl.to("#hk-s, #hk-st, #{pc_i}", {{opacity:0, duration:.2}}, {r3(h["dur"] - .15)});')
    E.fx("whoosh", s1a["out"], .45)

    # ---------------- s1: amalan sebelum tidur, untuk anak-anak ke dewasa?
    gold_t("AMALAN<br>SEBELUM TIDUR", s1a["out"] + .05, o(9.45, "s1b"), top=200, size=140)
    tag("SIHAT&Eacute; OLIVE OIL FOR KIDS", o(9.5, "s1b"), o(12.7, "s1b"))
    gold_t("MINYAK ZAITUN", o(9.6, "s1b"), o(12.75, "s1b"), top=200, size=140)
    gold_t("ANAK-ANAK<br>KE DEWASA?", o(12.8, "s1b"), s1b["out"] + s1b["dur"] - .05, top=200, size=150)
    glass_c("JAWAPAN ANAK", 'Untuk <b>kanak-kanak!</b>', o(16.1, "s1b") - .1, s3["out"] + .4)
    # ---------------- s3/s4: anak minum
    gold_t("BISMILLAH!", o(19.1, "s3"), s3["out"] + s3["dur"] - .05, top=200, size=170)
    gold_t("MASHAALLAH!", s4["out"] + .05, s4["out"] + s4["dur"] - .05, top=200, size=170)
    # ---------------- s5: dewasa pun boleh, 15ml
    glass_c("DEWASA PUN BOLEH", 'Tak ada <b>masalah</b> pun', o(33.7, "s5"), o(36.7, "s5"))
    gold_t("15ML", o(37.9, "s5"), s5["out"] + s5["dur"] - .05, top=200, size=230); E.fx("impact-bass-1", o(37.95, "s5"), .4)
    glass_c("SUKATAN SAYA", '15ml &asymp; <b>1 sudu besar</b>', o(37.95, "s5"), s5["out"] + s5["dur"] - .05)
    E.fx("riser", m1 - 1.4, .2)
    # ---------------- label facts canvas
    canvas("Sihat&eacute; olive oil", "for kids", T_CV, s7["out"], [
        pcard("front", "SIHAT&Eacute;", "250 ml", 70, 430, 430, 560, -3, T_CV + .3),
        wcard("Organic", "&#127807;", 540, 450, 470, True, T_CV + .7),
        wcard("Extra virgin", "&#129746;", 540, 620, 470, False, T_CV + 1.1),
        wcard("Cold press", "&#10052;", 540, 790, 470, False, T_CV + 1.5),
        wcard("Unfiltered", "&#10024;", 540, 960, 470, False, T_CV + 1.9),
    ], stamps=[("MADE IN TURKEY", 250, 1170, 76, T_CV + 2.8)])
    # ---------------- CTA
    cta_bar(s7["out"] + .1, o(57.5, "s7") - .1, o(59.0, "s7"), T_FAM + 1.6)
    # ---------------- family shot + end card
    HTML.append('      <div id="fam-s" class="script" style="top:150px; font-size:64px; opacity:0">amalan kecil sebelum tidur &#10084;</div>')
    A(f'tl.to("#fam-s", {{opacity:1, duration:.4}}, {r3(T_FAM + 1.8)}); tl.to("#fam-s", {{opacity:0, duration:.2}}, {r3(T_END - .1)});')
    end_card(T_END, line="FOLLOW UNTUK AMALAN KELUARGA")
    CANV_DK = True
    E.music = [(0, .12), (m0 - .3, .12), (m0 + .2, .5), (T_CV + 5.0, .5), (s7["out"] - .1, .13), (T_FAM - .2, .13), (T_FAM + .3, .45),
               (TOTAL - .4, 0), (TOTAL, 0)]

o = E.o
for i, c_ in enumerate(E.cuts()):
    E.zoom.append((c_, "set", *[(1.0, 0), (1.06, 10), (1.03, -8)][i % 3]))
for s in E.vo:
    if s["dur"] > 3.5:
        E.zoom.append((round(s["out"] + s["dur"] / 2, 3), "ease", 1.1, 0))

# ---------------- subtitles (all voice segments; stacked whisper words re-timed)
KEY = re.compile(r"(?i)^(olive|oil|zaitun|minyak|anak|kanak|dewasa|15ml|tidur|bismillah|mashaallah|sihat|kids|dapatkan|amalkan|masalah)")
FIX = {"suplimen": "supplement"}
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
