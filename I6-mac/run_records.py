#!/usr/bin/env python3
"""runs of record of #6: two lanes, nice 10, each job under a 2 h wall limit; log, err, rc, start, end in logs/rec_NN_name.*
usage: run_records.py [phase]   phase main (default) or post"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
RAW = os.path.expanduser("~/Source/negative-mass-raw/I6-mac")
NR = os.path.expanduser("~/Source/negative-mass-i6/phase2/nonradial")
PY = os.path.expanduser("~/Source/negative-mass/.venv/bin/python")
S2, S3 = f"{NR}/scan_eps-1_w0.7603_l2.csv", f"{NR}/scan_eps-1_w0.7603_l3.csv"
MAIN = [
    ("scan_a1.30_l3", "scan a1.30 3"), ("scan_a1.20_l3", "scan a1.20 3"), ("scan_a1.10_l3", "scan a1.10 3"),
    ("scan_a1.30_l2", "scan a1.30 2"), ("scan_a1.20_l2", "scan a1.20 2"), ("scan_a1.10_l2", "scan a1.10 2"),
    ("conv_a1.30_l3", "conv a1.30 3"), ("conv_a1.30_l2", "conv a1.30 2"), ("conv_a1.20_l3", "conv a1.20 3"),
    ("conv_a1.20_l2", "conv a1.20 2"), ("conv_a1.10_l3", "conv a1.10 3"), ("conv_a1.10_l2", "conv a1.10 2"),
    ("scanctrl_weak_l3", f"scan weak 3 --grid={S3} --gmax 300 --tag ctrl"), ("scanctrl_weak_l2", f"scan weak 2 --grid={S2} --tag ctrl"),
    ("kappa_a1.30_l3", "kappa a1.30 3"), ("kappa_a1.20_l3", "kappa a1.20 3"), ("kappa_a1.10_l3", "kappa a1.10 3"),
    ("kappa_a1.30_l2", "kappa a1.30 2"), ("kappa_a1.20_l2", "kappa a1.20 2"), ("kappa_a1.10_l2", "kappa a1.10 2"), ("kappa_weak_l2", "kappa weak 2"),
    ("dcmp_a1.30", "dcmp a1.30"), ("dcmp_a1.20", "dcmp a1.20"), ("dcmp_a1.10", "dcmp a1.10"),
    ("minibs", "minibs"), ("starrows", "starrows"), ("verify_weak", "verify weak"),
    ("verify_a1.30", "verify a1.30"), ("verify_a1.20", "verify a1.20"), ("verify_a1.10", "verify a1.10"),
    ("verify_a1.30_mut_eps", "verify a1.30 --mutate=eps"), ("verify_a1.30_mut_omega", "verify a1.30 --mutate=omega"),
    ("kappa_a1.30_l2_mut_qext_sign", "kappa a1.30 2 --mutate=qext_sign"),
    ("planted", "planted"), ("planted_mut_coarse", "planted --mutate=coarse"),
]
POST = [   # after the scans: the mutations that reuse the record scan's partial file
    ("scan_a1.30_l2_mut_jump", "scan a1.30 2 --mutate=jump"), ("scan_a1.30_l2_mut_gmax", "scan a1.30 2 --mutate=gmax"),
]
phase = sys.argv[1] if len(sys.argv) > 1 else "main"
jobs = MAIN if phase == "main" else POST
off = 0 if phase == "main" else 100
env = dict(os.environ, RAW=RAW, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", NPROC="1")

def run(i_job):
    i, (name, args) = i_job
    L = f"{RAW}/logs/rec_{i + 1 + off:02d}_{name}"
    open(L + ".start", "w").write(time.strftime("%FT%TZ", time.gmtime()) + "\n")
    with open(L + ".log", "w") as lo, open(L + ".err", "w") as le:
        p = subprocess.run(["nice", "-n", "10", "gtimeout", "7200", PY, "compact_polar.py"] + args.split(), stdout=lo, stderr=le, cwd=NR, env=env)
    open(L + ".rc", "w").write(f"{p.returncode}\n")
    open(L + ".end", "w").write(time.strftime("%FT%TZ", time.gmtime()) + "\n")
    return name, p.returncode

with open(f"{RAW}/logs/rec_joblist_{phase}.txt", "w") as f:
    for i, (n, a) in enumerate(jobs):
        f.write(f"{i + 1 + off:02d} {n} {a}\n")
with ThreadPoolExecutor(2) as ex:
    for name, rc in ex.map(run, list(enumerate(jobs))):
        print(name, rc, flush=True)
open(f"{RAW}/logs/rec_{phase}.done", "w").write(time.strftime("%FT%TZ", time.gmtime()) + "\n")
