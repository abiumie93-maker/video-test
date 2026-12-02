"""TikTok biasa vs TikTok Shop app (harga) - 1 video in the TikTok Shop reference concept (bright grade, gold titles over the head,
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

# Video section for harga/ (spliced into tools/gen.py by the build step, same helpers as blackhead/suplemen).
# TikTok biasa vs TikTok Shop app: price comparison (prices read from the user's own screen recordings).
M_, H_, P_ = "main", "hn", "app"

def phone_item(clip, ms, a_, b_, left, top, rot, t0):
    i = uid("ph")
    el = (f'<div id="{i}" class="phone" style="left:{left}px; top:{top}px; transform:rotate({rot}deg); opacity:0"><div class="scr"><div class="notch"></div>'
          f'<video id="{i}v" class="clip" src="{FT + clip}.mp4" muted playsinline data-start="{r3(a_)}" data-duration="{round(b_ - a_, 3)}" '
          f'data-media-start="{ms}" data-track-index="2" style="position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover"></video></div></div>')
    return i, el, t0
def price_card(id_, label, price, sub, left, top, width, good, t0):
    bg = "linear-gradient(180deg,#2ED47A,#16A35A)" if good is True else "#fff"
    col = "#fff" if good is True else ("#D9730D" if good == "mid" else "#B3261E")
    good = good is True
    lab = "#E9FFF2" if good else "#3A2414"
    el = (f'<div id="{id_}" class="wcard" style="left:{left}px; top:{top}px; width:{width}px; flex-direction:column; align-items:flex-start; gap:4px; '
          f'background:{bg}; padding:24px 30px"><span style="font-family:Montserrat; font-weight:800; font-size:30px; letter-spacing:.08em; color:{lab}">{label}</span>'
          f'<span style="font-family:Anton; font-size:96px; line-height:1; color:{col}">{price}</span>'
          f'<span style="font-family:Montserrat; font-weight:700; font-size:26px; color:{lab}; opacity:.85">{sub}</span></div>')
    return id_, el, t0

if VID == "1":
    h = E.say("h", 0.00, 4.70, clip=H_)          # Kalau korang belum download aplikasi TikTok Shop, video ni untuk korang.
    a1 = E.say("a1", 0.05, 7.45, clip=M_)        # wife nak beli pasu bunga; bila buka dekat TikTok biasa,
    a2 = E.say("a2", 8.75, 46.95, clip=M_)       # (cut "dia akan suruh") dia bagi 2 harga... download app... GT1 Living RM32.59
    # user's own TikTok Shop app recording (VID_20261201_230742): same shop, same item -> RM25.49
    p1 = E.say("p1", 1.85, 7.75, clip=P_)        # Tengok dekat saya punya pula... akaun GT1 Living My, sama tekan buy now
    p2 = E.say("p2", 8.40, 17.15, clip=P_)       # 2 dry branches, hot, RM25.49 guys. Nampak tak beza... lagi banyak item
    p3 = E.say("p3", 17.40, 21.45, clip=P_)      # So memang dia orang nak kita encourage beli dekat TikTok Shop App (cut repeat "lebih kepada TikTok Shop App")
    p4 = E.say("p4", 24.65, 26.54, clip=P_)      # So korang yang belum ada TikTok Shop App tu, (cut unclear "korang dah ... belum?")
    p5 = E.say("p5", 27.45, 30.40, clip=P_)      # korang dah tengok belum? Dapat tak harga yang macam saya tunjuk ni?
    for s in (h, a1, a2, p1, p2, p3, p4, p5): E.synced(s)
    m0, m1 = montage([("svid_225551", 4.0, 2.2), ("svid_225655", 2.0, 2.2), ("svid_225655", 10.2, 2.0)],
                     [None, None, None])
    T_SUM = E.hold(7.5)
    T_END = E.hold(3.2)
    E.shot(T_SUM, T_END - T_SUM, FT + "main.mp4", 22.0, style="filter:blur(30px) brightness(.6)")
    E.shot(T_END, 3.2, FT + "hn.mp4", 1.0, style="filter:blur(26px) brightness(.5)")
    TOTAL = round(E.t, 3); o = E.o

    # ---------------- hook
    HTML.append('      <div id="hk-s" class="script" style="top:140px; font-size:62px">Video ni untuk korang&hellip;</div>')
    A('tl.set("#hk-s", {opacity:1}, 0);')
    g0 = gold_t("BELUM DOWNLOAD<br>TIKTOK SHOP APP?", 0, h["out"] + h["dur"] - .1, top=210, size=130); A(f'tl.set("#{g0}", {{opacity:1}}, 0);')
    E.fx("impact-bass-1", .05, .45)
    HTML.append('''      <div id="hk-st" class="stamp2" style="left:250px; top:1120px; font-size:84px; transform:rotate(-6deg); z-index:7">JIMAT SAMPAI RM10!</div>''')
    stamp("#hk-st", o(2.4, "h"))
    A(f'tl.to("#hk-s, #hk-st", {{opacity:0, duration:.2}}, {r3(h["out"] + h["dur"] - .15)});')
    E.fx("whoosh", a1["out"], .45)

    # ---------------- a1: wife wants the vase
    tag("TIKTOK BIASA vs TIKTOK SHOP APP", a1["out"] + .2, o(2.6, "a1"))
    canvas("Wife saya nak beli", "pasu bunga ni", o(2.8, "a1"), o(5.0, "a1"), [
        pcard("vase", "PASU BUNGA", "GT1 Living-MY", 300, 430, 480, 600, -3, o(3.0, "a1")),
    ])
    # ---------------- a2: two prices
    canvas("Satu barang,", "dua harga!", o(10.6, "a2"), o(17.9, "a2"), [
        price_card(uid("pr"), "TIKTOK BIASA &middot; BUY NOW", "RM32.59", "kedai sama, barang sama", 120, 440, 840, False, o(11.1, "a2")),
        price_card(uid("pr"), "TIKTOK SHOP APP", "RM21.56", "harga dalam app", 120, 760, 840, True, o(12.5, "a2")),
    ], stamps=[("BEZA RM11.03!", 300, 1100, 86, o(13.0, "a2"))])
    canvas("Dia suruh", "download app", o(18.2, "a2"), o(26.0, "a2"), [
        phone_item("svid_225551", 7.0, o(18.2, "a2") - .15, o(26.0, "a2"), 320, 430, -3, o(18.4, "a2")),
    ], stamps=[("LAGI JIMAT!", 640, 1150, 76, o(25.2, "a2"))])
    gold_t("MEMANG<br>BETUL!", o(26.2, "a2") - .1, o(30.1, "a2"), top=200, size=200)
    glass_c("CONTOH: GT1 LIVING-MY", 'Kedai <b>sama</b>, barang <b>sama</b> &mdash; tengok beza harga', o(33.2, "a2"), o(39.0, "a2"))
    glass_c("TEKAN TIKTOK SHOP BIASA", 'Pilih saiz&hellip; <b>RM32.59</b>', o(39.2, "a2"), o(44.8, "a2"))
    gold_t("RM32.59", o(45.0, "a2") - .2, a2["out"] + a2["dur"] - .1, top=200, size=220)

    # ---------------- p: the same vase bought in the user's own TikTok Shop app
    E.fx("whoosh", p1["out"], .45)
    gold_t("DALAM APP<br>SAYA PULA", p1["out"] + .05, o(4.2, "p1"), top=200, size=150)
    glass_c("AKAUN SAYA &middot; TIKTOK SHOP APP", 'Kedai sama <b>GT1 Living-MY</b> &rarr; tekan <b>Buy now</b>', o(4.3, "p1"), o(7.75, "p1"))
    glass_c("PILIHAN SAMA", 'Pasu + <b>2 dry branches</b>', o(8.45, "p2"), o(10.45, "p2"))
    gold_t("RM25.49", o(10.55, "p2"), o(12.3, "p2"), top=200, size=230); E.fx("impact-bass-1", o(10.6, "p2"), .4)
    canvas("Satu pasu,", "tiga harga!", o(12.4, "p2"), p2["out"] + p2["dur"], [
        price_card(uid("pr"), "TIKTOK BIASA &middot; BUY NOW", "RM32.59", "harga asal yang keluar", 120, 420, 840, False, o(12.5, "p2")),
        price_card(uid("pr"), "TIKTOK TUNJUK HARGA APP", "RM21.56", "harga yang dipapar", 120, 660, 840, "mid", o(13.0, "p2")),
        price_card(uid("pr"), "BELI DALAM APP SAYA", "RM25.49", "new customer &middot; free shipping", 120, 900, 840, True, o(13.5, "p2")),
    ], stamps=[("SAYA JIMAT RM7.10!", 230, 1150, 78, o(14.1, "p2")), ("BELI BANYAK, LAGI JIMAT!", 150, 1290, 60, o(15.7, "p2"))])
    gold_t("BELI DEKAT<br>TIKTOK SHOP APP", o(19.3, "p3"), p3["out"] + p3["dur"] - .05, top=200, size=130)
    gold_t("BELUM ADA<br>TIKTOK SHOP APP?", p4["out"] + .05, o(28.5, "p5"), top=200, size=130)
    glass_c("CUBA SENDIRI", 'Dapat tak harga <b>macam saya</b>?', o(28.6, "p5"), p5["out"] + p5["dur"] - .05)

    # ---------------- montage: 2 more examples, then summary
    canvas("Contoh lain", "dulang kayu", m0 - .1, m0 + 2.2, [
        price_card(uid("pr"), "BUY NOW", "RM22.97", "TikTok biasa", 120, 1310, 400, False, m0 + .2),
        price_card(uid("pr"), "TIKTOK SHOP APP", "RM12.97", "jimat RM10", 560, 1310, 400, True, m0 + .5),
        phone_item("svid_225551", 1.0, m0 - .1, m0 + 2.2, 320, 345, -2, m0 + .05),
    ])
    canvas("Contoh lain", "tray kayu", m0 + 2.2, m1, [
        price_card(uid("pr"), "BUY NOW", "RM11.20", "TikTok biasa", 120, 1310, 400, False, m0 + 2.5),
        price_card(uid("pr"), "TIKTOK SHOP APP", "RM4.12", "jimat RM7.08", 560, 1310, 400, True, m0 + 2.8),
        phone_item("svid_225655", 2.5, m0 + 2.2, m1, 320, 345, 2, m0 + 2.3),
    ])
    E.fx("riser", T_SUM - 3.2, .22)
    rows = [("Pasu bunga", "RM32.59", "RM25.49", "-RM7.10"), ("Dulang kayu", "RM22.97", "RM12.97", "-RM10.00"), ("Tray kayu", "RM11.20", "RM4.12", "-RM7.08")]
    items = []
    for k, (n, b, a, d) in enumerate(rows):
        i = uid("rw")
        items.append((i, f'''<div id="{i}" class="wcard" style="left:80px; top:{430 + k*190}px; width:920px; justify-content:space-between; font-size:44px; padding:26px 30px">
          <span style="width:300px">{n}</span><span style="color:#B3261E; text-decoration:line-through; font-size:40px">{b}</span>
          <span style="color:#16A35A">{a}</span><span style="background:#2ED47A; color:#fff; border-radius:12px; padding:4px 12px; font-size:38px">{d}</span></div>''',
                      T_SUM + .5 + k * .45))
    canvas("Beza harga", "TikTok biasa vs app", T_SUM, T_END, items, stamps=[("DOWNLOAD APP DULU!", 210, 1060, 74, T_SUM + 2.4)])
    HTML.append('<div id="disc" style="position:absolute; left:0; right:0; top:1300px; text-align:center; z-index:6; opacity:0; font-family:Montserrat; font-weight:700; font-size:30px; color:#3A2414">*Harga ikut skrin saya masa rakaman (pasu: harga new customer). Promo boleh berubah.</div>')
    A(f'tl.to("#disc", {{opacity:.8, duration:.3}}, {r3(T_SUM + 1.6)}); tl.to("#disc", {{opacity:0, duration:.2}}, {r3(T_END - .1)});')
    # poll + end card
    HTML.append('''      <div id="poll"><div class="q">KORANG BELI GUNA&hellip;</div>
        <div class="opts"><div class="op" id="po-a"><b>A</b>TIKTOK BIASA</div><div class="op" id="po-b"><b>B</b>TIKTOK SHOP APP</div></div></div>''')
    A(f'tl.fromTo("#poll", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:.45, ease:"expo.out"}}, {r3(T_SUM + 3.6)}); tl.to("#poll", {{opacity:0, duration:.2}}, {r3(T_END - .1)});')
    A(f'tl.to("#po-b", {{background:"#F2B33D", color:"#2A1A0C", scale:1.04, duration:.2}}, {r3(T_SUM + 4.8)});'); E.fx("click-soft", T_SUM + 4.8)
    end_card(T_END, line="FOLLOW UNTUK TIPS JIMAT")
    CANV_DK = True
    E.music = [(0, .11), (m0 - .3, .11), (m0 + .2, .5), (TOTAL - .4, 0), (TOTAL, 0)]

# ---------------- camera (talking parts)
o = E.o
for i, c_ in enumerate(E.cuts()):
    E.zoom.append((c_, "set", *[(1.0, 0), (1.06, 10), (1.03, -8)][i % 3]))
for s in E.vo:
    if s["dur"] > 3.5:
        E.zoom.append((round(s["out"] + s["dur"] / 2, 3), "ease", 1.1, 0))

# ---------------- subtitles (all voice segments; stacked whisper words re-timed)
KEY = re.compile(r"(?i)^(tiktok|shop|app|apps|download|harga|jimat|rm\d|dua|wife|pasu|bunga|kedai|sama|jauh|encourage|betul)")
FIX = {"App.": "app.", "App": "app", "branch,": "branches,", "dry": "dry"}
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
p = json.load(open(os.path.join(ROOT, f"v{VID}/edit-plan.json"))); p["music_file"] = "assets/music/be-chillin.mp3"
json.dump(p, open(os.path.join(ROOT, f"v{VID}/edit-plan.json"), "w"), indent=1)
