import json, math, sys
D = "/tmp/claude-1000/s/171777348423/scratchpad/dev/planted_dx4e-4/"
def evs(path):
    return [json.loads(l) for l in open(path) if l.strip() and json.loads(l).get("kind") == "eval"]
pts = []
for fn, B in (("planted_B0_dx0.0004_none.jsonl", 0.0), ("planted_hyperbola0.05_dx0.0004_none.jsonl", 0.05)):
    for e in evs(D + fn):
        pp = math.sqrt(e["p"] ** 2 - B ** 2)   # hyperbola eps_G = -1: p'^2 = p^2 - B^2
        pts.append((pp, e["status"], e["B"], e["p"], e["t"], e["peak"], e["nsteps"], e.get("rho_max")))
pts.sort()
coll = lambda s: s in (1, 2)
print("sorted by p' (relative to 0.1850259447470307); collapse = status 1 or 2")
last = None
for pp, st, B, p, t, peak, ns, rho in pts:
    if abs(pp / 0.1850259447470307 - 1) < 3e-5:
        print(f"{(pp/0.1850259447470307-1):+.3e}  B={B:<5} status {st}  t {t:.6f} peak {peak:.6f} steps {ns} rho {rho:.3e}")
# monotone test: any collapse point below a non-collapse point
cl = [x for x in pts if coll(x[1])]; di = [x for x in pts if not coll(x[1])]
print("n collapse", len(cl), "n disperse", len(di))
lowest_c = min(x[0] for x in cl); highest_d = max(x[0] for x in di)
print("lowest collapse p'", lowest_c, "highest disperse p'", highest_d, "inverted" if lowest_c < highest_d else "monotone")
