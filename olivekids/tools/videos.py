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
