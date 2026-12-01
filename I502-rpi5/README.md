# I502-rpi5: #366's two growing l = 2 zeros of the compact phantom star's polar determinant, tracked from alpha_0 = 1.30 down to 1.10, and #6's kappa_eff - kappa_c at the same stars

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, 8 GB, shared with choptuik-large-d). Python 3.14 (`~/Source/negative-mass-venv314`).
Issue: https://github.com/nmoinvaz/negative-mass/issues/502 (follows #366 and #6). Coordinator: t2x. At most 2 processes, `nice 10`, one thread each.
Code: `phase2/nonradial/compact_polar_track502.py` on `wip/i502-track`; it imports #6's `compact_polar.py` and #366's `compact_polar_zero366.py` unchanged
(`Z.secant`, `Z.STARTS`, `CP.make_star`, `CP.problem`, `CP.VARIANTS`, `CP.kappa_funcs`). Inputs, read-only: `../I6-mac` (`stars/snap/star_a1.{10,15,20,25,30}00.npz`,
`stars/follow.jsonl`, `data/kappa_a1.{10,20,30}_l2.csv`). Status words as in AGENTS.md: every result is *numerical evidence*. The determinant is #6's `polar_solver`,
so no number here is independent of #6 and #366; what each check shares with the thing it checks is stated at the check.

This README is extended before each part is read: the pilot first (cost only), then the declaration with the planted cases and mutations, then the effects of the mutations
from development runs, all before any run of record is read.

## Pilot (cost only; the one check read from it is T1 for s1)

One secant root of s1 at alpha_0 = 1.30 with #366's method (`Z.secant`, start 1e-4 + 0.019068i), `nice 10`, one thread, load 0.4, 2026-11-30 15:5x PST.

| run | s1 | \|D\| | evals | wall | peak RSS |
|---|---|---|---|---|---|
| scratch script (`pilot/pilot_s1_a130.log`) | 9.9268143423e-5 + 1.906807305621e-2 i | 4.6e-12 | 8 | 28.9 s | |
| the repository script, `compact_polar_track502.py root` (`pilot/root_s1.log`) | 9.9268143424e-5 + 1.906807305626e-2 i | 4.6e-12 | 8 | 27.8 s secant, 28.8 s wall | 111 MB |

`pilot/time_D_per_star.log`: one D evaluation costs 3.1 to 4.2 s at each of the five stars. `pilot/root_s1.attempt0_isolated_mode.log` is a failed first launch (`python -I` hides the
script's directory from `sys.path`); it is kept.

**Discrepancy, reported not fixed.** The task text's reference for s1 (9.92681434e-5 + 0.0190680731i) is #366's root rounded to 10 decimals. My root differs from it by 4.4e-11, so a bar of 1e-12
against that text fails. #366's own output (`compact_polar_zero366_output.txt`, 9.9268143423e-5 + 1.906807305621e-2 i) is reproduced to 5.3e-14. The bar stays 1e-12 (T1) and is applied to #366's full-digit
roots (`REF` in the script).

## Declaration, part 1 (written before any run of record; the dev runs listed in part 2 are not runs of record)

**Order.** Nothing under `runs/` is read before this part and part 2 are committed to the raw repository. Dev material (planted continuations, mutation runs) is in `dev/` and `logs/dev_*`.
Two lanes at most (`scripts/launch_I502.sh LIST`, flock queue, `lists/<LIST>`, `done/<job>.rc`, `queue.log`); a second lane never shares a list that has jobs depending on earlier jobs in it.

**Stars.** `compact_polar.make_star("a1.NN", 1e-10)`: #6's T10 star (BVP tolerance 1e-10) from the snapshot of alpha_0 = 1.30, 1.25, 1.20, 1.15, 1.10 (`CP_SNAP`); the determinant is
`CP.problem(st, 2, rtol=1e-10, phi_cut=1e-9)`, l = 2. Zeros are in the variable s of #6's `D(s)`; Re s > 0 is a growing oscillatory mode.

**Tracking rule** (`track --zero=s1|s2`). Start at alpha_0 = 1.30 from #366's starts (`Z.STARTS`); at each star in descending alpha_0 run `Z.secant` from the previous star's root
(first step Newton with relative offset 1e-6, tolerance 1e-14, at most 40 steps). A root is *accepted* if all three hold: |D(s)| <= 1e-8 (#366's roots have |D| <= 2.5e-9), the last step is <= 1e-10,
and the jump to the previous root is <= 0.05 (a quarter of |s1 - s2| = 0.196 at 1.30). A star where the root is not accepted ends that zero's track and the zero is reported *lost* there.
Followed zeros are not re-searched; a midpoint star (alpha_0 = 1.275 and so on from `phantom_follow.py`) is a contingency that would be declared as an amendment, dated, at the end of this file.
Each accepted root is then re-solved from the base root under #6's five variants (`CP.VARIANTS`: base, rtol 1e-12, phi_cut 1e-12, R x 1.25, r0 = 3e-3) and with the Zerilli start moved
2, 4 and 8 times farther out (#366's `zfac`); 8 roots, all of which must meet the same |D| and step bars.

**Class and bracket.** At a star the zero is *growing* if Re s > 0 for all 8 roots, *decaying* if Re s < 0 for all 8, *undetermined* otherwise. The *bracket* is the first adjacent pair of stars
(alpha_hi, alpha_lo), 0.05 apart, with growing at alpha_hi and not growing at alpha_lo. If no class change occurs by 1.10 the report says so. The sign of Re s below about 1e-8 is not resolved
by the 8 roots (spread bar below), and below 1e-5 not by a box count (below).

**winding2 boxes** (`boxes`, `boxcheck`; `winding2.py 2 x0 x1 y1 --y0=Y0 --star=a1.NN --plant=RE,IM --cachedir=cache`, default guard 1, T10 star, rtol and phi_cut as above).
Counts are of zeros of D at that star in the box; every box carries winding2's own planted-zero check (difference of counts with and without the factor (s - s0) must be 1 +- 0.05).
- **CB** (continuity box, every accepted star): Re s in [min(x, x') - m, max(x, x') + m], Im s in [min(y, y') - h, max(y, y') + h], where s = x + iy is the root, s' = x' + iy' the previous star's root (the
  start at 1.30), m = max(2 max(|x|, |x'|), 2e-5), h = max(2 |y - y'|, 1e-3). Expected count 1: the tracked zero is the only zero of the star's D in the box.
- **SBR, SBL** (side boxes, at the two stars of each bracket only, and only if |Re s| >= 1e-5 there; a box edge within about 1e-6 of a zero fails on resolution in #366's n1 and n3b boxes):
  R = Re s in [0, X], L = Re s in [-X, 0], X = max(4 |Re s|, 1e-4), Im s in [y - 1e-3, y + 1e-3]. Expected: R 1 and L 0 at the growing star, R 0 and L 1 at the not-growing star. This is
  the "box on each side of the crossing" of the acceptance, read as boxes on each side of the line Re s = 0 at the two stars that bracket the sign change; D is analytic across Re s = 0 near both zeros
  (the branch cuts of k+- = sqrt(1 + (s -+ i w)^2) lie on Re s = 0 at |Im s| >= 1 - w, about 0.567; both zeros and every box have Im s <= 0.23).
A bracket star with |Re s| < 1e-5 gets no side boxes; that is reported, not repaired.

**Planted continuations** (`track --plant=P1|P2|P3`, same code path, star loaded at each alpha_0, secant, jump bar, bracket): the function is D(s) (s - p(alpha_0)) with p known; the start is
p(1.30) + 2e-4 (1 + i) (the real starts are 7e-10 off). P1: p = 4e-4 (alpha_0 - 1.17)/0.13 + 0.11i, Re p changes sign between 1.20 and 1.15, expected bracket (1.20, 1.15), 5 stars accepted.
P2: p = (5e-4 - 1e-3 (1.30 - alpha_0)) + 0.14i, never crosses, 5 stars accepted, bracket none. P3: p = 2e-4 + 0.11i down to 1.20 and 2e-4 + 0.30i at 1.15 (a jump of 0.19), expected 3 stars accepted and the zero lost at 1.15.
The factor does not depend on the star, so a planted continuation tests the tracking, the jump rule and the bracket logic, not star loading; star loading is T2 and the unmutated stars' own identity.

**kappa_eff - kappa_c** (`kappa`): #6's `kappa_funcs(2)` and `cmd_kappa` formulas at the five stars, gamma = the first 14 points of #6's grid (1e-4 to 4.75e-2; the pole of q_int at 1.30 is at 6.43e-3).
Reported per star: the sign at gamma = 1e-4, the gammas where it is negative, min(kappa_eff - kappa_ext). The onset in alpha_0 (first star where it is negative at small gamma, bracketed to 0.05 by
the stars 1.10 ... 1.30) is compared with the Re s brackets of the two zeros in the report; the comparison is a reading, not a check.

### Checks, bars, mutations

All checks are in `report` (rc 1 if any fails) or `boxcheck`; a failing check is reported, never changed. IDs:

| id | check | bar | `--mutate=` | dev-run effect |
|---|---|---|---|---|
| T1 | root at alpha_0 = 1.30 reproduces #366's full-digit s1 and s2 (`root --alpha=1.30`, `track` row 1) | abs 1e-12 | `wrong_l` (l = 3) | part 2 |
| T2 | the snapshot is the labeled star: alpha_c = label (1e-9) and w = `follow.jsonl` row's w (1e-6) at every star | as stated | `star_shift` (the neighbouring snapshot) | part 2 |
| T3 | every star's root accepted (|D| <= 1e-8, last step <= 1e-10, jump <= 0.05) | as stated | `secant_cap` (2 steps), `track_offset` (start 1e-2 i off), `no_jump_check` (with P3) | part 2 |
| T4 | the 8 roots at a star: spread from the base root <= 1e-8 (#366's at 1.30: <= 2.5e-10), each meets the |D| and step bars, each variant moved its own parameter (r_m of phi_cut, R, rtol, r0) | as stated | `variant_noop` | part 2 |
| T5 | boxes (above) | counts within 0.05 of expected; planted difference 1 +- 0.05; rc 0 | `box_swap` (R and L expectations swapped); winding2 `--mutate=misplant` on one real box | part 2 |
| T6 | P1, P2, P3 recover p (<= 1e-9), give the expected bracket and loss | as above | `sign_flip` (class sign), `bracket_shift` (bracket + 0.05), `no_jump_check` | part 2 |
| K1 | kappa_eff - kappa_c = s^2/(q_int - g) at every gamma | abs 1e-7 (#6's `ID_TOL`) | `kappa_ident` (q_ext in place of q_int in the right side) | part 2 |
| K2 | the table at 1.10, 1.20, 1.30 reproduces #6's stored `kappa_a1.NN_l2.csv` (q_int, q_ext, kappa_eff, kappa_ext, identity) | relative 1e-6 (#6's `CTRL_K`) | `kappa_l3` (l = 3), `kappa_star` (the neighbouring star) | part 2 |

**Disclosure of what was read before these bars.** #366's printed roots and spreads at 1.30 (`compact_polar_zero366_output.txt`), the pilot above, the per-star D timings (which show |D(s_start)| of
5.9e-2 at 1.25, so the zero moves about 1e-3 per star), one dev run of the s2 root at 1.30 (`dev/devS2root.log`: 2.9e-14 from #366's s2, last step 7.6e-15, 11 evaluations; this moved the step bar from a
planned 1e-12 to 1e-10 only through the reading of #366's |D| noise floor, not through a failure), and #6's stored kappa tables at 1.10, 1.20, 1.30 (the sign at gamma = 1e-4: +2.9e-6, +7.6e-7, -5.8e-8; the sign change lies
between 1.20 and 1.30). No real continuation below 1.30 has been read.

## Declaration, part 2: the effect of each mutation in development runs (written before any run of record is read)

**Code of record: `compact_polar_track502.py` at commit a8b88c5 on `wip/i502-track`** (the dev suite below, `devF_*`, ran on exactly this file; `git status` clean for it). The graph
script `compact_polar_track502_graph.py` is not part of any run. Round 1 (`dev_*`, same lists with the same names minus `F`) ran on cf52c66 and on edits made while it ran; it is kept as
exploration and is not the evidence for any effect below.

**Defect found by a planted check, fixed before the runs of record.** In round 1, the unmutated P3 failed its bracket check (`logs/dev_P3_rep.log`: bracket (1.2, 1.15) where none is expected): `bracket()` treated a *lost* star as
"not growing". A star where the zero is lost has no class, so it cannot close a bracket; a8b88c5 skips lost stars, and adds `class_changes` (every adjacent pair of followed stars whose class differs). The README rule
("growing at alpha_hi and not growing at alpha_lo") is unchanged; the code now says what the rule says. Round 2 passes P3 (`logs/devF_P3_rep.log`). Wording fix: P3 expects 3 accepted stars and the zero
lost at 1.15; the "recovered" check counts the 4 recorded star rows (the lost row is recorded too).

**Unmutated dev runs (all must pass).**

| run | log | result |
|---|---|---|
| P1 (bracket (1.20, 1.15), 5 accepted) | `devF_P1_rep` | 3 of 3, error 0, bracket [1.2, 1.15] |
| P2 (no crossing, 5 accepted) | `devF_P2_rep` | 3 of 3, bracket none |
| P3 (jump 0.19 at 1.15) | `devF_P3_rep` | 3 of 3, lost at 1.15, bracket none |
| s1 at 1.30, 8 roots (T1 to T4) | `devF_tr_s1_v8_rep` | 4 of 4: \|s - s_366\| 5.33e-14, spread 2.48e-10, liveness failures none |
| kappa, stars 1.30 and 1.20 (K1, K2) | `devF_kappa_rep` | 4 of 4: identity 1.6e-15 and 8.3e-16, stored table 2.4e-10 and 1.4e-11 relative |
| winding2 on #366's s1 box (`2 5e-05 0.00015 0.02 --y0=0.018 --star=a1.30 --plant=0.00012,0.0195`) | `devF_refbox` | winding +1.0000, planted difference +1.0000, PASS (389 s, 98 evals); #366's count reproduced |
| boxes of the 1.30 s1 root: CB, SBR, SBL (`boxes --sb-all --prefix=devF_`), `boxcheck` | `devF_s1_a1.30_{CB,SBR,SBL}`, `devF_boxcheck` | +1, +1, 0 against expected 1, 1, 0; planted difference 1 each; 3 of 3 (347 to 356 s each) |

**Mutations (each must make its check fail; rc of the report or the script in the last column).**

| id | `--mutate=` | dev log | what failed | rc |
|---|---|---|---|---|
| T1 | `wrong_l` | `devF_m_wrong_l` | root of l = 3 at 1.30: s = -7.94e-3 - 0.1033i, distance 1.23e-1 from #366's s1 (bar 1e-12) | 1 |
| T2 | `star_shift` | `devF_m_star_shift_rep` | star identity dac 5.0e-2, dw 5.9e-3; T1 6.87e-2 and T3 lost at 1.30 also fail | 1 |
| T3 | `secant_cap` (2 steps) | `devF_m_secant_cap_rep` | T3: last step 5.3e-10 > 1e-10, lost at 1.30; T1 still passes (7.4e-14), so the cap is caught by the step bar alone | 1 |
| T3 | `track_offset` (start 1e-2 i off) | `devF_m_track_offset_rep` | secant leaves the basin: s = 0.143 + 0.126i after 42 evaluations, T1 1.79e-1, T3 lost. The basin of s1 is smaller than 1e-2 | 1 |
| T3, T6 | `no_jump_check` (P3) | `devF_m_no_jump_check_rep` | zero accepted at 1.15 across the 0.19 jump: recovered FAIL (5 rows against 4), bracket check FAIL (lost at none, expected 1.15) | 1 |
| T4 | `variant_noop` | `devF_m_variant_noop_rep` | all 8 roots identical (spread 9.5e-14, which passes), liveness failures for all 4 parameters: r_m, R, rtol, r0 unchanged. The liveness test carries the check | 1 |
| T5 | `box_swap` | `devF_m_box_swap` | SBR and SBL expectations swapped, 1 of 3 pass | 1 |
| T5 | winding2 `--mutate=misplant` | `devF_refbox_misplant` | planted difference +0.0000 (expected 1), FAIL, rc 1; the count itself (+1.0000) is unchanged | 1 |
| T6 | `sign_flip` (P1) | `devF_m_sign_flip_rep` | classes flipped, bracket none (expected [1.2, 1.15]) | 1 |
| T6 | `bracket_shift` (P1) | `devF_m_bracket_shift_rep` | bracket [1.2, 1.2] (expected [1.2, 1.15]) | 1 |
| T6 | `secant_cap` (P1) | `devF_m_secant_cap_P1_rep` | the planted continuation is lost at 1.30, recovered error nan | 1 |
| K1, K2 | `kappa_ident` | `devF_m_kappa_ident_rep` | K1 6.6e-1 and 4.7e-1, K2 3.8e1 and 1.3 | 1 |
| K2 | `kappa_l3` | `devF_m_kappa_l3_rep` | K2 5.8e2 and 2.0e1 (K1 passes: the identity holds at any l) | 1 |
| K2 | `kappa_star` | `devF_m_kappa_star_rep` | K2 2.7e1 and 1.8 (K1 passes: the identity holds at any star); both rows come from star 1.25 (1.30 - 0.05 and 1.20 + 0.05) | 1 |

Every mutation fires; none is inert. `secant_cap` fires T3 and not T1, `kappa_*` fire K2 and not K1, and `variant_noop` fires the liveness test and not the spread: each is the check named in the first column of the table, not an
extra one. What a dev run does not show: `star_shift` and `kappa_star` are tested at 1.30 only (and 1.30, 1.25 for the first); the shifted star for the lower stars is not run.

**Cost, measured.** A track star: 28 s for the root plus 8 variant roots of 17 to 27 s each (about 4 min at 1.30 for s1); a winding2 box 347 to 389 s (86 to 98 evaluations at 3.5 to 4 s). The planned runs of record:
lane A `track --zero=s1 --variants=v8`, lane B `track --zero=s2 --variants=v8` then `kappa` at the five stars, then the boxes of both tracks split between the lanes.

**Before the runs.** If a zero is lost before the class changes, the report says where it was lost and no bracket is claimed. Midpoint stars (the contingency above) would be a dated amendment at the end of this file, written before
the midpoint run is read. Nothing under `runs/` has been read at the time of this part.

## Declaration, part 3 (2026-11-30 19:00 PST; written after the runs of record of part 1 ended and before any run named below)

**What the runs of record gave (the facts that prompt this part; read before this part was written).** Both zeros are lost at the first step, alpha_0 = 1.25 (`logs/rec_track_s1`, `rec_track_s2`, the reports
`*_rep`; `runs/track_s1.json`, `track_s2.json`). The classes at 1.30 are growing for both (spread 2.48e-10 and 4.23e-12). No bracket exists.

| zero | at 1.25 | secant | where s went |
|---|---|---|---|
| s1 | LOST, T3 fails | 42 evaluations, 5539 s (the job ended 18:51:04, before the 2 h rule) | s = -7.2252497554e-03 - 0.6429092984461i, \|D\| 5.0e-04, last step 9.9e-04, jump 6.62e-01 |
| s2 | LOST, T3 fails | 42 evaluations, 203 s | s = -5.7686531686 + 0.1439915899633i, \|D\| 4.7e-05, last step 2.5e-02, jump 5.77 |

The s1 job was slow, not hung. A traced rerun of the same call (`diag/trace_s1_a1.25.log`, `compact_polar_track502_trace.py`, not a record; stopped by me at evaluation 16) shows evaluation 1 at the
1.30 root giving \|D\| = 5.95e-2 and evaluation 2 (relative offset 1e-6) the same \|D\|, so the first secant step is 0.176 and the iterate leaves the zero's neighbourhood at once (eval 3: -0.102 - 0.124i). By
evaluation 11 it is at Im s = -0.58 and after that stays at Im s = -0.63, where the evaluation time rises from 3.5 s to 15, 31, 21, 74 and 170 s: the outer radius R_s = r_m + 40/(min Re k) grows without bound
toward the branch point of k at Im s = -(1 - w) = -0.567. D is evaluated there on either side of the cut Re s = 0, so the iterates are not on one analytic sheet. This is the reason for the window guard below.
The rounded-reference note is settled: the coordinator confirmed that the full-digit #366 value is the reference (T1 passes at 5.3e-14 for s1 and 2.9e-14 for s2).

The record boxes (CB at 1.30 for both zeros, `lists/run3.txt`, no side boxes because no bracket exists) run first. The CB box of s1 is a replay of the cache of the dev box `devF_s1_a1.30_CB` (the same
star and the same box edges, so the same evaluations); that is recorded here and not hidden.

**Amendment, requested by the coordinator (hc, 2026-11-30 18:50): two parts.**

*(a) Near-axis count at alpha_0 = 1.25 (does any zero with small Re s remain?).* `winding2.py 2 -1e-3 1e-3 0.3 --y0=0.005 --star=a1.25 --plant=5e-4,0.1 --cachedir=$R502/cache`: the upper box
-1e-3 < Re s < 1e-3, 0.005 < Im s < 0.3, on the I6-mac star a1.25. The count N is the result and has no expected value. It is read only if winding2 exits 0, which needs its planted difference to be
1 +- 0.05; a run with another difference is reported as a failed control and N is not used. Control that can fail: winding2's `--mutate=misplant` on the same cache (the plant moved out of the box, the
expectation not) must give rc 1; this is the T5 mutation already shown on `devF_refbox_misplant`. If N >= 1, the box is split into the right half [0, 1e-3] and the left half [-1e-3, 0] (plant at +-5e-4 + 0.1i), 
and N_R + N_L must equal N (a mismatch is reported as a result). A zero with \|Re s\| < 1e-5 is not resolved by a count at an edge of Re s = 0 (as in part 1); the report says so if N_R or N_L cannot decide.
Beyond the box nothing is claimed: N = 0 means that no zero lies within 1e-3 of the axis between Im s = 0.005 and 0.3.

*(b) Smaller steps in alpha_0.* Stars at 1.26, 1.27, 1.28, 1.29 are built with `compact_polar.py stars --out $R502/stars502 --targets 1.10,1.15,1.20,1.25,1.26,1.27,1.28,1.29,1.30` (job `stars502`, the same
steps of 0.01 as #6, so the stars at 1.10 ... 1.30 repeat #6's). All runs of (b) read `CP_SNAP=$R502/stars502/snap`; I6-mac is not written. Control S1: the target rows of `stars502/follow.jsonl` against
I6-mac's `stars/follow.jsonl` at 1.10, 1.15, 1.20, 1.25, 1.30: \|w - w_6\| <= 1e-6 (BAR_W) and alpha_c equal to 1e-9; the largest differences are printed. The continuation is
`compact_polar_track502_fine.py track` (imports `compact_polar_track502.py` unchanged, so #366's secant, the bars BAR_D 1e-8, BAR_STEP 1e-10, BAR_SPREAD 1e-8 and BAR_PLANT 1e-9 and the 8 variants are the same):

| rule | value |
|---|---|
| start | the accepted 1.30 root of the record track (for s1 and s2), `m_prev` undefined |
| nominal step | h = 0.01 down to 1.25; the stars are the nodes 1.29, 1.28, 1.27, 1.26, 1.25 |
| window rule (the coordinator's) | a step whose move \|s_new - s_prev\| is more than 10 times the previous accepted move is halved (the star at the midpoint is built on demand and the secant restarts from s_prev) |
| reference move | the previous accepted move, but not less than REF_FLOOR = 1e-5; for the first step FIRST_REF = 2e-3 (a tenth of \|s1\| = 0.0191: my choice, not the coordinator's) |
| halving | also when the secant does not meet the root bars within 40 evaluations or leaves the window below; at most to HMIN = 0.0025; a failure at HMIN ends the zero's track as lost, with the reason |
| after an accepted step | h doubles, up to 0.01, never past the next node |
| window guard (my addition, from the s1 trace above) | an iterate with \|Re s\| > 0.2 or \|Im s\| > 0.5 aborts the secant at once (the branch point is at Im s = +-0.567; D is not computed there); counted as a failure of the step (halved) |
| star limit | 7200 s per star; at the limit the star is given up, the zero is recorded as not converged with its last s, \|D\|, step, and the track ends there (no halving) |
| absolute cap | the part-1 BAR_JUMP 0.05 stays |
| roots | at each accepted star the 8 variants as in part 1, class from the 8, bracket = first adjacent pair growing -> not growing |
| midpoint stars | `compact_polar.py stars --out $R502/stars502/mid/a<alpha> --targets 1.10,<alpha>` (4 decimals), copied into `stars502/snap`; the star identity (w against that build's `follow.jsonl`) is checked as in part 1 |

Boxes after the tracks: CB at every accepted star, side boxes SBR/SBL at the bracket stars if \|Re s\| >= 1e-5 (job names with 4 decimals, `fine_` prefix), `boxcheck` as in part 1 (T5). kappa_eff - kappa_c
at gamma = 1e-4 is added at 1.26 ... 1.29 (`kappa --alphas=1.26,1.27,1.28,1.29`, own stars, `runs/kappa_fine.json`) and the onset is compared with the bracket of Re s: both are reported as brackets in alpha_0
with their widths. If a zero is still growing at 1.25 the report says that the sign change lies below 1.25 and does not claim an onset; the extension below 1.25 is a recommended task.

**Planted truth, first.** P4(alpha) is a planted zero (D times (s - p), p known): Re p = 5e-4 - 0.02 (1.30 - alpha) for alpha >= 1.28 and 1e-4 - 0.30 (1.28 - alpha) below, Im p = 0.11, started 2.8e-4 off p(1.30).
Its moves per node are 2e-4, 2e-4, 3e-3 (1.28 -> 1.27, 15 times the previous move), 3e-3, 3e-3. Expected (written before the run): the step 1.28 -> 1.27 is rejected by the window rule and halved;
the accepted stars are 1.29, 1.28, 1.275, 1.27, 1.26, 1.25 (1.275 move 1.5e-3 is 7.5 times 2e-4, accepted; then 1.275 -> 1.27 with h = 0.005 move 1.5e-3); Re p crosses 0 at alpha = 1.27967, so the
bracket is (1.28, 1.275); p is recovered to 1e-9 at every accepted star.

**Checks (new, fine part), each with a mutation that must fire it.**

| id | check | `--mutate=` |
|---|---|---|
| S1 | own stars at 1.10 ... 1.30 reproduce #6's rows (w to 1e-6) | `star_shift` (compares with the neighbouring target row) |
| F1 | P4 recovered at every accepted star to 1e-9, accepted alphas exactly as listed, one rejected step 1.28 -> 1.27 | `no_window` (window rule off: the step is accepted, the sequence differs) |
| F2 | P4 bracket (1.28, 1.275) contains the planted crossing 1.27967 | `sign_flip`, `bracket_shift` |
| F3 | every accepted step of every track obeys the window rule when recomputed from the JSON (move <= 10 x max(previous move, floor), or at HMIN) | `no_window` |
| F4 | a track reaches 1.25 without loss (a lost zero is a result, as T3) | `secant_cap` (2 evaluations: non-convergence, halving down to HMIN, lost with the reason) |
| F5 | the star limit gives the star up and records s, \|D\|, step | `timeout` (limit 1 s) |
| F6 | star identity at every star (own follow rows) | `star_shift` |
| F7 | variants at every accepted star: spread <= 1e-8 | `variant_noop` |

The dev runs use `dev/` and the prefix `devG_`, and the dev stars are the same `stars502` folder (the stars are deterministic builds). The real tracks are read only after F1-F3 pass and every mutation fires.

## Dev results, fine part (written before the real tracks `fine_s1`, `fine_s2` were started or read)

**Unmutated.** S1 (`devG_stars`, rc 0): 5 of 5 target rows reproduce #6's `follow.jsonl` (w to 1e-6, alpha_c to 1e-9). P4 (`devG_P4`, `devG_P4_rep`, rc 0): F1-F6 pass; accepted alphas
[1.30, 1.29, 1.28, 1.275, 1.27, 1.26, 1.25] as declared, one rejection (1.28 -> 1.27, ratio), bracket (1.28, 1.275), planted error 0 at every star, star identity dw 5.5e-10. The midpoint star 1.275 was
built on demand (150 s). Real s1 pilot to 1.29 (`devG_s1_pilot`): F3-F7 pass; s1(1.29) = 1.0124303176e-04 + 0.01975318685i, move 6.85e-4 = 0.3 x the first reference, 17 evaluations, 56 s, spread 2.56e-10.

**Mutations (all fire, each on its declared check).**

| mutation | log | check that fired | other checks that fired | rc |
|---|---|---|---|---|
| `star_shift` (S1) | `devG_stars_star_shift` | S1, all 5 rows | | 1 |
| `star_shift` (P4) | `devG_P4_star_shift_rep` | F6 | | 1 |
| `no_window` | `devG_P4_no_window_rep` | F1, F3 | F2 (bracket (1.28, 1.27)) | 1 |
| `sign_flip` | `devG_P4_sign_flip_rep` | F2 | | 1 |
| `bracket_shift` | `devG_P4_bracket_shift_rep` | F2 | | 1 |
| `secant_cap` | `devG_P4_secant_cap_rep` | F4 | F1, F2 | 1 |
| `timeout` | `devG_P4_timeout_rep` | F5 | F1, F2, F4 | 1 |
| `variant_noop` | `devG_s1_pilot_variant_noop_rep` | F7 (spread 4.7e-14, 4 liveness failures) | | 1 |

None is inert. The real tracks were started at 19:42 after every row above was read.

## Part (a) as run (near-axis count at alpha_0 = 1.25), read against the declaration of part 3

| job | box (Re s, Im s) | winding | planted difference | max phase step | rc |
|---|---|---|---|---|---|
| `axis_a1.25_N` | [-1e-3, 1e-3] x [0.005, 0.3] | +2.0000 | +1.0000 | 0.40 | 0 |
| `axis_a1.25_N_misplant` | same, `--mutate=misplant` | +2.0000 | -0.0000 | 0.40 | 1 (fires) |
| `axis_a1.25_R` | [0, 1e-3] x [0.005, 0.3] | +2.0000 | +1.0000 | 1.65 | 1 (FAIL: step above 0.45) |
| `axis_a1.25_L` | [-1e-3, 0] x [0.005, 0.3] | +0.0000 | +1.0000 | 1.65 | 1 (FAIL: step above 0.45) |

N = 2 is read (rc 0, plant difference 1): two zeros lie in |Re s| < 1e-3, 0.005 < Im s < 0.3 at alpha_0 = 1.25. N_R + N_L = 2 + 0 = N. Neither half passes winding2's own bar (max phase step
0.45 with the plant factor): the step of 1.65 rad is the same in both halves, so it lies on their shared edge Re s = 0, at the finest bisection (1e-5 of the edge, 3e-6 in Im s); a zero lies within a few 1e-6 of that edge. As declared, N_R
and N_L are reported as not decided, and the side of that zero is not claimed by the boxes; the tracks (s2 has Re s = 6.9e-7 at 1.30) are the instrument for it.

Fine kappa table (`kappa_fine`, rc 0, K1 4 of 4, K2 not applicable: no stored table at 1.26 ... 1.29): kappa_eff - kappa_c at gamma 1e-4 is +2.233e-07 (1.26), +1.490e-07 (1.27), +7.727e-08 (1.28),
+8.392e-09 (1.29), negative at 0 of 14 gamma at each. With the record's 1.30 (-5.830e-08, 9 of 14 negative) the onset of kappa_eff < kappa_c at gamma 1e-4 lies in (1.29, 1.30).

## Real tracks as run (part b), read against the declaration of part 3

All mutations of part 3 fired before the tracks were started (see "Dev results, fine part"). Logs: `logs/fine_s1.log`, `logs/fine_s1_rep.log`, `logs/fine_s2.log`, `logs/fine_s2_rep.log`; tracks
`runs/fine_s1.json`, `runs/fine_s2.json`; kappa `runs/kappa_fine.json`.

**s1: reaches 1.25, no halving needed (rc 0, 9 of 9 checks: F3, F4, F5, F6 and F7 at five stars).**

| alpha_0 | Re s | Im s | move | ratio to previous move | evals | class | spread over 8 variants |
|---|---|---|---|---|---|---|---|
| 1.30 | +9.9268e-05 | 0.019068073 | start | | 5 | growing | 2.5e-10 |
| 1.29 | +1.0124e-04 | 0.019753187 | 6.85e-04 | 0.3 (first step: ref 2e-3) | 17 | growing | 2.6e-10 |
| 1.28 | +1.0321e-04 | 0.020477915 | 7.25e-04 | 1.1 | 31 | growing | 2.6e-10 |
| 1.27 | +1.0516e-04 | 0.021246468 | 7.69e-04 | 1.1 | 22 | growing | 2.7e-10 |
| 1.26 | +1.0711e-04 | 0.022063683 | 8.17e-04 | 1.1 | 14 | growing | 2.8e-10 |
| 1.25 | +1.0906e-04 | 0.022935144 | 8.71e-04 | 1.1 | 12 | growing | 2.9e-10 |

Re s grows by about 2e-6 per 0.01 as alpha_0 falls and never nears 0; the class is growing at all 8 variants at every star. No bracket of a sign change exists in [1.25, 1.30], so no onset is
claimed for s1 and the sign change, if there is one, lies outside this interval. The comparison with kappa_eff - kappa_c (onset in (1.29, 1.30), negative only at 1.30 among the stars here) is
therefore: s1 is growing at stars where kappa_eff - kappa_c is positive (1.25 ... 1.29, +8.4e-09 ... +3.0e-07 at gamma 1e-4), so the two do not change sign together on this interval. This reads s1 at
1.25 as one of the N = 2 zeros of part (a) (Re s = +1.09e-04, Im s = 0.0229, inside the box |Re s| < 1e-3, 0.005 < Im s < 0.3), on the right of the axis.

**s2: lost at the first step.** Three attempts from the 1.30 root (`logs/fine_s2.log`):

| alpha_0 | h | s reached | \|D\| | move | ratio to ref (2e-3) | reason |
|---|---|---|---|---|---|---|
| 1.2900 | 0.0100 | -2.35e-02 + 0.3571i | 1.0e-06 | 1.44e-01 | 71.8 | NONCONV (42 evaluations, last step 3.9e-06) |
| 1.2950 | 0.0050 | +1.53e-01 + 0.7974i | 3.6e-03 | 6.02e-01 | 300.8 | WINDOW (iterate left the guard) |
| 1.2975 | 0.0025 = HMIN | -8.46e-02 + 0.2987i | 4.4e-03 | 1.19e-01 | 59.3 | NONCONV (42 evaluations, last step 1.1e-02) |

s2 is "lost at 1.2975: nonconv" and F4 fails (3 of 4 checks). The track is not tuned or retried with other settings. The diagnosis below is a diagnostic, not a run of record (`diag/`,
`compact_polar_track502_trace.py`).

**Why the secant cannot follow s2 (numerical evidence; the mechanism is not established).**

- At the 1.30 root, \|D\| = 5.9e-10 and \|D'\| = 2.3e3 (Re direction) and 2.5e3 (Im direction). One step away, \|D\| is already 3.9e-03 at delta = +1e-5 and it stays between 2.6e-3 and 7e-3 out to
  delta = 1e-2 (`diag/scan_s2_a1.30.log`). D is a plateau of about 4e-3 with a zero of width below 1e-5: \|D'\| times that width is 2.3e-2, six times the value of D at 1e-5.
- A zero of the form D = c (s - z) / (s - p) with \|c\| = 4.1e-3 (the plateau) and \|D'(z)\| = \|c\| / \|z - p\| = 2.3e3 has \|z - p\| = 1.8e-6. This is consistent with the scan; I did not locate p, so
  the form is a reading and not a fit.
- With that width, the basin of a secant or Newton step is of order 1e-6 in s, and a change in alpha_0 of 0.0025 moves the root by more than that: at 1.2975 and 1.29 the first secant step lands on
  the plateau (`diag/trace_s2_a1.29.log`, `trace_s2_a1.2975.log`: \|D\| 4.5e-3 and then 1.7e-3 ... 8.7e-3). A damped Newton iteration with a finite-difference derivative and backtracking, started at the
  1.30 root on the 1.2975 star, makes 135 evaluations and ends at \|D\| = 4.105e-03, step 1.4e-06 (`diag/trace_s2_a1.2975_newton.log`), so the failure is not a defect of the secant alone.
- The root bar of part 1 (\|D\| <= 1e-8) is a statement about this normalization of D. A tracker that does not rely on \|D\| basins (a smooth unnormalized determinant, or a step in alpha_0 of order
  1e-6 and below) is a recommended task; it is not tried here.

The first record attempt at 1.25 (0.05 step, `diag/trace_s1_a1.25.log`) of s1 left the window at once, as described in part 3.

Boxes: the 5 CB boxes of s1 (1.29 ... 1.25, `lists/run8.txt`) are the only fine boxes: s2 has no accepted fine star and s1 has no bracket, so no side boxes (SBR/SBL) exist. They were started at 20:12
after the tracks ended and are read against T5 as in part 1 (count 1, planted difference 1 +- 0.05, max phase step < 0.45, `boxcheck --digits=4 --prefix=fine_`).

## Fine boxes and the final report (read against the declaration of part 3)

`lists/run8.txt` (5 CB boxes of s1 at 1.29 ... 1.25, run in two lanes from `lists/run8_a.txt` and `lists/run8_b.txt`; 6 to 7 minutes each, rc 0). Each box is [-|Re s| - m, |Re s| + m] around the
root and its previous root, planted zero inside, expected winding 1 and planted difference 1 (T5).

| alpha_0 | winding | max phase step | planted difference | max step with plant | min \|D\| on the boundary | rc |
|---|---|---|---|---|---|---|
| 1.29 | +1.0000 | 0.40 | +1.0000 | 0.38 | 1.40e-02 | 0 |
| 1.28 | +1.0000 | 0.34 | +1.0000 | 0.40 | 1.57e-02 | 0 |
| 1.27 | +1.0000 | 0.34 | +1.0000 | 0.39 | 1.80e-02 | 0 |
| 1.26 | +1.0000 | 0.34 | +1.0000 | 0.39 | 2.08e-02 | 0 |
| 1.25 | +1.0000 | 0.33 | +1.0000 | 0.40 | 2.39e-02 | 0 |

`logs/fine_boxcheck.log`: 5 of 7 pass. The two rows that read NOT RUN are `fine_s1_a1.3000_CB` and `fine_s2_a1.3000_CB`: boxcheck expects a box at every accepted star including the 1.30 start, and none was
run under the `fine_` prefix because the 1.30 stars are the record's (`s1_a1.30_CB`, `s2_a1.30_CB`; `logs/rec_boxcheck_final.log`: T5 2 of 2). This departs from the part 3 wording "CB at every accepted
star" and is not hidden. No side boxes exist: s1 has no bracket and s2 has no accepted fine star. The boxes establish that exactly one zero, the tracked one, lies in each box; they straddle Re s = 0 and do not decide
its sign, which comes from the root of the track (Re s = +1.0e-04 .. +1.1e-04, 8 of 8 variants growing).

`logs/fine_final_report.log`: 24 of 25 checks pass; the one failure is F4 for s2. The kappa comparison it prints: kappa_eff - kappa_c at gamma 1e-4 first goes negative (alpha_0 rising) in (1.29, 1.30);
neither zero has a bracket of Re s, so the intervals do not overlap. Output of record, graph and note are in the branch `wip/i502-track` (`compact_polar_track502_output.txt`, `.svg`, `.md`).

Not run: the l = 3 near-axis search at 1.30 (outside the list; no protocol was declared for it).
