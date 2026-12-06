# I556-rpi5: how Re s falls with l for the trapped modes (l = 2 to 5), the l = 4 and 5 predictions, and the precision l = 4 needs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d).
Issue: https://github.com/nmoinvaz/negative-mass/issues/556

Written before any run of record (2026-12-05). A failed check is a result. No bar is changed after data; a change is an
*Amendment* at the end, with its date and the reason, and the old bar stays visible.
Status words for every result: *numerical evidence*, *conjecture*, *conditional*.

## Question

Under #553's hypothesis H, Re s is proportional to g^2. A radiating l-pole source of size R at frequency sigma couples as
(sigma R)^(l+1), so Re s should fall by about (sigma R)^2 per l step for comparable modes. Does that law fit the l = 2 and 3
rates of the trapped modes, what does it predict for the l = 4 and 5 modes #555 registered, and does l = 4 need binary128
from the start?

Time dependence is e^{s t}, s = i sigma + Re s. #554's pole p = sigma0 + i eta has Re s = -eta. A growing mode has eta < 0, a
negative delay and a negative energy. "Rate" below means |eta| = Re s.

Stars: `I560-rpi5/needle/stars/snap/star_a1.3000.npz` sha256 1d83afda0923fbc5efe9114abde8ffa848fb426073a4de8836a1677229dbba7d and
`star_a1.1000.npz` sha256 f0fe53fca4aa494cff427037c7574ecb69d76447f23c23218635f6b62262ac9a, read in place and sha256 checked by
every driver. R = r_edge of #554's `Star`: 31.472828846548175 at 1.30, 14.868467116779195 at 1.10 (the driver checks both).

## Modes (21)

`ellscale556_lib.MODES`: l = 2 and 3 are the known zeros and #555's registered modes (12 modes, rate known from #502, #512,
#544 to #552, #560); l = 4 and 5 are the nine modes #555 registered (sigma_T from `I555-rpi5/count555_output.txt`).
Id `<star>l<l>n<n>`, n the rank by sigma within the listed modes of that star and l. At 1.10 the lists for l = 3 to 5 hold one
mode each, so n there is a label, not a physical rank. l = 2 at 1.30 and 1.10 includes the known s1, which #555 missed.

| star | l | modes sigma (rate known, l = 2 and 3 only) |
|---|---|---|
| 1.30 | 2 | 0.01906807 (9.9268e-5), 0.215468028 (6.8925e-7), 0.339739575 (2.1599e-8), 0.461890451 (2.2433e-11) |
| 1.30 | 3 | 0.039690063 (4.1804e-5), 0.258710946 (1.3609e-6), 0.387769604 (3.0539e-8), 0.512637131 (2.4245e-9) |
| 1.30 | 4 | 0.062230798, 0.301017932, 0.434445427, 0.561922638 |
| 1.30 | 5 | 0.086187556, 0.342617047, 0.480059837 |
| 1.10 | 2 | 0.05283095 (1.4415e-4), 0.355080223 (3.1688e-7), 0.563323264 (2.1304e-8) |
| 1.10 | 3 | 0.432371925 (2.7129e-7) |
| 1.10 | 4 | 0.507233168 |
| 1.10 | 5 | 0.199837937 |

## Codes and what they share

| driver | code | forbidden in its import closure |
|---|---|---|
| `ellscale556_real.py` | #554: `realaxis554_star/est/pl/check`, #501's background and coefficient modules | `polar_solver`, `compact_polar*`, `indep_polar501` |
| `ellscale556_d6.py` | #6: `compact_polar`, `polar_solver`, #502's `compact_polar_track502`, #551's route 3 | `indep_polar501*`, `realaxis554*` |
| `ellscale556_fit.py` | numpy only | `realaxis554*`, `compact_polar*`, `polar_solver`, `indep_polar501*` |

The first two share the two star snapshots and the lib helpers (`ell2cand560_lib`, `ellscale556_lib`); the check prints the
modules. #501's solver is not used. The fit shares nothing with either (it reads their json).

## Checks, bars and mutations (every one runs before a run of record)

Mutated runs exit 1; a mutated run that exits 0 means the check cannot fail and is itself a failure.

| id | check | bar | `--mutate=` (must fire) |
|---|---|---|---|
| I | import closures above | no forbidden module in a closure, every local import resolves | `--plant polar_solver` (`ellscale556_imports.py`) |
| RP | #554's estimator on PL1 planted at the nine l = 4 and 5 sigma_T, widths 1e-5, 1e-8, 1e-11, 1e-13 (barred), 1e-4 and 1e-15 (reported, no bar), eps = +-1, variants clean, noise, bgphase, neighbor, the three ladder guesses (864 barred cases, 432 reported) | relative error of eta <= 1 %, sign(eta) = eps, delay sign = eps and valid, abs(eta) > 3 spread | `conj`, `rate2`, `noise` |
| RC | #554 on the 12 known l = 2 and 3 modes (ladder 1e-6, 1e-9, 1e-12 from the known sigma) | each member: abs(abs(eta) - Re s known) <= max(0.02 Re s, 3 spread), tau sign -1, gate; members agree to 1 % | `c_shift` (known x 1.1), `ell`, `qsign` (Star mutations on 130l3n2 and 130l2n2) |
| FP | the fit code on planted data: the five series (below) with eta from F1 and per-series constants spanning 8 decades, log-normal noise 5 %, seed 556; and from F1 with R = 2.5 r_edge | F1 passes the series bar in every series and recovers each constant to 15 %; F1 pooled over the star FAILS (constants differ); l = 2, 3 extrapolation to l = 4, 5 within a factor 1.5; FS recovers a planted slope to 0.1; on the R = 2.5 r_edge plant F1 FAILS and FR recovers R_eff to 10 % | `exp` (fit exponent l + 1 instead of 2l + 2), `sign` (sign of ln(sigma R) flipped), `cshift` (planted l = 4, 5 data x 4), `noise` (noise 1.5 in ln) |
| DP2 | #551's route 3 on needles planted at the four l = 4 sigma_T of 1.30, widths 5e-8, 4e-10, 1e-11, second secant point 1e-11 and 1e-12 away, offsets 1e-12, 1e-11, 1e-10 (barred where the offset <= the width), 1e-9, 1e-8 (reported), three noise seeds | recovered within max(1e-12, 1e-4 w), last step <= 1e-10 | `p3_registered` (#366's secant, second point at s0 (1 + 1e-6)) |
| DFP | #549's floor estimator on its planted controls (`indep_ell3_549_noise.py --planted`, imported unchanged) | exit 0 | `--mutate nolin`, `--mutate double` (exit 1) |
| DC3 | #6 with route 3 at l = 3 on the known zeros 130l3n1 and 130l3n2 from the known value + 1e-7 | abs(s - known) <= 1e-6, last step <= 1e-10 | `c_shift` (known + 1e-5), `ell` (l = 2) |
| REG | the l = 4 and 5 analyses refuse to start unless `runs/PRED.json` exists, its sha256 equals `runs/PRED.sha`, and the issue comment with that sha is posted | exit 3 otherwise; posting the sha on the issue before the l = 4, 5 job list is started is procedure, not code | `reg_missing` (the gate reads a missing path); the unmutated gate also runs on `130l4n1` before registration (job `REG_pre`, exit 3) |
| R1 | #554 ladder (1e-6, 1e-9, 1e-12 guesses, start sigma_T) on each l = 4 and 5 mode | every member: eta < 0, abs(eta) > 3 spread, tau sign -1 and valid, abs(sigma0 - sigma_T) <= 20 abs(eta) + 2e-8 (#555's P bar); members agree to 1 % | `ell`, `qsign` (a mutated run must differ from R1 of record by more than 2 %, or fail a member) |
| RV | the ten variants of `realaxis554_check.VARIANTS` from the ladder's middle width | every variant: member_ok | (as R1) |
| D1 | #6 at rtol 1e-12 with route 3 on the two l = 4 modes at 1.30 with the largest abs(eta) of R1, six starts S1 to S6 as #560 (S1 abs(eta) + i sigma_T, S2 abs(eta) + i sigma0_554, S3 to S6 sigma0_554 + {-1e-8, -1e-9, +1e-9, +1e-8}), if none converges the same starts with the second secant point 1e-11 then 1e-12 away | root: abs(D) <= 1e-8, last step <= 1e-10, in box B = {abs(Im s - sigma_T) <= 20 abs(eta) + 2e-8, 0 < Re s <= 10 abs(eta)} | `ell` (l = 3), `p3_registered` |
| DV | the eight #6 variants from the root | spread <= 1e-8, every variant meets the root bars | (D1's) |
| DF | #549's floor fit at the root, 21 points, step 1e-14 | reported: floor, slope, position scale; `sign_resolved` iff the variant Re s range < Re s / 10 | |
| SC | #555's l = 4 and 5 predictions scored: count per star and l, and the P bar per mode | see Scoring | `sigma_shift` (sigma_T + 1e-3), `count_plus` (registered count + 1) |

Classes of a D1 mode, as #560: FOUND (root bars met in B, P bar met, DV met, abs(Re s - abs(eta_554)) <= B_ETA =
max(0.02 abs(eta_554), DV Re range, #554 variant range)); FOUND-UNRESOLVED (a root in B but a bar missed); NOT FOUND.

## Laws and series (declared before any fit)

Law forms for ln(rate) at l, sigma, with R = r_edge of the star:

* F1: ln rate = c + (2l + 2) ln(sigma R). The issue's law.
* F2: F1 with -2 ln((2l + 1)!!), the flat-space multipole normalization.
* FR: ln rate - (2l + 2) ln sigma = c + (2l + 2) ln R_eff, c and R_eff free (the law with the size fitted).
* FS: ln rate = a + b l (free slope).

Series (`ellscale556_lib.series_of`, a rule on sigma only, run before any data): from each l = 2 mode in sigma order, step to the
unused mode of the next l nearest in sigma while the step is <= 0.10; a chain shorter than 3 modes is dropped. The rule gives
1.30-C1 (130l2n1, 130l3n1, 130l4n1, 130l5n1), 1.30-C2 (n2, l = 2 to 5), 1.30-C3 (n3, l = 2 to 5), 1.30-C4 (n4, l = 2 to 4) and
1.10-C1 (110l2n2, 110l3n1, 110l4n1). C1 at 1.30 is also the lowest trapped mode series. 110l5n1 and the 1.10 l = 2 modes 110l2n1
and 110l2n3 are in no series.

Bars:

* **S** (issue): per star, F1 with one constant pooled over every l = 2 and 3 mode of the star: max abs(ln resid) <= ln 10
  (a factor 10). S passes for a star when it holds, fails when it does not; F2 and the per-series reading (one constant per
  series, bar ln 3) are reported beside it. The pooled constant is the issue's "one constant"; the per-series reading is the
  weaker law.
* **LAW** (l = 2 to 5): the same two readings on every point of every series at 1.30 and 1.10; plus FS slope b with its standard
  error per series (3 or 4 points) and FR's R_eff beside r_edge.
* **Predictions** (registered before any l = 4 or 5 analysis): from the l = 2 and 3 members of each series, the four forms
  predict ln rate at each l = 4 and 5 member: eight modes (1.30: 4 + 3, 1.10: 1; 110l5n1 is in no series and is not
  predicted). Rate of record of a mode = the median of the #554 ladder's 1e-9 member (`runs/R1_<id>.json`). `runs/PRED.json`
  holds ln rate per form and mode and the sigma_T, and its sha256 is posted on the issue before the l = 4 and 5 analyses.
* **PR** (scoring): form X holds at a mode when abs(ln(rate observed / rate predicted)) <= ln 3; X holds when it holds at
  all eight modes. The number of modes within ln 3 and within ln 10 is reported per form.

Precision (declared here):

* PV1, predicted: a registered l = 4 mode is predicted unresolved in float64 when the smallest form prediction is < 1e-15 (the
  float64 spacing of sigma near 0.3 is 5.5e-17 and #560 saw a rate range of 6.6e-17 at 2.2e-11).
* PV2, observed S-code: a mode is resolved when R1 and RV pass and abs(eta) > 3 x the variant range.
* PV3, observed D: a root is resolved when D1 is FOUND with `sign_resolved`; Re s < 1e-13 is at #6's noise floor (position
  scale 1.1e-14 to 1.5e-14 at l = 2).
* **Verdict**: l = 4 needs binary128 from the start iff any of the four 1.30 l = 4 modes fails PV2 or either D root fails PV3.
  l = 5: PV2 only. PV1 and the verdict are compared.

## Scoring of #555's registered l = 4 and 5 predictions

For each star and l the registered count is the number of modes listed above (4, 3, 1, 1). A mode is *confirmed* when R1 and RV
pass at its sigma_T (P bar of R1). The count is confirmed when every listed mode is confirmed. #555's caveat stands: counts
are lower bounds for eta of order 1e-4 or more, and modes below sigma 0.004, closer than 1e-4 to each other or within 0.005 of
1 - omega were unseen; this task does not search for unregistered modes.

## Order of work

1. This README, the scripts, `scripts/` and the star check are pushed before any run of record.
2. I, RP, RC, FP, DP2, DC3 with every mutation (planted checks pass).
3. l = 2 and 3 rates of record (RC's ladder, see A1); the S fit; `PRED.json` registered on the issue.
4. REG, then R1, RV at the nine l = 4 and 5 modes; then LAW, PR, SC, PV.
5. D1 at the two largest-rate l = 4 modes at 1.30 (a pilot of the smaller one first, stop 2 h per start set).
6. Output of record, graph, note.

Resources: at most 2 processes, nice 10, one BLAS thread, load gated below 4, no stop on memory. 8 h of compute is the cap.

## Amendments

**A1** (2026-12-05, before any run of record and before any l = 4 or 5 analysis). A dev run of RC on `130l2n1`
(`dev/smoke_dev_real.log`) recovered abs(eta) = 9.9212e-5 (known 9.9268e-5, 0.06 %) but its E1.3 spread was 1.5e-2, so
`member_ok` failed. #554's estimator samples out to 300 w with w = max(abs(eta), 1e-6), which is 0.03 here and crosses
sigma = 0 (sigma = 0.019). No bar changes: RC and R1 keep the bars above and a failure is a result.

The rate of record of a mode, defined here: abs(eta) of the ladder's 1e-9 member where the mode's R1 (RC for a known mode)
passes. A l = 2 or 3 mode whose R1 fails takes its known Re s of the table, and the source is printed in `LAW.json` and
the closing comment. An l = 4 or 5 mode whose R1 fails has no rate, is not scored and counts as not confirmed (PV2: not
resolved). The two cases are fitted and reported separately where they change a fit (every series is also fitted without
the fallback modes).

**A2** (2026-12-05, before any l = 4 or 5 analysis). DC3's first run (`logs/DC3.log`, rc 1) used the known Re s with #555's
sigma_T as the reference, and the zero's own Im s is 3.4e-6 from sigma_T (130l3n1: found 4.1804429e-5 + 0.039693443627 i, #548's
stored c01 4.180437873e-5 + 0.039693443262 i, difference 6e-10). The reference was wrong, not the bar. DC3 is rerun as DC3b
against the stored zeros `ZERO_L3` of `ellscale556_lib.py` (#548's c01 and c02, taken from `realaxis554_summary.STORED`), bar
and mutations unchanged (jobs `DC3b`, `DC3b_c_shift`, `DC3b_ell`). The first run stays on record as a failure of the check as
first written. The sigma_T of the table are #555's registered values and are not zero positions (the P bar of R1 absorbs
this: 20 abs(eta) + 2e-8).

**A3** (2026-12-05, before any R1 of record and before any l = 4 or 5 analysis). RP as declared **FAILED**: 10 of 480 barred
cases at l = 4 (`runs/RP_4.json`, rc 1) and 8 of 384 at l = 5 (`runs/RP_5.json`, rc 1). Every one of the 18 failures has width 1e-13, variant `neighbor` and ladder guess 1e-6: the 1e-6 member captures the planted
neighbor pole at +-5e-5 (a self-consistent mode, sign(eta) = tau sign), while the 1e-9 and 1e-12 members find the plant. The
declared bar demanded every ladder member right. R1 does not use a member alone: it accepts a ladder only when the three eta
agree within ETA_AGREE = 1 %, so a captured neighbor is rejected there. The failed check stays failed in the record and in
the closing table. The jobs that waited on it (`RP_4_conj`, `RP_4_rate2`, `RP_4_noise`, the R1 jobs at the known modes and
their mutations) exited 99 without running; their logs are in `runs/skipped_A3/` and the jobs are requeued under the same
names. Added, as the gate for what follows (not as a replacement of RP):

- **RP-L** (`ellscale556_rpl.py`, jobs `RPL`, `RPL_conj`, `RPL_rate2`, `RPL_noise`, `RPL_dropagree`): R1's ladder rule on the
  rows of RP_4 and RP_5. Bars on the barred widths: (a) no accepted ladder is wrong (middle eta within EPS_BAR of the plant,
  planted sign and delay sign); (b) no ladder rejected at 1e-5, 1e-8, 1e-11. Rejections at 1e-13 are reported, with no bar.
  It does not test the P bar (the rows store no position; RC tests it). Mutations: `conj`, `rate2`, `noise` on the planted
  run (the RP_4 mutation jobs, whose rows RP-L reads) and `--mutate=dropagree` (accept on the first member alone); each must
  exit 1.
- **Floor for the S code**: a rate below 1e-11 is not resolved by the S code in PV2, since the per-member RP bar holds
  only down to w = 1e-11. R1 and RV at smaller |eta| are still run and reported.
- RP-L gates the R1 jobs (`RPL=0` and the four mutations at 1). The coordinator may overrule A3; the l = 4 and 5 results
  then carry "numerical evidence under A3, RP as declared not met".

**A4** (2026-12-05, coordinator's condition on A3, declared before any l = 4 or 5 run). A l = 4 or 5 mode whose recorded
|eta| (the 1e-9 ladder member of R1) is below the S-code floor ETA_FLOOR = 1e-11 is reported as "below floor, class
undetermined" with its sigma0 and |eta| bound (the largest |eta| among the fitted ladder members). It is neither confirmed
nor missed in #555's count (SC), and it is neither held nor missed by a prediction in the law scoring (PR): the registered
count of PR is the number of predicted modes not below floor. The floor takes precedence over an R1 verdict. SC passes iff the
listed count equals #555's registered count and no listed mode is missed (not confirmed and not below floor). Check FL
(`ellscale556_fit.py --mode=floor`, jobs `FL`, `FL_floor_off`): six synthetic R1 files, eta 5e-12, 2e-11, 9.99e-12, 1.0001e-11,
3e-14 (R1 failing) and a failed middle member; the class and the rate-of-record rule must come out as written;
`--mutate=floor_off` sets the floor to 1e-30 and must exit 1. FL gates the l = 4, 5 R1 jobs.


### Stage D launch (2026-12-05)

R1 at the four l = 4 modes of 1.30 gave |eta| 2.19e-05 (n1), 1.81e-06 (n2), 2.14e-08 (n3), 1.48e-08 (n4), so D1 runs on n1 and n2 as declared.
The pilot is the smaller, n2 (`scripts/jobs_d1.txt`, started at once). n1 (`scripts/jobs_d2.txt`) starts when queue C has finished, so at
most two processes run. Each job stops at 2 h (the runner's `timeout 7200`). The mutations run only after their mode's D1 job ends.

## Result of record (2026-12-05)

`phase2/nonradial/ellscale556_output.txt` (branch `wip/i556-ell-scaling`; `ellscale556_output.sh` regenerates it from `runs/`) is the record. It exits 1
with four failed checks, all reported and none changed:

| check | outcome | cause |
|---|---|---|
| RP | FAIL as declared, 18 of 864 barred ladder cases (l = 4: 10, l = 5: 8) | all at width 1e-13, variant `neighbor`, guess 1e-6 (A3) |
| RC | FAIL, 130l2n1 | R1 fails on the sigma = 0 window; the known Re s is used (A1) |
| D1-mut-130l4n1 | FAIL, `p3_registered` exits 0, `ell` exits 1 | the root is found without route 3 (Re s 2.2e-5) |
| D1-mut-130l4n2 | FAIL, `p3_registered` exits 0, `ell` exits 1 | the same (Re s 1.8e-6) |

RP-L, FL, DP2 (its `p3_registered` fires), DC3 (A2), REG, R1, RV, R1-mut, SC (both mutations fire) and D1 for both modes pass. D1 `p3_registered`
is a failed check, not a pass: route 3 is not exercised by a real root at |eta| >= 1.8e-6. Nothing was run at l = 4 below that (130l4n3 and 130l4n4
at 2.1e-8 and 1.5e-8 are a recommended task). Scoring: 9 of 9 registered #555 modes confirmed, none below the floor. Precision: l = 4 needs
binary128 from the start is False (PV1 none, PV2 all, PV3 both). Laws: F1 0 of 8 within a factor 3, F2 1, FR 4, FS 5; no form holds (PR).
`ellscale556_rates.svg` is the graph (`ellscale556_graph.py`), `ellscale556.md` in the worktree is the proposed text.
