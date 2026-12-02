#!/usr/bin/env python3
"""#520 part 4: re-solve every accepted star of runs/real_track.json from its stored root (secant only, no scan) with the projected ray D (compact_polar_branch520_ray2),
through the frozen script's own `attempt` (same bars: |D| <= 1e-8, last step <= 1e-10, same star identity).

Control (planted truth, declared in README part 4): with RAY2_MUT=noproj the D is the unprojected ray D that produced the stored roots, so every root must come back to
|new - stored| <= 1e-9 with the bars met (the machinery reproduces the stored fixed points).  Mutation `--mutate=read_shift` reads the stored root 3e-8 off: the control must FAIL
at every star.  With the projection on, the script only reports |new - stored| (a reading: the size of the noise error of the stored root); it exits 1 only if a star does not converge.

Run from $NR with env520.sh sourced:
  $PY $R520/scripts/reroot.py --out=$R520/runs/reroot_proj.json   > $R520/logs/reroot_proj.log
  RAY2_MUT=noproj $PY $R520/scripts/reroot.py --out=$R520/runs/reroot_noproj.json [--mutate=read_shift] > $R520/logs/reroot_noproj[_read_shift].log"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.environ["NR"])
import compact_polar_branch520_proj as P                    # noqa: E402,F401  (patches B.RayProblem; the history is not used here)
import compact_polar_branch520 as B                         # noqa: E402
from compact_polar_branch520_ray2 import PROJ               # noqa: E402

BAR = 1e-9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tracks", default=os.path.join(B.R520, "runs", "real_track.json"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--mutate", default=None, choices=[None, "read_shift"])
    a = ap.parse_args()
    tr = json.load(open(a.tracks))
    print(f"re-solve of {a.tracks} with the {'PROJECTED' if PROJ else 'UNPROJECTED (control)'} ray D; mutation {a.mutate}; bar for the control {BAR:g}", flush=True)
    rows, bad = [], 0
    for st in tr["stars"]:
        if not st.get("ok"):
            continue
        al, s0 = st["alpha"], complex(*st["s"])
        t0 = time.time()
        rec, _ = B.R.attempt(2, al, s0, None, None, 7200.0, True, scan=False)
        z = complex(*rec["s"])
        ref = s0 + (3e-8 if a.mutate == "read_shift" else 0.0)
        d = abs(z - ref)
        ok = bool(rec["bars"]) and (d <= BAR if not PROJ else True)
        bad += not ok
        rows.append(dict(alpha=al, stored=[s0.real, s0.imag], new=[z.real, z.imag], diff=float(d), absD=rec["absD"], last=rec["last"], nD=rec["nD"], bars=bool(rec["bars"]), ok=ok,
                         sec=time.time() - t0))
        print(f"alpha_0 = {al:.4f}  stored {s0.real:+.10e} {s0.imag:+.12e}i  new {z.real:+.10e} {z.imag:+.12e}i  |new - stored| {d:.2e}  |D| {rec['absD']:.1e}  last {rec['last']:.1e}  "
              f"evals {rec['nD']}  bars {'ok' if rec['bars'] else 'FAIL'}  {'PASS' if ok else 'FAIL'}" + ("" if not PROJ else "  (reading)") + f"  ({time.time() - t0:.0f} s)", flush=True)
        if a.out:
            json.dump(dict(proj=PROJ, mutate=a.mutate, rows=rows), open(a.out, "w"), indent=1)
    print(f"{len(rows) - bad} of {len(rows)} stars {'pass' if not PROJ else 'converged'}; max |new - stored| {max(r['diff'] for r in rows):.2e}", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
