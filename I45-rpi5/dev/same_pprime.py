import json, math, sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/nathan/Source/negative-mass-i45/notes/ghost_admixture")
import admix
P0 = 0.1850259447470307
base = dict(n=2, dx=4e-4, Lg=0.05, rg=3.0, dg=1.0, disp_tmin=7.0)
recs = [json.loads(l) for l in open("/tmp/claude-1000/s/171777348423/scratchpad/dev/planted_dx4e-4/planted_hyperbola0.05_dx0.0004_none.jsonl") if l.strip()]
ev = [e for e in recs if e.get("kind") == "eval"]
sel = [e for e in ev if 1.3e-6 < math.sqrt(e["p"] ** 2 - 0.05 ** 2) / P0 - 1 < 1.7e-6]
sel.sort(key=lambda e: e["p"])
print(len(sel), "records in the window", flush=True)
for e in sel:
    pp = math.sqrt(e["p"] ** 2 - 0.05 ** 2)
    r0 = admix.run(pp, 0.0, **base)
    print(f"p'/P0-1 {pp/P0-1:+.4e}  B=0.05: status {e['status']} t {e['t']:.6f} peak {e['peak']:.6f} steps {e['nsteps']}"
          f"  | B=0 same p': status {r0['status']} t {r0['t']:.6f} peak {r0['peak']:.6f} steps {r0['nsteps']}", flush=True)
