# I490-win: #454's m = 6 static runs under two more roundoff realizations (#490, part 2)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/490. Code:
`notes/wormhole_evolution/ct_convergence.py` at main da4daf2 or later (`job --noise=U --seed=S`: #253's relative noise U × 2⁻⁵² on the
data, seed S × 1000 + m), worktree `C:\Users\nathan\Source\negative-mass-i490`. Kit by the coordinator. Part 1 of #490 (the tolerance
ladder) was done by the coordinator: the departure is tolerance-independent.

## What runs

| lane | D | steps |
|---|---|---|
| 0 | 4 (X = 20) | static m = 6 at `--noise=1 --seed=1`, then `--seed=2` (#454's m = 6 took about 2 h here) |
| 1 | 6 (X = 12) | static m = 6 at seeds 1, 2, then m = 5 at seeds 1, 2 |

Cap 6 h per step. On the Mac at D = 6, m = 3 the noise moved t_dep by 3.4e-7 and 2.8e-7 (seeds 1, 2), the truncation seed dominating there.

## Criteria (declared by the coordinator before the runs, 2026-11-29)

- RUNS: every step rc 0 with an event at tol 1e-2.
- ROUNDOFF (#490 part 2): with #454's unperturbed t_dep(m = 6) as the third realization, the spread of t_dep(m = 6) over the three is
  compared with the departure of the m 5 → 6 slope from ln 4/W in t: 0.1367 at D = 4, 0.0034 at D = 6. The departure is called
  roundoff if the spread exceeds it; otherwise it is not roundoff of this kind. At D = 6 the m = 5 spread is reported beside it.
The coordinator does the analysis; the runner reports the numbers only.

## Run history

(the runner fills this in)
