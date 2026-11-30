# I498-win: G's ET edge at B = 0.175 and 0.2 at h = 0.0125 and 0.02, for e(h) at five h (#498)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/498. Code: main 13247bb or later,
unchanged (#286's `settled_mass_b_stall_jobs.py`, #411's `settled_mass_prompt_edge0025.py edge`), worktree
`C:\Users\nathan\Source\negative-mass-i498`. Kit by the coordinator; the coordinator does the analysis.

## What runs

| lane | steps |
|---|---|
| 0 | stall scan B = 0.175, h = 0.0125 (`jobs_lane0.txt`); edges (0.175, 0.0125) and (0.175, 0.02) |
| 1 | stall scans B = 0.2 at h = 0.0125 and 0.02 (`jobs_lane1.txt`); edges (0.2, 0.0125) and (0.2, 0.02) |

p*_h: #266's scan where it exists (I266-mac, h = 0.02, B = 0.175), else this folder's (`runs/stallscan_B<B>_h<h>/`). Edge: `--tol=5e-11`,
as #411. An X = 30 point at h = 0.0125 needs about 1 GB (#470: 5.55 GiB at h = 0.005, scaling as h^-2). Estimate under 1 h per lane; cap 4 h
per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- RUNS: every step rc 0; each new stall scan hi − lo <= 1e-12; each edge status ok with w <= 2e-9.
- MONO: at B = 0.175 and 0.2, e = edge/p*_h − 1 is monotone in h over the five h (0.02, 0.0125, 0.01, 0.005, 0.0025; the last three from
  #382 and #397).
- FIT: e(h) = e0 + c h^p by least squares over the five h: rms residual <= 1e-6 at each B (about 2e-4 of |e|). p and e0 are reported with
  the fit over the four finest h as their spread.
- A planted e(h) = e0 + c h^p with known (e0, c, p) and 1e-8 noise through the same fit recovers p to 0.02 (the coordinator's script, run
  before the reading). Mutation `drop_h`, which drops h = 0.02, changes the fit's p.
The runner reports numbers only.
