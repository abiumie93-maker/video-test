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
