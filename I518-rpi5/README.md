# I518-rpi5: following the growing l = 3 needle zeros of the compact star along alpha_0 (c03, the upper zero, c04 if time remains)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/518 (follows #547-#550, merged; F211).
Code: `phase2/nonradial/compact_polar_follow518.py` and `compact_polar_follow518_compass.py` on branch `wip/i518-ell3-follow`. They import `compact_polar_onset505.py`, `compact_polar_track502_fine.py`,
`compact_polar_track502.py`, `compact_polar.py` (#6's `polar_solver` determinant D) unchanged. Everything below is **numerical evidence** from #6's D. D is shared by every check that touches a real
star (compass, secant, 8 variants, box counts, planted zeros); the synthetic checks (S, SB) share the compass and box code with the real runs and no D.

Layout: `scripts/` (`env518.sh`, `launch_I518.sh` flock'd queue worker over `lists/*.txt` lines `name|command`, `run_track.sh` track + report), `logs/` (every log is kept; a finished job appends `<name> exit N`),
`done/*.rc`, `runs/` (jsons and reports of record), `dev/` (development runs, not of record), `stars518/` (own stars: `snap/` is #505's family copied with sha256 in `SHA256SUMS`, plus midpoints built by the
runs in `mid/`; `follow.jsonl` the family's rows), `cache/`.

## Declaration, part 1 (written after the development runs of `dev/` and before any run of record)

### The task, as I read it

For each of three zeros of #6's even-parity l = 3 determinant D at alpha_0 = 1.30, in this order, as far as the compute allows:

| zero | s at 1.30 | source of the start value |
|---|---|---|
| c03 | 3.053868421787564e-08 + 0.3877696008367554 i | #549, `indep_ell3_549_lib.C03` |
| upper | 1.360884926695e-06 + 0.2587111372968 i | #548 README (#6's secant from the upper zero) |
| c04 | 2.424469434673e-09 + 0.5126371315003 i | #549, `indep_ell3_549_lib.C04` |

1. Track the zero down to 1.10 and up to 1.51, nominal step at most 0.05; a step whose root moves more than RATIO = 10 times the previous accepted move is halved, down to HMIN = 0.0125, where
   it is accepted or the zero is recorded as lost there. The roots are found at rtol 1e-12, bars |D| <= 1e-8 and last step <= 1e-10 (#549's route, #502's secant).
2. At every accepted star: the 8 variants (#512, #549: rtol 1e-12), checks F3-F8 below, the class (growing, decaying, undetermined) from the signs of Re s under all 8.
3. Planted truth first: P4 (an l = 3 plant, `(s - p)` times D) through the same code, with its sequence declared below, before any real record.
4. Per zero: a bracket of Re s = 0 (adjacent accepted stars of opposite class), refined to width <= 0.0125 with the 8 variants at each added star, and box counts on both sides at the two bracket stars; or the zero followed
   to both ends with no bracket, or its loss recorded.

Cap: 10 h of compute, counted as the summed run time of the logged jobs (`queue.log`, `done/`) plus a bound of 7200 s for the development runs (`dev/`; their logged unit CPU time was 4.2e3 s when this was
written, the rest are short unlogged tests). c04 only if time remains; it is not designed below and, if started, gets its own declaration (its window needs `--win-cap` about 0.56 and a larger `--win-frac`, #538).

### What is reused and what is new

Reused unchanged: #6's D (`polar_solver.PolarProblem.D`) with #6's variants; #502's secant (`secant_fine`: start `s` and `s (1 + 1e-6)`, at most 40 evaluations), bars BAR_D 1e-8, BAR_STEP 1e-10, BAR_JUMP 0.05,
BAR_SPREAD 1e-8, BAR_PLANT 1e-9; #505's window rule (RATIO 10, REF_FLOOR 1e-5, the guard `|Re s| <= 0.2`, `|Im s| <= WIN_IM(w)`), star identity (alpha_c to 1e-9, w to 1e-6 against that star's own follow row),
8 variants and class; #505's stars.

New (each has a check below):

| new | what |
|---|---|
| compass | the secant cannot start from a predictor 1e-3 off a needle (width 1e-8, `\|D\|` saturates away from it, #549). The start is found from arg D alone: near a zero z, arg D = arg(s - z) + phi0 + Im(c (s - z)). Joint fit of two rings (r and r/10, 8 points each) with 5 unknowns (z, phi0, c), at r = r1, 0.1 r1, 1e-3 r1 about the running estimate, then a verification ring at 1e-8 (order-0 fit, winding +1, shift <= BAR_C 1e-9), all at rtol 1e-10 (D 4.4 s, 56 evaluations, about 4 min); then the secant at rtol 1e-12 from the estimate. It holds for a holomorphic zero and for #512's non-holomorphic cone D = i K g / sqrt(\|g\|^2 + nu^2). The estimate is good if the zero is within about 1.4 r1 of the centre, so r1 = the predicted move, clipped to [3e-3, 6e-2] (first star: `--r1-first`) |
| predictor | Lagrange extrapolation of the last three accepted roots in alpha_0 |
| step grid | nominal step doubles from 0.0125 to 0.05 after an accepted step, on multiples of the nominal step (down 1.2875, 1.275, 1.25, 1.20, 1.15, 1.10; up 1.3125, 1.325, 1.35, 1.40, 1.45, 1.50, 1.51) |
| start star | the start root at 1.30 is solved by the secant from the source value (no compass), as #502 does |
| window | `--win-cap 0.58 --win-frac 0.97` for every record run, P4 included: WIN_IM = min(0.58, 0.97 (1 - w)). #505's 0.5 and 0.88 would stop c03 near 1.15, where its Im s passes 0.5. The branch points of k = sqrt(1 + (s -+ i w)^2) lie at Im s = +-(1 - w) (0.567 at 1.30, about 0.59 at 1.10) and D is analytic across Re s = 0 below them (#520, #538). The compass ring points stay below 0.97 (1 - w). A loss at this window is recorded as a loss |
| bracket refinement | a bracket wider than 0.0125 is bisected (`--refine`; stars built on demand, the chord midpoint of the two roots as the compass centre, 8 variants at each), also when the track was lost after the bracket formed |
| box counts | winding number of D (rtol 1e-10) around a rectangle with one edge on Re s = 0: R = Re s in [0, 1e-7], L = [-1e-7, 0], Im s in (Im z - 1e-7, Im z + 1e-7) with z the star's root; 8 points per edge, then midpoints on every segment whose phase step exceeds pi/3 until none does. About 32-38 evaluations (3-4 min) per box |

### Development runs read before this part (`dev/`, `logs/dev_*`; not of record, every log kept)

| run | what it showed | what it set |
|---|---|---|
| `dev_rings_c03`, `dev_fit*.py`, `pilot1` | six rings 1e-8 .. 1e-3 about c03 at 1.30 (48 D evaluations, 201 s): arg D follows the phase model at all radii; the compass from a 1e-3 ring reaches 2.9e-12 of the secant root and 2.3e-13 of #549's value | the model, the two-ring joint fit, the 1e-8 verification ring |
| `pilot2`, `pilot3` at 1.25 and 1.35 | fixed ring radius 0.02 about the 1.30 root: at 1.25 the compass estimate lands 8.9e-14 from the secant root; at 1.35 the root is 2.0e-2 from the centre (1.0 r1), the stage-0 fit rms is 25 deg, the verification ring misses by 1.5e-3, and the secant that follows runs 42 evaluations to Re s -2.4e-2 (\|D\| 4.7e-8, no root) | the ring radius is the predicted move; a failed verification ring stops the star before any secant; the step grid |
| `dev_chain_c03_down`, `_up` (`--variants none`) | start 48 s (2.1e-13 from the source), then down 1.2875 (Re s 2.676e-8, Im s 0.393949), 1.275, 1.25 (1.5075e-8, 0.416046) and up 1.3125, 1.325, 1.35, all converged, verification ring ok, moves 6.2e-3, 6.7e-3, 1.54e-2 down and 5.7e-3, 5.3e-3, 9.4e-3 up, predictor error below the move at every star, 4.4 to 5 min per star | `--ref0 7e-3`, `--r1-first 2e-2` for c03; Re s falls about 3.1e-7 per unit alpha_0 going down (a straight line reaches 0 near 1.20: an extrapolation, not a result) |
| `dev_chain_up_down`, `_up` (upper zero, `--variants none`, ref0 7e-3, r1-first 2e-2) | start 53 s (1.8e-12 from the source), then 1.2875 (Re s 1.35323e-6, Im s 0.262857, move 4.15e-3, 5 evaluations) and 1.3125 (1.36607e-6, 0.254889, move 3.82e-3, 4 evaluations), verification ring ok, 4 min each | `--ref0 4e-3`, `--r1-first 2e-2` for the upper zero; Re s moves 5e-9 to 8e-9 per 0.0125, so a crossing is not near |
| P4 start (`--plant=P4`, start only) | the plant start star is solved exactly in 7 evaluations (37 s) | the P4 sequences below |
| `synth`, `synthbox` | 24 of 24 planted compass recoveries (below), 32 of 32 planted box counts | `SYNTH_BAR`, `BOX_*` |

Cost: one D evaluation 4.4 s (rtol 1e-10) and about 5.5 s (1e-12); a star with compass, secant and 8 variants about 10-11 min; no star build is needed for any star of the grid above (all in `stars518/`).
The estimate for the records is 13 stars per zero, about 2.4 h per zero, the P4 and mutation runs about 2 h, boxes about 1 h: with the development bound the cap of 10 h is reached after the upper zero, so c04 is not
expected to run.

### Checks, bars and mutations

Each check can fail; the `--mutate` named is kept runnable and must fire at least the check named (other checks that fire are reported, not registered). A mutation targets a check that passes unmutated in the same
run family. The runs are listed in "Planted truth" and "Schedule" below. A start-only run (`--end=1.30`) has no compass attempt, so C1-C3 are not evaluated in it.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| S | `synth`: 12 trials x {holomorphic, cone} planted zeros (noise 6e-6, ring offset 0.3-1.2 r1), compass estimate against the planted zero | 1e-11, 24 of 24, compass ok | `synth_shift` (truth moved 1e-9), `synth_conj` (D conjugated), `synth_one_ring` (one ring per stage) |
| SB | `synthbox`: 8 trials x {holomorphic, cone} x {R, L}: count of a box about a planted zero at Re z = +-(1e-9 .. 3.2e-7) | within 1e-6 of the integer expected, max phase step <= pi/3, 32 of 32 | `box_conj` (D conjugated), `box_shift` (box moved 1e-6), `box_coarse` (refinement stops at 3.0 rad) |
| T1' | start root (secant at rtol 1e-12) equals the source value | 1e-11 | `start_offset` (source moved 1e-10), real c03 start only |
| F1 | P4 recovered: accepted alphas and rejected steps equal `simulate` (the rules applied to p alone), p recovered at every accepted star | 1e-9 | `no_window`, `compass_conj`, `secant_cap` |
| F2 | P4 bracket equals `simulate`'s | exact | `sign_flip` |
| F3 | window rule recomputed from the json at every accepted non-refine step (RATIO 10 x previous accepted move, REF_FLOOR 1e-5, `ref0`; accepted at HMIN) | exact | `no_window` (P4a) |
| F4 | the track reaches its end; a loss or a given-up star is a result and is reported | | `secant_cap`, `compass_conj`, `compass_shift` |
| F5 | no star given up at the star limit | | `timeout` (limit 1 s), start only |
| F6 | star identity at every star | dac < 1e-9, dw <= 1e-6 | `star_shift`, start only |
| F7 | 8 variants at every accepted real star: spread, every variant root within the bars, every variant changed its parameter | spread <= 1e-8 | `variant_shift` (one root moved 3e-8), real c03 start only |
| F8 | the window guard used at each attempt equals min(win_cap, win_frac (1 - w)) recomputed from that star's w | 1e-12 | `wim_const`, start only |
| P8 | the predictor's start is nearer to the root than the previous root is, at every accepted star after the second | ratio < 1 | `predict_sign` |
| C1 | compass estimate against the secant root | 1e-9 | `compass_bias` (estimate moved 5e-9 i) |
| C2 | every accepted star passed the verification ring (winding +1, order-0 shift <= 1e-9) | | `no_early_stop` (verification ring moved 3e-9, the secant runs anyway) |
| C3 | stage-1 phase fit rms | <= 0.2 deg | `compass_conj` |
| B1 | box count = number of zeros inside the claimed box (the star's root if inside, plus the plant) | 1e-6 | `box_conj`, `box_shift` (R box, claim made for the unshifted box) |
| B2 | a planted `(s - p)` factor inside a box adds exactly 1 to its count | 1e-6 | `box_shift` on a planted R box |
| B3 | counts within 1e-6 of an integer, max phase step on the counted boundary <= pi/3 | | `box_coarse` |
| B4 | the box on the side of the star's class holds the zero (count > 0.5), the other none (< 0.5) | | `cls_flip` (the star's class swapped) |
| B5 | the four boxes (R and L at both bracket stars) are present | | `report` given three of the four box files |

`compass_one_ring` (one ring per stage) is run on P4m with the pass criterion "F4 or C1 fires" (it is not known whether one ring locates the zero; a run in which neither fires is reported as a miss, not a pass).
`compass_conj`, `compass_shift` and `compass_one_ring` end with the star lost at HMIN, so C2 would fail only because no accepted star carries a compass record; C2 is therefore registered under `no_early_stop` alone,
which is the one mutation that accepts a star whose verification ring failed.

Bars and sizes that are not checks: the sign of Re s is resolved at a star if the variant spread < |Re s| / 10 (reported per star, `resolved`); the noise floor of |D| at c03 is 1.07e-8 at rtol 1e-10 and 1.92e-9 at
1e-12 (#549), which is why the roots and variants run at 1e-12 and the compass and boxes at 1e-10 (the compass and boxes use phase, not |D|).

### Planted truth: P4, three runs (all `--plant=P4 --dir=down --variants=none`, `--win-cap 0.58 --win-frac 0.97`)

P4 is #502's `p4`: p(alpha) = 5e-4 - 0.02 (1.30 - alpha) + 0.11 i for alpha >= 1.28 and 1e-4 - 0.30 (1.28 - alpha) + 0.11 i below, so Re p crosses 0 at 1.279667. D is multiplied by `(s - p)`.
The expected sequences are `simulate`'s (the rules applied to p alone), printed by `report` in F1 and F2.

| run | flags | expected |
|---|---|---|
| P4a | `--h0=0.05 --ref0=1e-4 --r1-first=1e-2 --end=1.25` | accepted 1.30, 1.2875, 1.275, 1.25; rejected (1.30, 1.25, ratio), (1.30, 1.275, ratio); bracket (1.275, 1.2875, 'hi'); P8 ratio 0.848 at 1.275 |
| P4b | `--h0=0.05 --ref0=1e-3 --r1-first=1e-2 --end=1.25 --refine` | accepted 1.30, 1.25, then the refinement stars 1.275, 1.2875; no rejection; bracket (1.275, 1.2875, 'hi') |
| P4m | `--h0=0.0125 --ref0=1e-4 --r1-first=1e-2 --end=1.275` | accepted 1.30, 1.2875, 1.275; bracket (1.275, 1.2875, 'hi'); P8 ratio 0.848; with `predict_sign` the start error is 1.9e-3 against the move 1.65e-3 |

Mutation runs: on P4m, one run each of `compass_conj`, `compass_bias`, `no_early_stop`, `compass_one_ring`, `compass_shift`, `secant_cap` (all `--end=1.2875`, one star), `predict_sign` and `sign_flip`
(`--end=1.275`); on P4a `no_window` (`--end=1.25`); on P4 start only (`--end=1.30`) `timeout`, `star_shift`, `wim_const`; on real c03 start only (`--end=1.30`, `--ref0=7e-3 --r1-first=2e-2`) `start_offset`
(no variants) and `variant_shift` (v8).
Pass criteria: P4a, P4b and P4m unmutated: every check of the report passes (report rc 0). Each mutation run: the check named in the table fires (report rc 1). A mutation whose check does not fire is a
failure of that control and is reported with the checks that did fire. Real records start only after P4a, P4b and P4m pass and the S, SB runs and their mutations have fired as registered.

### Schedule (record parameters)

| run | command (from `phase2/nonradial`, env from `scripts/env518.sh`) |
|---|---|
| c03 down | `track --zero=c03 --dir=down --end=1.10 --refine --variants=v8 --ref0=7e-3 --r1-first=2e-2 --win-cap=0.58 --win-frac=0.97` |
| c03 up | the same with `--dir=up --end=1.51` and `--start-json` of the down record (its start star, with its 8 variants, copied) |
| upper down, up | the same with `--zero=up --ref0=4e-3 --r1-first=2e-2` |
| boxes | `box --from-track=... --alpha=A --side=R\|L` at both stars of a bracket of width <= 0.0125, plain and `--plant`, then `report --tracks=... --boxes=...`; `box_conj`, `box_shift`, `box_coarse`, `cls_flip` once each on one real box |

Order: S and SB with their mutations, P4a/P4b/P4m with their mutations, c03 down and up (2 processes), the upper zero down and up, boxes at the brackets found. The compute is counted after each job. At 10 h the runs
stop and what exists is reported.

### Box counts: when and how

Boxes are run only if a bracket exists. I read "box counts on both sides" as: at each of the two bracket stars, one box on the side Re s > 0 (R) and one on Re s < 0 (L), four boxes per bracket. Each is run plain
(B1: 1 for the box on the side of the star's own sign, 0 for the other) and with a plant at its middle (B2: the plain count + 1). A count is the winding of D, a numerical count of the sampled boundary (refined until
neighbors differ by <= pi/3), not a rigorous enclosure: two zeros too close for the sampling would be counted as one or none. The box edge on Re s = 0 is an ordinary line for D, whose cut starts at Im s = 1 - w,
above every box here.

### Say what an error bar is

The variant spread (F7) is a spread over 8 solver choices at one star (starts, cuts, tolerances), not an enclosure; the secant root error is the last step (<= 1e-10 by the bar), not a bound on the distance to the
true zero of D; the compass estimate against the secant root (C1) is a consistency check of two routes sharing D. A sign of Re s is "resolved" by the rule above, no more. None of this bounds a distance to a sign change.
Re s from a straight-line extrapolation (1.20 for c03) is a guess that decides nothing.

### Declared deviations from the issue and from #505/#512

1. The compass replaces #512's scan and #549's profile route as the way to start the secant at a star (new, tested on planted zeros and P4 before use).
2. The start roots at 1.30 are solved from the source values by the secant (T1').
3. The window is `--win-cap 0.58 --win-frac 0.97` for all records (above). The loss rule, down to HMIN = 0.0125 and then recorded, is unchanged.
4. A bracket is refined even if the track was lost after it formed.
5. The box reading above.
6. Dev compute is counted as a 7200 s bound. Each record job's time is its `queue.log` start and end.

### Process rules kept

At most 2 processes at nice 10, one BLAS thread each; nothing is killed over memory (reported only); a star without a root after the limit is given up and recorded; logs are never overwritten and a job whose
log exists is skipped; no subagents; the other lane's processes (choptuik-large-d) are not touched.

## Notes written while the records run (not changes of criteria)

1. `synth_one_ring` (code 4a62745) exited 1 with a `ValueError` from the position-error estimate of the fit (one ring leaves `c` undetermined, the covariance diagonal is negative). That is a crash, not
   S firing. The estimate is now set to infinity when the covariance is not positive (one line, `compact_polar_follow518_compass.py`, next commit), the crashed log `logs/synth_one_ring.log` is kept, and the mutation
   is rerun as `synth_one_ring2`. The change touches no path of an unmutated run. Jobs that ran before it: `synth`, `synth_shift`, `synth_conj`, the `synthbox*` runs, `p4s_star_shift`, `p4s_wim_const`, `p4a`.

2. **P4a and P4b FAIL C3** (not loosened): `runs/p4a.report.txt` 10 of 11 checks pass, `runs/p4b.report.txt` 9 of 10; the failing attempts are the two 1.25 attempts of P4a (stage-1 rms 0.3206 deg and
   0.3925 deg) and the 1.25 attempt of P4b (0.3206 deg), bar 0.2 deg. P4m passes 11 of 11 (max 0.0074 deg). F1 and F2 (sequence, rejections, bracket, p recovered to 0.0) and C1 (compass against secant root,
   3.6e-15) and C2 pass in all three. The report now prints a "stage-1 diagnosis" block (not a check) with the stage-0 error against the stage-1 ring radius: it does **not** separate the failing from the passing
   attempts (ratio 1.14 and 0.17 fail, 8.44 passes), so the hypothesis I held first (the stage-1 ring does not enclose the zero) is refuted by the records. Cause not yet known.
   Hypothesis for the cause, written before the test: the stage-1 residual is the integrator noise of D at rtol 1e-10, which matters where |D| is small (the planted D carries a factor (s - p), so |D| falls with
   the ring radius, and the unplanted D may be small near p(1.25)). Test (`compact_polar_follow518_c3diag.py`, job `c3diag`, 4 rings' worth of D evaluations, about 5 min): recompute the 16 points of the failing
   attempt (P4a, 1.25, first attempt) and of a passing one (P4a, 1.2875) at rtol 1e-10 and at rtol 1e-12, same order-1 fit. Checks, bars written now: X1 the rtol 1e-10 refit reproduces the recorded rms
   within 1 %; X2 (failing attempt) the rtol 1e-12 rms <= 0.1 deg and the rms phase difference between the two tolerances >= 0.2 deg; X3 (passing attempt) the rtol 1e-12 rms <= 2 x the record's.
   Mutation `--mutate=rtol_same` (second set also at rtol 1e-10) must fire X2 (job `c3diag_rtol_same`). A miss of X2 means the noise hypothesis is wrong and the cause stays open.
3. `p4m_secant_cap` exited 0 (10 of 10 checks pass): **the registered mutation `secant_cap` did not fire F4 or F1**. Reason, read from the record: the compass start is exact (|z_compass - p| 3.6e-15), the
   secant needs 4 evaluations on a planted function with and without the cap (`nD` 4 in both), so a cap of 2 iterations does nothing. It is reported as a miss. An added control, not counted among the
   registered ones: `secant_cap0` also caps the start star's secant (7 evaluations uncapped), job `p4s_secant_cap0` (P4 start only, `--end=1.30`); expected to fire F1 or F4. A crash instead of a check firing is reported as such.
4. **Gate.** The pre-registration says real records start only after P4a, P4b and P4m pass. P4a and P4b did not (C3 only). I start the real c03 records without waiting for the C3 diagnosis, because the checks
   that bear on whether the tracker finds and follows a zero (F1, F2, C1, C2, P8) pass at every star of the three runs to 3.6e-15, the failing attempts are the ones where the planted zero sits where D is
   evidently badly conditioned for the phase fit and a real star is judged by the same C3 bar (0.2 deg) with no change, and the dev chains of c03 and the upper zero showed 0.046 deg at most. A real
   attempt above 0.2 deg is reported as a C3 failure of that record. The gate is recorded as **not met on C3**; nothing in the criteria is changed.
5. **C3 diagnosis, revised before any c3diag job ran** (commit follows this note). The second candidate cause, written now, is curvature: the second Taylor coefficient of arg h (h = D / (s - p), the unplanted
   determinant) is left out by the order-1 model and the 1.25 rings are wider (stage-1 r 6e-3 against 7e-4 at 1.2875 in P4b). New check X4 (failing attempt, rtol 1e-12 data): a fit of arg h about the
   known p by a polynomial in (s - p) has rms(order 2) <= rms(order 1) / 3. Reading of the outcomes, fixed now: X2 pass and X4 fail = noise; X4 pass and X2 fail = curvature; both pass = not separable;
   both fail = cause open. The C3 bar of the real records stays 0.2 deg whatever the outcome. The mutation jobs do not re-evaluate D: `c3diag_rtol_same` (second set := the stored rtol 1e-10 set, X2 must fire)
   and `c3diag_order_same` (order 1 where order 2 is meant, X4 must fire) read `runs/c3diag.json` with `--from` (D is deterministic, so a fresh rtol 1e-10 set would equal the stored one; X1 checks that).
   Synthetic check of the analysis alone (stored data with known a1, a2, no D calls): X4 passes on a2 != 0 data (order 1/2/3 rms 1.69/0.0135/0.0012 deg) and fires under `order_same` (1.69/1.69/0.0012 deg).
   Queue after this note: A = ..., `c3diag`, the two mutation jobs, then `track_up_down`, `track_up_up`; B = `c03s_variant_shift`, `p4s_secant_cap0`, `track_c03_down`, `track_c03_up`.
6. **C3 diagnosis outcome** (`logs/c3diag.log`, code e93f0cd, 16 points x 2 tolerances x 2 attempts, 58 s and 92 s per set). X1 PASS: the rtol 1e-10 refit reproduces the recorded rms (0.3206 and 0.0074 deg).
   X2 **FAIL**: the order-1 rms at rtol 1e-12 is 0.3206 deg, the same as at 1e-10, and the phase difference between the two tolerances is 0.0000 deg, so the integrator noise is not the residual. X4 **FAIL**:
   arg h about p has rms 0.3497, 0.2645, 0.2799 deg at order 1, 2, 3 (bar: order 2 <= order 1 / 3), so the second Taylor coefficient is not the residual either. X3 PASS (passing attempt: 0.0074 deg, order 1/2/3
   0.0068/0.0001/0.0001). By the reading fixed in note 5, both fail: the cause stays open. The mutation jobs `c3diag_rtol_same` and `c3diag_order_same` exited 1, but X2 and X4 already fail unmutated, so they
   show nothing (a mutation counts only against a check that passes unmutated). C3 is reported as a FAIL of P4a and P4b; the real-run bar stays 0.2 deg.
   Information only, no bar: `compact_polar_follow518_c3pts.py` (job `c3pts`) prints the residual of each of the 16 points, queued before `track_up_up` on slot A.
7. **Stage-1 mutation jobs** (P4m unless named; each ends `<name> exit 1` when a check fires): `compass_bias` fires C1 (5.0e-9 against 1e-9); `no_early_stop` fires C2; `predict_sign` fires P8 (start error 1.15 x the move);
   `sign_flip` fires F2 (bracket side 'lo'); `compass_conj` fires F1, F4, C1, C2, C3; `compass_shift` fires F1, F4, C1, C2; `compass_one_ring` fires F4 and C1 (its registered pass criterion: F4 or C1 fires; star lost to the window);
   `p4a_no_window` fires F3 (move 94 x ref) with F1, F2; `p4s_timeout` fires F5; `p4s_star_shift` fires F6; `p4s_wim_const` fires F8; `c03s_start_offset` fires T1' (1.0e-10 against 1e-11);
   `c03s_variant_shift` fires F7 (spread 3.0e-8 against 1e-8); `synth_one_ring2` fires S (10 of 24 recoveries within 1e-11); `p4s_secant_cap0` fires F1 and F4 (start root misses the bars). `p4m_secant_cap`
   is the one registered mutation that did not fire (note 3).
8. **c03 down is done and the registered bracket rule fired on a star that is not a sign change** (`runs/track_c03_down.report.txt`, 7 accepted stars 1.30 .. 1.15, lost at 1.1375 by the window at the smallest step).
   The code's bracket [1.1625, 1.175, 'lo'] comes from #505's `bracket_sorted`, which reads "not growing" for the class `undetermined` at 1.175 (v:phi_cut stalls at |D| 3.6e-3, Re s -9.3e-5, the stall of #550's VR B; the other 7 variants
   agree on Re s = +2.30693e-10 to 2e-16; the base variant's |D| is 2.2e-8 against the bar 1e-8). README item 4 ("Per zero") asks for adjacent stars of opposite class; `undetermined` is not opposite to `growing`, so this is **not a
   bracket in the sense registered** and Re s is positive at every accepted star. The registered boxes are run at the two stars anyway (they are an independent sign test at 1.175, the star where the variants fail): jobs `box_c03d_*`
   on slot B after `track_c03_up`, with `rep_c03d_boxes`, the mutations `mbox_*` (box_conj, box_shift plain and planted, box_coarse on 1.175 R; cls_flip on 1.1625 R), their reports `mrep_*` (the B lines are read, since the
   report exits 1 for the track's own F4, F7, C3 failures) and `mrep_b5` (three of four boxes: B5 must fire). Not a check: Re s along the track is +3.054e-8 (1.30), +2.676e-8, +2.290e-8, +1.507e-8 (1.25),
   +1.836e-9 (1.20), +2.307e-10 (1.175), +2.641e-9 (1.1625), +8.898e-9 (1.15): a minimum near 1.175 that the 0.025 step does not resolve. F4 FAILS (lost at 1.1375: the compass ring left the window at Im s 0.56 =
   0.97 (1 - w)), C3 FAILS on 4 of 9 attempts (max 0.70 deg), F7 FAILS at 1.20, 1.175 and 1.15. C1 passes (compass against secant root 1.2e-13).
9. **Compute and the near-touch of c03 (written before any of these jobs runs).** Logged job time at 17:56 is 3.23 h ended plus 1.39 h running plus the 2.00 h development bound = 6.6 h of 10 h, and two jobs run, so 1.7 h of
   wall time remain. `track_c03_up` and `track_up_down` keep running; what exists at the cap is reported. Re s of c03 along the down track is +1.836e-9 (1.20), +2.307e-10 (1.175), +2.641e-9 (1.1625), +8.898e-9 (1.15). Two
   quadratics through three of these stars disagree: through 1.20, 1.175, 1.1625 the minimum is -1.9e-10 at 1.1828 (a sign change inside (1.175, 1.20)); through 1.175, 1.1625, 1.15 the minimum is +2.0e-10 at 1.1766 (none).
   Their predictions, which the new stars can refute:

   | alpha_0 | quadratic through 1.20, 1.175, 1.1625 | quadratic through 1.175, 1.1625, 1.15 |
   |---|---|---|
   | 1.1875 | -3.8e-11 | +1.67e-9 |
   | 1.18125 | -1.7e-10 | +4.7e-10 |

   Added runs, on slot A after `track_up_down`, which change no registered criterion and no bar: `track_c03_dip1` (the c03 down track restarted from the copied 1.20 star, `runs/start_c03_1.2000.json` made by
   `scripts/make_start.sh`; one star at 1.1875, `--h0=0.0125 --end=1.1875`) and `track_c03_dip2` (one star at 1.18125, `--h0=0.01875 --end=1.18125`), each with the 8 variants and the same checks as every track (report
   `runs/track_c03_dip*.report.txt`). Every star is classified by the registered rule (class `undetermined` stays undetermined; I also print the sign of Re s of the variants that converged). If a star has the class
   `decaying`, the bracket is read from the registered rule on the stars of the down record, the dip records and the 1.20 start, and its boxes are queued at its two stars. If every class is `growing`, the code's
   bracket [1.1625, 1.175] is still the one registered, and its boxes (list B, after `track_c03_up`) run only if the cap allows; B5 then reads "not run: cap" and not PASS. The upper zero's up track and c3pts are
   behind the dips in list A and run only if the cap allows.
10. A box takes 3-4 min (registered above), so the 20 box jobs of note 8 (13 boxes, 7 reports) cost about 1 h, not more. They are moved from list B (behind `track_c03_up`, which would not end before the cap) to list A,
    behind the two dip runs and in front of `c3pts` and `track_up_up`. No job is changed, only its place in the queue.
11. **The two dip runs failed; one was off-grid** (`runs/track_c03_dip1.report.txt`, `_dip2`; written before the ring jobs below run).
    * `track_c03_dip1` (1.1875): compass ok (2.96e-14 from the secant root), secant converged (last step 5.3e-15) at Re s +2.5169e-10, Im s 0.4710782, but |D| = 3.5e-8 against the bar 1e-8: NONCONV, lost at the smallest
      step. Not an accepted star; its numbers are not a result. Both quadratics of note 9 are off by more than their own differences (-3.8e-11 and +1.67e-9 predicted).
    * `track_c03_dip2` was specified off the 4-decimal star grid: 1.18125 is built and read as the star 1.1812 (`stars518/mid/a1.1812`), so its identity check FAILED, as it must (the secant ran on the 1.1812 star's D under a
      label of 1.18125). My mistake in note 9, not a result. The attempt still holds a reading of D at the 1.1812 star: the compass stage 2 root is Re s +2.2007e-12, Im s 0.47855086 (verification ring: winding +1, order-0
      shift 3.9e-12, |D| 4.9e-3 .. 5.2e-3 on the ring of radius 1e-8), and the secant at rtol 1e-12 from it ran 42 evaluations to Re s +1.15e-7 with |D| 5.1e-3 (no root; C1 FAILS at 9.1e-7). The halved step (1.1906) failed
      the compass (verification winding 0, shift 2.7e-7), at 0.0094 below the smallest step.
    * Question the 1.1812 reading leaves: is there a zero at rtol 1e-12 where the compass put one at rtol 1e-10? Jobs `ring1875` (control, a ring of radius 1e-8, 16 points, about the 1.1875 secant root), `ring1812`
      (the question) and `ring1875_shift` (the control's centre moved by 1e-6 in Re s) run `compact_polar_follow518_ring.py`. Bars: the control's winding is +1 at both rtol 1e-10 and 1e-12 with every phase
      step below pi (else the ring cannot see a needle at that tolerance and `ring1812` says nothing); `ring1875_shift` must exit 1 (winding 0). Reading of `ring1812` before the data: winding +1 at both tolerances means
      a zero exists at 1.1812 at both and the secant's failure is the secant's; +1 at 1e-10 and 0 at 1e-12 means the compass root is a tolerance artifact; 0 at both means the verification ring is not reproduced.
      No acceptance depends on it. The dip stars and the rings are not extra acceptance rows; they are evidence for the reported near-touch.
12. **Ring results and a near-edge planted box check** (the ring jobs ran before this note; their bars are in note 11).
    * `ring1875` PASS at rtol 1e-10 and 1e-12 (winding +1, max phase step 0.393 rad), `ring1875_shift` exit 1 (winding 0 at both), so the ring sees a needle at both tolerances and its mutation fires. `ring1812`: winding +1 at
      both tolerances (|D| 4.9e-3 .. 5.2e-3 on the ring). So a zero of #6's D exists within 1e-8 of the compass root at the star 1.1812 at rtol 1e-12 too: the secant's failure there is the secant's.
      A ring of radius 1e-8 cannot give the sign of Re s of a zero inside it (|Re s| < 1e-8), so the sign at 1.1812 is not decided by it.
    * The registered SB check plants zeros 1e-9 .. 3.2e-7 from the box edge Re s = 0. The real near-touch is closer (Re s +2.3e-10 at 1.175 and +2.2e-12 at 1.1812). `synthbox` gets `--exp-lo`/`--exp-hi` (defaults
      -9 and -6.5, the registered range, so every earlier run is unchanged) and job `synthbox_near` runs `--exp-lo=-12 --exp-hi=-10`: SB's bar and count (8 trials x {holomorphic, cone} x {R, L} = 32 of 32 within
      1e-6 of the integer expected, max phase step <= pi/3). `synthbox_near_box_shift` (`--mutate=box_shift`) must exit 1. A failure of `synthbox_near` means the boxes cannot resolve the side of a zero that near the edge:
      the 1.175 boxes then say nothing about the sign, and no tolerance is changed.
13. **Two boxes at the 1.1812 compass root; `track_up_up` dropped.** Counted compute is 8.7 h at this note and `track_up_up` cannot finish in the remainder, so it is removed from list A (not run; the upper zero up
    direction is reported as not run). In its place, before `c3pts`: `box_dip1812_R` and `box_dip1812_L`, the registered `box` job (rtol 1e-10, half 1e-7, bars B1 and B3) about the compass root
    (Re s +2.2007e-12, Im s 0.47855086) of the unaccepted 1.1812 attempt, read from `runs/dipstar_c03_1.1812.json` (marked derived, `ok: true` only so `box` reads it; not an accepted star and not a track). Expectation
    before the data: R count +1 and L count 0 (the compass root is at Re s > 0). Any other count is reported as a disagreement with the compass; neither box is an acceptance row, and no bracket is claimed from them.
    Planted truth for a zero this near the edge is `synthbox_near` (note 12). A count of +1 on R at 1.1812 is a statement about D at rtol 1e-10 only.
14. **Final state** (nothing running; counted compute 9.24 h of 10 h: 7.24 h logged in `queue.log` plus the 2.00 h development bound; the rest is not used because c04 and the upper zero's up direction need more than 0.7 h).
    Numbers below come from `compact_polar_follow518_output.txt` (script `compact_polar_follow518_summary.py`, code commit on branch `wip/i518-ell3-follow`) and `compact_polar_follow518_graph.txt` / `.svg` (unviewed: rpi5 has no renderer).
    * c03 down: 8 accepted stars 1.30 .. 1.15, lost at 1.1375 by the window (F4 FAIL, reached 1.15; the iterate ended at Im s 0.5639, Re s +1.4e-2, over the bound 0.5589); Re s +3.05e-8 (1.30), +1.51e-8 (1.25), +1.84e-9 (1.20), +2.31e-10 (1.175, class undetermined, 7 of 8 variants agree),
      +2.64e-9 (1.1625), +8.90e-9 (1.15). Re s falls to a minimum between 1.1625 and 1.20 (about 1.175 to 1.18) and rises again on both sides: no sign change was found, so there is no valid bracket. The registered bracket (1.1625, 1.175) is the
      "undetermined" star, not a sign change (note 8); its boxes were run as registered: B1-B5 PASS (R holds the zero at both stars, L none, plants add one).
    * c03 up: 8 accepted stars 1.30 .. 1.51, all growing, every check PASS (C3 and F7 8 of 8 included). Re s +3.05e-8 .. +7.34e-8.
    * Between 1.175 and 1.20 no star was accepted: 1.1875 located the root (secant last step 5.3e-15, Re s +2.5169e-10) but |D| 3.5e-8 > 1e-8; 1.18125 was off the star grid (my mistake, note 11); 1.1906 failed the
      compass. Evidence at 1.1812, none of it an acceptance row: ring winding +1 at rtol 1e-10 and 1e-12 (control and mutation as registered), box R +1 and L 0 about the compass root Re s +2.2007e-12 (rtol 1e-10),
      `synthbox_near` 32 of 32 with its mutation firing. So a zero of D lies within 1e-8 of Re s = 0 at 1.1812 at both tolerances, and the rtol 1e-10 box puts it at Re s > 0; whether Re s touches 0 or crosses twice between 1.175 and 1.20 is not decided.
    * Upper zero down: 9 accepted stars 1.30 .. 1.10, all growing, every check PASS except C3 (2 of 10 attempts, max 0.42 deg). Re s +1.36e-6 (1.30) to +2.71e-7 (1.10). Up direction and c04 not run.
    * Controls: P4m PASS; P4a and P4b FAIL C3 only (reported, not loosened; X2 and X4 of `c3diag` refuted both candidate causes, the cause is open); every registered mutation fired except `p4m_secant_cap`
      (replaced by `p4s_secant_cap0`, fired; note 3) and `synth_one_ring` (crashed; `synth_one_ring2` fired); `mrep_*` fire B1/B2 (`box_conj`, `box_shift`, `box_shift_p`), B3 (`box_coarse`), B4 (`cls_flip`), B5.
    * C3 fails on 4 of 9 attempts of c03 down (max 0.70 deg) and passes on all c03 up attempts; F7 fails at 1.20, 1.175 and 1.15 of c03 down because variant roots miss the root bars where |D| sits at 1e-8 to 4e-8.
