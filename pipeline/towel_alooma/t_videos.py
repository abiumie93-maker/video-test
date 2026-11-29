"""ALOOMA towel — 2 videos (~1 min). ranges: (clip, a, b[, 'keep'])  keep = action shot without speech."""
S = "S_20261021_232643768"; L = "VID_20261027_174905"
SHIFT = {S: -0.12, L: -0.14}
V = {}
V["t1"] = dict(
    title="Test serapan tuala ALOOMA",
    hook=("SEMUA AIR", "HILANG?!"),
    ranges=[(S, 85.5, 89.3), (S, 4.1, 6.15), (S, 8.5, 9.4), (S, 9.95, 10.9),
            (S, 14.2, 17.3), (S, 17.6, 19.1), (S, 22.25, 28.2), (S, 28.3, 30.6), (S, 33.1, 35.4), (S, 36.6, 37.0), (S, 38.1, 40.5),
            (S, 52.8, 55.0, "keep"), (S, 56.0, 58.1), (S, 61.75, 64.0, "keep"), (S, 72.0, 74.7, "keep"),
            (S, 74.75, 77.75), (S, 83.2, 85.2), (S, 91.6, 97.3, "keep"), (S, 101.2, 104.5), (S, 105.0, 110.4)],
    broll=[(S, 4.6, 1.2, "clip", "VID_20261021_221617.mp4@1.5"), (S, 10.0, 1.0, "clip", "VID_20261021_221702.mp4@0.5"),
           (S, 101.8, 1.5, "clip", "VID_20261021_221702.mp4@3.5"),
           (S, 106.0, 1.3, "clip", "VID_20261021_221607.mp4@0.3")],
    cards=[("Cara saya test", S, 17.6, 28.2, [("Isi air dalam periuk", "ok", S, 18.56), ("Rendam tuala", "ok", S, 23.12), ("Tengok berapa banyak diserap", "info", S, 25.72)]),
           ("Hasil test", S, 74.8, 85.2, [("Air dalam periuk habis", "ok", S, 77.18), ("Tuala penuh air", "ok", S, 83.71)])],
)
V["t2"] = dict(
    title="5 hari tak basuh, bau?",
    hook=("5 HARI TAK BASUH", "BAU KE?"),
    ranges=[(L, 67.0, 71.0), (L, 10.65, 15.0), (L, 19.4, 20.9), (L, 21.25, 25.6), (L, 25.9, 31.0), (L, 31.3, 38.0),
            (L, 38.6, 44.5), (L, 45.1, 53.5), (L, 53.95, 55.1), (L, 57.9, 63.0), (L, 79.1, 86.0), (L, 86.1, 89.7), (L, 90.3, 91.0)],
    broll=[(L, 13.3, 1.4, "clip", "VID_20261021_221617.mp4@3"), (L, 19.8, 1.4, "clip", "S_20261021_232643768.mp4@86.5"),
           (L, 41.0, 1.3, "clip", "S_20261021_232643768.mp4@72.5"), (L, 59.6, 1.3, "clip", "VID_20261021_221702.mp4@1"),
           (L, 81.8, 1.3, "clip", "VID_20261021_221607.mp4@0.5")],
    cards=[("Satu tuala · satu keluarga", L, 25.9, 38.0, [("Saya pakai", "ok", L, 27.34), ("Anak pakai", "ok", L, 28.46), ("Isteri pakai", "ok", L, 29.9),
                                                          ("5 hari belum basuh", "info", L, 37.6)]),
           ("Tuala ALOOMA", L, 57.9, 63.0, [("Cepat kering", "ok", L, 59.9), ("Kurang bau", "ok", L, 62.52)])],
)
KEYWORDS = ["tuala", "alooma", "serapan", "serap", "diserap", "sedut", "air", "kering", "bau", "wangi", "busuk", "kepam", "5", "hari",
            "basuh", "licin", "beg", "kuning", "standard", "besar", "murah", "bagus", "periuk", "keluarga", "test", "size", "lubang-lubang",
            "cepat", "perah", "penuh", "approved", "trusted", "review", "anak", "berbau", "basah"]
FIX = {"aloma": "ALOOMA", "aloma,": "ALOOMA", "toala": "tuala", "sarapan": "serapan", "rendap": "rendam", "bagku": "beg kuning",
       "bat": "beg", "siang": "Ini", "bawah": "Bau", "bini": "isteri"}
