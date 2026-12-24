# I250-negative-mass-sprite1: runs of #217's lifetime law at c = -1 along class R and a tuned family

Machine: Fly sprite `negative-mass-sprite1` (x86 Linux, numba 0.68.1, `~/venv/bin/python`), nice 10, OMP_NUM_THREADS=1, at most four processes.
Issue: https://github.com/nmoinvaz/negative-mass/issues/250

Code: `notes/black_universe/evolve_classr.py` (negative-mass main at 0580c6f plus the new files). Note: `notes/black_universe/evolve_classr.md`, whose opening section is the design;
`DESIGN.md` here is the copy saved before the first run of record.

- `runs/c2.jsonl`: c2 per unit amplitude of classes R and L from the linear solver (slice functional), h = 0.01, 0.005, 0.0025.
- `runs/scanR_h*.jsonl`: family R, member + A x pulse on the + ray, diagonal Y to t = 30, one line per A (h = 0.01, 0.005 with extras, 0.0025).
- `runs/tuned_h*/`: family T, member + A x pulse on the - ray: `points.jsonl` (bisection and series), `summary.json`, and for h = 0.0025 `own.json`. The bisection of h = 0.0025 ran in
  one process (`tuned --h=0.0025`, killed after `summary.json` was written); its series ran on three processes (`tuned_part --part=i/3`) and `tuned_finish` merged `own.json`.
- `logs/`: `check.log`, `check_mut_*.log`, `analyze.log`, `analyze_mut_*.log`, the job logs.
- `repro/`: `evolve.py job --c=-1` at h = 0.02 and 0.01, unchanged, against #217's stored summaries.
- `dev/`: the development pilots that preceded the design (`pilot_R.py`, `pilot_L.py`, `pilot_c2.py`, `own_L.py` and their logs).
