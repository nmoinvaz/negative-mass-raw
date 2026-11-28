#!/usr/bin/env python3
"""ind34: the coordinator's checks of #34 from its raw records (criteria in README.md beside this file).

    python3 ind34.py arith [--mutate=rho-l1]          K1: mu_M, S_M, rho_c, E_5, the bar and R3's verdict against the printed output
    python3 ind34.py cmp NEW.jsonl [--mutate=rec-shift] A2: rerun zeros against run_result.jsonl's M = 3 records, within 1e-12
    python3 ind34.py cmpcheck NEW.jsonl [--mutate=text]  A3: rerun check texts against run_check.jsonl's M = 5 record
    python3 ind34.py report                          R-a, R-b, R-c: reported, not gated

Imports nothing from the repository. Exit 1 when a gated check fails.
"""
import json
import os
import re
import sys

MUT = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.path.dirname(HERE), "I34-mac")
OUT = os.path.expanduser("~/Source/negative-mass-i34/notes/wormhole_next/mu_inf_stokes_output.txt")
RESULTS = []


def check(name, ok, detail):
    RESULTS.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}", flush=True)


def half(s):
    """Half a unit of the last printed digit of s (fixed or e-notation)."""
    mant = s.lstrip("+-").split("e")[0]
    exp = int(s.split("e")[1]) if "e" in s else 0
    dec = len(mant.split(".")[1]) if "." in mant else 0
    return 0.5 * 10.0 ** (exp - dec)


def jl(path):
    return [json.loads(x) for x in open(path) if x.strip()]


def lam(M, which):
    """The K4 zero at lambda = which from run_check.jsonl's text, as printed (7 decimals)."""
    rec = [r for r in jl(os.path.join(RAW, "run_check.jsonl")) if r["M"] == M][0]
    c = [c for c in rec["checks"] if c["tag"].endswith(f"lambda = {which}")][0]
    return float(re.search(r"zero at (-?[0-9.]+)", c["text"]).group(1))


def stats(M):
    pts = [r for r in jl(os.path.join(RAW, "run_result.jsonl")) if r["M"] == M]
    ok = [r for r in pts if abs(r["zeros"]["boost"][0]) <= 1e-4]                  # R0
    z1 = [r["zeros"]["zero1"][0] for r in ok]
    z2 = [r["zeros"]["zero2"][0] for r in ok]
    return dict(n=len(pts), nv=len(ok), mu=sum(z1) / len(z1), S=(max(z1) - min(z1)) / 2, z2=sum(z2) / len(z2), z1=z1, z2s=z2)


def arith():
    s3, s5 = stats(3), stats(5)
    w = 1 if MUT == "rho-l1" else 2
    rho = abs(lam(3, w) - w) / abs(lam(5, w) - w)
    E5 = abs(s5["mu"] - s3["mu"]) / (rho - 1)
    bar = E5 + s5["S"]
    verdict = "consistent with -1" if abs(s5["mu"] + 1) <= bar else "excludes -1"
    txt = open(OUT).read()
    m3 = re.search(r"M 3: mu_M = (\S+)\s+integration half range S_M (\S+)", txt).groups()
    m5 = re.search(r"M 5: mu_M = (\S+)\s+integration half range S_M (\S+)\s+\|mu_M \+ 1\| = (\S+)\s+mu_M - mu_\(M-2\) = (\S+)\s+rho_c = (\S+)\s+E_M = (\S+)", txt).groups()
    z2 = re.findall(r"M (\d): \d of \d grid points valid; zero1 mean \S+, half range \S+; zero2 mean (\S+)", txt)
    fin = re.search(r"mu_inf = (\S+) \+- (\S+) .*: (consistent with -1|excludes -1)", txt).groups()
    pairs = [("mu_3", s3["mu"], m3[0]), ("S_3", s3["S"], m3[1]), ("mu_5", s5["mu"], m5[0]), ("S_5", s5["S"], m5[1]),
             ("|mu_5 + 1|", abs(s5["mu"] + 1), m5[2]), ("mu_5 - mu_3", s5["mu"] - s3["mu"], m5[3]), ("rho_c", rho, m5[4]),
             ("E_5", E5, m5[5]), ("zero2 M3", s3["z2"], dict(z2)["3"]), ("zero2 M5", s5["z2"], dict(z2)["5"]),
             ("mu_inf", s5["mu"], fin[0]), ("bar", bar, fin[1])]
    ok = True
    for name, v, p in pairs:
        good = abs(v - float(p)) <= half(p)
        ok &= good
        print(f"  {name}: {v:.10g} against printed {p} {'ok' if good else 'OFF'}")
    ok &= verdict == fin[2] and s3["nv"] == s3["n"] == 6 and s5["nv"] == s5["n"] == 6
    print(f"  verdict: {verdict} against printed '{fin[2]}'; valid points {s3['nv']} of {s3['n']} (M 3), {s5['nv']} of {s5['n']} (M 5)")
    check("K1", ok, "mu_M, S_M, zero2, rho_c, E_5, bar and verdict from the records equal the printed output")


def cmp(new):
    old = {(r["r1"], r["rtol"]): r["zeros"] for r in jl(os.path.join(RAW, "run_result.jsonl")) if r["M"] == 3}
    if MUT == "rec-shift":
        k0 = sorted(old)[0]
        old[k0] = dict(old[k0], zero1=[old[k0]["zero1"][0] + 1e-11])
    nw = {(r["r1"], r["rtol"]): r["zeros"] for r in jl(new) if r["M"] == 3}
    worst, n = 0.0, 0
    for k in sorted(old):
        for z in ("zero1", "zero2", "boost"):
            d = abs(nw[k][z][0] - old[k][z][0])
            worst = max(worst, d)
            n += 1
            print(f"  r1 {k[0]} rtol {k[1]:g} {z}: rerun {nw[k][z][0]:.16g}, record {old[k][z][0]:.16g}, difference {d:.1e}")
    check("A2", len(nw) == len(old) == 6 and worst <= 1e-12, f"{n} zeros at {len(nw)} grid points, largest difference {worst:.1e} (bar 1e-12)")


def cmpcheck(new):
    old = [r for r in jl(os.path.join(RAW, "run_check.jsonl")) if r["M"] == 5][0]["checks"]
    if MUT == "text":
        old = [dict(old[0], text=old[0]["text"] + " ")] + old[1:]
    nw = [r for r in jl(new) if r["M"] == 5][-1]["checks"]
    same = [(a["tag"] == b["tag"] and a["ok"] == b["ok"] and a["text"] == b["text"]) for a, b in zip(old, nw)]
    for a, b, s in zip(old, nw, same):
        print(f"  {'same' if s else 'DIFF'} {a['tag']}: {b['text']}" + ("" if s else f"  (record: {a['text']})"))
    check("A3", len(old) == len(nw) and all(same) and all(c["ok"] for c in nw), f"{sum(same)} of {len(old)} check lines equal, all pass {all(c['ok'] for c in nw)}")


def report():
    s3, s5 = stats(3), stats(5)
    print("R-a: signs of the M = 3 and M = 5 errors")
    for w in (0, 1, 2):
        e3, e5 = lam(3, w) - w, lam(5, w) - w
        print(f"  lambda = {w}: M 3 {e3:+.1e}, M 5 {e5:+.1e}")
    print(f"  zero2 about -2: M 3 {s3['z2'] + 2:+.3e}, M 5 {s5['z2'] + 2:+.3e}, ratio {abs(s3['z2'] + 2) / abs(s5['z2'] + 2):.1f}")
    print(f"  zero1 about -1: M 3 {s3['mu'] + 1:+.3e}, M 5 {s5['mu'] + 1:+.3e}")
    print("R-b: two readings of two terms")
    rho2 = abs(lam(3, 2) - 2) / abs(lam(5, 2) - 2)
    rz = abs(s3["z2"] + 2) / abs(s5["z2"] + 2)
    d = s5["mu"] - s3["mu"]
    for name, r in (("rho_c (lambda = 2)", rho2), ("zero2's ratio", rz)):
        mono = s5["mu"] + d / (r - 1)
        e3 = -d / (1 + 1 / r)                                  # alternating: mu_3 = mu + e3, mu_5 = mu - e3 / r
        alt = s3["mu"] - e3
        print(f"  {name} {r:.2f}: monotone mu_inf {mono:.5f} (|+1| {abs(mono + 1):.1e}), alternating {alt:.5f} (|+1| {abs(alt + 1):.1e})")
    print("R-c: the finite-D fits of ghost_mu_table.log (quoted)")
    log = os.path.expanduser("~/Source/negative-mass/notes/wormhole_next/ghost_mu_table.log")
    fits = [float(x) for x in re.findall(r"mu_inf = (-?[0-9.]+)", open(log).read())]
    print(f"  {len(fits)} fits: {', '.join(f'{f:.4f}' for f in fits)}; range [{min(fits):.4f}, {max(fits):.4f}]; mu_5 = {s5['mu']:.4f} "
          f"{'inside' if min(fits) <= s5['mu'] <= max(fits) else 'outside'}")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    args = [a for a in sys.argv[2:] if not a.startswith("--")]
    if cmd == "arith":
        arith()
    elif cmd == "cmp":
        cmp(args[0])
    elif cmd == "cmpcheck":
        cmpcheck(args[0])
    elif cmd == "report":
        report()
        return
    else:
        raise SystemExit(__doc__)
    bad = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS)} criteria, {len(RESULTS) - len(bad)} pass; failed: {bad}; mutation {MUT}", flush=True)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
