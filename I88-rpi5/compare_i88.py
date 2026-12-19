#!/usr/bin/env python3
"""Compare the logs of run/ with the predictions of README.md and with the scratch script of #76 (ref/).

usage: python3 compare_i88.py     (from this folder; exits 1 when a prediction fails)
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
EXACT = {  # mutation: the checks that must fail, and no others (README.md)
    "sigma": {"fns11_3_1_is_sigmabar_grad", "fns11_3_1_paper_solution"},
    "chisign": {"pauli_form_equiv"},
    "conj": {"conjugation_exchanges_blocks"},
    "frame": {"bent_plane_eq21"},
    "conf": {"conformal_law", "chi_expanding"},
    "trk": {"K_is_sym_grad_beta", "chiF_equals_minus_trK"},
    "lower": {"spin_vector_lowering"},
    "norm": {"spin_vector_norm"},
    "boost": {"boost_generator"},
    "tangent": {"bent_plane_frame", "bent_plane_chiF", "bent_plane_eq21"},
}
SCRATCH = {"sigma", "chisign", "conj", "frame", "conf", "trk", "lower"}  # in #76's table


def parse(path):
    txt = (HERE / "run" / path).read_text()
    passed = re.findall(r"^\s+\[PASS\] (\S+?):", txt, re.M)
    failed = re.findall(r"^\s+\[FAIL\] (\S+?):", txt, re.M)
    return passed, failed


bad = []
passed, failed = parse("fns11.log")
rc = (HERE / "run" / "fns11.rc").read_text().strip()
ok = rc == "0" and not failed and len(passed) == 14
print(f"{'ok  ' if ok else 'BAD '} unmutated: exit {rc}, {len(passed)} PASS, {len(failed)} FAIL")
if not ok:
    bad.append("unmutated")
ref = {}
rfile = HERE / "ref" / "ref_controls.log"
if rfile.exists():
    for ln in rfile.read_text().splitlines():
        m = re.match(r"(FIRED|MISSED)\s+--mutate=(\S+)\s+exit (\d+)\s+fails: (.*)", ln)
        if m:
            ref[m.group(2)] = (m.group(1), set() if m.group(4) == "-" else set(m.group(4).split(", ")))
for name, want in EXACT.items():
    passed, failed = parse(f"mut_{name}.log")
    rc = (HERE / "run" / f"mut_{name}.rc").read_text().strip()
    ok = rc == "1" and set(failed) == want and len(passed) + len(failed) == 14
    extra = ""
    if name in SCRATCH:
        same = name in ref and ref[name][1] == set(failed)
        extra = f"; scratch of #76 fails the same set: {same}"
        ok = ok and same
    print(f"{'ok  ' if ok else 'BAD '} --mutate={name}: exit {rc}, fails {sorted(failed)}, predicted {sorted(want)}{extra}")
    if not ok:
        bad.append(name)
print("all predictions met" if not bad else f"NOT MET: {bad}")
sys.exit(1 if bad else 0)
