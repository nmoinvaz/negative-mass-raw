# I558-rpi5: stars at g = 0 and in the upper zero's dip, both codes, and a check on kappa

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/558. Code: branch `wip/i558-gzero-stars` of nmoinvaz/negative-mass, files
`phase2/nonradial/gzero558*`. #6's, #551's, #554's, #556's and #557's code is imported unchanged; the only edits are
named below under "Wrappers". This README is written before any run of record. Everything below is numerical evidence
unless a line says otherwise.

## What is measured

| id | star alpha_0 | why |
|---|---|---|
| G0 | 1.18088 | c03's g = 0 as interpolated in #554 (the issue's value) |
| U0 | 1.0771 | inside #554's interpolated zero of g on the upper family (1.0767 to 1.0775) |
| U1 | 1.0781 | gap star above U0 (between 1.0750 and 1.0875) |
| U2 | 1.0719 | gap star below U0 (between 1.0688 and 1.0750) |

Per star: #6's D with #551's route 3 and rules R1 to R5 (class growing / decaying / undetermined), #554's real-axis
code (ladder of three width guesses, ten numerical variants, delay sign, g with its five references, outcome
O1 to O4 with the neighbors from I554-rpi5), and #557's `energy557_real` (E and L_out, predicted Re s) beside the
measured Re s. Hypothesis H (#553): negative-energy trapped modes radiate positive-energy gravitational waves,
Re s = L_out_eff / (2|E|) with L ~ g^2. H predicts at g = 0 a minimum of Re s at 0, a width near 0 and an unchanged delay
sign. Numbers quoted later come from files in this folder produced by the scripts named here.

## Stars

Built by `compact_polar_cross527.ensure_star` (walk down in alpha_c from the nearest snapshot above, BVP tolerance 1e-8,
five-decimal labels) from the byte-identical neighbor snapshots in `stars558/snap` (cmp-checked copies from I551-rpi5 and
I552-rpi5, sha256 in `stars558/SHA256SUMS_in`). D uses the re-solve at tolerance 1e-10 (`compact_polar.make_star(spec, 1e-10)`),
as in #551. Neighbor records: `hist/star_*.json` (copies of I551-rpi5 `star_*_r3.json` for 1.1750, 1.1781, 1.1812, 1.1875 and of
I552-rpi5 `star_*.json` for 1.0688, 1.0750, 1.0875) and `hist554/res_T_*.json` (copies of I554-rpi5).

## Wrappers (the only changes to imported code)

- `gzero558_cls.py` runs #551's `cmd_star`, `hist_from` and `cmd_verdict` with the source text substitution
  `round(a.alpha, 4)` and `round(r["alpha"], 4)` to five decimals (the only difference; the substituted source is written to
  `runs/cls_source_diff.txt`). #551's `main` is not used because it demands `CP_SNAP = stars551/snap`.
- `gzero558_real.py` registers the four stars as modes of #556's `ellscale556_real` (`E.MODE`, `E.SNAP`, `E.R_EDGE`,
  `E.PRED_ELLS = (3,)`, `WIDTHS_REP` gains 1e-14) and calls its `plant` and `cand`; #554's `realaxis554_run.py` is run
  for the residues g and the numerical variants; `pbar` is replaced as stated in C-S.
- `gzero558_energy.py` registers the star as a mode of #557's `energy557_real.measure` and writes the R1 record it reads.

## Independence record

D (#6: collocation determinant of the l = 3 perturbation system, Zerilli start at r_m, determinant of the match) and the S
code (#554: shooting with QR chain, no determinant, real s = i sigma) share: the background snapshot and `SnapBG`
(`indep_polar501_bg`), `tail_coef`, the coefficient matrix `indep_polar501_coef` (T and c) and the star `E`/`r_edge` rule.
They share no solver, no root finder and no match condition. #557's energy code shares the S code's Star and chain and
shares nothing with the six perturbation equations it tests (`energy557_linearize.py`).

## Checks, bars and mutations (declared before any run)

Planted first (P*), then the star (S*), then the measurement (R*, C*, E*, H*). Every check has a mutation that must fire
(exit 1 / MUTATION FIRED); a mutation that does not fire is reported as a failed check, not repaired.

| id | what | bar | mutation (fires) |
|---|---|---|---|
| P1 | #554 `realaxis554_pl.py` PL1/PL2 unchanged | all rows ok (1 % in eta, signs, delay valid) | `--mutate=rate2`, `conj`, `noise` |
| P2 | #556 `plant` at sigma_T of each new star, widths 1e-5, 1e-8, 1e-11, 1e-13 barred; 1e-4, 1e-14, 1e-15 reported; 2 signs, 4 variants, 3 ladder guesses | every barred case within 1 % of the planted eta, sign, delay valid, |eta| > 3 spread | `--mutate=rate2`, `conj`, `noise` |
| P3 | #551 `synth` S1 to S4 and `plant3` P3a unchanged | as #551 | `synth_mirror`, `synth_jitter`, `synth_nospread`, `synth_noisyroot`, `synth_offsetroot`, `p3_registered` |
| P4 | real-D planted secant: from z0 + 1e-11 (+Re and -Im) at stars 1.1750 and 1.1875 through the wrapper (#551's P3b at its own stars, 1.2000 not available) | converged, error <= 1e-12 against the stored root, last step <= 1e-10 | `p3_shift` (known root moved by 1e-9) |
| P5 | #557 toy `energy557_plant.py` P1 to P3 unchanged | as #557 | `drop_cross`, `inL`, `noBW` |
| K | kappa (below) | below | `--mutate=kappa` |
| S0 | each new star: `|alpha_c - label| < 1e-9` and `|w - w_L| <= 1e-5`, `|M - M_L| <= 1e-5 M`, `w_L`, `M_L` the cubic Lagrange values through the four nearest snapshot stars | as stated | `star_off` (the star built at label + 1e-3, filed under the label) |
| S0b | snapshot (tolerance 1e-8) against the re-solve at 1e-10 (the star D uses): `|w - w_10| <= 1e-8` | as stated | `star_off` |
| R1..R5 | #551's rules unchanged (`decide`): R1 last secant step <= 1e-10; R2 eight variants on one side, spread <= 1e-8 and < |Re s|/10; R3 ring winding +1 at rtol 1e-10 and 1e-12; R4 boxes R and L at integers (1,0) or (0,1), equal at both rtol; R5 root class = box class; box half-width 1e-7 (waived rule of #552 at |Re s| >= 1e-7) | as #551; a star failing any is `undetermined`, with the failing ids reported | #551's `ring_shift`, `ring_conj`, `box_shift`, `box_conj`, `box_coarse`, `r2_nocenter`, `root_last`, `root_far`, `variant_shift`, `cls_flip`, `sign_flip`, `count_split` (star mutations on U0 only, verdict mutations on all records) |
| BR | a sign change between two classified stars is a bracket with the box counts of both stars (`verdict`) | reported with counts on both sides | `sign_flip`, `count_split` |
| C-S | #556 `cand` ladder on each star: guesses 1e-6, 1e-9, 1e-12, `member_ok` (eta < 0, |eta| > 3 spread, delay sign -1, valid), members agree to 1 %, sigma0 within the P bar of the start, ten variants (rm20, rm28, rm44, rfar80, rfar150, gauss6, gauss10, mesh_half, r00_1e-3, r00_5e-3) all `member_ok`, resolved iff |eta| > 3 x variant range. Start = the D root's Im s of the same star when R1 holds (P bar 20 |eta| + 2e-8); otherwise the Lagrange interpolation of Im s from the neighbors and the P bar 1e-5 | as stated; a star failing is `undetermined` for the S code, with the reasons | `ell`, `qsign`, `c_shift` (not run on stars without a known value), `reg_missing` |
| C-O | #554 outcomes O1 TOUCH / O2 NO SIGN CHANGE / O3 CROSSING / O4 UNDECIDED for each family (c03 with G0; upper with U0, U1, U2) with the neighbors of I554-rpi5, five references, each of the ten variants; sign agreement of g between references | as #554 `classify`; a family with a member missing is O4 | #554's `window`, `window3` (P1) |
| C-X | the D root and the S pole agree: `|sigma0 - Im s| <= 20 |eta| + 2e-8`, `|-eta - Re s| <= max(2 % Re s, 3 spread)` where D has a class | as stated; disagreement is reported, not repaired | `c_shift`-like: Re s of D scaled by 1.1 (`--mutate=d_shift`) |
| E0 | #557 checks on each star's mode as in `energy557_real`: R0 <= 1e-6, R1 <= 1e-10, R2 <= 1e-6, RM <= 1e-6, split <= 1e-12 | as #557 | `swapab`, `c2`, `noH0p`, `noi`, `csign`, `drop_H0F`, `Ecut3`, `noBW` (on U1 only) |
| E1 | E < 0 (phantom scalar) and golden rule `|pred/measured - 1| <= 0.05` for each star where C-S is resolved; at G0 the leading order vanishes and the ratio is reported, no bar | as stated | `noBW` |
| REG | the prediction file `runs/PRED.json` (below) with `runs/PRED.sha` must exist and match before any measurement of a new star | exit 3 otherwise | `reg_missing` |
| PR | observed Re s of each new star inside [lo / 3, 3 hi] of the registered range; at a star whose registered range includes 0 only the upper bound 3 hi is barred | as stated | `pred_shift` (observed x 10) |
| H1 | Re s >= 0 on both sides of g = 0: no star of G0, U0, U1, U2 is classed `decaying` by D (R1..R5) and none has a resolved S pole with eta > 0 | refuted by one such star | none (a refutation is the result) |
| H2 | width near 0: `|g|` at G0 and U0 is at most 1/3 of the smallest |g| of the neighbors on that family | as stated | `g_scale` (g x 10) |
| H3 | delay sign unchanged: tau_sign = -1 and valid wherever C-S is resolved | as stated | `qsign` |

Estimators and floors. D's noise floor is `D_FLOOR` 1e-13 (|Re s| below it is not resolved by D); the S code's eta
floor `FLOOR` 1e-15 (the plants P2 at 1e-13 barred, 1e-14 and 1e-15 reported locate it). At G0 H predicts Re s about
6e-16 (Re s proportional to g^2 to 1 %, signed sqrt(Re s) linear in alpha_0 across c03, zero at 1.18089): below both
floors, so G0 is expected `undetermined` for D and possibly for the S code. If so, the answer for G0 is the largest
bound the planted widths allow (the smallest planted width that P2 recovers), not a measured value.

### K: kappa check

#554's `kappa` mutation (scalar Robin sign flipped) fired no check at r_far = 110: the scalar sidebands are down to
exp(-kappa 80) there. The check uses the sensitivity at a small r_far. Development run (not of record, star 1.1812,
r_m = 20, sigma 0.15, 0.30, 0.42, 0.4785, scratch only, max |S(r_far) - S(110)|):

| r_far | unmutated | `kappa` |
|---|---|---|
| 30 | 2.8e-6 | 5.3e-3 |
| 34 | 9.2e-9 | 5.5e-6 |
| 40 | 8.1e-9 | 6.1e-9 |
| 60 | 2.2e-12 | 1.2e-12 |

K558 (of record) on each new star at r_m = 20, sigma in (0.15, 0.30, 0.42, sigma_0 of the star): the unmutated S code
at r_far = 30 differs from its S at r_far = 110 by at most 1e-5, and at r_far = 34 by at most 1e-7; with
`--mutate=kappa` it must fail at least one of the two bars (r_far = 30 at 5.3e-3 and 34 at 5.5e-6 in development). The
same two comparisons are run with the mutation on the star 1.1812 (the development star) as the reference row. A
failure of the unmutated code at either bar is a failed check, reported.

## Registered prediction

`gzero558_pred.py` computes, before any new-star run and only from `hist/` and `hist554/`, for each new star the range
[lo, hi] of Re s = rho g(alpha)^2 where rho is the median of eta/g^2 over the neighbors of the family and g(alpha) is the
signed g interpolated by (a) the linear pair and (b) the polynomial through all family members (the two as in #554 `g_zero`),
and the Im s by Lagrange. It writes `runs/PRED.json` and `runs/PRED.sha` and commits both before the first new-star run.

## Plan, order and cost

Cap 8 h of compute, at most 2 processes, nice 10, OMP/OPENBLAS threads 1, detached `systemd-run --user
--unit=nm-i558-<name> --property=Nice=10`, load gate below 4 (the machine shared with choptuik-large-d is never touched).
Order: P1 to P5 and K, S0/S0b and the star builds, PRED, then per star D (root with route 3, variants, ring and box at
1e-10 and 1e-12, 20 to 30 min on rpi5) and S (about 20 s per run, 3 ladder runs and 10 variants), E (minutes), then the
mutations, then the summary. Logs in `logs/`, exit codes in `done/<name>.rc`, job lists in `lists/`. Nothing stops a
process because of its memory use. Raw output stays in this folder.

## Amendments

No bar is loosened. Amendments add a check, fix a defect in my own script, or gate a run; each is dated by the first run it
precedes.

**A1 (S0 sign).** `S0_build` (first run, `logs/S0_build.log`, exit 1) failed S0 on every star because the bar `S0_BAR M`
used the signed M, which is negative on these stars (M = -0.61 at 1.0781): the declared bar `|M - M_L| <= 1e-5 |M|` was
never evaluated. The script now uses `abs(M)`; the bars are the declared ones. The first run's w differences (U1 5.7e-6,
U0 3.6e-6, U2 1.4e-6, G0 8.4e-10) meet the bar 1e-5. `S0_build_r2` and `S0_star_off_r2` are the runs of record; the first
logs stay (`logs/S0_build.log`, `logs/S0_star_off.log`).

**A2 (P4 inputs, gate).** `P4_none` and `P4_p3_shift` (first runs, exit 1) crashed before any root: #551's `star_identity`
reads `stars558/mid/a<tag>/follow.jsonl`, absent for the input stars 1.1875 and 1.1750. The files are byte copies of
I551-rpi5 `stars551/mid/a<tag>/follow.jsonl` (`stars558/SHA256SUMS_follow_in`). The first worker B had started `D_U1` while
`P4_none` had exited 1 (the `after:` of `launch_I558.sh` waits for an exit status, not a zero); I stopped worker B, moved
that log to `logs/aborted/D_U1.gated_before_P4_fix.log` (no result came from it) and use `launch_I558_v2.sh`, whose
`afterok:` runs a job only when every dependency exited 0 (otherwise the job gets exit 4 and a log saying so). Every D job
is `afterok` of `S0_build_r2`, `P3_plant3` and `P4_none_r2`. `P4_none_r2` and `P4_p3_shift_r2` are the runs of record.

**A3 (K as declared FAILED; K2 added).** `K_none` (exit 1) and `K_kappa` (exit 1) of record, with the declared sigma list
and bars (30: 1e-5, 34: 1e-7), reported as a failed check:

| row | unmutated r_far 30 | unmutated r_far 34 | `kappa` r_far 30 | `kappa` r_far 34 |
|---|---|---|---|---|
| U1 1.0781 | 1.3e-10 | 2.2e-11 | 1.1e-5 (fires) | 9.3e-7 (fires) |
| U0 1.0771 | 2.1e-9 | 1.4e-9 | 2.8e-6 | 6.8e-8 (no bar fails: not fired) |
| U2 1.0719 | 5.1e-8 | 2.2e-9 | 1.1e-2 (fires) | 2.9e-4 (fires) |
| G0 1.18088 | 2.7e-6 | 2.8e-7 (bar 1e-7 FAILS) | 6.3e-3 (fires) | 5.3e-6 (fires) |
| ref 1.1812 | 9.1e-4 (FAILS) | 7.9e-4 (FAILS) | 5.3e-3 (fires) | 8.9e-4 (fires) |

Cause of the two unmutated failures (`dev/kappa_dev2.txt`, not of record): the fourth sigma is the star's own sigma_0, a
resonance of width eta (6e-13 at 1.1812, below 1e-15 at G0). |S| = 1 on the real axis, so |S(30) - S(110)| at sigma_0 is the
phase shift from a displacement of the pole of order eta, and the Robin tail moves the pole by more than eta; the row cannot
test r_far independence at 1e-7. `K2` (declared here, before its first run) replaces sigma_0 by sigma_0 - 0.02 (outside
every width), keeps (0.15, 0.30, 0.42), and bars max_sigma |S(r_far) - S(110)| at r_far = 28: 1e-4, 30: 1e-5, 34: 1e-7 (the
28 bar is new, the other two are K's). The unmutated code must meet all three on each star and the `kappa` mutation must
fail at least one on each star. `gzero558_star.py kappa --k2`; `K2_none` and `K2_kappa` are the runs. K stays reported
as failed whatever K2 gives.

**A4 (P2 failed as declared; RP-L added as the gate).** `P2_none` (exit 1, `logs/P2_none.log`, `runs/P2_none.json`) failed
8 of 384 barred cases (96 per star; 2 per star). Every failure has width 1e-13, variant `neighbor` and ladder guess 1e-6: the
1e-6 member fits the planted neighbor pole at +-5e-5 of the PL1 variant (or, once, garbage with spread 4e-5), the 1e-9 and
1e-12 members find the plant. The same 18-of-864 pattern failed #556's RP (I556-rpi5 README A3); I took the width set
and the three-guess requirement from that plant without carrying its remedy into this declaration. The failed check stays
failed in the table. What it bounds: at widths 1e-5, 1e-8, 1e-11 every case (288 of 288) is recovered, so an S-side eta
>= 1e-11 is covered by P2; at 1e-13 only 88 of 96 single members are. Added, as in #556 and before the S side of any star
runs (the C-S ladder already rejects a ladder whose members disagree by more than 1 %): **P2-L** (`ellscale556_rpl.py`,
unchanged, `--src=P2_<mut>`), the ladder verdict applied to the planted rows. Bars: no accepted ladder is wrong at the barred
widths, and no ladder is rejected at 1e-5, 1e-8, 1e-11; rejections at 1e-13 and everything at 1e-4 and 1e-15 are reported
without a bar. Mutations: `P2L_dropagree` (accepts on the first member alone) must exit 1, and `P2L_conj`, `P2L_rate2`,
`P2L_noise` (the ladder verdict on the mutated planted rows) must exit 1. A mutation of P2 itself exits 1 trivially while
`P2_none` fails, so those three exits do not count as the firing of P2; the firing is read off P2-L. Test run of P2-L on
`P2_none.json` (scratch, before the jobs of record): PASS, 0 accepted-and-wrong, 0 rejected at >= 1e-11, and `dropagree`
FAIL as it must. Reported by that run (all four stars together, 32 ladders per width): at 1e-13 the ladder rejects 8 and accepts 24 right; at
1e-15 (reported, below the floor) it accepts 6 wrong ladders, so ladder agreement does not protect a width at the floor.
The jobs are `P2L_none`, `P2L_dropagree` (before the D jobs in the second queue) and `P2L_conj`, `P2L_rate2`, `P2L_noise`
(at its end, after the planted S-side mutations they read).

**A5 (K2 fired on 2 of 5 rows; K3 added).** `K2_none` (exit 0, all five rows meet 28: 1e-4, 30: 1e-5, 34: 1e-7; G0 at 28 is
9.3e-5 against 1e-4) and `K2_kappa` (exit 1, `logs/K2_kappa.log`): the `kappa` mutation fails a bar at G0 (1.3e-2 at 28) and at the 1.1812
reference row (1.3e-2), and fails none at U1, U0, U2 (3.5e-6, 7.8e-6, 1.1e-6 at r_far 28, below the bar 1e-4 that G0's sensitivity
set). The brief's requirement ("a check at a smaller r_far that fires") is therefore met by K2 on the c03 family only; K2 is
reported as on target at 2 of 5 rows. Added after seeing these numbers, and said so: **K3**, the contrast of the mutated
against the unmutated deviation at r_far 28, read from the stored K2 rows (`gzero558_summary.py k3`): the mutated deviation is
at least 100 times the unmutated one on every row (contrasts in the K2 data: U1 3.7e4, U0 2.4e3, U2 2.3e3, G0 137, 1.1812
135). The bar 100 is a round number below the smallest contrast, chosen after the data; the check still can fail:
`--mutate=same` takes the unmutated rows in both roles (contrast 1) and must exit 1 (`K3_same`). Jobs `K3_none`, `K3_same`.
K stays reported as failed, K2 as 2 of 5.

**A6 (the first D jobs ran #520's ray D; G1 added, the D side rerun).** `D_U1` (first run, exit 1, log
`logs/aborted/D_U1.ray_d_11_variants.log`, record `runs/aborted/star_1.0781.ray_d.json`) failed R2 with 11 variants where #551's rule
requires 8. Cause, a defect of `gzero558_cls.py`: it imported `compact_polar_cross527` for its five-decimal labels, and that module
imports `compact_polar_branch520`, which sets `CP.problem` to #520's ray D and `T.run_variants` to its 11-variant list. The D jobs
(`P4_none_r2`, `P4_p3_shift_r2`, `D_U1`, and `D_U0` until stopped, `logs/aborted/D_U0.ray_d_stopped.log`) therefore did not run #6's D
with #551's variants as the brief says. The synthetic planted checks (`P3_*`) call no D and are unaffected; the star-side scripts use
cross527 for star building only. Fix: the four label functions are copied into `gzero558_cls.py` (no branch520 import). New check
**G1**, run at the start of every `star` and `p4` job (exit 3 if it fails) and as the job `G1_none` (`gzero558_cls.py guard`): `CP.problem`
is defined in `compact_polar`, `T.run_variants` in `compact_polar_track502`, `T.VAR_LIST` has 8 entries, `compact_polar_branch520` is not in
`sys.modules`, and the labels equal #527's on 7 alphas (compared in a subprocess that imports cross527). Mutation `--mutate=ray_import`
imports cross527 first and must exit 1 (`G1_ray_import`). Reruns (list `lists/B3.txt`, same job names for the D jobs so that worker A's
`after:D_<key>` still holds): `P4_none_r3`, `P4_p3_shift_r3`, `D_U1`, `D_U0`, `D_U2`, `D_G0`, then the V and M jobs. The ray-D rows
stay in the raw folder as a record, and are not used for a class. Bars are unchanged.

## Results

All numbers are numerical evidence. They come from `runs/STARS.md`, `S.md`, `ENERGY.md`, `CLAIMS.json`, `CHECKS.md` (one row
per job, 135 jobs, every one with an exit code in `done/`) and the logs, produced by `gzero558_summary.py`
(`checks`, `stars`, `s`, `energy`, `claims`, `k3`). No bar was changed after seeing data; the two additions made after data
are K3 (A5) and the P2-L gate (A4), both declared as such. `lists/B.txt` is the first worker-B list, stopped at A2 and
A6; its P3 jobs are the P3 jobs of record, its D jobs were not used.

### Stars

| star | alpha_0 | D class (#6, route 3, R1 to R5) | Re s (D) | Re s (S, -eta) | g | eta/g^2 | delay sign | outcome |
|---|---|---|---|---|---|---|---|---|
| U2 | 1.0719 | growing | +3.5033e-08 | +3.5033e-08 | -3.3227e-04 | -0.317 | -1 valid | O1 TOUCH |
| U0 | 1.0771 | growing | +7.9699e-11 | +7.9701e-11 | +1.5076e-05 | -0.351 | -1 valid | O1 TOUCH |
| U1 | 1.0781 | growing | +1.7324e-09 | +1.7324e-09 | +6.7585e-05 | -0.379 | -1 valid | O1 TOUCH |
| G0 | 1.18088 | undetermined (R2, R4) | +2.83e-16 | +2.1731e-16 | +2.4322e-08 | -0.367 | -1 valid | O1 TOUCH |

- No star is decaying and no sign of Re s changes: **no bracket**, in either family (`V_up`, `V_c03`: the box counts at
  every star are (1, 0) at rtol 1e-10 and 1e-12, the winding is +1 on every ring; at G0 R4 still fails on the step size of
  the box walk, below).
- U0 (1.0771) is the minimum of Re s on the upper family (6 stars: 1.0875 to 1.0688), 7.97e-11, spread over the ten S
  variants 1.2e-24. It is not at g = 0: g = +1.51e-05 there, and the interpolated zero of g is 1.07682 (linear and
  polynomial interpolation through the stars, not a star; no bar). So 7.97e-11 is an upper bound for the minimum.
- G0 (1.18088): g = +2.43e-08 (the neighbor minimum is 1.29e-06 at 1.1812), the interpolated zero is 1.18089. S resolves
  Re s = +2.1731e-16 (ten-variant range 3.8e-20, so |eta| exceeds 3 times it by a wide margin). D does not: R2 fails (spread
  1.27e-08 against the bar 1e-08, and the eight variants lie on both sides), R4 fails (max step 3.118 rad), so G0 is
  *undetermined* under #551's rules. D's own Re s there (+2.83e-16) is below D's floor 1e-13 and is not used. The S and D
  values differ by 23 %, both below that floor.
- Gap stars U1 (1.0781) and U2 (1.0719) are growing on both codes. The relative differences of S's Re s to D's are 5.2e-06 (U1),
  2.4e-05 (U0) and 1.2e-07 (U2).

### What H predicted and what was seen

H predictions were registered in `runs/PRED.json` (rho = -0.3666 on c03 and -0.3633 on the upper family, the median of
eta/g^2 over the neighbors; range from the neighbor spread and from g interpolated by two methods) before any new-star run.

| claim | outcome |
|---|---|
| PR: Re s inside the registered range | met at all four stars (U1 1.73e-09 in [9.6e-11, 7.7e-09]; U0 7.97e-11 in [2.9e-11, 7.5e-10]; U2 3.50e-08 in [1.4e-08, 1.4e-07]; G0 2.17e-16 in [1.1e-17, 3.0e-15], the G0 range excludes zero) |
| H1: Re s >= 0 on both sides of g = 0 (no star classed decaying, no resolved S pole with eta > 0; no mutation, a refutation is the result) | not refuted: no decaying star, no S pole with eta > 0, no sign change, no bracket |
| H2: width near g = 0 is small | holds: |g| at G0 2.43e-08 against 1.29e-06 (ratio 0.019), at U0 1.51e-05 against 1.07e-04 (0.14); bar 1/3 |
| H3: delay sign unchanged | holds: -1 and valid on all four stars and on every neighbor |
| CX: D and S agree on every star where both classify | met at U1, U0, U2 (largest Im difference 1.0e-08 at U0, bar 2.2e-08); not applicable at G0 (D has no class) |

eta/g^2 is -0.317 to -0.379 on the upper stars and -0.367 at G0, inside the neighbor spread (half-range over median 0.197 on
the upper family and 0.057 on c03). g and eta both come from #554's S code, so this agreement is not independent evidence for
H; it shows that the S code's own eta follows g^2 at G0 down to eta = 2e-16.

### Energy (#557, `runs/ENERGY.md`)

| star | E | L_out | Re s (S) | predicted 4 L_out / (2 |E|) over Re s (S) | E0 | E1 |
|---|---|---|---|---|---|---|
| U2 | -6.2343e-04 | +1.0920e-11 | +3.5033e-08 | 1.0000 | ok | pass |
| U0 | -7.7773e-04 | +3.0993e-14 | +7.9701e-11 | 1.0000 | ok | pass |
| U1 | -8.0649e-04 | +6.9860e-13 | +1.7324e-09 | 1.0000 | ok | pass |
| G0 | -5.7909e-03 | +2.6422e-16 | +2.1731e-16 | 419.9 | **FAIL** (R0 = 1.0156e-06 > 1e-06) | E < 0 yes; ratio reported, no bar |

E < 0 at all four stars (phantom scalar). At the three upper stars the golden rule holds to four digits. At G0 the E0 check
fails (the declared bar R0 <= 1e-06 is missed by 1.6 %), so E and L_out at G0 are not validated. What they say, with that
caveat: L_out = 2.64e-16 is 420 times the value the measured Re s implies (6.3e-19), and L_out / g^2 = 0.447 against
1.0e-04 to 1.5e-04 on the upper stars. The leading-order rate did not vanish at G0 in this code. A likely cause, not
tested, is that L_out at G0 sits at the arithmetic floor (|L_out|/|E| = 4.6e-14) or at the snapshot tolerance 1e-8; the
brief's expectation (leading order vanishes, measured Re s is the next order) is therefore neither confirmed nor refuted for
the energy side at G0.

### Checks that failed or did not fire (reported, not repaired)

| check | outcome |
|---|---|
| K (declared kappa check, A3) | FAILED: unmutated code meets its bars on 3 of 5 rows (G0 at r_far 34: 2.8e-07 against 1e-07; the 1.1812 reference row at both radii); `K_kappa` fires on 4 of 5 rows |
| K2 (r_far 28, A3/A5) | unmutated passes 5 of 5; the `kappa` mutation fires a bar on 2 of 5 rows (G0 and 1.1812; not U1, U0, U2) |
| K3 (A5, bar chosen after the K2 data) | contrast mutated / unmutated at r_far 28 is 135 to 3.7e04, bar 100, passes 5 of 5; `K3_same` fires. The brief's kappa check (fires at a smaller r_far) is met by K3 on all five rows and by K2 on c03 only |
| P2 (#556 plant at the new sigma_T) | FAILED as declared: 8 of 384 barred cases (width 1e-13, variant `neighbor`, guess 1e-6); the gate is P2-L, which passes (`P2L_none` 0; `P2L_dropagree`, `P2L_conj`, `P2L_rate2`, `P2L_noise` exit 1) |
| P3 `synth_noisyroot` | MISSED (exit 0, "S4 did not fire"), as in #551's own run; S4 is fired by `synth_offsetroot` (exit 1) |
| S0 first run | FAILED by a sign defect (A1); `S0_build_r2` passes 8 of 8 |
| E0 at G0 | FAILED (above) |
| E mutations `drop_H0F` (ratio 1.0003), `Ecut3` (ratio 1.0429, inside the 5 % bar) | MISSED by E0 and E1; the other six U1 mutations fire (swapab, csign by E0; c2, noH0p, noi by E0 and E1; noBW by E1) |
| M `r2_nocenter` at U0 | MISSED: #551's `recenter` (route 2) is not reached at U0, so the mutation changes nothing there |
| D at G0 | undetermined (above) |

Passed with their mutations firing (exit 1; unmutated exit 0): P1 (`rate2`, `conj`, `noise`), P3 (`synth_mirror`,
`synth_jitter`, `synth_nospread`, `synth_offsetroot`, `p3_registered`; `P3_synth` and `P3_plant3` exit 0), P4_r3
(`p3_shift`), P5 (`drop_cross`, `inL`, `noBW`), G1 (`ray_import`), S0/S0b (`star_off`), the rules at U0 (`ring_shift`,
`ring_conj`, `box_shift`, `box_conj`, `box_coarse`; `r2_nocenter` missed), BR at both families (`root_last`, `root_far`,
`variant_shift`, `cls_flip`, `sign_flip`, `count_split`), C-S (`ell`), the delay sign H3 (`qsign`), REG (`reg_missing`,
exit 3), CX (`d_shift`), PR (`pred_shift`), H2 (`g_scale`). H1 has no mutation, as declared. The remaining rows of
`CHECKS.md` are the ten-variant T jobs, which pass. `D_G0` exits 1 because its class is undetermined.

### What the codes share

D (#6/#551) and S (#554/#556) share the star snapshot, `SnapBG`, `tail_coef` and the coefficient matrix (README
"Independence record"). The CX agreement and the S/D relative differences are therefore checks of the solvers and of the
match condition, not of the background. g and eta are both outputs of the S code. #557's E and L_out take the S pole as
input. The G0 star (alpha_0 = 1.18088) exists only as a 1e-8 snapshot plus a 1e-10 re-solve; the D2-type check of
the snapshot tolerance (#529, #541) was not repeated here.

### Compute

Summed job wall time from `queue.log` is 5.35 h (D 2.35 h, P2 1.29 h, M 0.82 h, C 0.33 h, T 0.28 h, P4 0.19 h), including
the aborted ray-D runs and the superseded first runs; at most 2 jobs at once, `nice 10`, one BLAS thread each, under the
8 h cap. Memory was never a stop condition.
