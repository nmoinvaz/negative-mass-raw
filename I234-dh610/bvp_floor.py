"""A18: the qd BVP star's Z_c, P_c and M under four changed settings, against the declared star.

Every "rel" value is |x / x(decl) - 1|, a relative change; the absolute change of Z_c is printed beside it (Z_c = 1.0196).
D is the largest relative change of Z_c, as A18 defines it.

Run from this folder: ~/Source/negative-mass-venv314/bin/python -I bvp_floor.py
Exit 0 if the reproducibility check holds, 1 if it does not. The B1/B2 verdict is printed, not an exit code.
"""
import json
import sys
from mpmath import mp, mpf

mp.dps = 80
BAR = mpf("4.4e-55")
REPRO = mpf("1e-58")
NAMES = ["decl", "tail100", "tail120", "ntol60", "ptol58"]


def qd(path):
    for line in open(path):
        d = json.loads(line)
        if d.get("cmd") == "qdstar":
            return d["qd"]
    raise SystemExit(f"{path}: no qdstar record")


stars = {n: qd(f"run_06_bvp_{n}.jsonl") for n in NAMES}
stored = qd("run_04_rnorm100.jsonl")
ref = stars["decl"]
rows = []
D = mpf(0)
print(f"{'name':8} {'rel Z_c':>10} {'abs Z_c':>10} {'rel P_c':>10} {'rel M':>10}  converged  nodes steps  fnorm")
for n in NAMES:
    s = stars[n]
    rel = {k: abs(mpf(s[k]) / mpf(ref[k]) - 1) for k in ("zc", "pc", "M")}
    if n != "decl":
        D = max(D, rel["zc"])
    fn = s["fnorm"] if isinstance(s["fnorm"], str) else "/".join(s["fnorm"])
    dz = abs(mpf(s["zc"]) - mpf(ref["zc"]))
    print(f"{n:8} {mp.nstr(rel['zc'], 3):>10} {mp.nstr(dz, 3):>10} {mp.nstr(rel['pc'], 3):>10} {mp.nstr(rel['M'], 3):>10}  "
          f"{str(s['converged']):9}  {s['nodes']:5} {s['steps']:5}  {fn}")
rep = abs(mpf(ref["zc"]) / mpf(stored["zc"]) - 1)
ok = rep <= REPRO
print(f"\nreproducibility: bvp_decl Z_c vs stored run_04_rnorm100 qd.zc: {mp.nstr(rep, 3)} (bar {mp.nstr(REPRO, 2)}) "
      f"{'PASS' if ok else 'FAIL'}")
print(f"D (largest relative change of Z_c) = {mp.nstr(D, 3)} against {mp.nstr(BAR, 2)}: "
      + ("B1, the excess is consistent with a floor of the qd BVP" if D >= BAR
         else "B2, the BVP's Z_c is determined to better than the excess; it stays open"))
EXCESS = mpf("4.4e-54")
print(f"stricter threshold, D >= the excess itself ({mp.nstr(EXCESS, 2)}): {'holds' if D >= EXCESS else 'does not hold'}, "
      f"D / excess = {mp.nstr(D / EXCESS, 2)}")

shot = mpf(json.loads(open("run_04_rnorm100.jsonl").readline())["s3q"]["zc_shot"])
print("\npost hoc (not part of the declared rule): |Z_c(shooting, r_norm 100) / Z_c(star) - 1| for each star")
for n in NAMES:
    print(f"  {n:8} {mp.nstr(abs(shot / mpf(stars[n]['zc']) - 1), 3)}")
sys.exit(0 if ok else 1)
