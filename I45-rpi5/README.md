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
  dev/             development runs and mutation logs (none is a run of record), with the scripts that made them;
                   union_dx1e-4.py/.log (the overlap of collapse and dispersal near p*), same_pprime_planted.py,
                   ulp_sensitivity.py, ulp_summary.py (post hoc tests of the planted miss)
  pilot/           the timed B = 0 bisection at dx = 1e-4 (run of record), projection.txt (cost projection)
  controls/        36 (check, mutation) pairs of the design, one .log and .rc each, matrix.txt
  planted/         planted hyperbola and circle bisections at dx = 1e-4, planted_table.md, mutations_table.md,
                   same_pprime_*.{jsonl,log,rc} and ulp_*.{jsonl,log,rc} (post hoc), ulp_summary.txt
  d4/              D = 4 families: one jsonl per (B, dx), .rc in done/, run states in rundir/
  d5/              not made: D = 5 was not run (R2 not met)
  results/         analyze_B*_dx*.json (12), report_all.txt/.json/.rc (all 12 files, exit code 1),
                   results_tables.md, delta_triples_all.md, controls_table.md, cost.md, r4_power.txt;
                   report_B0*.txt and report_gate.txt are earlier partial reports (superseded, kept)
```

Each jsonl line is one evolution (`cfg`, then `eval` lines). A restart replays finished lines. Memory use is only
reported, nothing is stopped because of it.

State at the end (2026-12-18): all 12 D = 4 jobs, the planted check, the controls and the post hoc tests are done and no
process of this task is running. Numbers and tables: `notes/ghost_admixture/admix.md` §12 of branch
`wip/i45-ghost-admixture`.
