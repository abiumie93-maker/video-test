"""Hetch wet & dry vacuum (blower / wet / dry, tangki besar, wayar 5 m, pelbagai kepala) — 7 videos (~1 min)."""
PDIR = "p9"
UB = "X_20260217_153954"; ST = "VID_20260218_144201"; SY = "X_20260219_195550"; NL = "X_20260223_230230"; BL = "X_20260218_104717"
CAR1 = "VID_20260218_130543"; CAR2 = "VID_20260218_135820"; S1 = "VID_20260218_134945"; S2 = "VID_20260218_140958"; S3 = "VID_20260218_143100"
S4 = "VID_20260218_131414"; S5 = "VID_20260218_143136"; CTA = "X_20260222_223215"; FLOOR = "VID_20260218_143507"; WETF = "VID_20260223_223831"
TANK = "VID_20260218_150844"
SHIFT = {UB: -0.04, ST: -0.12, SY: -0.04, NL: -0.12, BL: -0.08, CAR1: -0.12, CAR2: -0.12, S1: -0.12, S2: -0.12, S3: -0.12, S4: -0.12, S5: -0.12,
         CTA: -0.08, FLOOR: -0.12, WETF: -0.12, TANK: -0.12}
MUSIC = ("music/inspiration.mp3", 0.13)   # FreePD "Inspiration" (CC0)
COMMON = {"kuning": (1992, 0.45), "approved": (2870, 0.35), "terbaik": (871, 0.4), "blower": (1490, 0.4), "kuat": (772, 0.35),
          "promosi": (2000, 0.4), "wow": (3083, 0.45), "clear": (3083, 0.4), "kotornya": (946, 0.25)}
def sfx(**extra):
    d = dict(COMMON); d.update(extra); return {"words": d}
SPEC = [("Blower", "ok"), ("Wet vacuum", "ok"), ("Dry vacuum", "ok"), ("Tangki besar", "ok"), ("Wayar 5 meter", "ok"), ("Pelbagai jenis kepala", "ok")]
V = {}
V["h1"] = dict(
    title="Unboxing Hetch", hook=("BLOWER + WET + DRY", "SATU MESIN?!"),
    zoom="strong", facecam=[UB], facezoom=1.3, sfx="mixkit", sfxvol=0.55,
    ranges=[(UB, 31.85, 38.3),                     # "Aku tengok review, memang ramai orang suka sangat vacuum ini sebab dia boleh dua dalam satu."
            (UB, 0.0, 1.95),                       # "Kita unboxing barang raya."
            (UB, 7.45, 10.95),                     # "Kalau korang beli ini memang best sebab postage dia cepat"
            (UB, 13.6, 15.95),                     # "Malam tadi bayar, hari ini dah sampai."
            (UB, 17.5, 24.4, "keep", -6), (UB, 24.4, 25.0), (UB, 27.4, 29.4),   # [box opened] "Vacuum baru!" "Wet & Dry Vacuum Cleaner"
            (UB, 39.1, 45.0),                      # "Korang nak vacuum rumah boleh, nak vacuum dalam kereta boleh. Nak vacuum karpet ke sofa."
            (UB, 46.7, 50.3),                      # "Aku beli yang full set guys. Ini barang-barang full set dia. Ini paling best."
            (UB, 54.2, 54.95), (UB, 55.75, 56.3),  # "Cantik kan? | Ini best."
            (UB, 60.5, 61.5),                      # "Kalau korang dapat juga roda."
            (UB, 65.1, 67.95), (UB, 69.5, 71.9),   # "Ini barang yang korang akan dapat kalau korang ambil full set. | Ini barang dia."
            (UB, 75.1, 76.1), (UB, 84.5, 86.0),    # "Kualiti okey ya" | "Oh, dapat lagi."
            (UB, 90.9, 95.5),                      # "Korang boleh buka untuk buat sedutan yang basah. Kalau kering korang pakai ini."
            (UB, 96.6, 101.05)],                   # "So apa lagi guys, korang boleh dapatkan Hetch Vacuum ini dekat beg kuning."
    calm=[(UB, 17.0, 25.0)],
    broll=[(UB, 8.6, 1.3, "clip", FLOOR + ".mp4@20"), (UB, 66.0, 1.3, "clip", WETF + ".mp4@6")],
    cards=[("Boleh vacuum", UB, 39.1, 45.0, [("Rumah", "ok", UB, 39.88), ("Kereta", "ok", UB, 41.26), ("Karpet & sofa", "ok", UB, 44.3)]),
           ("Hetch Wet & Dry", UB, 90.9, 101.05, [(t, k, UB, 91.5 + 1.25 * i) for i, (t, k) in enumerate(SPEC)])],
    sfxmap=sfx(baru=(871, 0.4), roda=(2364, 0.35), basah=(1311, 0.35), kering=(2364, 0.35)),
    cues=[(UB, 20.5, 1133, 0.5)],
    fix={"bayung,": "bayar,", "ila.": "", "kapek": "karpet", "lauk.": "", "abaik": "", "sedek": "", "peras.": "", "hatch": "Hetch", "ya,": "ya."},
)
V["h2"] = dict(
    title="Ujian sedutan", hook=("SEBALANG AIR", "BERAPA LAJU HABIS?!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55,
    ranges=[(ST, 3.1, 9.45),                       # "Guys, untuk yang tanya, kuat kesedutan mesin ni daripada Hetch vacuum ni."
            (ST, 10.2, 11.4), (ST, 12.6, 14.4),    # "So kita tengok kesedutan dia. | Air ni kau tengok, satu balang ni."
            (ST, 15.5, 18.4),                      # "So kita tersedut. Berapa sangat je dia perlukan."
            (ST, 19.0, 31.5, "keep", -6), (ST, 32.0, 35.5, "keep", -6),   # [the bowl gets sucked dry]
            (ST, 35.6, 41.4),                      # "So kalau boleh dapatkan vacuum ni terus dekat beg kuning, kesedutan memang kuat."
            (ST, 41.8, 44.3),                      # "Boleh pakai untuk blower, boleh pakai untuk wet and dry clean."
            (ST, 46.95, 49.95), (ST, 50.45, 53.6), # "So penuh dia untuk 14 liter ... | Aku dah cuci dua kereta. Aku dah vacuum satu rumah."
            (ST, 54.5, 56.9), (ST, 57.3, 59.75),   # "Campur sedut nasi lemak dan juga sedut air ni. | Masih lagi boleh pakai seterusnya guys."
            (ST, 60.2, 61.3), (NL, 59.6, 62.75),   # "So korang terus dapatkan ni." | "tengok sedutannya memang kuat. Telur pun dia boleh sedut."
            (ST, 67.2, 70.2), (ST, 71.6, 72.45)],  # "Korang boleh pakai terus Hetch wet and dry vacuum cleaner ni. | Terbaik approved."
    calm=[(ST, 18.0, 32.0)],
    broll=[(ST, 51.0, 1.3, "clip", S2 + ".mp4@10"), (ST, 53.0, 1.3, "clip", FLOOR + ".mp4@30"), (ST, 55.0, 1.3, "clip", NL + ".mp4@44")],
    cards=[("Ujian sedutan", ST, 12.6, 31.5, [("1 balang air", "info", ST, 13.9), ("Habis disedut", "ok", ST, 31.0)], "top"),
           ("Hetch Wet & Dry", ST, 41.8, 49.95, [("Blower", "ok", ST, 42.53), ("Wet & dry", "ok", ST, 43.8), ("Tangki 14 liter", "ok", ST, 47.97)])],
    sfxmap=sfx(air=(1317, 0.4), balang=(1317, 0.35), liter=(2364, 0.35)),
    cues=[(ST, 19.6, 1465, 0.55), (ST, 30.9, 3083, 0.45)],
    fix={"waycubed": "vacuum", "hetch": "Hetch"},
)
V["h3"] = dict(
    title="Sirap tumpah", hook=("SIRAP TUMPAH ATAS KARPET", "BOLEH HILANG?!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55,
    ranges=[(SY, 37.85, 39.05),                    # "Boleh hilang ke ni?"
            (SY, 2.8, 10.5),                       # "Aku nak tumpahkan sirap dekat sini dan kita cuba bersihkan menggunakan Hetch Vacuum Cleaner ni."
            (SY, 11.25, 16.2),                     # "So, kita cuba bersihkan dekat sini boleh ke tak boleh ... kita cuba sendiri, okey?"
            (SY, 40.0, 46.0, "keep", -4),          # [syrup poured]
            (SY, 21.1, 22.9),                      # "Bismillahirrahmanirrahim, tolonglah harap boleh."
            (SY, 55.0, 62.0, "keep", -8), (SY, 76.0, 81.0, "keep", -8),     # [wet vacuum on the syrup]
            (SY, 89.6, 92.0), (SY, 97.1, 100.0),   # "Dan kekeringan dia, so ini tissue, | ada sikit lembab lah. Tapi sangat okey."
            (SY, 100.7, 106.2),                    # "Kau biarkan dekat kipas, ia akan kering. Dan kau tengok hasilnya."
            (SY, 107.4, 110.8),                    # "Sama macam yang asal, guys. So, memang terbukti berkesan."
            (SY, 120.7, 125.2),                    # "Oh, tengoklah dalam dia. Penuh dengan air sirap."
            (SY, 126.6, 135.3)],                   # "So guys, kalau korang nak dapatkan Hetch Vacuum ni ... sebelum Raya sebab sekarang tengah ada harga promosi."
    calm=[(SY, 39.0, 85.0)],
    broll=[(SY, 123.0, 1.3, "clip", TANK + ".mp4@15")],
    cards=[("Ujian kering", SY, 89.6, 110.8, [("Lap dengan tisu: sikit lembab", "info", SY, 97.5), ("Biar bawah kipas: kering", "ok", SY, 103.89),
                                              ("Sama macam asal", "ok", SY, 108.2)])],
    sfxmap=sfx(sirap=(1317, 0.35), tissue=(2364, 0.35), kipas=(1464, 0.35), berkesan=(2870, 0.35)),
    cues=[(SY, 40.5, 2826, 0.3, "start", 2.0), (SY, 55.5, 1465, 0.55), (SY, 76.5, 1465, 0.5), (SY, 80.5, 3083, 0.45)],
    fix={"keringan": "kekeringan", "bagian": "bahagian", "jenis.": "", "remover": "", "bagi": "beg", "hetch": "Hetch", "akan..": "", "ia": "dia"},
)
V["h4"] = dict(
    title="Nasi lemak tumpah", hook=("NASI LEMAK TUMPAH!", "VACUUM BOLEH SEDUT?"),
    zoom="strong", facecam=[NL], facezoom=1.3, sfx="mixkit", sfxvol=0.55,
    ranges=[(NL, 59.6, 62.75),                     # "So guys, tengok sedutannya memang kuat. Telur pun dia boleh sedut."
            (NL, 4.1, 8.8),                        # "Kenapa Pia? Tumpah. Siapa buat?"
            (NL, 8.8, 11.9, "keep", -6),           # [Pia sweeping]
            (NL, 17.6, 19.4),                      # "Tak apa, kita kemas lagi. Kita pakai vacuum."
            (NL, 25.6, 31.0),                      # "Kita vacuum guna ni lah. Alang-alang nak marah pun benda dah jadi kan. Tak apalah."
            (NL, 32.5, 40.0, "keep", -6), (NL, 42.0, 50.0, "keep", -6), (NL, 50.0, 55.5, "keep", -6),   # [vacuuming the spill]
            (FLOOR, 30.0, 35.0, "keep", -10), (WETF, 10.0, 14.0, "keep", -12),
            (NL, 62.9, 64.4),                      # "Nasib baik lah sambal tak tumpah."
            (NL, 65.0, 72.5)],                     # "Kalau korang nak dapatkan vacuum yang kuat macam ni sedutannya dan boleh jadi blower ... beg kuning. Memang approved."
    calm=[(NL, 0, 57.0)],
    broll=[(NL, 27.5, 1.3, "clip", FLOOR + ".mp4@40")],
    cards=[("Tumpahan", NL, 32.5, 55.5, [("Nasi", "info", NL, 33.5), ("Telur", "info", NL, 44.0), ("Habis disedut", "ok", NL, 54.0)], "top")],
    sfxmap=sfx(tumpah=(946, 0.25), telur=(2925, 0.4)),
    cues=[(NL, 33.0, 1465, 0.5), (NL, 44.2, 1317, 0.4), (NL, 54.2, 3083, 0.45)],
    fix={"piah?": "Pia?", "kam": "", "-kam": "", "alah-alang.": "Alang-alang", "magah": "marah", "sudutannya": "sedutannya"},
)
V["h5"] = dict(
    title="Blower & kepala kecil", hook=("MALAS NAK SAPU?", "BLOWER JE!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55,
    ranges=[(BL, 34.8, 37.0),                      # "Aku blower je. Haa, blower satu rumah."
            (BL, 0.0, 4.75),                       # "Haa, apa lagi? Jom kita test, Hetch Vacuum Wet & Dry ni."
            (BL, 5.3, 17.4),                       # "yang ini memang best guys. Sebab dia ada banyak kepala ... Memang kemas."
            (BL, 17.8, 23.6),                      # "Kau tengok, aku dapat sedut dekat bahagian rail sliding door ni yang dah bertahun aku tak sedut."
            (BL, 24.7, 29.6),                      # "So, kat sini bila sedut, nampak? Clear. Semua daun-daun, semua habuk-habuk dekat situ memang clear."
            (BL, 30.2, 34.0),                      # "Dan juga, dia juga boleh jadi blower guys. Macam ni, aku malas nak sapu dekat luar."
            (BL, 37.6, 39.9),                      # "Daripada luar rumah. Alamak, memang senang lah."
            (BL, 40.3, 43.6), (BL, 44.3, 48.9),    # "Kau tengok kalau aku sembur dekat tepi ... | Kita sembur pula dekat sudut sini. Dekat dalam longkang ..."
            (BL, 49.7, 51.5),                      # "Walaupun daripada jauh pun boleh detect guys."
            (BL, 51.7, 58.4)],                     # "So, ini adalah air yang aku sedut daripada dalam rumah tadi. So, kau tengoklah berapa kotornya air tu."
    calm=[],
    broll=[],
    cards=[("Pelbagai jenis kepala", BL, 5.3, 17.4, [("Berus kecil untuk celah", "ok", BL, 11.16), ("Berus & sedut serentak", "ok", BL, 15.0)]),
           ("Mod blower", BL, 30.2, 48.9, [("Tiup daun & habuk luar rumah", "ok", BL, 35.4), ("Masuk tepi, sudut & longkang", "ok", BL, 46.44)])],
    sfxmap=sfx(kepala=(2364, 0.35), sedut=(1465, 0.3), senang=(871, 0.35)),
    cues=[(BL, 41.3, 1490, 0.4), (BL, 44.6, 1490, 0.4), (BL, 47.2, 1490, 0.4)],
    fix={"tes,": "test,", "sembuh": "sembur"},
)
V["h6"] = dict(
    title="Kereta 8 tahun", hook=("KERUSI KERETA 8 TAHUN", "BOLEH BERSIH?!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55, music=MUSIC,
    ranges=[(CAR2, 6.8, 9.5),                      # "Di belakang, kereta dah 8 tahun."
            (CAR1, 0.5, 3.05), (CAR1, 6.7, 11.4),  # "Hari ini kita nak cuci kerusi, | hari ini kita nak cuci kereta menggunakan vacuum ni. Let's go."
            (CAR2, 0.0, 5.0), (CAR2, 10.9, 12.9),  # "Ini belakang keadaan kereta Persona aku. Tengok betul-betul tompok-tompok tu kan. | Nanti kita tengok hasilnya."
            (S4, 0.5, 5.5, "keep"), (S1, 12.0, 20.0, "keep"), (S2, 6.0, 14.0, "keep"), (S3, 15.0, 21.0, "keep"),
            (S1, 27.0, 31.0, "keep"), (S2, 24.0, 28.0, "keep"), (S5, 0.5, 4.5, "keep"),       # [wet-vacuuming the seats] (clips have no sound)
            (CTA, 32.6, 38.05), (CTA, 38.05, 41.25)],   # "Kalau boleh dapatkan vacuum ni, terus dekat beg kuning sedutan memang kuat. Boleh pakai untuk blower ..."
    calm=[],
    broll=[],
    cards=[("Kerusi kereta 8 tahun", CAR2, 0.0, 12.9, [("Banyak tompok", "bad", CAR2, 4.02)]),
           ("Cara cuci", S1, 12.0, 20.0, [("Sembur pencuci", "info", S1, 14.0), ("Sedut dengan wet vacuum", "ok", S1, 17.0)], "top"),
           ("Hetch Wet & Dry", CTA, 38.05, 41.25, [("Blower", "ok", CTA, 38.7), ("Wet & dry", "ok", CTA, 39.9)])],
    sfxmap=sfx(),
    cues=[(S4, 1.0, 1465, 0.45), (S1, 14.0, 2826, 0.3, "start", 1.5), (S1, 17.0, 1465, 0.5), (S2, 7.0, 1465, 0.45), (S3, 16.0, 1465, 0.45),
          (S1, 28.0, 1317, 0.35), (S2, 25.0, 1465, 0.4), (S5, 1.5, 3083, 0.45)],
    fix={"persona": "Persona", "tampak": "Tengok", "tumpuk": "tompok", "-tumpuk": "-tompok"},
)
V["h7"] = dict(
    title="Persiapan raya", hook=("PERSIAPAN RAYA", "1 MESIN SEMUA KERJA"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55, music=MUSIC,
    ranges=[(ST, 62.0, 66.5),                      # "Terutamanya untuk persiapan raya korang. Korang nak bersihkan rumah, karpet, sofa."
            (S2, 10.0, 13.0, "keep"),
            (ST, 41.8, 44.3),                      # "Boleh pakai untuk blower, boleh pakai untuk wet and dry clean."
            (ST, 46.95, 49.95), (ST, 50.45, 53.6), # "So penuh dia untuk 14 liter. So memang lama boleh pakai. | Aku dah cuci dua kereta. Aku dah vacuum satu rumah."
            (FLOOR, 20.0, 23.0, "keep", -10),
            (BL, 5.3, 8.45),                       # "yang ini memang best guys. Sebab dia ada banyak kepala."
            (UB, 90.9, 95.5),                      # "Korang boleh buka untuk buat sedutan yang basah. Kalau kering korang pakai ini."
            (WETF, 4.0, 7.0, "keep", -12),
            (NL, 59.6, 62.75),                     # "So guys, tengok sedutannya memang kuat. Telur pun dia boleh sedut."
            (ST, 54.5, 56.9),                      # "Campur sedut nasi lemak dan juga sedut air ni."
            (S3, 30.0, 33.0, "keep"), (S1, 2.0, 5.0, "keep"),
            (SY, 107.4, 110.8),                    # "Sama macam yang asal, guys. So, memang terbukti berkesan."
            (TANK, 10.0, 13.0, "keep", -10),
            (SY, 130.7, 135.3),                    # "Korang boleh klik terus dan beli sebelum Raya sebab sekarang tengah ada harga promosi."
            (ST, 71.6, 72.45)],                    # "Terbaik approved."
    calm=[],
    broll=[(ST, 42.6, 1.3, "clip", BL + ".mp4@36"), (BL, 6.8, 1.3, "clip", BL + ".mp4@12"), (SY, 132.0, 1.4, "clip", UB + ".mp4@88")],
    cards=[("Hetch Wet & Dry Vacuum", ST, 41.8, 53.6, [("Blower", "ok", ST, 42.53), ("Wet vacuum", "ok", ST, 43.63), ("Dry vacuum", "ok", ST, 44.03),
                                                        ("Tangki besar 14 liter", "ok", ST, 47.97), ("Wayar 5 meter", "ok", ST, 49.6),
                                                        ("Pelbagai jenis kepala", "ok", ST, 52.0)])],
    sfxmap=sfx(raya=(871, 0.4)),
    cues=[(S2, 10.3, 1465, 0.45), (FLOOR, 20.3, 1465, 0.4), (WETF, 4.3, 1317, 0.4), (S3, 30.3, 1465, 0.4)],
    fix={"kapak,": "karpet,", "piah?": "Pia?", "sudutannya": "sedutannya", "hetch": "Hetch"},
)
KEYWORDS = ["hetch", "vacuum", "blower", "wet", "dry", "sedut", "sedutan", "kesedutan", "sedutannya", "kuat", "14", "liter", "kereta", "rumah",
            "karpet", "sofa", "kepala", "berus", "habuk", "clear", "sirap", "kering", "basah", "lembab", "kipas", "berkesan", "telur", "nasi", "lemak",
            "tumpah", "raya", "promosi", "beg", "kuning", "approved", "terbaik", "unboxing", "full", "set", "roda", "postage", "cepat", "8", "tahun",
            "tompok-tompok", "persona", "longkang", "rail", "air", "balang", "kotornya"]
FIX = {}
WATER = (); SPRAY = (); SPARKLE = (); CLICK = ()
