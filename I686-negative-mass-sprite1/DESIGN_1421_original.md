## #686: the l = 6 floor coefficient A_6 at γ = 1000, and the exponent between 1000 and 12000

Status: **numerical evidence** when it is done; this part is the design, written and saved (`~/out686/DESIGN.md`, copied from this section) before the first
run at (l, γ) = (6, 1000). The results follow it under "Results". No sentence claims novelty.
Files: `taylor_drift.py` mode `a6-check` (new; `floor-cplanes` and `floor-run` are used as they are), the output appended to `taylor_drift_output.txt`
(heading "#686"); raw folder `negative-mass-raw/I686-negative-mass-sprite1` (README first).

### Design

**What is tested.** #271 carried A, the floor coefficient of the signed gap g = D_scipy / D_crate − 1 (rms ≈ A (γ/1000)², A = median ε_Y / median sin θ_min),
from l = 5 to l = 6 unchanged, so its test at (6, 12000) tested γ² and the carry together. Here A_6 is measured at (6, 1000) with #271's protocol
(`floor-cplanes` once per ensemble, `floor-run` for `extra_chunks` e = 0 … 7, the exact-J system, rtol 1e-10, atol 1e-14, scipy variants `base` and `phi`),
and the exponent p of the floor between γ = 1000 and 12000 is read with #271's (6, 12000) ensembles (8 realizations each, rtol 1e-10), against 2.

**Not blind in one respect.** #271's (6, 12000) ensembles and its (5, 1000, base) ensemble are in hand and were read before this design to write the predictions
below. No realization at (6, 1000) exists. The window sizes were set from the bootstrap spread of the existing ensembles (below), not from any (6, 1000) number.
Not available here: negative-mass-raw `I187-mac` and `I114-win` (the clone holds `I196-mac` and `I271-negative-mass-sprite2`), so the reference D of every gap is the crate's
double-double D of the same `rows` call, stored as `d` in each `cplanes_*.json` (the row #271 used from `I187-mac` is the same call; check C6_STATS reproduces #271's printed statistics from it).

**Definitions.** Per ensemble of n realizations: gaps g_e as in #271 (`fl_stats`: mean, std with ddof = 1, rms about zero). A_eff = median ε_Y / median of the realizations' smallest sine
(the definition of #196 and #271; the smallest sine is the same to 3 digits in every realization of an ensemble, so A_eff is the median ε_Y over a fixed sine). **A_6 = A_eff(6, 1000)**.
**Ensemble error of A:** the bootstrap standard deviation (4000 resamples of the n realizations with replacement, seed 686, each resample takes the median ε_Y and the
median smallest sine of the drawn realizations), given as an absolute value and relative to A_6, with the 16 … 84 % range of the resamples. This is a spread over chunk grids, not a rigorous bound.
**Exponent.** p_rms = ln(rms_12000 / rms_1000) / ln 12, rms of the signed gaps (as in #271's PRED) of the (6, 12000) and (6, 1000) ensembles of the same name (rtol 1e-10 at both).
Its error is the bootstrap SD of p_rms (4000 draws, each ensemble resampled on its own). p_A = ln(A_eff,12000 / A_eff,1000) / ln 12 with the same A_eff but not divided by (γ/1000)² is the
mechanism's exponent (ε_Y / sin θ_min ∝ γ^p). Both are computed for `base` and `phi`.

**Predictions (written before any run at (6, 1000)).** Basis B1: #271's effective values at its cells with the γ² law exact, A_eff(6, 12000) / 144 (from `floor_l6_g12000_*_e*.jsonl`):

| ensemble | A_eff(5, 6000) / 36 (#271) | A_eff(6, 12000) / 144 (#271) | **predicted A_6** | predicted A_6 / A_5 (B1) | A_5 matched (rtol 1e-10, γ = 1000) | basis B2: A_6 / A_5 from the crate's D |
|---|---|---|---|---|---|---|
| base | 2.96e-10 | 1.84e-10 | **1.84e-10** | **0.62** | 2.88e-10 (8 realizations of #271, in hand) | 0.70 |
| phi | 8.26e-10 | 2.71e-10 | **2.71e-10** | **0.33** | none in hand (S5 below; the declared A of #196 is 4.4e-10 at rtol 1e-13) | 0.70 |

B2: the crate's D at γ = 1000 is 2.76e-10 at l = 6 and 1.93e-10 at l = 5 (the note's "Carrying A to l = 6", from `I187-mac`; the l = 5 value is also in `cplanes_l5_g1000_base.json`), ratio 1.43. If ε_Y is the same at both l and the
whole ratio sits in the smallest sine (D is the product of three sines), A_6 / A_5 = 1 / 1.43 = 0.70. B1 is the prediction that carries the pass rule; B2 is reported beside it.
Predicted mechanism values at γ = 1000 (from #271's (6, 12000) ensembles, ε_Y and sine exactly ∝ γ and 1 / γ): smallest sine 6.88e-5 (base), 3.42e-5 (phi) (the l = 5 values 4.81e-5 and 2.39e-5 times 1.43);
median ε_Y 1.25e-14 (base), 9.2e-15 (phi). Predicted rms of the gaps at (6, 1000) = rms_12000 / 144 = 1.82e-10 (base), 2.74e-10 (phi), which gives p_rms = 2 by construction.

**Pass rules (each can fail).**

| name | rule | miss |
|---|---|---|
| A6 | A_6 within a factor 2 of the B1 prediction, for `base` and for `phi` (both) | either outside [½, 2] × prediction |
| RATIO | A_6 / A_5 (matched A_5, rtol 1e-10) within a factor 2 of 0.62 (`base`) and 0.33 (`phi`) | outside; `phi` has no verdict without S5 |
| SIN6 | median smallest sine within a factor 1.2 of 6.88e-5, 3.42e-5 | outside: the sine is not ∝ 1 / γ at l = 6 |
| EPS6 | median ε_Y within a factor 2 of 1.25e-14, 9.2e-15 | outside |
| EXPO (the issue's test) | \|p_rms − 2\| ≤ 0.30, for `base` and for `phi` (both) | either outside |
| EXPO_A (information, not part of the issue's pass) | \|p_A − 2\| ≤ 0.30 | reported with the discrepancy if EXPO and EXPO_A differ in verdict |

The factor 2 of A6, RATIO and EPS6: the bootstrap relative SD of A_eff in #271's ensembles is 0.18 (5, 1000, base), 0.21 and 0.39 (5, 6000), 0.27 and 0.16 (6, 12000), so the difference of
a new and a predicted ln A has an SD of about 0.3 … 0.4 and ln 2 = 0.69 is about 1.8 to 2.3 SD. The sine is deterministic to 3 digits, so 1.2 is generous. The bar 0.30 of EXPO:
for Gaussian gaps with n = 8 at both γ the SD of ln rms is 1 / √(2n) = 0.25 each, so SD(p_rms) = 0.25 √2 / ln 12 = 0.142 and 0.30 is 2.1 SD (C6_EXPO_MC checks this by simulation).
**Power, stated before the data.** A pass of EXPO means p is not ruled out within 0.30; a true p of 2.3 passes half the time and a true p = 2 misses 5 % of the time. A6 and RATIO cannot separate B1 from the carry
A_6 = A_5 for `base` (2.88e-10 / 1.84e-10 = 1.57 < 2): A6 passing at `base` does not show the carry wrong. For `phi` the carry (matched A_5 expected near 8e-10 from #271's 5.7·(γ-scaled) values, a ratio of about 3 to the prediction) is outside the window.
What counts as a miss of the whole prediction: any of A6, RATIO, SIN6, EPS6, EXPO outside its rule; the report then names which, and no threshold is changed.

**Supplementary S5 (not in the issue; declared here).** The matched A_5 for `phi` at rtol 1e-10 does not exist (#196's is at rtol 1e-13; #271's `phi` ensembles are at 6000 only), and #271's own
REPRO showed that rtol 1e-10 doubles ε_Y against rtol 1e-13. S5 = (5, 1000, phi), 8 realizations, same protocol, run after the (6, 1000) ensembles; used only for the denominator of RATIO and
for the information line "A_6 against the carried A_5"; its absence leaves `phi`'s RATIO without a verdict.

**Controls, planted truth first (each run with its mutation once; `a6-check` exits non-zero when any check fails).**

| check | pass criterion (written before) | mutation, and what it must do |
|---|---|---|
| C6_STATS | `fl_stats` on #271's stored ensembles, gaps against the cplanes `d`, reproduces #271's printed mean, std, rms (12 values, the four ensembles (5, 6000) and (6, 12000), `base`, `phi`) within one unit of the last printed digit | `stat_ddof0`: std off by 6.5 %, fail |
| C6_EXPO | deterministic planted ensembles with rms_12000 / rms_1000 = 12^p exactly: p = 2, 2.29, 1.71 pass; 2.31, 1.69, 1, 3 fail; p recovered to 1e-9 | `gamma_ratio6` (ln 6 for ln 12): p = 2 reads 2.77, fail |
| C6_EXPO_MC | 4000 simulated Gaussian ensemble pairs (n = 8, seed 686), true p = 2: share with \|p − 2\| ≤ 0.30 within [0.90, 0.99]; true p = 1.5 and 2.5: share ≤ 0.20 | `gamma_ratio6`: share at p = 2 falls below 0.90, fail |
| C6_A | planted records (ε_Y, sine at the predicted values, 5 % spread): A6 passes at scale 1, 1.9, 1 / 1.9; fails at 2.1, 1 / 2.1, 4; the bootstrap SD of a planted ensemble with identical members is 0 and of one with known spread matches a direct computation to 10 % | `factor10` (window 10): the scale 2.1, 4 rows pass, fail |
| C6_SCALE | planted ε_Y ∝ γ and sine ∝ 1 / γ pass EPS6 and SIN6; ε_Y / 6 and sine × 6 fail | `sin_nogamma`, `epsy_const`: fail |
| C6_COMPLETE | a synthetic set of the planned ensembles of 8 distinct realizations is complete | `drop_real` (one realization dropped, i.e. A from 7 realizations) and `dup_real`: fail |
| C6_DQUOTE | the crate's D at (6, 1000, base) from `cplanes_l6_g1000_base.json` within 1 % of 2.76e-10 and at (5, 1000, base) within 1 % of 1.93e-10 (the note's quoted values) | `dquote_swap` (l = 5 value for l = 6): 43 % off, fail |
| C6_BUILD | the crate built here reproduces #271's `cplanes_l5_g1000_base.json`: D to 1e-20 relative, both planes' largest principal angle ≤ 1e-14 | `build_l6` (compared with #271's (6, 12000) planes in place of (5, 1000)): fail |
| C6_REPRO | one realization (5, 1000, base, e = 0) rerun here (`floor-run`) against #271's record: \|ΔD / D\| ≤ 3e-12 (a hundredth of the ensemble std 2.9e-10; bit-identical is expected on the same image and thread count), ε_Y within a factor 2 | `repro_e1` (compared with #271's e = 1): ΔD ~ 1e-10 … 1e-9, fail |
| C6_J6 | `jtable --l=6` regenerated here, byte-identical (md5) to #271's `crate_jtable_l6.jsonl`; the crate's star steps byte-identical to `crate_star_steps.jsonl`; `check_CJ_l` at (6, 1000): rms ≤ 10 ulp, max ≤ 100 ulp (#271's bars) | `cj_shift` (existing): fail |
| IDD | \|D\| = product of the three sines on every new realization (bar 1e-6, #271's) | `idd_drop`: fail |

A control that fires on real data stops the work until the cause is known; no threshold is changed after data. The existing `floor-check` is not changed and needs `I187-mac` and `I114-win`, which are not
in this clone, so it is not rerun here (said in the report); every existing mode's output is checked unchanged by running `check`-free modes' parsers: `python taylor_drift.py floor-check --help` and
the `--help` text of every other mode before and after the edit, and `diff` of the script shows additions only.

**Cost and limits.** At most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`, one realization per process. Estimated 50 s a realization at (6, 1000) (36 s at (5, 1000) in #271), the crate's planes and D
once per ensemble. A job not finished in 1500 s is recorded as stopped and is not a realization. Stop at 3 h of work.
