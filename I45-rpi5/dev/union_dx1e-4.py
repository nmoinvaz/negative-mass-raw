"""Union of every planted and B = 0 evaluation at dx 1e-4 mapped to the equivalent normal amplitude p', sorted.
    p'^2 = p^2 + eps_G B^2   (hyperbola eps_G = -1, circle eps_G = +1, B = 0 pilot and planted).
Prints the window around p*0 and whether any collapse lies below a dispersal (non-monotone classification)."""
import glob, json, math, os, sys
RAW = os.path.expanduser("~/Source/negative-mass-raw/I45-rpi5")
P0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.18502594103629236
W = float(sys.argv[2]) if len(sys.argv) > 2 else 3e-7
files = [(RAW + "/pilot/pilot_B0_dx1e-4.jsonl", 1.0, "pilot B=0"), (RAW + "/d4/B0_dx1e-4.jsonl", 1.0, "gate B=0")]
for f in sorted(glob.glob(RAW + "/planted/dx1e-4/planted_*_none.jsonl")):
    b = os.path.basename(f)
    files.append((f, -1.0 if "hyperbola" in b else (1.0 if "circle" in b else 1.0), b.replace("planted_", "").replace("_dx0.0001_none.jsonl", "")))
pts, seen = [], set()
for f, eg, tag in files:
    for l in open(f):
        if not l.strip():
            continue
        e = json.loads(l)
        if e.get("kind") != "eval":
            continue
        B = e["B"]
        q = e["p"] ** 2 + eg * B ** 2
        if q <= 0:       # net negative energy: no normal-field equivalent
            continue
        pp = math.sqrt(q)
        key = (round(pp, 17), tag)
        if key in seen:
            continue
        seen.add(key)
        pts.append((pp, e["status"], tag, e["t"], e["peak"], e["nsteps"]))
pts.sort()
coll = lambda s: s in (1, 2)
print(f"p*0 reference {P0!r}; window +-{W:g} relative; collapse = status 1 or 2")
for pp, st, tag, t, peak, ns in pts:
    r = pp / P0 - 1
    if abs(r) < W:
        print(f"{r:+.4e}  {'C' if coll(st) else 'D'} status {st}  {tag:<18} t {t:.6f} peak {peak:.6f} steps {ns}")
cl = [x for x in pts if coll(x[1])]; di = [x for x in pts if not coll(x[1])]
lc = min(cl)[0]; hd = max(di)[0]
print(f"n collapse {len(cl)}  n dispersal {len(di)}  lowest collapse {lc / P0 - 1:+.4e}  highest dispersal {hd / P0 - 1:+.4e}  "
      f"{'INVERTED' if lc < hd else 'monotone'}")
