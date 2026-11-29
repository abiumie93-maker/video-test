import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import v_videos as TV
R = os.path.dirname(os.path.abspath(__file__))
for k in (sys.argv[1:] or TV.V):
    w = f"{R}/p7/work/{k}"; os.makedirs(w, exist_ok=True)
    json.dump({"src": f"{R}/p7/src", "work": w, "ranges": [list(r) for r in TV.V[k]["ranges"]], "av_shift": TV.SHIFT, "thr": -33}, open(f"{w}/cut.json", "w"), indent=1)
