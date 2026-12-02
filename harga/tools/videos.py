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
