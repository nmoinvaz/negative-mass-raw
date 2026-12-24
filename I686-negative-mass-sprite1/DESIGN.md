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
A_6 = A_5 for `base` (2.88e-10 / 1.84e-10 = 1.57 < 2): A6 passing at `base` does not show the carry wrong. For `phi` the carry is outside the window if the matched A_5 is near #271's A_eff(5, 6000, phi) = 8.26e-10 (a ratio of 3.1 to the prediction).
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
in this clone, so it is not rerun here (said in the report); every existing mode's behavior is checked unchanged by `git diff` of the script (additions only, no existing line changed) and by running
`check` and `floor-check` with the same arguments on a copy of the original script and on the edited one (their outputs are compared with `diff`; both stop on the missing `I187-mac` in the same way).

**Cost and limits.** At most 4 processes, `nice -n 10`, `OMP_NUM_THREADS=1`, one realization per process. Estimated 50 s a realization at (6, 1000) (36 s at (5, 1000) in #271), the crate's planes and D
once per ensemble. A job not finished in 1500 s is recorded as stopped and is not a realization. Stop at 3 h of work.

**A1 (wording only, 2026-12-24 14:21 UTC, before any run at (6, 1000); the original is kept as `DESIGN_1421_original.md` in raw).** Two sentences were corrected: the `phi` carry sentence under "Power" and the sentence on how unchanged modes are checked. No number, rule or prediction changed.

**A2 (written 2026-12-24 14:27 UTC, after C6_REPRO fired and before any realization at (6, 1000); e = 0 of the control, the three kernel runs below and e = 1, 2 of C6_REPRO8 had run).**
C6_REPRO fired: (5, 1000, base, e = 0) rerun here gives D = −1.93018596409e-10 against #271's −1.93018596339e-10, \|ΔD / D\| = 3.6e-10 (bar 3e-12), ε_Y 3.7e-14 against 2.0e-14. C6_BUILD, C6_J6_FILES and CJ6 passed.
The stop rule applied and the cause was sought before any run of record. Tests (`repro_dx/` in raw, same job, one process): a rerun here is bit-identical (D −1.9301859640858825e-10); `OPENBLAS_CORETYPE=Haswell` bit-identical to the default (so presumably the kernel this machine selects; not read from OpenBLAS);
`Sandybridge` gives −1.930185963457361e-10 (ε_Y 2.2e-14); `Nehalem` −1.93018596286386e-10 (ε_Y 7.0e-15); `SkylakeX` stops with an illegal instruction (no AVX-512 here). This machine is an AMD EPYC (family 25, AVX2, FMA);
#271's sprite2 was an Intel Xeon. So the declared expectation "bit-identical on the same image" was wrong: scipy's integrator at this γ returns a different draw of the rounding floor when the BLAS kernel differs, and kernels follow the CPU.
It is not a defect of the build (C6_BUILD: D identical, planes within 3e-16) or of the inputs (C6_J6_FILES byte-identical). That sprite2 ran the SkylakeX kernel is not tested (it cannot be here).
**Consequence.** C6_REPRO keeps its declared bar and **stays a failing check** (the final `a6-check` therefore exits 1 on it, and the report says so). A new check is added, declared here before its data is complete:
**C6_REPRO8**: the eight realizations (5, 1000, base) e = 0 … 7 rerun here against #271's eight, with #271's own REPRO criteria (written before its data): std ratio within [1/3, 3], means within 3 standard errors of their difference, median ε_Y within a factor 3; mutation `repro_scale` (gaps × 10). Its pass says the realizations here are draws of
the distribution #271's ensembles sample, which is what the exponent between the two machines' ensembles needs; its failure would mean the (6, 1000) ensembles cannot be compared with #271's (6, 12000) ones and the exponent would not be read. No (6, 1000) number is used for it.
The (5, 1000, base) ensemble of this machine also gives a second A_5 (matched, this machine), reported beside #271's. No rule, prediction or window of the design changed.

**A3 (written 2026-12-24 14:29 UTC, after the eight (5, 1000, base) realizations of this machine, before any realization at (6, 1000)).**
C6_REPRO8 passes (gap std 2.94e-10 here and 2.94e-10 in #271's ensemble, means z +0.06), but the median ε_Y here is 5.85e-15 against #271's 1.39e-14 (ratio 0.42, inside the bar 3), so A_5 (median ε_Y / median sine, rtol 1e-10, γ = 1000, `base`) is
1.22e-10 here and 2.88e-10 on sprite2. The kernel dependence of D (A2) shows in ε_Y. The B1 predictions come from sprite2's (6, 12000) ensembles, so A6 and EPS6 compare two machines. Changes, declared before any (6, 1000) data:
(1) **RATIO is computed with the A_5 of the same machine**: `base` from the eight realizations of C6_REPRO8 here, `phi` from S5 here (the rule and the factor 2 are unchanged; the predictions 0.62, 0.33 are ratios of sprite2's own cells). RATIO_271 (A_5 of #271's ensemble, `base` only) is information.
(2) Information, not a rule: A_6 × (A_5 of sprite2 / A_5 here) for `base`, the machine-corrected A_6, against 1.84e-10; and the same correction for `phi` if S5 here exists, with #271's `phi` A_5 unavailable at γ = 1000, so none for `phi`.
(3) A6, EPS6, SIN6 and EXPO are as designed (the miss rule stands whatever the machine does). If A6 or EPS6 miss and the machine-corrected value is inside the window, the report says that the miss is read as a machine effect and not as an l effect, as a reading and not as a pass.
(4) Supplementary S12 (not in the issue), run only if time is left after S5: the (6, 12000) `base` ensemble rerun here, to separate the machine from l in A_eff; it costs about 515 s a realization on sprite2 (4 processes, 8 realizations, about 25 min per 4). It is read as information beside A6 and EXPO_A, with no rule of its own.

**A4 (written 2026-12-24 14:33 UTC, after the (6, 1000) realizations had finished and their checks had been read once; S5 not finished).**
Read once: A6, EPS6, SIN6, EXPO and EXPO_A pass; RATIO (A3's same-machine A_5) fails for `base`: A_6 / A_5 = 1.40 against 0.62 (ratio 2.26 > 2), because A_5 here is 1.22e-10 against sprite2's 2.88e-10 (the eight ε_Y here: 3.7e-14 … 1.4e-15, median 5.9e-15; sprite2's: 2.0e-14 … 3.0e-15, median 1.4e-14).
Whether this is the machine or the draw of eight is open. Supplementary **S5b** (information, no rule, nothing in the issue's pass depends on it): (5, 1000, base) e = 8 … 23 here, 16 more realizations of the same protocol, to read A_5 here on 24 and its bootstrap SD.
The line "machine-corrected A_6" of A3 (2) assumes the machine factor of l = 5 holds at l = 6; A_6 here (1.7e-10) is already inside 10% of sprite2's (6, 12000) value, so the correction is not applied to any verdict and is printed only. RATIO's verdict stands as declared in A3.

