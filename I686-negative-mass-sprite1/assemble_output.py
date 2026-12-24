# builds the "#686" section of taylor_drift_output.txt from the logs in this folder: python3 assemble_output.py > section.txt
import glob, json, os
R = os.path.dirname(os.path.abspath(__file__))
print("# #686: A_6 at (l, gamma) = (6, 1000) and the exponent of the floor between 1000 and 12000")
print("# `python taylor_drift.py a6-check --dir=<raw>/jsonl --dir271=<I271 raw>/jsonl --repro=<raw>/repro --s5b=<raw>/s5b --s12=<raw>/s12 --steps=... --jtable6=...` (final_checks.sh), run 2026-12-24 on the sprite negative-mass-sprite1;")
print("# raw folder negative-mass-raw/I686-negative-mass-sprite1 (README first). The design (predictions) was saved 14:21 UTC, before the first run at (6, 1000); amendments A1 to A4 follow it in the note.")
print("# The data of record: 8 realizations of (6, 1000) base and phi; S5 (5, 1000, phi) 8; S5b (5, 1000, base) e = 8 .. 23; S12 (6, 12000, base) 8 on this machine; the controls' (5, 1000, base) e = 0 .. 7 here.")
print("## the cause of C6_REPRO's failure (A2): D of (5, 1000, base, e = 0) by BLAS kernel, same job (repro_dx/, repro/, #271's record)")
def d(path):
    o = json.loads(open(path).readline()); return o["D"], o["eps_y"]
rows = [("this machine, default kernel, repro/", f"{R}/repro/floor_l5_g1000_base_e0.jsonl"), ("rerun, default", f"{R}/repro_dx/rerun/floor_l5_g1000_base_e0.jsonl"),
        ("OPENBLAS_CORETYPE=Haswell", f"{R}/repro_dx/hsw/floor_l5_g1000_base_e0.jsonl"), ("OPENBLAS_CORETYPE=Sandybridge", f"{R}/repro_dx/snb/floor_l5_g1000_base_e0.jsonl"),
        ("OPENBLAS_CORETYPE=Nehalem", f"{R}/repro_dx/nhm/floor_l5_g1000_base_e0.jsonl"), ("sprite2 (#271's record, Intel Xeon)", "/home/sprite/raw686/r/I271-negative-mass-sprite2/jsonl/floor_l5_g1000_base_e0.jsonl")]
for name, p in rows:
    D, e = d(p)
    print(f"  {name}: D {D!r} eps_Y {e:.3e}")
print("  OPENBLAS_CORETYPE=SkylakeX: illegal instruction on this machine (exit 132, no AVX-512)")
print("## the data of record (final_none.log, `a6-check` with every check)")
print(open(f"{R}/final_none.log").read().rstrip())
print("## each mutation, run once on the checks it concerns (all exit non-zero)")
for f in sorted(glob.glob(f"{R}/final_mut_*.log")):
    print("# --mutate=" + os.path.basename(f)[len("final_mut_"):-4])
    print(open(f).read().rstrip())
