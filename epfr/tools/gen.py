"""Pengalaman operasi Endoscopic Plantar Fascia Release (EPFR) + Calcaneal Spur Excision di KPJ Seremban (bius epidural).
Personal story, 1:30, fast-cut look (pika/tools/fastcut.py + pbfx), b-roll photos/videos on what is being said.
  python3 tools/mktranscript.py && python3 tools/gen.py   -> v1
Talk: c000133 (selfie in the ward, 2:30). B-roll: clv (CapCut "Operation Day" edit: title, OT gown, nurse, bed, wife, box),
c184820 (wristband/branula, room pan, window, selfie), c214735 (in bed after op, bandaged foot), c222822 (wife + food box),
chn (wife feeding him), assets/img/epidural.jpg ("macam gambar ni"), assets/img/bilik.jpg (KPJ room).
Not a promo: no beg kuning; end = "doakan saya cepat sihat" + follow @khalidkacak. Soft CC0 music bed under the voice."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut, r3
from pbfx import PB

E = Edit()
F = FastCut(E, WORDS)
P = PB(F)
w, end = F.w, F.end
T = "c000133"
HANDLE = "@khalidkacak"
FT = lambda c: f"assets/footage/{c}.mp4"
F.cap_fix.update({"GA": "GA", "Tramal": "TRAMAL", "KPJ": "KPJ", "epidural.": "EPIDURAL", "epidural": "EPIDURAL"})

E.css.append("""
  .follow { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:1330px; display:flex; align-items:center; gap:20px;
            padding:14px 16px 14px 14px; border-radius:999px; background:rgba(15,15,18,.62); backdrop-filter:blur(12px);
            border:2px solid rgba(255,255,255,.35); box-shadow:0 14px 34px rgba(0,0,0,.45); opacity:0; z-index:19; }
  .follow .av { width:96px; height:96px; border-radius:50%; background:linear-gradient(135deg,#25F4EE,#FE2C55); display:flex; align-items:center;
                justify-content:center; font-family:'Archivo Black'; font-size:52px; color:#fff; border:3px solid #fff; }
  .follow .nm { font-family:Montserrat; font-weight:800; font-size:46px; color:#fff; }
  .follow .nm small { display:block; font-weight:600; font-size:26px; color:#d8dbe0; letter-spacing:.04em; }
  .follow .bt { margin-left:6px; padding:14px 28px 16px; border-radius:16px; background:#FE2C55; color:#fff; font-family:'Archivo Black'; font-size:40px; }
  .shade { position:absolute; inset:0; background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.6)); opacity:0; z-index:9; }
  .flow { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; top:300px; display:flex; align-items:center; gap:12px; z-index:16; }
  .flow .st { opacity:0; padding:14px 26px 16px; border-radius:24px; font-family:'Archivo Black'; font-size:46px; color:#fff;
              box-shadow:0 12px 30px rgba(0,0,0,.45); text-align:center; line-height:1; }
  .flow .st small { display:block; font-family:Montserrat; font-weight:800; font-size:22px; letter-spacing:.12em; opacity:.9; margin-top:6px; }
  .flow .ar { opacity:0; font-family:'Archivo Black'; font-size:44px; color:#fff; text-shadow:0 4px 12px rgba(0,0,0,.7); }
  .vsc { position:absolute; top:300px; width:440px; padding:24px 18px 26px; border-radius:36px; background:rgba(12,14,20,.78); backdrop-filter:blur(14px);
         border:4px solid #3DDC84; box-shadow:0 0 30px rgba(61,220,132,.5), 0 20px 40px rgba(0,0,0,.45); color:#fff; text-align:center; opacity:0; z-index:16; }
  .vsc.bad { border-color:#FF3B3B; box-shadow:0 0 34px rgba(255,59,59,.6), 0 20px 40px rgba(0,0,0,.45); }
  .vsc .hd { font-family:'Archivo Black'; font-size:52px; color:#3DDC84; }
  .vsc.bad .hd { color:#FF5A5A; }
  .vsc .sb { font-family:Montserrat; font-weight:700; font-size:26px; color:#cfd4dc; margin-top:4px; }
  .vsc .v { font-family:Montserrat; font-weight:900; font-size:38px; margin-top:16px; line-height:1.15; }
""")


# ------------------------------------------------------------------ edit helpers
def seg(name, a, b, sync=True):
    s = E.say(name, a, b, clip=T)
    if sync:
        E.synced(s)
    return s


def cover(s, ins):
    """Talk segment (sync=False) with b-roll inserts ins = [(src_a, src_b, clip_or_img, media_start)]; talk footage elsewhere."""
    t = s["src_in"]
    for a, b, clip, ms in sorted(ins):
        if a > t + .05:
            E.synced(s, a=t, b=a)
        if clip.endswith(".jpg"):
            E.shot(E.o(a, s["name"]), b - a, clip, 0, kind="img")
        else:
            E.shot(E.o(a, s["name"]), b - a, FT(clip), ms)
        F.no_reframe_win.append((E.o(a, s["name"]), E.o(b, s["name"])))
        t = b
    if t < s["src_out"] - .05:
        E.synced(s, a=t)


F.no_reframe_win = []


def flow(items, times, t1):
    """Row of state pills (e.g. SEJUK -> PANAS -> KEBAS), each popping on its word."""
    i_ = F.uid("fw")
    parts = []
    for k, (big, small, col) in enumerate(items):
        if k:
            parts.append(f'<div id="{i_}a{k}" class="ar">&#10140;</div>')
        parts.append(f'<div id="{i_}s{k}" class="st" style="background:{col}">{big}<small>{small}</small></div>')
    E.html.append(f'      <div id="{i_}" class="flow">{"".join(parts)}</div>')
    for k, t in enumerate(times):
        if k:
            E.add(f'tl.to("#{i_}a{k}", {{opacity:1, duration:.12}}, {r3(t - .05)});')
        E.add(f'tl.fromTo("#{i_}s{k}", {{opacity:0, scale:1.5, y:20}}, {{opacity:1, scale:1, y:0, duration:.28, ease:"back.out(2)"}}, {r3(t)});')
        E.fx("pop", t + .03, .45)
    E.add(f'tl.to("#{i_}", {{opacity:0, duration:.2}}, {r3(t1)});')


def vscard(cls, head, sub, val, left, t0, t1):
    i_ = F.uid("vc")
    E.html.append(f'      <div id="{i_}" class="vsc {cls}" style="left:{left}px"><div class="hd">{head}</div><div class="sb">{sub}</div><div class="v">{val}</div></div>')
    E.add(f'tl.fromTo("#{i_}", {{opacity:0, y:60, scale:.85}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(1.8)"}}, {r3(t0)});')
    E.add(f'tl.to("#{i_}", {{opacity:0, y:-30, duration:.2}}, {r3(t1)});')
    E.fx("pop", t0 + .05, .5)


# ------------------------------------------------------------------ the edit (source seconds of c000133; every join checked by re-transcribing)
hk = seg("hk", 39.86, 41.85)                 # (dan) korang akan rasa macam kencing dalam seluar  -> hook
it = seg("it", 0.87, 4.76, sync=False)       # Alhamdulillah saya dah selesai dah operate kaki.   ("tadi malam selesailah" cut)
cover(it, [(0.87, 2.87, "clv", 0.0), (2.87, 4.76, "clv", 2.9)])
ce = seg("ce", 8.39, 11.06)                  # Jadi saya cucuk epidural.
pg = seg("pg", 11.27, 14.19)                 # So pengalaman cucuk epidural buat pertama kali  ("untuk korang yang mungkin nak tahu ... nanti" cut)
bl = seg("bl", 19.23, 23.09)                 # Jadi apa yang korang akan rasa, dia akan cucuk dekat bahagian belakang  (repeat "dekat bahagian belakang" cut)
gb = seg("gb", 24.27, 25.28)                 # Macam gambar ni.
ub = seg("ub", 28.39, 35.12)                 # Bila doktor masukkan ubat itu, dia akan rasa macam... ada air yang lalu daripada punggung sampai hujung jari.
sj = seg("sj", 43.94, 45.55)                 # Dia akan lalu sejuk  ("selepas satu minit je tu kut lebih kurang lah" cut)
pn = seg("pn", 48.41, 49.52)                 # Dia akan rasa panas.
kb = seg("kb", 51.72, 54.97, sync=False)     # dia akan rasa kebas-kebas, semut-semut.  (stutter "dia akan rasa" before it cut)
cover(kb, [(51.72, 54.97, "c214735", 2.0)])
sd = seg("sd", 86.61, 91.66, sync=False)     # Cuma bagusnya doktor bius saya tadi ni, dia bagi juga ubat untuk sedation.
cover(sd, [(86.61, 88.40, "clv", 4.35)])
gg = seg("gg", 92.66, 94.66)                 # sebab dalam tu terlalu sejuk dan menggigil
ts = seg("ts", 95.92, 96.90)                 # terus tak sedar lah.
jm = seg("jm", 54.97, 60.24)                 # So sekarang ni saya cucuk tu lebih kurang dah pukul 6 petang tadi. Sekarang ni dah pukul 11 malam,
gk = seg("gk", 62.57, 64.25, sync=False)     # tapi kaki saya dah start boleh gerak sikit.
cover(gk, [(62.57, 64.25, "c214735", 6.0)])
sb = seg("sb", 68.33, 73.06)                 # bila saya dah lepas operasi, pukul 10 lebih saja tu saya dah start rasa sakit belakang.
tr = seg("tr", 73.26, 77.41, sync=False)     # Jadi doktor dah order dan jururawat dah tolong cucukkan Tramal dekat saya.
cover(tr, [(74.65, 77.41, "c184820", 0.0)])
kr = seg("kr", 78.34, 79.95)                 # Sekarang ni sakit tu dah kurang balik.
mk = seg("mk", 99.15, 104.71)                # Bagusnya yang epidural ni adalah, lepas dia operasi, korang boleh terus makan.
p15 = seg("p15", 106.62, 109.04)             # saya dah puasa lebih kurang 15 jam.  ("Sebab korang dah puasa lama kan? Macam saya," cut)
ga = seg("ga", 110.06, 112.83)               # Kalau saya ambil GA yang full bius tu,  ("yang tak sedar tu" cut)
g6 = seg("g6", 113.80, 115.43)               # dia akan puasa lagi 6 jam.  ("lepas operation" cut)
p24 = seg("p24", 116.72, 119.60)             # Mungkin kena puasa lebih kurang 24 jam baru boleh makan.
wf = seg("wf", 120.46, 125.89, sync=False)   # Wife saya dah belikan saya makanan dan dah makan, wife saya tolong suapkan. Terima kasih sayang.
cover(wf, [(120.46, 123.15, "c222822", 0.3), (123.15, 125.89, "chn", 0.8)])
kp = seg("kp", 133.10, 142.11, sync=False)   # Yang saya buat operasi ni dekat KPJ Seremban. Doktornya baik, nursenya baik, fasiliti bagus. Alhamdulillah ... berpuas hati.
cover(kp, [(133.10, 135.95, "assets/img/bilik.jpg", 0), (136.75, 138.20, "clv", 5.5), (138.20, 139.95, "c184820", 3.2)])
dk = seg("dk", 143.54, 147.08)               # Kalau ada apa soalan korang boleh tanya kat bawah okey? Doakan saya cepat sihat.
HOLD = 2.25
t_end = E.t
E.hold(HOLD)
TOTAL = round(E.t, 3)
E.shot(t_end, HOLD, FT("c214735"), 0.6)       # peace sign in bed after the op

# ------------------------------------------------------------------ graphics
# hook
P.flash(.03, "255,200,60", .6)
F.wbox("PENGALAMAN CUCUK <b>EPIDURAL</b> &#128137;", 0, end(hk) - .05, top=170, size=50, sfx=None, instant=True)
F.chrome("RASA MACAM KENCING<br>DALAM SELUAR?!", .25, end(hk) - .05, top=290, size=86, tone="hot")
# intro (clv title card already carries "Operation Day / EPFR + Calcaneal Spur Excision" at the top)
F.chrome("SELESAI!", w(it, "selesai"), end(it) - .05, top=1080, size=140, tone="green")
F.ftag("&#129462;", "OPERATE KAKI", w(it, "operate"), end(it) - .05, 40, 1250)
# epidural
F.wbox("BIUS: <b>EPIDURAL</b> &#128137;", ce["out"], end(ce) - .05, top=200, size=58, cls="yel")
F.chrome("EPIDURAL", w(ce, "cucuk"), end(ce) - .05, top=300, size=150)
F.wbox("PENGALAMAN PERTAMA &#128556;", w(pg, "pengalaman"), end(pg) - .05, top=200, size=56)
F.wbox("APA YANG KORANG RASA? &#129300;", bl["out"], w(bl, "cucuk", 21.7) - .05, top=200, size=54, cls="yel")
F.icard("assets/img/epidural.jpg", w(bl, "cucuk", 21.7), end(gb) - .05, top=330, size=920)
F.ftag("&#128205;", "CUCUK DI BAHAGIAN BELAKANG", w(bl, "cucuk", 21.7) + .2, end(gb) - .05, 30, 1300)
F.ftag("&#128138;", "DOKTOR MASUKKAN UBAT", ub["out"], w(ub, "rasa") - .05, 40, 1180)
F.wbox("RASA MACAM AIR LALU &#128167;", w(ub, "air"), end(ub) - .05, top=200, size=56)
F.chips([("&#127825;", "PUNGGUNG", "#2347FF"), ("&#10140;", "", "rgba(0,0,0,0)"), ("&#9995;", "HUJUNG JARI", "#22B565")],
        w(ub, "punggung"), end(ub) - .05, top=330, gap=.35)
flow([("SEJUK", "&#10052;&#65039;", "#1E9BFF"), ("PANAS", "&#128293;", "#E5383B"), ("KEBAS", "&#128028; semut-semut", "#8A4DFF")],
     [w(sj, "sejuk"), w(pn, "panas"), w(kb, "kebas")], end(kb) - .05)
# sedation
F.ftag("&#129489;&#8205;&#9877;&#65039;", "DOKTOR BIUS", w(sd, "doktor"), w(sd, "ubat") - .05, 40, 1180)
F.wbox("+ UBAT SEDATION &#128164;", w(sd, "ubat"), end(sd) - .05, top=200, size=58, cls="yel")
F.ftag("&#129398;", "SEJUK &amp; MENGGIGIL", w(gg, "sejuk"), end(gg) - .05, 40, 1180)
F.chrome("TERUS TAK<br>SEDAR!", ts["out"], end(ts) - .02, top=300, size=120)
# timeline after the op
F.chips([("6:00", "PETANG &middot; CUCUK", "#2347FF")], w(jm, "pukul", 57.3), w(jm, "Sekarang", 58.9) - .05, top=330)
F.chips([("6:00", "PETANG", "#2347FF"), ("11:00", "MALAM", "#111")], w(jm, "Sekarang", 58.9), end(jm) - .05, top=330, gap=.3)
F.wbox("KAKI DAH BOLEH GERAK SIKIT &#129462;", gk["out"], end(gk) - .05, top=200, size=52, cls="yel")
F.ftag("&#128336;", "PUKUL 10 LEBIH", w(sb, "pukul"), w(sb, "sakit") - .05, 40, 1180)
F.chrome("SAKIT<br>BELAKANG!", w(sb, "sakit"), end(sb) - .05, top=300, size=130, tone="hot")
F.ftag("&#129489;&#8205;&#9877;&#65039;", "DOKTOR ORDER", tr["out"], w(tr, "jururawat") - .05, 40, 1180)
F.wbox("NURSE CUCUK <b>TRAMAL</b> &#128137;", w(tr, "jururawat"), end(tr) - .05, top=200, size=56)
F.ftag("&#10003;", "SAKIT DAH KURANG", kr["out"], end(kr) - .05, 40, 1180, cls="good")
# eating: epidural vs GA
F.wbox("BAGUSNYA EPIDURAL &#128077;", mk["out"], w(mk, "terus") - .05, top=200, size=56, cls="yel")
F.chrome("TERUS BOLEH<br>MAKAN!", w(mk, "terus"), end(mk) - .05, top=300, size=120, tone="green")
P.bigc("15 JAM", "DAH PUASA", w(p15, "15"), end(p15) - .05, top=330, size=200)
vscard("", "EPIDURAL", "sedar masa operasi", "&#10003; Lepas operasi<br>terus makan", 60, ga["out"], w(p24, "24") - .05)
vscard("bad", "GA", "full bius, tak sedar", "&#10007; Puasa lagi<br>6 jam", 580, w(ga, "GA"), w(p24, "24") - .05)
F.chrome("24 JAM<br>PUASA?!", w(p24, "24"), end(p24) - .05, top=300, size=130, tone="hot")
# wife
F.wbox("WIFE BELIKAN MAKANAN &#127857;", wf["out"], w(wf, "suapkan") - .6, top=200, size=54)
F.wbox("SIAP SUAPKAN &#129392;", w(wf, "suapkan") - .4, w(wf, "Terima") - .05, top=200, size=56, cls="yel")
F.chrome("TERIMA KASIH<br>SAYANG", w(wf, "Terima"), end(wf) - .05, top=300, size=110, tone="hot")
# KPJ Seremban
F.wbox("&#127973; KPJ SEREMBAN", kp["out"] + .05, end(kp) - .05, top=200, size=60, cls="yel")
F.ftag("&#129462;", "EPFR + CALCANEAL SPUR EXCISION", w(kp, "operasi"), w(kp, "Doktornya") - .05, 20, 1180)
F.checklist("PENGALAMAN SAYA", [("Doktor baik", w(kp, "Doktornya")), ("Nurse baik", w(kp, "nursenya")), ("Fasiliti bagus", w(kp, "fasiliti"))],
            w(kp, "Doktornya") - .1, w(kp, "berpuas") - .35, top=330)
F.chrome("PUAS HATI!", w(kp, "berpuas") - .3, end(kp) - .05, top=330, size=140, tone="green")
# ending
F.wbox("ADA SOALAN? KOMEN &#128071;", dk["out"], w(dk, "Doakan") - .05, top=200, size=56, cls="yel")
F.no_caption.add("zz")
E.html.append('      <div id="shade" class="shade"></div>')
E.add(f'tl.to("#shade", {{opacity:1, duration:.4}}, {r3(w(dk, "Doakan"))});')
F.chrome("DOAKAN SAYA<br>CEPAT SIHAT", w(dk, "Doakan"), TOTAL - .45, top=420, size=104, tone="green")
E.html.append(f'''      <div id="follow" class="follow"><div class="av">K</div><div class="nm"><small>FOLLOW UNTUK UPDATE RECOVERY</small>{HANDLE}</div>
        <div class="bt">+ FOLLOW</div></div>''')
tf = t_end + .1
E.add(f'tl.fromTo("#follow", {{opacity:0, y:40, scale:.9}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(2)"}}, {r3(tf)});')
E.add(f'tl.to("#follow .bt", {{scale:1.08, duration:.3, yoyo:true, repeat:{max(int((TOTAL - tf - .9) / .3), 1)}, ease:"sine.inOut"}}, {r3(tf + .5)});')
E.fx("pop", tf + .05, .5)
F.fade_out(TOTAL)

for wd in [(ce, "epidural"), (ub, "punggung"), (pn, "panas"), (ts, "sedar"), (sb, "sakit"), (mk, "makan"), (p24, "24"), (kp, "KPJ")]:
    F.punch(w(*wd))
F.punch(.08, 1.25)

F.captions()
F.camera()
# no hard re-frames on b-roll inserts (keep the slow push the shot already has)
E.zoom = [z for z in E.zoom if not (z[1] == "set" and any(a + .05 < z[0] < b - .05 for a, b in F.no_reframe_win))]
F.finish(os.path.join(ROOT, "v1"), TOTAL, write_project)
p = os.path.join(ROOT, "v1", "edit-plan.json")
plan = json.load(open(p))
plan["music_file"] = "assets/music/inspiration.mp3"           # CC0 (FreePD), soft bed under the voice
plan["music"] = [[0, .10], [round(TOTAL - 2.4, 2), .10], [round(TOTAL - 2.2, 2), .22], [round(TOTAL - .2, 2), 0]]
json.dump(plan, open(p, "w"), indent=1)
print("TOTAL", TOTAL, "voice end", t_end)
