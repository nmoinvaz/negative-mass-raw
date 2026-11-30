import sys, json, glob, os, time, collections
from fractions import Fraction as Fr
sys.path.insert(0, os.path.expanduser("~/Source/negative-mass-i417/notes/warp"))
_a, sys.argv = sys.argv, [sys.argv[0]]
import conical_params as cp
sys.argv = _a
RAW = os.path.expanduser("~/Source/negative-mass-raw/I183-rpi5")
U = {}
for d in ("dump_run_03a", "dump_run_03b"):
    for f in sorted(glob.glob(f"{RAW}/{d}/*.jsonl")):
        for ln in open(f):
            if not ln.startswith("{"): continue
            r = json.loads(ln)
            if "fi" not in r or "c" not in r: continue
            l = r.get("l", r.get("start_l"))
            cc = r["c"]; key = (r["fi"], tuple(cc) if isinstance(cc, list) else (cc, 0.0))
            U.setdefault(key, set()).add((l, d, os.path.basename(f)[:8]))
print("unique pairs", len(U))
withl = {k: v for k, v in U.items() if any(x[0] for x in v)}
print("with a start", len(withl))
multi = {k: v for k, v in withl.items() if len({x[0] for x in v if x[0]}) > 1}
print("pairs with differing starts across records", len(multi))
for k,v in list(multi.items())[:4]: print(k, sorted(v, key=str))
t = time.time()
cnt = collections.Counter(); out = []
for i, (k, v) in enumerate(sorted(withl.items())):
    f = Fr(k[0]); C = Fr(k[1][0]) + Fr(k[1][1])
    if f == 0: continue
    n = cp.eta_R(-f, -C) if f < 0 else cp.eta_R(f, C)
    if n is None:
        print('NONE', k); continue
    Ls = sorted({x[0] for x in v if x[0]})
    out.append((k[0], k[1][0], n, Ls))
    cnt[(n > 200, n > Ls[0], n > Ls[-1])] += 1
print(time.time() - t, "s")
print(cnt)
json.dump(out, open("/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/48c7af6c-4e65-4808-9a03-3cb19d6dd75b/scratchpad/universe.json", "w"))
