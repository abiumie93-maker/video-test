"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes.
Silent b-roll clips (whisper hallucinated "Terima kasih kerana menonton") are skipped."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = set()
FIX = {"Jisoo": "JisuLife", "Jisulah": "JisuLife", "Gisulah": "JisuLife", "Jisulife": "JisuLife", "Jisulife.": "JisuLife.",
       "Butterbeer.": "Butterbear.", "Butterbeer": "Butterbear", "MH.": "mAh.", "MH": "mAh", "taxi.": "Type-C.", "cabel": "kabel",
       "wifen": "wife", "wif": "wife", "istri": "isteri", "MashaAllah": "MasyaAllah", "Pernama": "Pernah nampak", "Stiker,": "sticker,",
       "stikernya,": "stickernya,", "stikernya": "stickernya", "beri!": "", "ma": "Masya", "Sya": "", "Yaa": "Ya", "se": "", "tergugat": "tergugat"}
# word fixes at one moment only (clip, source second) -> text
FIXAT = {("main", 22.1): "", ("main", 173.1): "", ("main", 26.9): "", ("main", 27.9): "secantik", ("main", 29.1): "semewah"}      # "Jisoo Life": Life merged into JisuLife
# words the transcriber dropped: (clip, text, start, end)
EXTRA = []
# whisper drifted by up to 1.4 s in the noisy fan demo: re-timed from short re-transcriptions + loudness (main only)
def _w(a, words):
    """[(text, start[, end])] -> (text, start, end); end defaults to the next word's start (or a for the last)."""
    out = []
    for i, w in enumerate(words):
        e = w[2] if len(w) > 2 else (words[i + 1][1] if i + 1 < len(words) else a)
        out.append((w[0], round(w[1], 2), round(e, 2)))
    return out
REPL = {
    (4.0, 20.4): _w(20.24, [("Ooooooh!", 8.68, 11.06), ("Sebenarnya,", 11.56), ("ini", 12.38), ("adalah", 12.62), ("hadiah", 13.32),
                            ("wife", 14.10), ("daripada", 14.54), ("dia", 15.33), ("punya", 15.68), ("klinik.", 15.92, 16.38),
                            ("Tapi", 16.72), ("biasalah,", 16.90, 18.06), ("wife", 18.20), ("ni", 18.45), ("hadiah,", 18.62), ("kita", 19.01),
                            ("yang", 19.26), ("unboxingkan.", 19.50)]),
    (20.4, 31.6): _w(31.7, [("Excited", 20.58), ("lah,", 21.08), ("JisuLife", 21.60), ("guys.", 22.30), ("JisuLife", 23.0),
                            ("Butterbear.", 23.59), ("Saya", 24.92), ("pun", 25.10), ("tak", 25.25), ("pernah", 25.43), ("beli.", 25.86),
                            ("Pernah", 26.10), ("nampak", 26.5), ("kipas", 27.17), ("secantik", 28.00), ("dan", 28.58), ("semewah", 28.94),
                            ("ni.", 29.58), ("Wah,", 29.96), ("dah", 30.06), ("tengok,", 30.22), ("korang", 30.53), ("tengok", 30.85),
                            ("kotak", 31.16), ("dia.", 31.42)]),
    (144.5, 161.0): _w(160.6, [("So,", 145.55, 145.95), ("kita", 146.85), ("unboxing", 147.1), ("benda", 147.6), ("yang", 147.9),
                               ("paling", 148.1), ("kita", 148.5), ("mahu", 148.78), ("tunggu.", 149.04, 149.38), ("Wuuu!", 150.8, 151.45),
                               ("Ya", 151.5), ("Allah,", 152.07, 152.9), ("cantiknya!", 153.0, 154.1), ("Fuh!", 154.6, 155.9),
                               ("Saya", 157.15), ("yang", 157.6), ("lelaki", 157.85), ("ni", 158.4), ("pun", 158.65), ("tergugat", 159.15, 160.0),
                               ("iman.", 160.25)]),
    (178.2, 183.0): _w(182.35, [("kita", 178.30), ("onkan", 178.68), ("kat", 179.24), ("belakang", 179.52), ("ni.", 180.0),
                                ("Lepas", 180.32), ("tu,", 180.82), ("kita", 181.14), ("tekan", 181.49), ("lama-lama.", 181.94)]),
    (229.0, 249.0): _w(248.0, [("dia", 229.43), ("tengok", 230.13), ("kekuatan", 231.59), ("dia", 233.09), ("ok", 233.78),
                               ("tak,", 233.85), ("kalau", 234.11), ("untuk", 234.40), ("tolak.", 234.69), ("Woah,", 235.0),
                               ("boleh", 236.59), ("guys!", 238.13), ("boleh", 244.11), ("boleh", 244.40), ("tolak", 244.72),
                               ("kuat", 245.0), ("kuat", 245.99), ("kuat!", 247.11)]),
    (255.4, 278.3): _w(277.45, [("So", 258.30), ("ni", 258.5), ("tempat", 258.61), ("charging", 258.86), ("dia,", 259.37),
                                ("Type-C.", 259.6), ("Dapat", 260.30), ("charger", 260.99), ("Type-C.", 261.79),
                                ("Bateri", 264.40), ("dia", 264.85), ("Lima", 266.08), ("ribu", 266.4), ("mAh.", 266.75),
                                ("Hmm", 275.92), ("menarik", 276.06), ("menarik", 276.55), ("menarik.", 277.04)]),
}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    if clip in SKIP:
        continue
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        if clip == "main" and any(a <= w["start"] < b for a, b in REPL):
            continue
        t = FIXAT.get((clip, round(w["start"], 1)), FIX.get(w["text"], w["text"]))
        if not t:
            continue
        out.append(dict(text=t, start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
m = []
for w in out:
    if m and m[-1]["text"] == "Butter" and w["text"].startswith("Bear"):
        m[-1]["text"] = "Butterbear" + w["text"][4:]; m[-1]["end"] = w["end"]; continue
    m.append(w)
out = m
out += [dict(text=t, start=a, end=b, file="main") for ws in REPL.values() for t, a, b in ws]
out.sort(key=lambda w: (w["file"], w["start"]))
out += [dict(text=t, start=a, end=b, file=c) for c, t, a, b in EXTRA]
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
