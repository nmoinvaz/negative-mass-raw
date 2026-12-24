#!/usr/bin/env python3
"""Tables of the gate, the scans and the controls of #233, from the jsonl files of runs 07, 10 and 11 beside it.
Run from this folder: python3 summarize.py > summary.txt"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def lines(name):
    path = os.path.join(HERE, name)
    if not os.path.exists(path):
        return []
    out = []
    for ln in open(path):
        ln = ln.strip()
        if ln.startswith("{"):
            out.append(json.loads(ln))
    return out


def gates(names):
    return {l["alpha_c"]: l for n in names for l in lines(n) if l.get("cmd") == "gate"}


print("declared form of G3 (run_07, D at each star's own r_m, relative difference against 1e-12)")
print("alpha_c  signs_equal  max_rel   G1 fnorm   G2 max rel(omega,N,M)")
for a, g in sorted(gates(["run_07_s1.jsonl", "run_07_s2.jsonl"]).items()):
    g2 = max(g["G2"][k] for k in ("rel_omega", "rel_N", "rel_M"))
    print(f"{a:<8} {str(g['G3']['signs_equal']):<12} {g['G3']['max_rel']:.2e}  {g['G1']['fnorm']:.1e}   {g2:.1e}")

print("\nG3 under A11 and A12 (run_11): (a) signs at each star's own r_m, (b) relative difference at the common r_m")
print("alpha_c  r_m1       r_m2       (a) signs  (b) max_rel  pass   own-r_m max_rel (declared form)")
for a, g in sorted(gates(["run_11_s1.jsonl", "run_11_s2.jsonl"]).items()):
    o = g["G3"]["own_rm"]
    print(f"{a:<8} {o['r_m1']:<10.4f} {o['r_m2']:<10.4f} {str(o['signs_equal']):<10} {g['G3']['max_rel']:<12.2e} {str(g['pass']):<6} {o['max_rel']:.2e}")

print("\nscans of record and second layout (run_11): sign changes of D on the base grid (57 points) and the dense grid (225 points)")
print("alpha_c  layout   r_m         base  dense  roots")
for n in ("run_11_s2.jsonl", "run_11_s1.jsonl"):
    rows = {}
    for l in lines(n):
        if l.get("cmd") == "mroots":
            rows.setdefault((l["alpha_c"], l.get("layout", "record")), {})[l["grid"]] = l
    for (a, lay), d in sorted(rows.items()):
        b, de = d.get("base"), d.get("dense")
        roots = (b["roots"] if b else []) + (de["roots"] if de else [])
        print(f"{a:<8} {lay:<8} {(b or de).get('r_m', float('nan')):<11.4f} {b['sign_changes'] if b else '-':<5} {de['sign_changes'] if de else '-':<6} {roots}")

print("\ncontrols")
for n, what in (("run_07_c2.jsonl", "C2 gate_skew at 3.5: G2 must refuse"), ("run_10_c3.jsonl", "C3 gate_dskew at 4.0: G3 (b) must refuse"), ("run_11_c4.jsonl", "C4 gate_dsign at 4.0: G3 (a) must refuse")):
    for g in gates([n]).values():
        o = g["G3"].get("own_rm") or {}
        print(f"{what}: pass {g['pass']}, G2 pass {g['G2'].get('pass')}, G2 max rel {max(g['G2'][k] for k in ('rel_omega', 'rel_N', 'rel_M')):.1e}, "
              f"G3 (a) signs {o.get('signs_equal')}, G3 (b) max_rel {g['G3']['max_rel']:.2e}")
