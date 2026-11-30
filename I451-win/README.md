# I451-win: G at D = 6, the departure slope at B = 0.04, 0.07 and 0.2 (#451)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/451. Code: main bdbc02d or later
(#324's `departure_lifetime.py pair --B= --bis=`, #326's `drift_b6_long.py bisect`), worktree `C:\Users\nathan\Source\negative-mass-i451`.
Kit by the coordinator. p*_h: #228's bisections (`I228-dh610/runs/bisect`, B = 0.04, 0.07 at both h, hi − lo ≤ 8.5e-13), #326's (B = 0.2,
h = 0.0025, 8.7e-13), and B = 0.2 at h = 0.00125 resumed here from #444's points (bracket 4.3e-10) to 1e-12.

## What runs

| lane | steps |
|---|---|
| 0 | `drift_b6_long.py bisect --B=0.2 --hk=2 --resume=<I444-win points> --tol=1e-12`, then pairs B = 0.2 at hk 1 and 2, δ = 1e-11 and 1e-12 |
| 1 | pairs B = 0.04 and 0.07 at hk 1 and 2, δ = 1e-11 and 1e-12 |

Each pair: `departure_lifetime.py pair --D=6 --hk=K --delta=δ --tcap=28 --B=B --bis=DIR --out=runs\pairs`. On the Mac one side at hk 1 took
35 s; hk 2 about 4 times that; a bisection run at hk 2 took about 4 min on the laptop in #444. Cap 4 h per step.

## Criteria (declared by the coordinator before the runs, 2026-11-30)

- RUNS: every step rc 0; B = 0.2's bisection at hk 2 reaches hi − lo ≤ 1e-12; every pair has fates (−1, +1) with its events inside t ≤ 28.
- SLOPE (#451's acceptance, #324's definitions): in each linear window of each pair, the slope of ε r_th equals r_th/(W − ṙ) to 2 % and the
  slope of ε equals r_th/W to 2 %, read with `departure_lifetime.py`'s own window and slope functions, unchanged, at each B, h and δ.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

(the runner fills this in)
