import json, sys
import os; P = os.environ.get("P", "p7"); c = sys.argv[1]; a = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
T = json.load(open(f"{P}/src/{c}.json"))
print(c, ' '.join(f"{w['w'].strip()}@{w['s']:.2f}" for s in T for w in s['words'] if a <= w['s'] < b))
