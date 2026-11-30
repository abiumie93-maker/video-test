"""sihaté Extra Virgin Olive Oil — 4 videos. o1/o2/o4 ~1 min, o3 = wife's voice-over (2 clips combined)."""
PDIR = "p8"
D13 = "VID_20261026_231702"; D6 = "X_20261017_125210"; W1 = "VID_20261027_235236"; W2 = "VID_20261027_235322"; CAR = "X_20261018_131551"
KIDS = "VID_20261021_224438.mp4"; KIDS2 = "VID_20261021_224448.mp4"; BACK = "VID_20261021_224454.mp4"; NUTRI = "VID_20261021_224502.mp4"
DUO = "VID_20261021_224913.mp4"; EH = "VID_20261021_224922.mp4"; POUR = "VID_20261027_235421.mp4"
SHIFT = {D13: -0.12, D6: -0.08, W1: -0.12, W2: -0.12, CAR: 0.0}
COMMON = {"kuning": (1992, 0.45), "10ml": (2826, 0.3), "5ml": (2826, 0.3), "15ml": (2826, 0.3), "serap": (1317, 0.4), "kosong": (2364, 0.35),
          "terbaik": (871, 0.4), "hebat": (871, 0.4), "approved": (2870, 0.35)}
def sfx(**extra):
    d = dict(COMMON); d.update(extra); return {"words": d}
FIXB = {"sehat": "Sihaté", "teh": "", "teh.": "", "teh,": "", "day.": "", "zaiton": "zaitun", "zaiton.": "zaitun.", "zaiton,": "zaitun,"}
V = {}
V["o1"] = dict(
    title="Hari ke-13", hook=("HARI KE-13", "AMALKAN MINYAK ZAITUN"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.55,
    ranges=[(D13, 0.1, 6.95),                      # "Hari ke-13. Jom kita amalkan olive oil daripada Sihaté ni. Macam biasa lah."
            (D13, 7.5, 14.3),                      # "So anak saya dah tidur. Selalunya Sofia akan minum olive oil for kids lah. Dan dia dah minum dah malam tadi."
            (D13, 15.3, 21.4),                     # "Cuma yang ini, saya, wife saya baru balik. So kita nak minum extra virgin olive oil early harvest ..."
            (D13, 22.2, 27.2),                     # "So yang ini kami akan minum untuk dewasa. Dan yang itu kami akan minum untuk anak-anak."
            (D13, 29.5, 34.85),                    # "So yang ni 10ml je ni. Kita ambil 10ml daripada Sihaté. Saya minum dulu."
            (D13, 36.9, 40.3, "keep"),             # "Bismillahirrahmanirrahim" [drinks]
            (D13, 45.6, 46.8), (D13, 46.8, 49.3, "keep"),   # "So ni untuk wife kita pula." [pours]
            (D13, 50.3, 54.6),                     # "So korang amalkan olive oil ni setiap hari minimum sekali lah."
            (D13, 55.25, 67.1),                    # "Tapi kalau korang nak minum, sebaiknya ambil pada waktu ketika perut kosong ... Usus korang dapat serap dengan baik."
            (D13, 67.2, 74.2)],                    # "So kalau korang nak dapatkan Sihaté ni yang kids dengan yang untuk dewasa, korang dapatkan dekat beg kuning."
    calm=[(D13, 36.0, 50.0)],
    broll=[(D13, 10.8, 1.3, "clip", KIDS + "@1"), (D13, 19.3, 1.4, "clip", EH + "@1.5"), (D13, 61.0, 1.4, "clip", NUTRI + "@0.5"),
           (D13, 69.4, 1.3, "clip", DUO + "@1")],
    cards=[("Sihaté untuk satu keluarga", D13, 22.2, 34.85, [("Early Harvest · dewasa", "ok", D13, 23.96), ("For Kids · anak-anak", "ok", D13, 26.9),
                                                            ("Sukatan: 10ml", "info", D13, 30.45)]),
           ("Cara amal", D13, 50.3, 59.0, [("Setiap hari, minimum sekali", "ok", D13, 52.86), ("Ambil masa perut kosong", "ok", D13, 58.62)])],
    sfxmap=sfx(), cues=[(D13, 37.6, 1317, 0.35), (D13, 47.2, 2826, 0.3, "start", 1.4)],
    fix=dict(FIXB),
)
V["o2"] = dict(
    title="Hari ke-6 dengan anak", hook=("ANAK KECIL PUN", "BOLEH MINUM?!"),
    zoom="strong", facecam=[D6], facezoom=1.6, sfx="mixkit", sfxvol=0.55,
    ranges=[(D6, 17.2, 20.15),                     # "Orang semua cakap, Pia hebat. Boleh minum minyak zaitun."
            (D6, 0.0, 2.75),                       # "Hari 6! Jom, mari kita pergi."
            (D6, 13.3, 16.75),                     # "Sofia ... minum 5ml lah. Boleh?"
            (D6, 20.3, 24.0), (D6, 27.3, 28.6),    # "Terkejut dia orang. Orang tua dalam tu pun tak boleh minum minyak zaitun. | Hebat tak?"
            (D6, 29.5, 36.0, "keep"), (D6, 39.7, 42.2),   # [Pia drinks] "5ml je." | "5ml. 5ml dia rasa macam tu."
            (D6, 45.8, 52.3),                      # "5, 10, 15ml sehari sekali. Atau pun dua kali sehari. Orang nak jaga kesihatan korang, luar dan dalam."
            (D6, 53.7, 61.4),                      # "Kalau kita minum satu keluarga, rasa seronok. Macam kami, dah hari ke-6 dah ... Happy kan?"
            (D6, 65.3, 69.3, "keep"),              # "Bismillahirrahmanirrahim" [dad drinks]
            (D6, 71.3, 72.85),                     # "Ui! Pia habiskan dia punya"
            (D6, 74.7, 77.3),                      # "Tengok guys, Sihaté memang terbaik."
            (D6, 80.0, 88.2),                      # "Minyak zaitun ni, lebih baik korang ambil ketika perut kosong. So supaya penyerapan ... lebih baik."
            (D6, 89.6, 93.15), (D6, 93.3, 94.55)], # "so kita akan bawa juga Sihaté ni pergi jalan-jalan bersama kita. | Kita tak akan gagal."
    calm=[],
    broll=[(D6, 46.5, 1.4, "clip", POUR + "@1"), (D6, 75.5, 1.4, "clip", KIDS2 + "@1"), (D6, 90.5, 1.4, "clip", DUO + "@2")],
    cards=[("Sukatan sehari", D6, 45.8, 52.3, [("5 / 10 / 15ml", "info", D6, 46.52), ("Sekali atau dua kali sehari", "ok", D6, 49.1)]),
           ("Tip", D6, 80.0, 88.2, [("Ambil masa perut kosong", "ok", D6, 82.96)])],
    sfxmap=sfx(happy=(871, 0.4), ui=(772, 0.4)), cues=[(D6, 30.6, 1317, 0.35), (D6, 66.8, 1317, 0.35)],
    fix=dict(FIXB, **{"lapar": "", "sepuluh": "", "si": "", "hati": "Sihaté", "upaya": "supaya", "mufa": "MUFA", "6!": "ke-6!", "waki": "", "-waki.": "", "wasa": "rasa"}),
)
V["o3"] = dict(
    title="Voice over isteri", hook=("GULA ASYIK", "NAIK TURUN?"),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.5,
    ranges=[(W2, 0.0, 7.05),                       # "So guys, untuk korang yang ada masalah kawalan gula yang tinggi ... gula asyik mencanak-canak,"
            (W1, 0.0, 4.6),                        # "Jom kita makan minyak zaitun. Hari ni hari ke-14."
            (W1, 5.0, 12.95),                      # "So produk daripada Sihaté minyak zaitun ni dia ada yang early harvest ... dewasa and ada juga yang untuk for kids."
            (W1, 13.6, 28.2),                      # "So anak-anak bila anak saya makan ... dah addicted tau korang ... tapi tak pada kes Sofia ya."
            (W1, 28.6, 45.3),                      # "kalau korang nak tahu apa khasiat ... protection jantung dan juga kesihatan menyeluruh."
            (W2, 7.8, 20.0),                       # "trust me, try untuk cuba minum dan amalkan virgin oil satu atau dua kali sehari. Sebab dia ... kawalan gula."
            (W2, 21.1, 36.0),                      # "Haa bukan tu je ... HDL dan mengurangkan korang punya LDL ... kesihatan jantung."
            (W2, 36.6, 39.0)],                     # "Jom sihat sama-sama. Jom!"
    calm=[],
    broll=[(W1, 6.0, 1.5, "clip", EH + "@1"), (W1, 11.6, 1.4, "clip", KIDS + "@0.5"), (W1, 22.0, 1.5, "clip", POUR + "@0.5"),
           (W1, 33.0, 1.5, "clip", NUTRI + "@1"), (W1, 40.0, 1.5, "clip", BACK + "@0.5"), (W2, 30.0, 1.5, "clip", DUO + "@1.5")],
    cards=[("Sihaté ada 2 jenis", W1, 5.0, 12.95, [("Early Harvest · dewasa", "ok", W1, 9.98), ("For Kids · anak-anak", "ok", W1, 12.78)]),
           ("Cara amal", W2, 7.8, 14.6, [("Satu atau dua kali sehari", "ok", W2, 13.68)])],
    sfxmap=sfx(addicted=(871, 0.4), google=(2568, 0.45)),
    fix=dict(FIXB, **{"si": "", "hati": "Sihaté", "haus": "harvest", "four": "for", "kaisah": "kes", "hasiat": "khasiat", "sual": "kolesterol",
                      "menengkatkan": "meningkatkan", "mencantak": "mencanak", "-cantak,": "-canak,", "belas.": "belas."}),
)
V["o4"] = dict(
    title="Hari ke-7 dalam kereta", hook=("ANAK MINTA LAGI", "MINYAK ZAITUN?!"), hook_dur=3.2, zoomlv=(1.0, 1.05, 1.0, 1.07),
    zoom="strong", facecam=[], sfx="mixkit", sfxvol=0.6,
    ranges=[(CAR, a, b, "keep") for a, b in zip([0.0, 3.2, 6.0, 12.0, 16.0, 20.0, 26.0, 30.0, 36.0, 38.0, 42.0, 44.0, 48.0, 50.0, 54.0, 58.0],
                                                 [3.2, 6.0, 12.0, 16.0, 20.0, 26.0, 30.0, 36.0, 38.0, 42.0, 44.0, 48.0, 50.0, 54.0, 58.0, 61.2])],
    # music-only edit with captions: contiguous "keep" pieces -> audio stays continuous, each piece gets its own zoom level
    calm=[],
    broll=[(CAR, 19.8, 1.6, "clip", KIDS + "@1.5"), (CAR, 34.0, 1.6, "clip", EH + "@1"), (CAR, 40.4, 1.5, "clip", BACK + "@1")],
    cards=[("Ciri minyak zaitun yang baik", CAR, 42.4, 53.9, [("Early harvest · polyphenol tinggi", "ok", CAR, 44.0), ("Ada lab test & COA setiap tahun", "ok", CAR, 48.0),
                                                             ("Botol gelap · simpan sejuk", "ok", CAR, 50.3)]),
           ("4 musuh minyak zaitun", CAR, 54.0, 57.9, [("Suhu panas", "bad", CAR, 54.2), ("Cahaya (UV)", "bad", CAR, 54.7), ("Udara / oksigen", "bad", CAR, 55.2),
                                                      ("Tempoh lama selepas buka", "bad", CAR, 55.7)]),
           ("Acidity", CAR, 58.0, 61.2, [("Bawah 0.8 · bawah 0.3 lebih baik", "ok", CAR, 58.3)])],
    sfxmap={"words": {}},
    cues=[(CAR, 6.0, 2357, 0.5), (CAR, 12.0, 3005, 0.45), (CAR, 16.0, 3005, 0.45), (CAR, 18.0, 3005, 0.45), (CAR, 26.0, 3005, 0.45),
          (CAR, 30.0, 3083, 0.4), (CAR, 36.0, 3005, 0.45), (CAR, 38.0, 3005, 0.45), (CAR, 42.0, 2364, 0.4)],
    fix={},
)
KEYWORDS = ["olive", "oil", "minyak", "zaitun", "sihaté", "early", "harvest", "kids", "10ml", "5ml", "15ml", "dewasa", "anak-anak", "perut", "kosong",
            "serap", "setiap", "hari", "sekali", "dua", "kali", "sehari", "beg", "kuning", "hebat", "terbaik", "gula", "kawalan", "hdl", "ldl", "jantung",
            "khasiat", "sofia", "pia", "keluarga", "addicted", "anti-radang", "anti-oxidant", "kesihatan", "ke-13", "ke-6", "ke-14", "empat", "belas"]
FIX = {}
WATER = (); SPRAY = (); SPARKLE = (); CLICK = ()
