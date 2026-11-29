"""Swiss Thomas wet & dry cordless vacuum + mop — 5 videos (~1 min each). ranges: (clip, a, b[, 'keep'])."""
PDIR = "p7"
EXP = "VID_20260929_174125"; WIFE = "X_20260929_205415"; TEST = "X_20260929_213215"; UNBOX = "X_20260929_221149"
EGG = "VID_20260928_210142"; WASH = "VID_20260928_210409"; SELF = "VID_20260928_210746"; TANK = "VID_20261004_091506"
SETUP = "VID_20261004_091802"; RACE1 = "VID_20260929_134751"; RACE2 = "VID_20260929_134808"; RACE3 = "VID_20260929_134826"
SHIFT = {EXP: -0.12, WIFE: -0.04, TEST: -0.08, UNBOX: -0.12, SETUP: -0.16, WASH: -0.20, TANK: -0.16, EGG: -0.16, SELF: -0.16,
         RACE1: -0.12, RACE2: -0.12, RACE3: -0.12}   # SyncNet (low-confidence clips take the value of the same phone/day)
COMMON_SFX = {"kuning": (1992, 0.45), "murah": (2000, 0.4), "mahal": (946, 0.25), "wow": (3083, 0.5), "button": (2585, 0.55),
              "klik": (1120, 0.6), "lock": (1120, 0.6), "tekan": (2585, 0.5), "approved": (2870, 0.35)}
def sfx(**extra):
    d = dict(COMMON_SFX); d.update(extra); return {"words": d}
V = {}
V["v1"] = dict(
    title="Eksperimen 4 bahan", hook=("JEM, SOS, KICAP & TELUR", "BOLEH SEDUT?!"),
    zoom="strong", facecam=[EXP], facezoom=1.45, sfx="mixkit", sfxvol=0.55,
    ranges=[(EXP, 36.35, 42.6),                                  # "Ini adalah eksperimen paling gila ... SPC yang baru siap."
            (EXP, 5.95, 16.5),                                   # "Saya akan eksperimen untuk sedut strawberry jam, sos cili dan juga kicap ..."
            (EXP, 25.2, 29.95),                                  # "Okey, wife saya tambah ... sebiji telur lagi"
            (WIFE, 5.2, 10.95),                                  # wife: "Apa ni? Sayang! Eh eh eh! Buat apa ni? ... habislah."
            (EXP, 44.85, 46.15),                                 # "Adakah vacuum ni berjaya?"
            (TEST, 5.0, 6.2), (TEST, 6.2, 9.6, "keep"), (TEST, 13.8, 14.6),       # "Ini power yang slow ya." [jam sucked] "Wow"
            (TEST, 15.9, 16.95), (TEST, 17.0, 19.6, "keep"), (TEST, 19.7, 20.35), # "Next, sauce chilli." [sucked] "Wala wala wala"
            (TEST, 29.3, 32.5),                                  # "Next, kicap. Kicap boleh?..."
            (TEST, 36.95, 38.8), (TEST, 38.8, 43.0, "keep"),     # "Telur, telur, telur. Telur boleh" [egg sucked]
            (TEST, 50.9, 52.3),                                  # "Wow, saya pun tak sangka."
            (TEST, 68.6, 71.95),                                 # "Saya dah buktikan dekat korang. Dengan wife saya, dia tak percaya."
            (TEST, 73.6, 78.0),                                  # "So saya telah buktikan yang vacuum mop memang power gila guys."
            (TANK, 84.2, 88.6)],                                 # "Korang boleh dapatkan Swiss Thomas Vacuum Mop ni dekat beg kuning."
    calm=[(TEST, 6.0, 44.0), (WIFE, 0, 12), (EXP, 35.0, 43.0)],
    broll=[],
    cards=[("4 bahan eksperimen", EXP, 5.95, 29.95, [("Strawberry jam", "info", EXP, 8.0), ("Sos cili", "info", EXP, 9.88), ("Kicap", "info", EXP, 11.68),
                                                      ("+ Telur (cabaran isteri)", "info", EXP, 28.6)]),
           ("Hasil eksperimen", TEST, 50.9, 71.95, [("Strawberry jam", "ok", TEST, 51.0), ("Sos cili", "ok", TEST, 51.35), ("Kicap", "ok", TEST, 51.7),
                                                    ("Telur", "ok", TEST, 52.05)])],
    sfxmap=sfx(jam=(1317, 0.45), cili=(1317, 0.45), kicap=(1317, 0.45), sayang=(772, 0.45), power=(772, 0.4), sangka=(871, 0.45)),
    cues=[(TEST, 6.6, 1465, 0.5), (TEST, 17.3, 1465, 0.5), (TEST, 39.3, 1465, 0.5), (TEST, 42.2, 3083, 0.45)],
    fix={"wifes": "wife", "sauce": "sos", "chilli": "cili", "chilli.": "cili.", "mommy": "mop", "katoi": "", "wala": "Walla"},
)
V["v2"] = dict(
    title="Cabaran berani mati", hook=("CABARAN BERANI MATI", "SEDUT TELUR?!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55, anchor={EGG: 0.0}, hook_y=600,
    ranges=[(EGG, 24.0, 26.45),                                  # "Tapi ini adalah cabaran berani mati"
            (EGG, 8.0, 11.75),                                   # "Sekarang ni saya nak gunakan vacuum mop saya yang baru ni"
            (EGG, 14.0, 16.95),                                  # "Untuk sedut telur ni, okey ke tak okey"
            (EGG, 17.55, 23.95),                                 # "Saya memang cuak sikit ... supaya tak rosak SPC floor"
            (EGG, 26.85, 28.75), (EGG, 30.25, 32.6),             # "Kalau jadi jadilah, kalau tak jadi, | biar saya yang rugi, okey, kita cuba"
            (EGG, 43.7, 50.8),                                   # "Korang tengok eh, memang kalau vacuum biasa memang takkan boleh lah ... boleh jadi ke tidak"
            (EGG, 55.1, 58.0),                                   # "Jom, let's go. Kita on dulu"
            (EGG, 68.8, 71.05),                                  # "Kat sini juga boleh kuatkan eh. Kita cuba"
            (EGG, 94.5, 101.5, "keep"),                          # [the yolk gets sucked up]
            (EGG, 128.6, 134.0),                                 # "walaupun dia berat ... roller di depan, so dia macam terdorong ke depan"
            (WASH, 29.75, 31.95),                                # "macam ni adalah kita punya telur tadi"
            (EGG, 176.85, 184.8)],                               # "Swiss Thomas Vacuum Mop ni memang menjadi, memang powerful ... beg kuning"
    calm=[(EGG, 94.0, 102.0)],
    broll=[(EGG, 44.4, 1.4, "clip", "VID_20261012_204503.mp4@3")],
    cards=[("Cabaran hari ni", EGG, 14.0, 50.8, [("Telur mentah atas lantai", "info", EGG, 15.05), ("Vacuum biasa? Takkan boleh", "bad", EGG, 47.27),
                                                 ("Vacuum mop? Jom cuba!", "info", EGG, 49.6)]),
           ("Hasil", EGG, 98.5, 101.5, [("Telur habis disedut", "ok", EGG, 99.3)], "top")],
    sfxmap=sfx(telur=(2925, 0.5), on=(2585, 0.55), berat=(2364, 0.35), powerful=(772, 0.4)),
    cues=[(EGG, 96.8, 1465, 0.6), (EGG, 99.2, 3083, 0.5), (WASH, 31.3, 1317, 0.45)],
    fix={"gelo": "telur", "bagar": "buat", "machine": "ada", "the": "", "berjadi": "menjadi", "berjadi,": "menjadi,", "omos": "", "swiss": "Swiss Thomas",
         "baik": "beg", "ku": "kuning", "deng": "", "kan,": "", "korang": "korang"},
)
V["v3"] = dict(
    title="Unboxing Swiss Thomas", hook=("VACUUM + MOP", "2 DALAM 1?!"),
    zoom="strong", facecam=[SETUP], facezoom=1.35, sfx="mixkit", sfxvol=0.55,
    ranges=[(UNBOX, 1.75, 6.35),                                 # "Guys, jom teman saya unboxing. Ini dia nama dia Swiss Thomas."
            (UNBOX, 6.8, 10.6), (UNBOX, 11.5, 11.95),            # "Kepala yang ada roller, kat sini macam ada mop sekali ni. | Bapak mantap."
            (UNBOX, 22.8, 26.3),                                 # "Handle, brush dengan charging."
            (UNBOX, 48.75, 52.7),                                # "Kalau tanya berat, memang ada sedikit berat daripada vacuum yang biasa."
            (UNBOX, 66.0, 70.0),                                 # "Roller dia berpusing eh."
            (UNBOX, 81.7, 90.55),                                # "Nak mop, macam tu boleh. So walaupun dia berat ... senang nak diaturkan."
            (SETUP, 0.9, 3.75),                                  # "Ada yang tanya macam mana cara nak pasang, senang je."
            (SETUP, 8.8, 14.6),                                  # "Filter ni dia akan sedut dekat sini, yang vacuum kering. So habuk-habuk semua akan dekat sini."
            (SETUP, 19.2, 22.7),                                 # "kita masukkan je ... lock dulu, dah setel."
            (SETUP, 23.2, 25.2), (SETUP, 28.75, 31.65),          # "Lepas tu ni tempat air dia | Kau klik tu, dah setel."
            (SETUP, 36.1, 38.2),                                 # "Kalau korang nak on, korang on kat sini, satu button."
            (UNBOX, 109.35, 111.35), (UNBOX, 112.45, 118.2)],    # "mesti dapat harga yang murah. Beli cepat guys, | Sebab harga dia sebelum ni memang sangat-sangat mahal ... beg kuning."
    calm=[(UNBOX, 60.0, 75.0)],
    broll=[(UNBOX, 23.5, 1.3, "clip", "VID_20261012_204519.mp4@1"), (UNBOX, 85.0, 1.4, "clip", "VID_20261012_204503.mp4@6")],
    cards=[("Dalam kotak", UNBOX, 6.8, 26.3, [("Kepala roller + mop", "ok", UNBOX, 7.82), ("Handle", "ok", UNBOX, 22.88), ("Brush", "ok", UNBOX, 24.3),
                                              ("Charging dock", "ok", UNBOX, 26.0)]),
           ("Cara pasang", SETUP, 8.8, 38.2, [("Filter · vacuum kering", "info", SETUP, 8.82), ("Tank habuk · klik lock", "ok", SETUP, 21.82),
                                              ("Tangki air · klik", "ok", SETUP, 29.02), ("Satu butang ON", "ok", SETUP, 38.0)])],
    sfxmap=sfx(roller=(1465, 0.45), filter=(2364, 0.4), habuk=(1464, 0.3), air=(1317, 0.4), mantap=(871, 0.45)),
    cues=[(UNBOX, 5.7, 1133, 0.6), (UNBOX, 68.5, 1465, 0.5)],
    fix={"pala": "Kepala", "sabar": "", "kau": "", "saya": "saya", "tendatkan": "rendahkan", "seratus": "", "-dua": "", "puluh.": "", "bek": "beg"},
)
V["v4"] = dict(
    title="Self cleaning", hook=("VACUUM", "CUCI DIRI SENDIRI?!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55,
    ranges=[(SELF, 65.55, 70.7),                                 # "Vacuum mop macam ni memang menyenangkan hidup isteri korang dan juga hidup korang juga."
            (SELF, 3.35, 8.55),                                  # "So yang ni guys, dia juga ada self cleaning function, so bila korang letak kat sini"
            (SELF, 14.4, 21.15),                                 # "So yang ni adalah cas, so kalau korang nak self cleaning, korang tekan button self cleaning kat situ."
            (SELF, 26.7, 29.7), (SELF, 33.15, 39.2),             # "So, dia akan berpusing roller dia. | Roller akan berpusing, bersihkan roller dia dan air dia akan masuk kat belakang."
            (SELF, 52.35, 56.1),                                 # "Bila dia dah selesai, dia akan stop sendiri. Sambil-sambil tu, korang boleh cas."
            (WASH, 2.1, 13.1),                                   # "So buat korang yang tanya macam mana nak buka belakang ni, senang je ... yang ini sahaja yang korang perlu cuci lah"
            (WASH, 13.8, 24.0),                                  # "So yang ini adalah tempat yang habuk-habuk ... korang just buang kat sini je lah"
            (TANK, 59.6, 61.0),                                  # "Maximum capacity ini 480ml."
            (TANK, 66.3, 74.5),                                  # "So bila ni habis, ni penuh. Dia akan bagi indikator dekat sini ... So dia akan stop."
            (SELF, 71.05, 73.7)],                                # "So dapatkan terus dekat beg kuning, approved."
    calm=[(SELF, 20.0, 40.0)],
    broll=[(WASH, 18.0, 1.3, "clip", "X_20261012_212953.mp4@97"), (TANK, 70.0, 1.2, "clip", "VID_20261012_204519.mp4@6")],
    cards=[("Self cleaning", SELF, 14.4, 56.1, [("Letak atas dock", "ok", SELF, 15.43), ("Tekan butang self cleaning", "ok", SELF, 19.71),
                                                ("Roller berpusing & dibersihkan", "ok", SELF, 34.86), ("Stop sendiri bila siap", "ok", SELF, 53.73)]),
           ("Tangki 480ml", TANK, 59.6, 74.5, [("Air bersih 480ml", "info", TANK, 60.67), ("Air kotor 480ml", "info", TANK, 65.27),
                                               ("Ada indikator penuh / habis", "ok", TANK, 69.63)])],
    sfxmap=sfx(roller=(1465, 0.45), berpusing=(1465, 0.45), air=(1317, 0.4), cuci=(2826, 0.35), habuk=(1464, 0.3), selesai=(2870, 0.35),
               indikator=(2568, 0.5), cas=(2568, 0.45), keluar=(2364, 0.4)),
    cues=[(SELF, 27.9, 1819, 0.3, "start", 2.5)],
    fix={"safe": "self", "kemisi": "capacity", "istri": "isteri", "nah,": ""},
)
V["v5"] = dict(
    title="Vacuum jadi kawan", hook=("VACUUM", "JALAN SENDIRI?!"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55,
    ranges=[(RACE3, 0.0, 6.6, "keep"),                           # "Astagfirullah!" [vacuum chasing him]
            (RACE1, 0.0, 3.95),                                  # "Sekarang ni saya nak buat challenge, saya nak cabar dia untuk lawan dengan saya."
            (RACE1, 9.7, 10.95), (RACE2, 0.0, 2.2),              # "Handsome, sedia? | Dan, sedia, mula."
            (RACE2, 2.2, 7.5, "keep"),                           # [the race]
            (RACE3, 6.6, 9.6),                                   # "Saya dah ada peneman sekarang. Bye bye!"
            (SETUP, 41.3, 47.45),                                # "Ini dia memang auto dengan function mop. So kalau korang biarkan, dia akan gerak."
            (SETUP, 54.0, 58.95, "keep"),                        # [moves by itself] "Laju juga, dia gerak."
            (TEST, 53.2, 56.2),                                  # "Dan lagi satu, dia boleh jadi ini. Teman bergerak."
            (TEST, 59.85, 67.1),                                 # "So kalau korang yang jenis tak ada kawan tu kan ... Pergi mall ke? Pergi jalan ke?"
            (TEST, 91.15, 94.75), (TEST, 95.25, 96.65), (TEST, 99.4, 100.95),   # dry / wet mode
            (TEST, 146.75, 152.5),                               # "So kalau harga asal memang RM1,000 lebih ... boleh tengok dekat mall. Memang mahal."
            (TEST, 154.55, 158.05),                              # "Tapi sebabkan kita ada platform yang macam ni, kita boleh beli dengan harga yang murah."
            (RACE3, 11.5, 13.6)],                                # "Saya dapatkan dekat beg kuning!"
    calm=[(RACE3, 0, 14), (RACE2, 0, 9), (SETUP, 50, 60)],
    broll=[(TEST, 61.5, 1.5, "clip", "VID_20261012_203359.mp4@40"), (TEST, 92.0, 1.4, "clip", "VID_20261012_202622.mp4@120"),
           (TEST, 99.6, 1.3, "clip", "VID_20261012_203149.mp4@60"), (TEST, 149.0, 1.5, "clip", "VID_20261012_203648.mp4@60"),
           (TEST, 155.5, 1.5, "clip", "VID_20261012_202914.mp4@80")],
    cards=[("Wet & dry", TEST, 91.15, 100.95, [("Karpet: cabut, jadi vacuum kering", "ok", TEST, 93.83), ("Lantai: vacuum + mop sekali jalan", "ok", TEST, 100.39)]),
           ("Harga", TEST, 146.75, 158.05, [("Harga asal RM1,000 lebih", "bad", TEST, 148.36), ("Sekarang harga promo", "ok", TEST, 157.56)])],
    sfxmap=sfx(astagfirullah=(772, 0.5), mula=(1143, 0.5), bye=(1464, 0.45), gerak=(1465, 0.45), kering=(2364, 0.4), basah=(1311, 0.4),
               mop=(1317, 0.35), kawan=(871, 0.4)),
    cues=[(RACE2, 2.3, 1490, 0.5), (SETUP, 55.0, 1465, 0.45)],
    fix={"ruluh": "", "terima": "", "kasih.": "", "boqui": "Pergi", "mommy": "mop", "istri": "isteri", "pampu": "mampu", "kapet": "karpet", "deck": "dock",
         "orang": "", "kata": "", "apa?": "", "bek": "beg"},
)
KEYWORDS = ["vacuum", "mop", "swiss", "thomas", "telur", "jam", "sos", "cili", "kicap", "spc", "floor", "berjaya", "power", "powerful", "gila",
            "roller", "berpusing", "self", "cleaning", "button", "butang", "air", "habuk", "filter", "kering", "basah", "karpet", "lantai",
            "480ml", "indikator", "beg", "kuning", "harga", "murah", "mahal", "promo", "rm1,000", "unboxing", "berat", "senang", "cabaran",
            "berani", "mati", "lock", "klik", "challenge", "auto", "gerak", "teman", "kawan", "approved", "wow", "eksperimen"]
FIX = {"bek": "beg", "mommy": "mop"}
WATER = ()
SPRAY = (); SPARKLE = (); CLICK = ()
