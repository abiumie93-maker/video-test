"""Lovely Lace automatic air freshener — 1 video (~1 min). ranges: (clip, a, b[, 'keep'])."""
PDIR = "p6"
A = "AF"
SHIFT = {A: -0.08}
V = {}
V["a1"] = dict(
    title="Rumah wangi macam mall",
    hook=("RUMAH WANGI", "MACAM MALL?!"),
    zoom="strong", facecam=[A], calm=[(A, 61.0, 68.0)],
    ranges=[(A, 86.55, 89.3),                                   # hook: "Barulah rasa macam masuk rumah ke masuk mall."
            (A, 0.0, 1.62, "keep"), (A, 2.38, 5.0, "keep"),     # "Abang, | rumah kita ni bau hapak lah. Tak rasa ke?"
            (A, 10.55, 12.02), (A, 13.65, 15.8), (A, 16.6, 18.62),  # "Bukanlah, dia bau macam | debu, macam habuk | walaupun dah cuci, still bau tu ada lagi."
            (A, 61.65, 67.85), (A, 69.2, 70.95),                # "Tengoklah. Sent by Lovely Lace ... dekat mall-mall tu | Yang setiap kali masuk wangi tu."
            (A, 100.6, 105.8),                                  # "Automatic air freshener ... Warna putih cantik."
            (A, 115.9, 120.62),                                 # "Kalau korang ambil Lovely Lace ni, korang akan dapat kotak yang sangat eksklusif."
            (A, 123.95, 126.15),                                # "Dan dia ada empat jenis bauan, guys."
            (A, 153.1, 158.6),                                  # "Dia bagi tempat untuk tampal ... dinding. Dia bagi sekali dengan bateri."
            (A, 175.3, 181.6),                                  # timer 5 / 15 / 30 minit
            (A, 196.2, 203.6),                                  # "Kalau korang pernah pergi kedai Lovely Lace, korang akan bau ni. Dan rumah korang akan jadi rumah yang lovely."
            (A, 209.0, 211.45),                                 # "Cara pasang ni senang kan. Sekarang masukkan di sini."
            (A, 244.25, 249.0), (A, 255.15, 257.25)],           # CTA
    broll=[(A, 63.0, 1.6, "img", "img.jpg"),
           (A, 103.3, 1.2, "clip", "AF.mp4@93.5"),
           (A, 119.0, 1.3, "clip", "AF.mp4@49.5"),
           (A, 156.6, 1.3, "clip", "AF.mp4@216.5"),
           (A, 210.0, 1.4, "clip", "AF.mp4@235.5")],
    cards=[("Masalah rumah", A, 10.55, 18.62, [("Bau hapak", "bad", A, 10.7), ("Bau debu & habuk", "bad", A, 13.72), ("Dah cuci, bau masih ada", "bad", A, 17.8)]),
           ("Dalam set", A, 115.9, 126.15, [("Kotak eksklusif", "ok", A, 118.93), ("4 jenis bauan", "ok", A, 124.53)]),
           ("Siap dengan", A, 153.2, 158.6, [("Pelekat dinding", "ok", A, 155.26), ("Bateri", "ok", A, 158.16)]),
           ("Set masa semburan", A, 175.3, 181.6, [("5 minit", "info", A, 177.37), ("15 minit", "info", A, 179.05), ("30 minit", "info", A, 180.55)])],
)
KEYWORDS = ["hapak", "bau", "debu", "habuk", "cuci", "lovely", "lace", "mall", "wangi", "automatic", "freshener", "putih", "cantik",
            "eksklusif", "kotak", "empat", "bauan", "dinding", "bateri", "minit", "lima", "belas", "tiga", "puluh", "senang", "beg", "kuning", "set"]
FIX = {"plinix": "Lovely Lace", "le": "", "list": "Lace", "list.": "Lace.", "list...": "Lace...", "bawaan": "bauan", "bangku": "beg kuning",
       "tampan": "tampal", "rasakah": "rasa ke", "polipari": ""}
WATER = ()
SPRAY = ("wangi", "bau", "freshener", "lovely", "bauan")
SPARKLE = ("cantik", "eksklusif", "lovely", "mall", "wangi")
CLICK = ("minit", "set", "bateri", "masukkan", "tampal", "tampan")
