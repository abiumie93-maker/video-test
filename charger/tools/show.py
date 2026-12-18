"""print a transcript as timed lines: python3 tools/show.py <key> [...]"""
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for k in sys.argv[1:]:
    d = json.load(open(os.path.join(ROOT, "assets", f"tr_{k}.json"))); w = d if isinstance(d, list) else d["words"]
    print("==", k); line = []; t0 = None; prev = None
    for x in w:
        if prev is not None and x["start"] - prev > .6 and line:
            print(f'{t0:6.2f}-{prev:6.2f} ' + ' '.join(line)); line = []; t0 = None
        if t0 is None: t0 = x["start"]
        line.append(x["text"]); prev = x["end"]
        if x["text"][-1:] in ".?!" or len(line) > 16:
            print(f'{t0:6.2f}-{prev:6.2f} ' + ' '.join(line)); line = []; t0 = None
    if line: print(f'{t0:6.2f}-{prev:6.2f} ' + ' '.join(line))
