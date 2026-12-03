#!/usr/bin/env python3
"""The coordinator's cross-machine recheck of #520 (criteria in README.md, declared before any run).

    python3 rc520.py roots [--mutate=offset]
    python3 rc520.py box --star=1.0128|1.0125 [--mutate=expect1]

Env: R520 (a scratch copy of I520-rpi5), CP_SNAP, NR (the review worktree's phase2/nonradial), PY.
"""
import json, os, subprocess, sys

o = dict(a.lstrip("-").split("=", 1) for a in sys.argv[2:] if "=" in a)
cmd, MUT = sys.argv[1], o.get("mutate")
NR, R520 = os.environ["NR"], os.environ["R520"]
STORED = {}
for s in json.load(open(os.path.join(R520, "runs", "refine_track.json")))["stars"]:
    if s.get("ok"):
        STORED[f"{s['alpha']:.4f}"] = complex(*s["s"])

if cmd == "roots":
    sys.path.insert(0, NR)
    argv, sys.argv = sys.argv, sys.argv[:1]
    import compact_polar_branch520_proj               # noqa: F401  (patches the projected ray D in)
    import compact_polar_branch520 as B
    sys.argv = argv
    ok = True
    for al, sign in (("1.0128", 1), ("1.0125", -1)):
        P, st, v = B.T.new_problem("a" + al, 2)
        z, r, last, n = B.T.find_root(P, STORED[al])
        ref = STORED[al] + (1e-8 if MUT == "offset" else 0)
        good = abs(z - ref) <= 1e-9 and (z.real > 0) == (sign > 0)
        ok &= good
        print(f"RC1 {al}: Mac {z.real:+.10e} {z.imag:+.12e}i |D| {r:.1e} ({n} D); stored {ref.real:+.10e} {ref.imag:+.12e}i; "
              f"|diff| {abs(z - ref):.1e}; Re s {'>' if z.real > 0 else '<'} 0: {'PASS' if good else 'FAIL'}", flush=True)
    print(f"RC1: {'PASS' if ok else 'FAIL'}" + (f" (mutation {MUT})" if MUT else ""))
    sys.exit(0 if ok else 1)

if cmd == "box":
    al = o["star"]
    line = next(l for f in os.listdir(os.path.join(R520, "lists")) for l in open(os.path.join(R520, "lists", f))
                if l.startswith(f"q_s1_a{al}_CB|"))
    c = line.split("|", 1)[1].strip().replace("timeout 14400 ", "")
    cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_" + al)
    os.makedirs(cache, exist_ok=True)
    c = c.replace("$PY", os.environ["PY"]).replace("$NR", NR).replace("$R520/cache_ray2", cache)
    print("command:", c, flush=True)
    p = subprocess.run(c, shell=True, capture_output=True, text=True)
    out = p.stdout + p.stderr
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"box_{al}.log"), "w").write(out)
    import re
    w = re.search(r"^RESULT .*winding = ([-+0-9.]+)", out, re.M)
    d = re.search(r"^PLANTED .*difference ([-+0-9.]+)", out, re.M)
    exp = (1 if al == "1.0128" else 0) + (1 if MUT == "expect1" else 0)
    cnt = round(float(w.group(1))) if w else None
    dif = round(float(d.group(1))) if d else None
    good = p.returncode == 0 and cnt == exp and dif == 1
    print(f"RC2 {al}: rc {p.returncode}, count {cnt} (expected {exp}), planted difference {dif} (expected 1): {'PASS' if good else 'FAIL'}"
          + (f" (mutation {MUT})" if MUT else ""))
    sys.exit(0 if good else 1)
