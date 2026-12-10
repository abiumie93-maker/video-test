"""Explainer-format DEMO / template (style of the user's reference clip, see tools/expl.py), built on the EPFR footage.
  python3 tools/gen.py  -> v1   (cutouts are made on the fly by tools/cutout.py; needs mediapipe + libegl1)
  npx hyperframes@0.9.79 render v1 --quality delivery -o renders/work.mp4; python3 tools/mix.py v1 renders/work.mp4 out.mp4
Copy this file for a new video: list the voice segments (pauses/repeats cut), then place
  X.title (mixed serif/sans key line), X.section (1) 2) 3) with blur), X.leak, X.behind (B-roll behind the speaker),
  X.follow (end: comment + FOLLOW @khalidkacak), X.captions(), X.camera().
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import Edit, write_project, ROOT, WORDS
from expl import Expl, r3

E = Edit()
T = "c000133"
X = Expl(E, WORDS, T, text_top=1300)    # his face is big and low in this selfie: text on the chest
X.cap_fix.update({"epidural.": "epidural"})


def seg(name, a, b):
    s = E.say(name, a, b, clip=T)
    E.synced(s)
    return s


# ---------------------------------------------------------------- voice (source seconds of c000133)
hk = seg("hk", 39.86, 41.85)     # "dan korang akan rasa macam kencing dalam seluar"  (hook)
it = seg("it", 0.87, 4.76)       # "Alhamdulillah, saya dah selesai dah operate kaki"
ce = seg("ce", 8.39, 11.06)      # "jadi saya cucuk epidural"
bl = seg("bl", 20.85, 23.09)     # "dia akan cucuk di bahagian belakang"
gb = seg("gb", 24.27, 25.28)     # "macam gambar ni"
dk = seg("dk", 143.54, 147.08)   # "kalau ada apa-apa soalan korang boleh tanya kat bawah okey? doakan saya cepat sihat"
END = E.hold(2.4)
TOTAL = r3(E.t)
w = X.w

# ---------------------------------------------------------------- hook
X.behind(f"assets/footage/clv.mp4", hk["out"], X.end(hk), ms=4.4)        # OT bed + nurse behind him
X.title([[("korang akan rasa", "sr", 92, w(hk, "korang"))],
         [("macam", "sn", 100, w(hk, "macam")), ("kencing", "sn", 100, w(hk, "kencing"))],
         [("dalam seluar?!", "sr gd", 108, w(hk, "dalam"))]], hk["out"], X.end(hk))

# ---------------------------------------------------------------- intro
X.leak(it["out"])
X.behind("assets/footage/c214735.mp4", it["out"] + .1, X.end(it), ms=2.0)   # in bed after, bandaged foot
X.title([[("dah selesai", "sr", 96, w(it, "selesai"))],
         [("operate", "sn", 112, w(it, "operate")), ("kaki", "sn gd", 112, w(it, "kaki"))]], w(it, "selesai"), X.end(it))

# ---------------------------------------------------------------- section 1
X.section(1, [("cucuk epidural", w(ce, "cucuk"))], w(ce, "cucuk") - .35, X.end(ce) + .3, color="rd")
X.behind("assets/img/epidural.jpg", bl["out"], X.end(gb), kind="img", card=True)
X.title([[("macam", "sr", 96, w(gb, "Macam")), ("gambar ni", "sn", 100, w(gb, "gambar"))]], w(gb, "Macam"), X.end(gb))

# ---------------------------------------------------------------- end
X.title([[("ada soalan?", "sr", 96, w(dk, "soalan"))], [("komen", "sn", 110, w(dk, "tanya")),
         ("kat bawah", "sr gd", 100, w(dk, "bawah"))]], w(dk, "soalan"), w(dk, "Doakan"))
X.title([[("doakan saya", "sr", 92, w(dk, "Doakan"))], [("cepat sihat", "sn gd", 112, w(dk, "cepat"))]],
        w(dk, "Doakan"), X.end(dk))
X.follow(END, TOTAL, bg=("assets/footage/clv.mp4", 7.0))   # him on the bed, peace sign

X.captions()
X.camera()
X.fade_out(TOTAL)
X.make_cutouts()
E.music = [(0, .10), (TOTAL - 2.4, .10), (TOTAL - 2.2, .2), (TOTAL - .2, 0)]
proj = os.path.join(ROOT, "v1")
write_project(E, proj, TOTAL, card_lift=False, bg="#000")
p = json.load(open(os.path.join(proj, "edit-plan.json")))
p["music_file"] = "assets/music/inspiration.mp3"
json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
if not os.path.lexists(os.path.join(proj, "assets")):
    os.symlink("../assets", os.path.join(proj, "assets"))
