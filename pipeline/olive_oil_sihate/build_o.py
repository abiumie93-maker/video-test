import json, os, sys
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R); import o_videos as TV
for k in (sys.argv[1:] or TV.V):
    w = f"{R}/p8/work/{k}"; os.makedirs(w, exist_ok=True)
    json.dump({"src": f"{R}/p8/src", "work": w, "ranges": [list(r) for r in TV.V[k]["ranges"]], "av_shift": TV.SHIFT, "thr": -33}, open(f"{w}/cut.json", "w"), indent=1)
