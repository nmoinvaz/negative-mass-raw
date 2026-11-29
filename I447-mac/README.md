# I447-mac: refit of #267's three-parameter relation on the stored members, leaving the corner out (#447)

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, loaded), Mac runner `negative-mass-mac-i401-me`, 2026-11-29. Issue: https://github.com/nmoinvaz/negative-mass/issues/447 (done after #401, `I401-mac`).
Code: negative-mass branch `wip/i401-first-law`, `notes/wormhole_evolution/settled_mass_refit40.py` (e0156eb), which imports #401's `settled_mass_first_law.py` for the loader of the stored members (and through it #41, #253, #267, #225
unchanged). Python `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, at most 2 processes, nice 10.
Inputs, read only: `I267-mac` and `I266-mac` (through #267's and #266's own readers: `states`), `I387-mac/runs/h<h>/grid/t<T>/member.json`, `I400-mac/runs/h<h>/t<T>/member.json`. **Stored runs only; nothing is evolved.**
This README was written before any run of record (h = 0.01, 0.005) was analyzed. Before it: the development set at h = 0.02 (21 members: #267's 9, #387's 9, #400's t_dep = 38, 40, 42; #400's t_dep = 36 has no
departure state at h = 0.02) and the planted cases. The frozen relation's misses on #387 and #400 at h = 0.005 are in the notes of #387 and #400 (read before). I also read #401's table of record (`I401-mac`: r_th, M_start, the plateau of every member at both h) before this file was committed, so the
plateaus and throat radii of the 58 records were seen; no refit, residual or fold was computed on a record.

## What is tested

The relation, as frozen by #267 (post hoc, nine points) and read blind by #402: M = r_th (M_0 + a g1 + b g1^2 + c rdot_th), (a, b, c) = (0.2300, 0.272, 0.78), M_0 = the B = 0 plateau at the h of the member (0.223095 at h = 0.01,
0.223086 at 0.005). It missed #400's members t_dep = 42 .. 54 by +6.0e-5 .. +7.6e-5 (bar 6e-5), a nearly constant offset. Here (a, b, c) are refitted by least squares in M (minimizing sum (M - M_pred)^2, since the bars
are in M), with M_0 **fixed** (the B = 0 plateau of that h) and **free** (one M_0 for all members), over the stored members:

| set | members | h |
|---|---|---|
| S267 | #267's nine post hoc points: #266's B = 0.025, 0.05, 0.1, 0.125 (delta = 1e-8) and #267's delta = 1e-7, 1e-9, 1e-10, 1e-11, 1e-12 (the points the relation was fitted on) | 0.005 |
| S387 | #387's grid members t_dep = 22, 24, ..., 38 (corner 1: restart at t = 18) | 0.005 |
| S400 | #400's members t_dep = 36, 38, ..., 56 (corner 2: restart at t = 34) | 0.01 and 0.005 (22) |

**P40** = S267 + S387 + S400 = 9 + 9 + 22 = 40 (the issue's "40 stored members"; "#267's nine" is read as the nine points of the relation's own fit, which need #266's runs for the four B). Declared variants (reported, gating nothing):
ALL (both h for every set, 58), H0.005 and H0.01 (one h, 29 each), P40- (P40 without S400's t_dep = 36, 38, whose gamma_1 is read on 3 and 4 radii, and 56, at the data's floor).

Folds (leave the corner out): **LO2** fits S267 + S387 (corner 1 and #267) and predicts S400 (corner 2); **LO1** fits S400 and predicts S387. LO1 on S267 is post hoc. The predictive standard error of each held-out
member (from the fit's covariance) is reported beside the miss.

**Acceptance (the issue's, "either is the answer"):** (i) the refit holds: rms over P40 <= 1e-5 (RMS) and every held-out member within 2e-5 (HELD2, HELD1), M_0 fixed and free; or (ii) a residual trend against t_dep above
3 sigma is shown (TREND: all members, per-t_dep means so that the two h are not counted twice; TRENDS: the stall members S387 + S400 alone). sigma is the OLS standard error of the slope of the per-t_dep mean residuals.
The outcome is printed (`Outcome`); RMS, HELD2, HELD1, TREND, TRENDS are outcome checks: each fails or passes as the data say and **none is changed after the records**.

## Checks (id[key]: key = fixed or free)

| id | what | bar | development value (h = 0.02) |
|---|---|---|---|
| PLR0 | planted relation (0.2300, 0.272, 0.78) at the stored states' (r_th, g1, rdot, h, set), no noise, through the same `run_fits`: both fits recover the coefficients, rms and every held-out member at rounding level | coefficients 1e-6, rms 1e-10, held-out 1e-6 | 1.2e-13, 1.3e-16, 1.2e-7 (the fold fitted on 3 members of S400 has cond 1e5 .. 1e6) |
| PLR1 | planted relation + noise 3e-6 (seed 3): rms <= 1e-5, fixed-M_0 coefficients within 5 standard errors, no trend above 3 sigma (all or stall) | as stated | rms 2.8e-6, 1.3 standard errors, trend 0.9 sigma |
| PLR2 | planted +7e-5 on S400 only (the size the frozen relation missed by): LO2 misses by the planted 7e-5 (a fold that fitted the corner would miss less), fixed and free | within 1e-6 | 7.0e-5 |
| PLR3 | planted drift 2e-6 per unit t_dep on S387 + S400 (outside the span of the regressors): the stall trend test is above 3 sigma (the all-member test may be absorbed by the fit, reported) | > 3 sigma | stall 154 / 151 sigma (fixed / free), all 1.7 / 1.8 sigma |
| PLR4 | planted +7e-5 on S387 only: LO1 misses by the planted 7e-5, fixed and free | within 1e-6 | 7.0e-5 |
| XSOL | the lstsq solution equals scipy's gelsy solution on the same design | 1e-6 | 2.2e-16 (fixed), 7.4e-15 (free) |
| RMS, HELD2, HELD1 | outcome checks (above) | 1e-5, 2e-5, 2e-5 | fail (rms 2.0e-5; held-out 4.3e-5; 1.1e-3 on 3 members) |
| TREND, TRENDS | outcome checks (above) | 3 sigma | TREND 1.5 / 1.6 sigma (fail), TRENDS 4.1 / 4.0 sigma (pass) |

Known: PLR3 shows the all-member trend can be absorbed by (a, b, c) when the drift is outside S267 (the fit's residuals are orthogonal to its regressors, which are correlated with t_dep): that is why TRENDS is declared
beside TREND, before the records. The outcome (ii) holds if either fires for a fit.

## Mutations (`--mutate=NAME`; computed in the development set before declared)

Ids as in the output. Computed with `scripts/verify_muts.py --workers=1` on the committed code in `dev/mut2/` (baseline at h = 0.02: the outcome checks RMS, HELD2, HELD1, TREND fail, 17 checks; the planted checks pass);
`dev/mut/` (before PLR2, PLR4 were tightened to "misses by the planted offset": `fold_leak` fired nothing) is kept. `m_off` (S400's M + 3e-5) was blind in development (the outcome checks already fail at the baseline) and is not in the code.

| mutation | what it breaks | checks that fail (the declared set) |
|---|---|---|
| `no_speed` | the throat speed column zeroed in the design | PLR0, PLR1, PLR2, PLR4 |
| `m0_swap` | M_0 of the fixed fit shifted by 5.7e-5 (the M_0 of h = 0.02 in place of 0.005) | PLR0, PLR1 |
| `fold_leak` | S400 included in the LO2 fit set | PLR2 |
| `fold_swap` | the wrong corner held out in LO2 and LO1 | PLR2, PLR4 |
| `trend_perm` | the residuals paired with the wrong members in the trend test | PLR3, TRENDS (fixed, free) |

Blind spots, kept: no mutation fires XSOL, and none of the outcome checks (RMS, HELD2, HELD1, TREND) has a mutation that fires it newly (they fail at the development baseline); `no_speed` and `fold_swap` change them on the real data
(TREND and HELD1 stop failing) and are not a declared effect. `scripts/declared_i447.json` has the sets.

## Development findings (h = 0.02, not runs of record)

Not runs of record; h = 0.02, 21 members (S267 9, S387 9, S400 3: t_dep = 38, 40, 42), so LO1 fits 3 members (ill-conditioned: cond 8e4, 4 parameters with M_0 free: rank-deficient) and its held-out misses (1.1e-3) mean nothing about the relation.
- Planted block: all five pass (table above).
- Frozen relation on the same members (M - M_pred): S267 mean +4.8e-6 (rms 1.4e-5), S387 mean +3.5e-5, S400 mean +6.5e-5 (the offsets #387 and #400 found).
- Refit over the 21: rms 2.0e-5 (M_0 fixed and free; bar 1e-5), LO2 held-out 4.3e-5 (3 members; predictive se 6.7e-6 .. 7.1e-6; bar 2e-5). Residual against t_dep: all members 1.5 sigma (fixed), 1.6 (free); stall members (S387 + S400) 4.1 and 4.0 sigma.
  So at h = 0.02 the refit does not hold and the stall residual has a trend above 3 sigma: the second branch of the acceptance. These are development readings; the outcome of record is the output below.

## Runs of record

`I401-mac/runs/records/states_records.json` (#401's `states` run: #267's and #266's departure states at h = 0.01, 0.005), then
`python settled_mass_refit40.py analyze --states=<raw>/I401-mac/runs/records/states_records.json --hs=0.01,0.005 --out=runs/records` from `notes/wormhole_evolution`
(exit 1 if a gating check fails; output `settled_mass_refit40_output.txt`).

## Results (runs of record, 2026-11-29)

| step | command (from `notes/wormhole_evolution`) | exit | output |
|---|---|---|---|
| run 1 | `settled_mass_refit40.py analyze --states=<raw>/I401-mac/runs/records/states_records.json --hs=0.01,0.005 --out=runs/records` at e0156eb | 1 | `logs/analyze_records_run1_wrong_h.log`, `runs/records_run1_wrong_h/refit40.json`: **S267 and S387 taken at the coarser h (0.01) by a bug** (`max(hs)`), not the declared P40 |
| run 2 | the same at 51f425d (S267 and S387 at the finer h, as declared above; nothing else changed) | 1 (8 outcome checks fail, as the data say) | `logs/analyze_records.log` = `settled_mass_refit40_output.txt` in the code repo, `runs/records/refit40.json` |

Code: negative-mass `wip/i401-first-law` e0156eb (driver), 51f425d (fix of the h selection), 0941b49 (note, output). Run 1 was read before the fix; the outcome is the same in both (run 1: rms 2.04e-5 / 1.93e-5, LO2 6.05e-5, LO1 3.4e-4, stall trend 5.9 sigma).

- **Outcome:** the refit does not hold: rms 1.97e-5 (M_0 fixed), 2.11e-5 (free), bar 1e-5; LO2 (fit S267 + S387, predict S400) misses by up to 5.87e-5 / 6.82e-5 (bar 2e-5); LO1 (fit S400, predict S387) by 3.43e-4 / 3.03e-4.
  Refit coefficients (fixed M_0): a = 0.23102 +- 0.00055, b = 0.2466 +- 0.0096, c = 0.8226 +- 0.0069.
- **Trend:** stall members (S387 + S400) +1.27e-6 +- 2.0e-7 per unit t_dep (6.2 sigma fixed, 6.7 free); all members 1.7 / 1.8 sigma (TREND fails, TRENDS passes: the second branch of the acceptance is met by the stall reading only).
- Variants (ALL, H0.005, H0.01, P40-): rms 1.9e-5 .. 2.2e-5, LO2 4.1e-5 .. 6.8e-5, all-member trend 1.7 .. 2.5 sigma, stall trend 4.3 .. 22 sigma.
- Development before the records: `dev/mut` (before PLR2, PLR4 were tightened), `dev/mut2` (the declared sets).

