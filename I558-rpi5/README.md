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

(none yet)

## Results

(written after the runs)
