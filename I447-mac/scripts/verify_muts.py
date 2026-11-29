#!/usr/bin/env python3
"""Run a driver's `analyze` with each --mutate=NAME and compare the checks that newly fail with the declared set.

    verify_muts.py --prog=PATH.py --outdir=DIR --args="analyze --states=... --hs=0.02 --dev" [--declared=FILE.json] NAME [NAME ...]

The baseline (no mutation) is run first and its failing check ids are kept (`baseline.out`); each mutation's output is `DIR/<name>.out`.
`DIR/verify.log` lists, per mutation, the newly failing ids; with --declared (JSON {name: [ids]}) it prints MATCH or DIFF.
At most 2 processes: the mutations run in a pool of --workers (default 2). Python and NUMBA_NUM_THREADS come from the environment. nice 10.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def run(prog, args, mut, out):
    cmd = ["nice", "-n", "10", sys.executable, prog] + args.split() + ([f"--mutate={mut}"] if mut else [])
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(prog)))
    open(out, "w").write(r.stdout + ("\n--- stderr ---\n" + r.stderr if r.stderr else "") + f"\n--- exit {r.returncode} ---\n")
    return r.returncode, set(re.findall(r"^\[FAIL[^\]]*\] (\S+?):", r.stdout, flags=re.M))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prog", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--args", required=True)
    ap.add_argument("--declared", default=None)
    ap.add_argument("--no-baseline", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("names", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    base = os.path.join(a.outdir, "baseline.json")
    if a.no_baseline and os.path.exists(base):
        bf = set(json.load(open(base)))
    else:
        rc, bf = run(a.prog, a.args, None, os.path.join(a.outdir, "baseline.out"))
        json.dump(sorted(bf), open(base, "w"))
        print(f"baseline: exit {rc}, failing {sorted(bf)}", flush=True)
    declared = json.load(open(a.declared)) if a.declared else {}
    log = open(os.path.join(a.outdir, "verify.log"), "a")

    def one(name):
        rc, fs = run(a.prog, a.args, name, os.path.join(a.outdir, f"{name}.out"))
        new = sorted(fs - bf)
        gone = sorted(bf - fs)
        msg = f"{name}: exit {rc}, newly failing {new}" + (f", no longer failing {gone}" if gone else "")
        if name in declared:
            msg += "  MATCH" if sorted(declared[name]) == new else f"  DIFF (declared {sorted(declared[name])})"
        return msg

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for msg in ex.map(one, a.names):
            print(msg, flush=True)
            log.write(msg + "\n")
            log.flush()


if __name__ == "__main__":
    main()
