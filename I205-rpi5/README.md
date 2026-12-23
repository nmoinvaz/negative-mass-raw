# I205-rpi5: floor test of c* and the c* bisections for the conical flow (#205)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB), one process at `nice -n 10`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/205
Worktree: `~/Source/negative-mass-i205`, branch `wip/i205-cstar`. Crate: `notes/warp/conical_global`, release build of the
`offgrid` binary (multishoot 5.0.0, multisolver 0.3.0, multidouble 6.1.0; #183 used 4.2.0, 0.2.2, 5.1.0).

## What this folder holds

| file | what |
|---|---|
| `step1_walks.jsonl` | one line per `offgrid` call of step 1 (arguments and parsed output), written as each call finishes |
| `step1_output.txt` | the step-1 report (controls, C*(floor) table, eta*(c) table, decision), copy of `notes/warp/conical_cstar_step1_output.txt` |

## Step 1 (written before the run): does c* depend on the floor?

`offgrid walk --to FLOOR --rstop R` replaces #183's fixed `ETA_MIN = 1e-6`. A walk is labelled `S` (an F->0 end at
eta* >= FLOOR) when the locator fires with |F/F'| <= 10 R, `FLOOR` when the walk reaches FLOOR, `INNER` when the locator
fires with F/F' above that (a near-singular crossing with F finite; the walk is repeated with R/100, down to 1e-18).

Controls first, each must be able to fail (`--mutate=NAME` runs the script with the named error and expects exit 1):

| control | pass rule | mutation |
|---|---|---|
| K1 reproduction | crate `bisect` gives #183's C* at F_inf = 0.01 and 0.1 within #183's printed bracket width (9.1e-13, 6.8e-12) | eq-coeff |
| K1b walk route | the walk-route bisection at floor 1e-6, R = 1e-12 gives the same C* within that width plus 1e-12(1+C) | eq-coeff, swap |
| K2 planted closed form | K = -0.5: eta* from the walk vs the root of h(eta) = K + 7/8 asinh eta + eta sqrt(eta^2+1)/8 at F_inf = 0.02, 0.01, 0.005: relative difference at 0.005 <= 1e-4 and the ratio per halving in [3, 5] | eq-coeff, eta-scale |
| K3 floor invariance | C = 0.30 at F_inf = 0.01 (eta* about 2e-4): label S and the same eta* to 1e-7 relative at floors 1e-6 ... 1e-12 | locator-side |

Decision rule, fixed before the run. With C*(f) the bisected transition at floor f and R = C*(1e-10) / C*(1e-6):
(a) c* is a property of the flow: R - 1 <= 1e-3 at both F_inf.
(b) C* moves with the floor: C* strictly increases as f falls, R - 1 >= 0.1 at both F_inf, and eta* falls monotonically with C
in the table (no jump).
(c) neither.

## Changes made after the first runs, before the run of record

- K1b was not met: the walk route (S label needs |F/F1| <= 10 R) gave C* 4.1e-11 (F_inf 0.01) and 4.6e-09 (0.1) from #183's,
  and the walk-route C* itself moves with the locator stop R by 3.5e-8 (R = 1e-11 ... 1e-15). K1b stays in the output as a
  NOTE (NOT MET), not as a gate. K1c replaces it as the gate: the walk-route C* at floor 1e-6 agrees with #183's within its own
  spread over R = 1e-11 ... 1e-15. The crate `bisect` (K1) is the exact reproduction and still gates at #183's printed width.
- The floor transition is the change between a Singular stop above the floor and an End at the floor, with R fixed per floor
  (min(1e-12, max(1e-4 floor, 1e-18))). Beyond c ~ 70 (F_inf 0.01) the stop is the inner crossing at x_c = 2 eta* (F/p = 1) that R
  cannot pass, so the S label alone would drop out; the rule counts both. The S label also needs |F/F1| <= 1e-3 x.
- Mutation `alpha1` was replaced by `eta-scale` (eta* times 1.001), which K2 catches; `swap` (flips the stop/End test) is caught by K1c.
- Walk logs under a mutation are `step1_walks_mut_<name>.jsonl`. All five mutations exit 1: eq-coeff, locator-side, series-coeff
  (K1, K1c, K2, K3 fail), eta-scale (K2 fails), swap (K1c fails).

## Files

- `step1_output.txt`: the report of `conical_cstar.py step1` (same file as `notes/warp/conical_cstar_step1_output.txt`).
- `step1_walks.jsonl`: every crate call of the run of record, one JSON line each (arguments and the crate's JSON).
- `step1_walks_mut_*.jsonl`: the same for the mutation runs.

## Steps 2 to 4 (design committed before the runs of record)

Design and prediction: `notes/warp/conical_cstar.md` (branch `wip/i205-cstar`), prediction output `conical_cstar_predict_output.txt`.
Run of record (branch commits 30dc3c1 controls, aa33247 results): `conical_cstar.py controls`, `record`, then the mutated runs
(`controls --mutate=...` for eq-coeff, locator-side, series-coeff, eta-scale, swap, split-coeff, n6-scale; `record --floors=1e-6
--mutate=...` for the same seven). Every run was a detached `systemd-run --user` unit at `nice -n 10`, one process, with
`OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1`. The launcher scripts only call the commands above with `--out`/`--csv` into this folder.

| file | what |
|---|---|
| `controls_output.txt`, `controls_walks.jsonl`, `controls_exit.log` | controls, every crate call, exit codes of the controls runs |
| `controls_output_mut_<name>.txt`, `controls_walks_mut_<name>.jsonl` | the seven mutated controls runs (the three crate mutations were rerun after the K4 message fix) |
| `record_output.txt`, `record.csv`, `record_walks.jsonl`, `record_steps.log` | run of record (planted case, six F_inf at f = 1e-5, 1e-6, 1e-7, T4), every crate call, one line per bisection step |
| `record_output_mut_<name>.txt`, `record_walks_mut_<name>.jsonl`, `record_steps_mut_<name>.log`, `record_mut_exit.log` | the seven mutated record runs at `--floors=1e-6` |
| `record_cstar.svg`, `plot_record.py` | c*(F_inf) at the three floors with the first-order prediction, and the differences against their tolerances |

The record run was repeated once after the csv column `c_pred` was renamed `prediction` (it held the row prediction): same
output text and same csv rows.

- `debug_pre_commit/`: debug runs made before the design commit, at the floor 1e-4 only (the floors 1e-5 and 1e-7 were not run):
  `controls --checks=K4,K5,K7`, `record --floors=1e-4` (planted f = 0.5, six F_inf at f = 1e-4, T4), and the same `record` under
  `split-coeff` and `n6-scale` (files with `_mut_` in the name).
