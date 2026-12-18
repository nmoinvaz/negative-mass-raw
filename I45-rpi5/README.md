# I45-rpi5: ghost admixture at Choptuik's threshold in 1+1, normal plus ghost scalar collapse (#45)

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, shared with choptuik-large-d), at most 2 processes, nice 10,
`OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/45
Python: `~/Source/negative-mass-venv314/bin/python`. Code and design: `notes/ghost_admixture/` of branch
`wip/i45-ghost-admixture` of this project's repository (design `admix.md`, solver `admix.py`, driver `admix_bisect.py`,
fits `admix_analyze.py`, rules `admix_report.py`, checks `check_admix.py`).

Written 2026-12-17, before the first run of record. The design was pushed first (its commit hash is in the issue).
Solver adapted from choptuik-large-d `solver/matter/ell_collapse.py` at commit 8524d1aedb531563682f0efda6ad9eb5dd640714,
read-only (no file of that checkout is written).

## Layout

```
I45-rpi5/
  README.md        this file
  dev/             development runs and mutation logs (none is a run of record), with the scripts that made them
  pilot/           the timed B = 0 bisection at dx = 1e-4 (run of record)
  planted/         planted hyperbola and circle bisections at the record dx, with their mutation logs
  d4/              D = 4 families: one jsonl per (B, dx), run states in rundir/
  d5/              D = 5, only if D = 4 meets R1 and R2
  results/         admix_analyze.py and admix_report.py output
```

Each jsonl line is one evolution (`cfg`, then `eval` lines). A restart replays finished lines. Memory use is only
reported, nothing is stopped because of it.
