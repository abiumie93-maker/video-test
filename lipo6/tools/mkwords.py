"""assets/tr_<clip>.json (hyperframes transcribe of the demucs voice, word level) -> transcript.json [{text,start,end,file}]
with spelling fixes (brand names, misheard words)."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {"Coba": "Cuba", "eko": "ekor", "Baikonim.": "beg kuning.", "Bag": "beg", "bad": "beg", "Bay": "beg", "suplimen": "supplement",
       "sublimen": "supplement", "penyarapan": "penyerapan", "liukoside": "leukosit", "lepasi": "Lipo-C", "lepusi": "Lipo-C",
       "liposi": "Lipo-C", "leposomal": "liposomal", "usuh": "usus", "cita": "cipta", "sehat": "sihat", "Narina": "Narinar",
       "mamalaya-mamalaya": "mamalia-mamalia", "mimikin,": "meniru,", "detek": "kesan", "sesemua": "selesema", "secair": "sachet", "Bag": "beg", "lepoci": "Lipo-C", "fahasan": "faham", "dahfakasih": "dah makan", "Bek": "beg", "sehat.": "sihat.",
       "Cdengan": "C dengan", "Tec": "beg", "Kueneng": "kuning", "Kueneng.": "kuning.", "didetek": "dikesan", "Yaitu": "Iaitu",
       "mamalaya-mamalaya": "mamalia-mamalia"}
# (clip, word, source second) -> replacement ("" drops the word)
AT = {("e1107_125353", "Muda", 18.13): "Gula", ("e1107_125353", "semua", 69.91): "semut",
      ("e1107_125353", "Di", 34.14): "Dekat"}
BRAND = {("LiPo", "Kids"): "Lipo-Kids", ("life", "for"): None, ("Life", "for"): None}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    d = json.load(open(f))
    ws = d if isinstance(d, list) else d["words"]
    k = 0
    while k < len(ws):
        w = ws[k]
        t = FIX.get(w["text"], w["text"])
        end = w["end"]
        # "LiPo Kids" / "life for kids" -> one word "Lipo-Kids"
        if w["text"] == "LiPo" and k + 1 < len(ws) and ws[k + 1]["text"].startswith("Kids"):
            t = "Lipo-Kids" + ws[k + 1]["text"][4:]; end = ws[k + 1]["end"]; k += 1
        elif w["text"].lower() == "life" and k + 2 < len(ws) and ws[k + 1]["text"] == "for" and ws[k + 2]["text"].lower().startswith("kids"):
            t = "Lipo-Kids" + ws[k + 2]["text"][4:]; end = ws[k + 2]["end"]; k += 2
        # "lipo C..." / "lipo kids" / "lipo somal" -> Lipo-C / Lipo-Kids / liposomal
        if w["text"].lower() == "lipo" and k + 1 < len(ws):
            nx = ws[k + 1]["text"]
            if nx[:1] == "C":
                t = "Lipo-C" + (" " + nx[1:] if len(nx) > 1 and nx[1].isalpha() else nx[1:]); end = ws[k + 1]["end"]; k += 1
            elif nx.lower().startswith("kids"):
                t = "Lipo-Kids" + nx[4:]; end = ws[k + 1]["end"]; k += 1
            elif nx.lower().startswith("somal"):
                t = "liposomal" + nx[5:]; end = ws[k + 1]["end"]; k += 1
        for (c, wd, s), rep in AT.items():
            if c == clip and wd == w["text"] and abs(w["start"] - s) < .3:
                t = rep
        if len(t) > 1 and t[0] == "C" and t[1].islower() and out and out[-1]["text"].lower() == "vitamin":
            t = "C " + t[1:]                       # whisper glued "vitamin C" to the next word ("Cbadan")
        if t:
            out.append(dict(text=t, start=round(w["start"], 2), end=round(end, 2), file=clip))
        k += 1
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
