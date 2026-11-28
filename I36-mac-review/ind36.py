#!/usr/bin/env python3
"""ind36: own parse of #36's control and count logs (criteria in README.md beside this file).

    python3 ind36.py ctl|counts [--mutate=refD4|noplant]

Imports nothing from the repository. Exit 1 when a check fails.
"""
import json
import os
import re
import sys

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "I36-mac")
REFS = os.path.expanduser("~/Source/negative-mass/notes/wormhole_next/ghost_mu.jsonl")
STATES = {4: "lowDn_D4.0000", 5: "down_D5.0000", 6: "down_D6.0000"}
NOTE = {4: ("+2.6e-10", "-6.2e-10", "-5.9e-10"), 5: ("+2.9e-9", "+2.9e-9", "+2.8e-9"), 6: ("-1.5e-7", "-1.6e-7", "-1.6e-7")}
RESULTS = []


def check(name, ok, detail):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


def half(s):
    mant, exp = s.lstrip("+-").split("e")
    return 0.5 * 10.0 ** (int(exp) - (len(mant.split(".")[1]) if "." in mant else 0))


def ref(D):
    for ln in open(REFS):
        r = json.loads(ln)
        if r["state"].startswith(STATES[D]) and r.get("mode") == 1 and r.get("plant") is None and r["M"] == (64 if D == 4 else 48):
            return r["zeros"][-1]["mu"] if D != 4 else [z["mu"] for z in r["zeros"] if -0.4 < z["mu"] < -0.3][0]
    raise SystemExit(f"no reference for D = {D}")


cmd = sys.argv[1]
if cmd == "ctl":
    ok, verdict = True, {}
    for D in (4, 5, 6):
        mu = ref(4 if (MUT == "refD4" and D == 5) else D)
        z = [float(re.search(r"^zero (\S+)", open(os.path.join(RAW, "logs", f"ctl_D{D}_xm{xm}.log")).read(), re.M).group(1)) for xm in ("0.45", "0.5", "0.55")]
        d = [x - mu for x in z]
        good = all(abs(a - float(b)) <= half(b) for a, b in zip(d, NOTE[D]))
        E = max(max(abs(x) for x in d), max(z) - min(z))
        verdict[D] = E <= 1e-9
        ok &= good
        print(f"  D = {D}: reference {mu:.12f}; zeros {', '.join(f'{x:.12f}' for x in z)}; differences {', '.join(f'{x:+.1e}' for x in d)} (note {', '.join(NOTE[D])}) {'ok' if good else 'OFF'}; E(D) {E:.1e}: {'met' if verdict[D] else 'not met'}")
    check("K1", ok and verdict == {4: True, 5: False, 6: False}, f"differences as the note prints them; control met at {[D for D, v in verdict.items() if v]} (note: D = 4 only)")
elif cmd == "counts":
    def cnt(name):
        t = open(os.path.join(RAW, "counts", name + ".log")).read()
        return int(re.findall(r"box B0 .*?winding of det M (-?\d+)", t)[-1])
    pl = "plant-0.15+0.5j"
    want = {}
    for D in (4, 5, 6):
        want[f"cnt_D{D}_l0_kf21"] = 2
        for l in (1, 2):
            want[f"cnt_D{D}_l{l}_kf21"] = 0
            want[f"cnt_D{D}_l{l}_kf21_{pl}"] = 0 if MUT == "noplant" else 2
            want[f"cnt_D{D}_l{l}_kf41"] = (2 if l == 1 else 4) if D == 4 else 0
    for l in (1, 2):
        want[f"cntA3_D4_l{l}_kfnone"] = 0
        want[f"cntA3_D4_l{l}_kfnone_{pl}"] = 0 if MUT == "noplant" else 2
    got = {k: cnt(k) for k in want}
    bad = [k for k in want if got[k] != want[k]]
    for k in want:
        print(f"  {k}: {got[k]} (expected {want[k]}){'' if got[k] == want[k] else ' OFF'}")
    check("K2", not bad, f"{len(want) - len(bad)} of {len(want)} counts as the note's table; off: {bad}")
bad = [n for n, ok in RESULTS if not ok]
print(f"\n{len(RESULTS)} criteria, {len(RESULTS) - len(bad)} pass; failed: {bad}; mutation {MUT}", flush=True)
sys.exit(1 if bad else 0)
