"""POV montage — "masuk wad untuk operation sampai discharge" (KPJ Seremban, 9-11 Dis 2026), ~60 s, NO speech.
Brief (2026-12-14): "Buatkan 1 video compile semua keadaan saya kat KPJ Seremban.. dengan music yang sesuai.. buat macam POV,
masuk ward untuk operation sehingga discharge.. jangan isi apa2 suara bercakap.. cuma suasana. Video dalam 1 minit."
Clips in time order (their own file timestamps become the on-screen date/time stamps). Every cut sits on the bar grid of
the ORIGINAL music (tools/music.py 60 5: 84 BPM, soft -> light beat on operation day -> break going into OT -> full
from "selesai operation" to discharge). Sound = music + SFX only (no clip audio: clips have people talking).
  python3 tools/music.py 60 5 && python3 tools/gen_pov.py && NOMUSIC= bash tools/fin.sh pov POV_KPJSeremban
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen
from gen import V, r3, FOOT, ROOT, write_project

BAR = 60 / 84 * 4
CSS = """
  .stamp { position:absolute; left:60px; top:120px; z-index:35; opacity:0; display:flex; align-items:center; gap:14px; padding:10px 24px 12px 18px;
           border-radius:16px; background:rgba(8,10,16,.5); color:#fff; font-family:Montserrat; font-weight:800; font-size:34px; letter-spacing:.04em; }
  .stamp b { width:20px; height:20px; border-radius:50%; background:#FF3B3B; box-shadow:0 0 14px #FF3B3B; }
  .stamp i { font-style:normal; color:#F7C948; }
  #prog { position:absolute; left:0; top:0; height:10px; width:1080px; z-index:36; background:linear-gradient(90deg,#F7C948,#FF8A3D);
          transform-origin:0 50%; box-shadow:0 0 18px rgba(247,201,72,.7); }
  .blk { position:absolute; inset:0; z-index:30; background:#07080c; opacity:0; }
  .blkt { position:absolute; left:0; right:0; top:880px; z-index:31; text-align:center; opacity:0; color:#fff; font-family:'Playfair Display';
          font-style:italic; font-size:76px; }
"""

# (clip, ms, bars, day, time, line1 (serif), line2 (sans), style)
FEED = "transform-origin:0% 30%;"
SCENES = [
    ("c1209_184820", 0.3, 1.5, "HARI 1", "9 DIS &middot; 6:48 PTG", "POV:", "masuk wad untuk operation", ""),
    ("c1209_201111", 30.0, 1, "HARI 1", "9 DIS &middot; 8:11 MLM", "kemas barang", "dulu", ""),
    ("c1209_213734", 8.0, 1, "HARI 1", "9 DIS &middot; 9:37 MLM", "Wad", "ANGGERIK", ""),
    ("c1209_213943", 30.0, 1, "HARI 1", "9 DIS &middot; 9:39 MLM", "malam sebelum", "operation", ""),
    ("c1210_151005", 1.5, 1, "HARI 2", "10 DIS &middot; 3:10 PTG", "hari", "OPERATION", ""),
    ("c1210_151704", 1.0, 1, "HARI 2", "10 DIS &middot; 3:17 PTG", "pakai baju OT,", "relaks dulu", ""),
    ("c1210_153609", 0.5, 1, "HARI 2", "10 DIS &middot; 3:36 PTG", "isteri", "teman sampai OT", ""),
    ("c1210_160428", 17.0, 1.5, "HARI 2", "10 DIS &middot; 4:04 PTG", "bismillah,", "masuk OT", ""),
    ("c1210_160655", 3.0, 1, "HARI 2", "10 DIS &middot; 4:06 PTG", "", "", "filter:saturate(.55) brightness(.85);"),
    (None, 0, 1, "", "", "", "", ""),                                       # black: "beberapa jam kemudian..."
    ("c1210_214735", 0.3, 1, "HARI 2", "10 DIS &middot; 9:47 MLM", "Alhamdulillah,", "SELESAI OPERATION", ""),
    ("c1210_215153", 12.0, 1, "HARI 2", "10 DIS &middot; 9:51 MLM", "rehat", "dulu", "transform-origin:66% 30%;"),
    ("c1210_222513", 66.0, 1.5, "HARI 2", "10 DIS &middot; 10:25 MLM", "isteri", "suapkan makan", FEED),
    ("c1210_222822", 3.6, .5, "HARI 2", "10 DIS &middot; 10:28 MLM", "", "", ""),
    ("c1211_000425", 0.3, 1, "HARI 3", "11 DIS &middot; 12:04 PG", "kaki", "berbalut", ""),
    ("c1211_062056", 1.0, 1, "HARI 3", "11 DIS &middot; 6:20 PG", "pagi", "hari ketiga", ""),
    ("c1211_125309", 1.0, 2, "HARI 3", "11 DIS &middot; 12:53 TGH", "belajar jalan", "bertongkat", ""),
    ("c1211_192843", 90.6, 1, "HARI 3", "11 DIS &middot; 7:28 MLM", "Alhamdulillah,", "DISCHARGE!", ""),
]


def pov():
    v = V("pov", talk=[]); X, E = v.X, v.E
    E.css.append(CSS)
    t = 0.0
    times = []
    for sc in SCENES:
        d = sc[2] * BAR
        times.append((r3(t), r3(t + d)))
        t += d
    end_scenes = t
    E.hold(r3(end_scenes)); E.hold(BAR)          # last bar: follow card
    total = r3(E.t)

    v.H('      <div id="prog"></div>')
    v.A(f'tl.fromTo("#prog", {{scaleX:0}}, {{scaleX:1, duration:{r3(end_scenes)}, ease:"none"}}, 0);')
    v.A(f'tl.to("#prog", {{opacity:0, duration:.3}}, {r3(end_scenes)});')
    prev_day = None
    for k, ((clip, ms, bars, day, when, l1, l2, style), (a, b)) in enumerate(zip(SCENES, times)):
        if clip is None:                         # black interstitial, music break
            v.H(f'      <div id="blk{k}" class="blk"></div><div id="blkt{k}" class="blkt">beberapa jam kemudian&hellip;</div>')
            v.A(f'tl.to("#blk{k}", {{opacity:1, duration:.4}}, {r3(a - .2)}); tl.to("#blk{k}", {{opacity:0, duration:.25}}, {r3(b - .1)});')
            v.A(f'tl.fromTo("#blkt{k}", {{opacity:0, y:20, filter:"blur(8px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:.6}}, {r3(a + .35)});')
            v.A(f'tl.to("#blkt{k}", {{opacity:0, duration:.25}}, {r3(b - .35)});')
            continue
        big = clip in ("c1210_222513", "c1210_215153")
        s0 = {"c1210_215153": 1.5}.get(clip, 1.1)
        v.broll(clip, a, b + (.05 if k + 1 < len(SCENES) else 0), ms=ms, s0=s0 if big else 1.0, push=1.2 if big else 1.09,
                style=style, sfx="whoosh-short" if k % 2 == 0 and k else None)
        if when:
            i = v.uid("st")
            v.H(f'      <div id="{i}" class="stamp"><b></b>{day} <i>&middot;</i> {when}</div>')
            v.A(f'tl.fromTo("#{i}", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.25, ease:"power2.out"}}, {r3(a + .08)});')
            v.A(f'tl.to("#{i}", {{opacity:0, duration:.15}}, {r3(b - .12)});')
            v.A(f'tl.fromTo("#{i} b", {{opacity:1}}, {{opacity:.15, duration:.45, repeat:{int((b - a) / .9)}, yoyo:true, ease:"none"}}, {r3(a)});')
            E.fx("click-soft", a + .1, .25)
        if day and day != prev_day and k:
            X.leak(a - .1)
        prev_day = day or prev_day
        if l1 or l2:
            key = l2.isupper()
            rows = ([(l1, "sr", 88 if len(l1) < 14 else 80, a + .25)] if l1 else [])
            rows2 = [(l2, "sn gd" if key else "sn", (120 if len(l2) < 12 else 96) if key else (100 if len(l2) < 16 else 84 if len(l2) < 20 else 64), a + .55)]
            X.title(gen.T_(rows, rows2) if l1 else gen.T_(rows2), a + .2, b - .05)
    # sound: impact where the music comes back (selesai operation) and on DISCHARGE, riser into both
    t_back, t_dis = times[10][0], times[-1][0]
    E.fx("riser", t_back - 1.6, .35); E.fx("impact-bass-1", t_back + .55, .55)
    E.fx("riser", t_dis - 1.6, .35); E.fx("impact-bass-1", t_dis + .55, .6); E.fx("pop", t_dis + .6, .4)
    X.follow(r3(end_scenes), total, bg=(FOOT + "c1211_192843.mp4", 92.0))
    X.fade_out(total)
    E.music = [(0, .62), (r3(total - .4), .62), (total, 0)]   # music only: steady (the track itself carries the arc)
    proj = os.path.join(ROOT, v.name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/original5.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    print("pov total", total, "scenes end", r3(end_scenes))


if __name__ == "__main__":
    pov()
