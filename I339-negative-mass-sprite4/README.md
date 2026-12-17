# I339-negative-mass-sprite4: logs of the near-c = 0 check of κ r_S c₁ = −c/π and the floor of T1

Machine: Fly sprite (Linux 6.12.119-fly x86_64, 8 cores, Python 3.14.4, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0), one process, `nice -n 10`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/339 (depends on #310). Code: `notes/black_universe/static_c1_near0_339.py` on main at ef43323 (uncommitted file).
numba is not installed here; the script stubs it so that `static_c1_all.py` (unchanged) imports. Nothing in the script calls a jitted function.

## What it holds

- `runs/check.log`: the run of record (`check`, exit code at the end of `run.log`).
- `runs/mut_<name>.log`, `runs/mut_base.log`: one run per mutation and the unmutated run, `mutations` compares their fired sets with the declared ones below.
- `dev/pilot.log`, `dev/pilot2.log`: development runs (see "Order of work").
- `run.log`: the commands and exit codes.

## Checks and bars (written before the run of record)

The grid is 13 values c = −10^(−2−k/4), k = 0 … 12 (−1e-2, …, −1e-3, …, −1e-4, …, −1e-5). The issue's two members are c = −1e-3 and −1e-4.

| id | what | bar |
|---|---|---|
| T1x | κ r_S c₁ = −c/π from closed forms in mpmath at 50 and 80 digits (root by Newton, no double constant); K at the horizon = −2c/π; \|A(ρ_h)\| | relative ≤ 1e-12; \|A(ρ_h)\| ≤ 1e-40 |
| X1 | the closed c₁ against `exact_ref` (d_L of r_S(L), 120 digits) and −c/π against d_L of the Misner–Sharp mass at ρ = 1e20 | ≤ 1e-12 |
| T0n | A′ > 0 on [−15/√\|c\|, 15/√\|c\|], A(−X) < 0 < A(X): one simple horizon | A′ > 0 |
| T1m | T1's identity error (double constants, at ρ_h and with the double root moved by −8 … 8 ulp) against the roundoff envelope 100 u amp(c), u = 2^-53, amp = (R_h/2 + \|R′_h\|/(2κ))/c₁ from mpmath | error ≤ envelope |
| T1rep | the identity error recomputed here equals the figure printed by the imported `scm.check_T1` | equal to its two digits |
| R310 | the imported `check_T1` with #310's class `Ellis2` at c = −0.01 reads 6.0e-13 | within a factor 2 |
| F1 | slope of log10(T1 error) against log10(1/\|c\|) (largest over ±8 ulp) equals the slope of amp | within 0.5 |
| P0 | the same fit on planted data with exponent 1, 1.5, 2 (scatter 0.3 … 3, seed 339) | within 0.2 |

T1 against its own bar 1e-12 is reported at every c and not asserted: it is the quantity under measurement. The imported `check_T1` is run at c = −1e-2, −1e-3, −1e-4, −1e-5 and its verdict printed.
Acceptance of the issue: T1x ≤ 1e-12 at c = −1e-3 and −1e-4; T1's floor reported against 1/|c|.

## Mutations (each run once, expected to exit 1)

`sign_off` (rhs +c/π), `cpi_off` (π → 3.14159), `root_loose` (ρ_h off by 1e-8 relative), `kappa_off` (κ → 1.01 κ, both T1x and the imported T1), `rs_one` (r_S := 1, both), `c1_noshift` (drop R′_h/(2κ), both), `kappa_1e9` (the double κ of T1 × (1 + 1e-9)), `fit_flip` (fit against |c| instead of 1/|c|).

Declared fired sets (check ids, over the 13 values of c unless stated):

| mutation | fires |
|---|---|
| `sign_off`, `cpi_off`, `root_loose` | T1x |
| `kappa_off` | T1x, T1m, R310 |
| `rs_one` | T1x, T1m, F1, R310 |
| `c1_noshift` | T1x, X1, T1m, R310 |
| `kappa_1e9` | T1m, T1rep (the four named c), F1, R310 |
| `fit_flip` | P0 |

## Order of work

1. The envelope constant (100), the slope tolerances (0.5, 0.2) and the idea of T1m and F1 were fixed before any run.
2. `dev/pilot.log`: first run, T1 measured at ρ_h only. At c = −0.01 it read 4.3e-14, not #310's 6.0e-13. Cause found by moving the root: the scan bracket of this file differs from `Ellis2`'s, brentq returns a root one ulp away, and the identity error at c = −0.01 runs from 4e-14 to 9e-13 over ±3 ulp. The imported `Ellis2` reproduces 6.0e-13 here.
3. Added after that: the ±8 ulp scan (the floor is the largest error over the last bits of ρ_h), the check R310, and the use of the ±8 ulp maximum in F1. `dev/pilot2.log` is that run; its checks passed. No bar was changed after seeing a control fire.
4. Then this README, then the run of record, then the mutations.
5. The first mutation runs (`dev/runs_v1`) crashed in the final report of `rs_one` and `kappa_off` (the fitted exponent was ≤ 0, so "reaches 1e-12 at |c|" overflowed); their exit 1 came from the traceback, not from a check. Fixed in `report()` only, and the whole set (`runs/`) rerun. The fired sets of `runs_v1` and `runs` are equal.
6. Four of the declared fired sets were wrong when compared with the runs (`runs/mutations.log`): `root_loose` also fires X1, `kappa_off` and `c1_noshift` also fire F1, `kappa_1e9` does not fire T1m below c = −1e-3 and not R310. The declarations above are left as written; the reasons are in the note, Sec. 5.
7. The wide bracket for `mp_family` that the first runs used is not needed: `exact_ref` returns equal floats with and without it at c = −1e-3, −1e-4, −1e-5. It was removed so that `static_c1_all.py` and `static_c1_members.py` are used as they are, and the whole set was rerun (`runs/`). `dev/runs_v1` (crash in the report) and `dev/runs_v2` (with the bracket) equal `runs/` check for check, apart from timings and the crash.

Commands (from `notes/black_universe`, exit codes in `run.log`): `nice -n 10 ~/venv/bin/python -I static_c1_near0_339.py check`; the same with `--mutate=NAME` for each name; `... mutations <runs dir> mut_`.
