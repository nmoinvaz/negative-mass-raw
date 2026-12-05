# I552-rpi5: the upper l = 3 zero of the compact star followed in alpha_0 below 1.10 and above 1.30 (c04 if time remains): declarations, runs, logs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; at most 2 processes of mine, nice 10, one thread each).
Issue: https://github.com/nmoinvaz/negative-mass/issues/552 (follows #518, #551, #520).
Code: `phase2/nonradial/compact_polar_upper552.py` on branch `wip/i552-upper-follow` (from origin/main 6492f61). It imports #518's tracker (`compact_polar_follow518.py`), #551's
`compact_polar_touch551_cls.py` (rule R1 to R5, secant route 3, ring part, synthetic functions) and `compact_polar_touch551.py` (`q_ref`) unchanged, and #6's determinant D
(`polar_solver.PolarProblem.D`) unchanged. Everything is **numerical evidence** from that one D. Nothing in #6 or in the imported files is edited.

Layout: `scripts/` (`env552.sh`, `launch_I552.sh` flock'd queue worker over `lists/*.txt` lines `name|command`, `run_track.sh` track + report), `logs/` (every log is kept; a
finished job appends `<name> exit <rc>`), `done/*.rc`, `runs/` (jsons and reports of record), `dev/` (development runs, not of record), `stars552/` (`snap/` the 14 snapshots copied
byte-identical from I518-rpi5 and I520-rpi5 with sha256 in `SHA256SUMS`; `mid/` the midpoint stars, six copied and the rest built by `ensure_star` into the same folder;
`follow.jsonl` the 100 rows of the family's follow file: I520's rows below 1.10 and I518's from 1.10, overlap max |dw| 7.26e-10), `cache/`, `queue.log`.

## The task, as I read it

Zero: the upper l = 3 zero of D, 1.360885e-06 + 0.2587111373 i at alpha_0 = 1.30. #518 found it growing at 9 stars from 1.30 to 1.10 (Re s from +1.361e-6 to +2.713e-7).
Straight-line and quadratic extrapolations of its last three stars put Re s = 0 at alpha_0 near 1.077 to 1.084. These are extrapolations, not error bars.

Order: 1. the zero down from 1.10 toward 1.0125 (stars on the 0.0125 grid, nominal step 0.0125 to 0.05); 2. the zero up from 1.30 to 1.51; 3. c04 (2.42e-9 + 0.5126 i at 1.30), both ways,
only if time remains. Cap: 8 h of counted compute, then stop and report what exists. Result wanted: a bracket of Re s = 0 with ring and box counts at rtol 1e-10 and 1e-12 on both
sides, or the zero followed to both ends, or its loss recorded.

## Tools fixed by the coordinator (not chosen by me)

- Secant start: #551's route 3 (second point at s0 + 1e-10 s0/|s0|), switched on for every secant in the run (`use_route3`: the compass-start secant, the 8 variants, the box centers).
- Acceptance of a star's class: #551's rule R1 to R5 (root; 8 variants; ring winding at 1e-10 and 1e-12; two box counts; root class = box class), declared here, not decided after the data.
  #518's F3 to F8 per star as in #518. The tracker's own step acceptance is #518's (bars |D| <= 1e-8, last step <= 1e-10, ratio rule, window rule), unchanged.
- Compass rings: #551's ray-integrated `q_ref` wherever a ring point has Re s < -2e-3 (`QREF_RE`), through a dispatcher that wraps `CP.problem`; #6's `q` serves the rest.
  `q_ref` and #6's `q` agree to 1e-4 for Re s >= -2e-3 (check Q2 below). #6's `q` and `polar_solver.py` are not edited.

## What I chose (declared before any run of record)

1. **Starts.** Anchor A1 (`runs/up_anchor110.json`): `--zero=up110`, #518's accepted root at 1.10 (`runs/track_up_down.json` of I518-rpi5) re-solved under route 3 at rtol 1e-12
   (bar |s - source| <= 1e-11, check T1'), then the 8 variants. Anchor A2 (`runs/up_anchor130.json`): `--zero=up`, the source value at 1.30 (#548 README, 12 digits) re-solved the same
   way (bar 1e-11; #518's root differs from it by 1.8e-12). Each chain starts from its anchor's accepted start star (`--start-json`, as #518's two chains share one), so a start star
   is solved once.
2. **Step rule and window**: #518's, unchanged. HMIN 0.0125, HMAX 0.05, H0 0.0125, RATIO 10, REF_FLOOR 1e-5, BAR_JUMP 0.05, `--win-cap 0.58 --win-frac 0.97` (window bound
   min(0.58, 0.97 (1 - w))). A zero that leaves the window is recorded lost at that star and the loss is a result. The upper zero's Im s rises with falling alpha_0 (0.2587 at 1.30,
   0.4324 at 1.10) toward the branch point at Im s = 1 - w, so a loss near 1.05 to 1.07 is possible and is not a defect of the run.
3. **Down chain**: `--ref0=0.03 --r1-first=0.05 --end=1.0125 --refine` (the zero moves about 0.024 in Im s per 0.0125 at 1.10 and faster below). Stars 1.0875 and 1.0375 are built by
   `ensure_star` (not in I518/I520). **Up chain**: `--ref0=0.004 --r1-first=0.02 --end=1.51 --refine` (#518's values).
4. **Box width.** #518 and #551 use BOX_HALF 1e-7 (designed for c03 at Re s 1e-10 to 1e-8). The upper zero has Re s 2.7e-7 to 1.4e-6, outside such a box. The box is the same rectangle
   about the root with half-width W = max(1e-7, 4 |Re s|) (`box_w`), the ring is unchanged (radius 1e-8).
5. **Box waiver.** The box counts (about 16 to 22 min a star in #551) run at: the two anchors (1.10, 1.30), the last accepted star of each chain, every star with |Re s| < 1e-7, and both stars
   of each sign change of Re s (the bracket and its refined ends; `plan`). At every other star R4 and R5 read the root's own side (`decide`, waived only where |Re s| >= 1e-7, at which
   R2 resolves the sign with spread <= 1e-8 < |Re s|/10); the waiver is printed in the record's check message. Without a box and |Re s| < 1e-7 the star is undetermined.
6. **Pass 2** (`parts`): per accepted star, ring at rtol 1e-10 and 1e-12, box where item 5 says, then `decide`. Star records are `runs/star_<alpha>.json`, the class table `verdict`.
7. **Compute accounting.** Counted compute = the sum of (end - start) over the jobs of `queue.log` (all lanes) plus a declared 1.0 h bound for the development runs of `dev/` (the P5 dev chain included;
   an overrun is stated). Cap 8 h. At the cap I stop and report what exists.
8. **Load rule.** One process first, the second only when the 15-minute load is below 4. Nothing is killed over memory; a memory watcher only reports.

## Checks, bars and mutations (every one can fail; the mutation is runnable)

Commands run from `phase2/nonradial` with `scripts/env552.sh` sourced. `compact_polar_upper552.py CMD`.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| W1-W4 | `selftest`: R4/R5 waiver: no box and \|Re s\| 3e-8 undetermined; 2e-7 growing; box (1, 0) at 3e-8 growing; Re s -2e-7 decaying | as stated | `--mutate=waive_all` (W1), `--mutate=no_waive` (W2) |
| Q1 | `qcheck`: `q_ref` independent of its start offset (x1.0 against x1.3), 7 points of a ring with Re s < -2e-3 at 1.30 | max rel diff <= 1e-9 | `--mutate=q_short` (start offset x0.02) |
| Q2 | `qcheck`: #6's `q` equals `q_ref` for Re s >= -2e-3 (22 points) | max rel diff <= 1e-4 | `--mutate=no_V` (q_ref without the potential) |
| S1-S4 | `synth`: 120 planted zeros (holomorphic and cone D, both signs, \|Re p\| 1e-6 to 1e-13, 3 repeats) through the ring, the scaled box (`box_w`) and `decide`; S1 never the wrong sign; S2 the planted sign at \|Re p\| >= 1e-11; S3 undetermined at \|Re p\| <= 3e-13 (jitter 1e-13); S4 root to 1e-12 where \|Re p\| >= 1e-11 | all 120 | S1 `synth_mirror`; S2 `synth_jitter`, `box_shift`, `box_conj`, `box_coarse`, `box_w_fixed`; S3 `synth_nospread`; S4 `synth_offsetroot` |
| P3b | `p3`: route 3 from 1e-11 offsets (+Re, -Im) at 1.30 and 1.10 returns #518's stored roots | error <= 1e-12, last step <= 1e-10 | `--mutate=p3_shift` (known root shifted 1e-9) |
| P5 | `track --plant=P5` then `report`: a planted zero p(a) = 3e-5 (a - 1.06) + i (0.11 + 0.5 (1.30 - a)), start 1.10, end 1.0125, `--ref0=0.006 --r1-first=0.02 --variants=none --refine`, `--end=1.05` (the crossing at 1.06 is refined at 1.0625; the mutation `no_qref` runs to 1.0875 only, one attempt carries C3), through the whole tracker with the dispatcher and route 3. F1 recovered with the declared sequence, F2 bracket, F3, F4, F6, F8, P8, C1, C2, C3 as in #518 | #518's | `--mutate=sign_flip` (F1, F2); `--qmut=no_qref` (C3: production q on every ring) |
| A1, A2 | T1' (in `report`): the start root equals the source value | \|s - source\| <= 1e-11 | `--mutate=start_offset` on `track --zero=up110 --start-alpha=1.10 --end=1.10 --variants=none` (T1': the source value shifted by 1e-10) |
| R1-R5 | `parts` then `verdict`, per real star (rule of #551, text in `compact_polar_touch551_cls.decide`): R1 root converged, last <= 1e-10, within the start radius; R2 8 variants converged, one side, spread <= 1e-8 and < \|Re s\|/10; R3 ring winding +1 at 1e-10 and 1e-12; R4 box counts integer, steps <= pi/3, equal at both tolerances, (R, L) = (1, 0) or (0, 1); R5 class of the root = class of the boxes | as stated | `parts --mutate=` `ring_shift`, `ring_conj` (R3), `box_shift`, `box_conj`, `box_coarse`, `box_w_fixed` (R4) on the 1.10 star, `--tols=1e-10`; `verdict --mutate=` `root_last`, `root_far` (R1), `variant_shift` (R2), `cls_flip`, `sign_flip` (R5), `count_split` (R4) on the same record |
| F3-F8, C1-C3, P8 | `report` on each real track, #518's checks (F7 includes the 8-variant spread <= 1e-8 and root bars) | #518's | #518's tracker mutations, not rerun (the tracker is unchanged) |

A mutation that does not fire is reported as a control that did not fire. A control that fires on real data stops the work until the cause is known. No bar is changed after data.

Error bars: the spread over the 8 variants is a spread over solver choices (`phi_cut`, rtol, order, window), not an enclosure. The ring and box counts are windings of D, not enclosures.
Extrapolated crossings are extrapolations.

## Order of work

1. Controls W, Q, S, P3b (minutes), then P5 and its mutations and A1 (the tracker with `--end=1.10`), then the real chains. A real record is not trusted until the controls above pass.
2. Lane A: down chain, then pass 2 of the down stars. Lane B (when the load allows): up chain, then pass 2. Pass-2 jobs are listed from the finished tracks by `plan`.
3. Anchor boxes (1.10, 1.30) and the star mutations before the other boxes. c04 only with compute left.

## Development notes (before the declaration was final)

- `synth` with `--mutate=synth_noisyroot` (multiplicative noise on the root-finding function) did not fire S4 (root error 1.7e-19): a multiplicative factor leaves a zero in place. It is
  removed; `synth_offsetroot` (additive 1e-10) replaces it and fires S4. This is the same mutation that did not fire in #551.
- Dev runs of W, Q and S passed (S 120 of 120) and every mutation of W, Q and S except the dropped one fired; the dev logs are in `dev/`. P5 dev chain: next note.

- P5 dev chain (`dev/dev_p5.*`, one process, before any run of record): `--end=1.0125`, accepted 1.10, 1.0875, 1.075, 1.05, 1.0125 and the refine star 1.0625 with planted error 0
  everywhere; F1, F2, F3, F4, F5, F6, F8, P8, C1, C2 pass, **C3 fails** on 1 of 5 attempts: the 1.0125 attempt, stage 1 (ring radius 1.9e-3 about the stage-0 estimate Re z +1.2e-4,
  so every ring point has Re s > -2e-3 and uses #6's `q`), rms 0.2344 deg (bar 0.20), winding [+1, 0]; stages 2 and the verify ring then pass and the star is accepted at the planted
  value. The other four attempts have stage-1 rms 0.0025 to 0.0240 deg. I did not change the dispatcher threshold (-2e-3, the coordinator's) or the C3 bar. The record P5 run
  is `--end=1.05` (stars 1.0875, 1.075, 1.05 and the refine 1.0625; the dev chain passed these with C3 rms <= 0.0240 deg), so it does not contain the failing attempt; this is
  stated here because the dev chain is not of record and the 1.0125 attempt was seen before the record run. If a record chain fails C3 the failure is reported as it stands.
  The same ring-radius band (stage 1 reaching Re s -1.8e-3 to -2e-3) can occur on the real chain.

## Amendments (each declared before the run it governs; the failure that prompted it is kept in `logs/`)

**A1 (2026-12-04, after the first run `up_down` of the down chain).** `logs/up_down.log`, `runs/up_down.json`, `done/up_down.rc` = 1 stay as the first try. With one accepted star the
tracker's first guess is that star itself, so the stage-0 ring (radius `--r1-first` 0.05) was centered about 0.03 in Im s from the root's expected place. Stage 0 gave z0 = -4.4e-4 + 0.43868i
(rms 62.3 deg), stage 1 (r 5e-3 about z0) did not contain the root, the verification ring had winding 0 and |D| 7.98e-3, the attempt at 1.0875 was NONCONV at the smallest step (HMIN = H0 = 0.0125) and the
chain was lost at 1.0875 (F4, C1, C2 fail; the zero's actual motion per step, from #518's stored roots 1.15, 1.125, 1.10: Im s 0.3498, 0.3838, 0.4324). Change: `track --seed=1.15,1.125` puts #518's
stored roots at those two alphas before the start star in the tracker's history, so #518's own predictor (Lagrange of the last three) gives the first guess, 5.708e-08 + 0.46218224i at 1.0875
(0.0298 from the start root = 1.0 x ref0); the first ring radius is then |guess - start| as at every later star. Acceptance, bars, step rule and window are not touched. The up chain keeps its declared call.
This amendment was made after seeing a failure; the controls below were written before they ran.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| P6 | `track --plant=P5 --seed=1.15,1.125 --zero=up110 --dir=down --start-alpha=1.10 --end=1.05 --ref0=0.006 --r1-first=0.02 --variants=none --refine`, then `report`: P5's checks (F1, F2, F3, F4, F5, F6, F8, P8, C1, C2, C3) with the seeded first guess (P8 now includes the first star) | as P5 | `--smut=seed_swap` (the two seed roots on each other's alphas), `--end=1.0875`: at least one of P8, F1, F4 fails |
| A3 | the real seeded down chain `up_down2` (`--seed=1.15,1.125`, otherwise the call of `up_down`) and its `report` | #518's | none new |

**A2 (2026-12-05, after `up_down2`; post hoc, the controls and bars below were written before they run).** `logs/up_down2.log`, `runs/up_down2.json` (rc 1) and `runs/up_down2.report.txt` stay as the
record of the declared rule at 1.0750.

*Finding W (a discrepancy in my launch, not a property of the zero).* Item 2 above declares `--win-cap 0.58 --win-frac 0.97`. No job line passed `--win-frac`, and the wrapper's default is #505's
`M.WIN_FRAC` = 0.88. All ten track records (`p5`, `p5_no_qref`, `p5_sign_flip`, `p6_seed`, `p6_seed_swap`, `start_offset`, `up_anchor110`, `up_anchor130`, `up_down`, `up_down2`) have `params.WIN_FRAC` = 0.88, so
their secant guard was min(0.58, 0.88 (1 - w)). F8 recomputes the guard from each record's own params and could not see it. The ring guard `wring` = 0.97 (1 - w) is a separate constant (`WIN_RING`) and was
as declared everywhere. At 1.0750 the guard 0.4898 is below the guess (Im 0.5047), so the secant would have stopped there had the compass passed.

*Finding R (the loss at 1.0750).* 1.0875 was accepted (Re s +8.5622e-8, Im s 0.4655525). At 1.0750 the seeded quadratic guess is -1.0526e-7 + 0.504650i, r1 = |guess - prev| = 0.0391 (#518's rule), and the
stage-0 ring's top, Im 0.5436, is above wring = 0.5399; the ring guard raised before any evaluation at the root. The gap 1 - w - Im s of the zero is 0.1365 at 1.10 and 0.0983 at 1.0875: the zero
approaches the branch point of k, and a ring of the radius #518's rule gives no longer fits. Not a failure of the root and not an effect of finding W.

*Changes, all in `compact_polar_upper552.py`; #518's acceptance, bars, step rule and secant are not touched.*
1. `--win-frac` default 0.97, `--win-cap` 0.58, new `--win-ring` (the ring guard factor, #518's `WIN_RING`, default 0.97, recorded in params).
2. `--ring-fit X` (default 0 = #518's rule; every A2 record uses X = 0.8): r1 <- max(R1_MIN, min(r1_518, X (wring - |Im guess|))), at every non-start attempt including the refinement. At 1.0750 on
   `up_down2`'s numbers: min(0.0391, 0.8 x 0.0353) = 0.0282, ring top 0.5329 < 0.5399. The ring is a numerical device; the root is the secant's at rtol 1e-12, and the verification ring and C1, C2 still decide.
3. New checks. **F9**: `WIN_FRAC`, `WIN_CAP`, `WIN_RING` of the record equal the declared 0.97, 0.58, 0.97 (P7 declares `WIN_RING` 0.42). The ten pre-A2 records fail F9; they stay as records and
   are listed as such. **F10**: at every non-start attempt `r1_used` = the rule recomputed from the stored `r1_in`, `ring_gap`, RING_FIT (1e-12 relative). **F11**: |Im guess| + `r1_used` <= wring.
   **F12** (P7 only, liveness of the control): the clamp changed r1 on at least one attempt.
4. Re-runs under A2: `up_anchor110_a2`, `up_anchor130_a2` (the same start solves; bar: root within 1e-11 of the pre-A2 record, Re s and Im s), `p5_a2`, `p6_a2` (P5, P6 calls with `--ring-fit=0.8`; bar: their checks as P5/P6
   and each accepted root within 1e-11 of the pre-A2 record; F10 with the clamp inactive, r1_used = r1_in), `up_down3` (the call of `up_down2` + `--ring-fit=0.8`, start from `up_anchor110_a2`;
   bar: #518's checks, and its 1.0875 root within 1e-11 of `up_down2`'s), `up_up` (queued unchanged but for `--ring-fit=0.8` and the `_a2` start).

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| P7 | `track --plant=P7 --seed=1.325,1.3125 --dir=down --start-alpha=1.30 --end=1.2625 --ref0=0.04 --r1-first=0.03 --hmax=0.0125 --variants=none --refine --win-ring=0.42 --ring-fit=0.8`, then `report`. P7(a) = 3e-5 (a - 1.2813) + i [0.06 + 3.2 d + 600 d^3], d = 1.30 - a: Im rises 0.04 per step, the quadratic predictor misses by about 7e-3, the ring guard 0.42 (1 - w) is 0.029 above the root at 1.2625 and the unclamped ring (0.055) does not fit, the clamped one (0.028) does (offline arithmetic with #518's predictor and the stored w, `scripts/sim_p7.py`). The nearest real zero is the upper zero 0.06 away in Im s | F1 (stars 1.2875, 1.275, 1.2625, error <= `T.BAR_PLANT`), F2 (bracket 1.2875 / 1.275), F3, F4, F6, F8, P8, C1, C2, C3, F9, F10, F11, F12 all pass; if C3 fails the cause is stated (the real zero at 0.06) and the bar stays | `--rmut=ring_off` (clamp skipped, record says 0.8): F4 and F10 and F11 fail |
| W | `p5_win88`: the P5 call with `--end=1.0875 --win-frac=0.88 --ring-fit=0.8` | all P5 checks pass except F9 | F9 fails (the control that can fail for finding W) |
| A2r | the five re-runs of item 4, compared to their pre-A2 records by `compact_polar_upper552_summary.py` | differences <= 1e-11 | none new (a difference is reported) |

C3 on the real chain: `up_down2` has C3 FAIL at 1.0875 (stage-1 rms 0.3261 deg, bar 0.20). The bar is #518's and stays. Diagnostic (not a check) `c3scale`: the stage-1 joint fit about the accepted root at ring
radii 3e-4 to 3e-2, with the dispatcher and with #6's q everywhere (`dev_c3scale_b`, `dev_c3scale_prodq_b`); its reading goes into the results.

**A3 (2026-12-05, after `p7`, before `p7b`).** `p7` (the P7 of A2, `runs/p7.json`, `p7.report.txt`, `logs/p7.log`) did not meet its declared bar: F1, F2 and F4 FAIL, F3, F6, F8, P8, C1, C2, C3 and F9 to F12 pass.
Cause: my P7 geometry. The third step moves the planted root by 0.0623 (Im 0.14938 to 0.21164), above `BAR_JUMP` 0.05, so #518's step rule rejected 1.2625 at the smallest step (status `jump`,
lost). `scripts/sim_p7.py` applied the ring guard but not the jump bar. What `p7` did show: the planted roots at 1.2875, 1.2750 and 1.2625 are recovered exactly (planted error 0), the clamp
changed r1 at 1.2625 from 0.0552 to 0.0284 (F12), the ring top stayed inside wring (F11, margin 0.0071), r1 followed the rule (F10), the parameters were the declared ones (F9). The bar is not
loosened. `p7_ring_off` was stopped by me 40 s after its start (rc 143, `logs/p7_ring_off.log` kept): it ran the same flawed plant and a clean run follows.

Replacement control P7b (a new plant name; P7 and its record stay): the cubic coefficient is 250, not 600, and `--win-ring=0.39`.
P7b(a) = 3e-5 (a - 1.2813) + i [0.06 + 3.2 d + 250 d^3], d = 1.30 - a. Offline arithmetic with #518's predictor, the stored w, the step rule's jump bar and the ring guard (`scripts/sim_p7b.py`,
which reuses `sim_p7.py`'s predictor and ring-guard code; the table is its output; its ring-fit test uses a top of Im guess + 0.995 r1, the table's tops are Im guess + r1):

| alpha_0 | Im p | move (bar 0.05) | guess error | r1 by #518's rule | wring = 0.39 (1 - w) | ring top unclamped | ring top clamped |
|---|---|---|---|---|---|---|---|
| 1.2875 | 0.10049 | 0.04049 | 2.9e-3 | 0.0376 | 0.2218 | 0.135 | 0.135 (no clamp) |
| 1.2750 | 0.14391 | 0.04342 | 2.9e-3 | 0.0405 | 0.2224 | 0.182 | 0.182 (no clamp) |
| 1.2625 | 0.19318 | 0.04928 | 2.9e-3 | 0.0463 | 0.2230 | 0.2366 (outside) | 0.2164 (inside) |

Call: `track --plant=P7b --seed=1.325,1.3125 --dir=down --start-alpha=1.30 --end=1.2625 --ref0=0.04 --r1-first=0.03 --hmax=0.0125 --variants=none --refine --win-ring=0.39 --ring-fit=0.8`, then `report`.
Bar: F1 (stars 1.2875, 1.275, 1.2625, planted error <= `T.BAR_PLANT`, no rejection), F2 (bracket 1.2875 / 1.275), F3, F4, F6, F8, P8, C1, C2, C3, F9, F10, F11 and F12 all pass (F12: the clamp changed r1 at
1.2625). Mutation `p7b_ring_off` (`--rmut=ring_off`): F4 (the unclamped ring leaves the guard at 1.2625), F10 and F11 fail. P7 is not used for any claim about the real chains beyond what its
passing checks say above. The A2 re-run and the real chains `up_down3`, `up_up` are queued after `p7b` and `p7b_ring_off`; a failure of either decides whether they stand.

**A4 (2026-12-05, after `up_anchor110_a2`).** `up_anchor110_a2` (a start-only record) exited 1 because F10 and F11 failed with "0 attempts". A2 declares F10 and F11 "at every non-start attempt", which is
vacuous for a record with no attempt beyond the start; my code required at least one. The code now tests the attempts after the start star (attempt 0, solved from its source value): a start-only
record reports "n/a, start only" and passes, and a record whose non-start attempts lack `r1_used` or break the rule fails. The queue's rc 1 of `up_anchor110_a2` stays in `queue.log`; its report
was regenerated from the same json (`runs/up_anchor110_a2.report.txt`; the first one is `runs/up_anchor110_a2.report_before_A4.txt`). The solve is not repeated. The re-checked P7 record gives the same
F9 to F12 as before.

**A5 (2026-12-05, after `up_down3`, before any run it governs).** `up_down3` (`runs/up_down3.json`, `up_down3.report.txt`, `logs/up_down3.log`, rc 1: F4 and C3 FAIL, 13 of 15 pass) accepted 1.0875
(Re s +8.56217e-8, Im s 0.4655525020252, the same root as `up_down2` to every printed digit) and was lost at 1.0750, status `nonconv`, at the smallest step. The ring clamp worked (r1 0.0392 -> 0.0282, no
window exit). The compass stages reached z = +5.6432e-9 + 0.50777896866i (stage 2, r 2.8e-5); the verification ring (R_VERIFY 1e-8) had winding +1, order-0 shift 2.01e-9 > BAR_C 1e-9, rms 0.0000 deg,
|D| on the ring 4.82e-4 to 6.96e-4 (ratio 1.44, the signature of a ring centered 0.18 R off), so #518's design (no secant from a start the verification ring rejects) stopped the star. The step rule
then repeated the attempt at the smallest step: `target_of` gives the same alpha for h = 0.0125, and every stage printed identical digits (the attempt is deterministic), so the second attempt could not differ.
The zero is not lost. Winding +1 on a ring of radius 1e-8 puts it inside that ring; the shortfall is that the three-stage compass estimate, at the rtol 1e-10 evaluation floor, is 2e-9 from the ring centre
where #518's bar is 1e-9 (at #518's 8 accepted stars of the upper chain C2 passes, 2 attempts were stopped by the verification ring and the step was halved; and C1 there has the ring centre within 2.77e-13
of the secant root; at 1.0875 the ring passed). The ring centre, 4.17255e-9 + 0.50777897004i, is #518's own value `z` of `locate`; it is what the secant would start from.

*Change (`compact_polar_upper552.py`; #518's `follow518.py` is not edited).* New `--compass-a5` (default off, recorded as `params.COMPASS_A5`). When it is on, a verification ring with winding +1 and
BAR_C < order-0 shift <= R_VERIFY (1e-8) no longer stops the star: the secant at rtol 1e-12 starts from the ring centre, and the star is accepted or rejected by exactly the bars of any star (root
|D| and last step, jump, ratio, the 8 variants at pass 1). The shortfall is kept, not hidden: the record has `compass.a5 = {shift, bar, r_verify}` and `compass.ok = False`, so **C2 fails for every
star started under A5** and the log prints `compass FAIL` beside `ACCEPTED`. BAR_C, C1, C2, C3 and the winding condition are not touched; a winding other than +1, or a shift above R_VERIFY, still
stops the star. This is a change of what a missed bar causes (a flagged, accepted star instead of a rejected one), declared after seeing one failure; the root's evidence is the secant's, not the compass's.
New check **F13** (records with `params.COMPASS_A5`): every A5 record has winding +1, BAR_C < shift <= R_VERIFY, `compass.ok` False and COMPASS_A5 on; no attempt whose secant ran had a verification ring
with winding != +1 or shift > BAR_C unless it is an A5 record. It reports the A5 stars.

*Bars for the real chain `up_down4`* (the call of `up_down3` + `--compass-a5`; it re-solves 1.0875 from the same start, a reproduction): the 1.0875 root within 1e-11 of `up_down3`'s; every check of #518
passes except C2 (which lists exactly the A5 stars) and C3 (report-only, r^2 scaling, see A2) and F4 if the chain ends before 1.0125; F13 passes; each A5 star's root meets the root bars. A5 stars are
reported as "compass bar missed, root by secant". If the secant from the ring centre does not converge, `nonconv` stands as the result. The remaining real chains (`up_up`, and c04 if it runs) are queued
with `--compass-a5`; `up_anchor130_a2` is a start-only solve and is unchanged.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| A5a | `p5_a5`: `track --plant=P5 --zero=up110 --dir=down --start-alpha=1.10 --end=1.0875 --ref0=0.006 --r1-first=0.02 --variants=none --refine --ring-fit=0.8 --compass-a5 --mutate=compass_shift` (#518's mutation: the compass estimate is moved by 3e-9 before the verification ring), then `report` | the star 1.0875 is accepted from the ring centre with the planted error <= `T.BAR_PLANT`; every check passes except **C2** (the target: the shift is 3e-9 > 1e-9); F13 passes and lists 1 A5 star | C2 must fail; if it passes, the shortfall is hidden |
| A5b | `p5_a5_flag_off`: A5a + `--amut=a5_flag_off` (the A5 start is not flagged) | **F13** fails (A5 record with `compass.ok` True) and C2 passes | F13 must fail |

A5a is the planted control for the new path: the compass shortfall is made by a known shift on a plant of known root, through the same code. Without A5 the same mutation stops the star at the
verification ring (#518's declared mutation, C1 and C2 and F1 fire), which is the 1.0750 behavior above.

**A6 (2026-12-05, after `up_down4`, before any run it governs; made after reading 1.0750 and the 1.0625 loss).** The task text fixed the down chain at steps of 0.0125 or larger (HMIN 0.0125 = H0). `up_down4`
ended at 1.0750 (Re s +4.17e-9, A5 star) and was lost at 1.0625 (window; the guess Im s 0.5591 above the branch point's height 1 - w = 0.5462), so with that step the chain cannot place a star between 1.0750
and 1.0625 and cannot say whether Re s changes sign there. I asked on #552 (comment 7436075585, and by `hc`); the coordinator approved on #552 at 2026-12-05T09:57:40Z: the down chain below 1.0750 may use
steps under 0.0125, down to HMIN 0.003125, everything else unchanged, the guard that stops a guess above the branch point included. They also asked that the closing table give 1 - w beside Im s for
every accepted star and for the guess that stops the chain (no run changes for it; `compact_polar_upper552_summary.py` prints it from `wring` / `wring_fit` of the records, 1 - w = wring / 0.97).

*Change (`compact_polar_upper552.py`, commit a13e479).* (1) `--a6` sets `--hmin=0.003125` (H0 0.0125, HMAX 0.05, RATIO 10, the window parameters, A2 and A5 are untouched) and records `params.A6`. Under #518's
rule a ratio breach is waived only at the smallest step, so the waiver now applies at 0.003125 instead of 0.0125: a breach at 0.0125 or 0.00625 halves the step. The stars 1.0875 and 1.0750 have ratios
1.1 and 1.3 (bar 10), so the replay of `up_down4` up to 1.0750 does not change. (2) `target_of` (#518, 4-decimal rounding) returns al_prev itself at h = 0.003125 from 1.0719 (1.071875 rounds to
1.0719): a stall that would solve the same star twice. The wrapper replaces it by #518's snapping plus one further grid point wherever #518's returns no progress; the stars of the finer grid are
1.0719, 1.0688, 1.0656 (4-decimal alphas). Check `steps` (`logs/steps_a6.log`, rc 0): S1 the replacement equals #518's on 732 cases of the old grid (h 0.0125, 0.025, 0.05, both directions), S2 a step of
h 0.00625 or 0.003125 moves by 0.4 h to 1.6 h, S3 twelve steps of h 0.003125 from 1.0750 descend. Mutation `steps --mutate=no_progress` (the replacement off; `logs/steps_a6_no_progress.log`, rc 1): S2 and
S3 fail (1.0719 -> 1.0719). (3) New check **F14** (records with `params.A6`): HMIN is 0.003125 under A6 and 0.0125 otherwise, and A6 is used only on the `up110` down chain.

*Controls (planted truth through the same code).* A6a `p5_a6` = `p5_a5`'s call without the mutation + `--a6`: all checks pass, F14 included. A6b `p5_a6_hmin_default` = A6a + `--amut=a6_hmin_default` (A6 recorded,
HMIN left at 0.0125): **F14** must fail and nothing else. Both run before the real chain; a failure of either stops `up_down5`.

*Bars for the real chain `up_down5`* (the call of `up_down4` + `--a6`; it replays 1.0875 and 1.0750 and then goes below): the roots of 1.10, 1.0875 and 1.0750 equal `up_down4`'s within 1e-11; F9, F13, F14, F8
pass (the guard is the declared one); every other check of #518 passes except C2 (lists exactly the A5 stars), C3 (report-only), F4 if the chain ends before 1.0125, and F11 on an attempt rejected as `window`
with the guess already beyond the ring guard (the miss of `up_down4`, same reading; F11 failing on an attempt that ran D is a miss); each new accepted star meets the root bars (F7, F6, `ident`). Outcomes,
all reported as found: (a) Re s changes sign between two accepted stars: bracket, `--refine`, then pass 2 (ring winding and box counts at rtol 1e-10 and 1e-12 on both stars, `plan`); (b) the chain ends
by window or `nonconv` at the smallest step with every accepted Re s positive: the result is "no sign change down to alpha_stop", with the guess that stopped it, its Im s and 1 - w. No crossing is claimed
from the finite differences.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| A6a | `p5_a6`: `track --plant=P5 --zero=up110 --dir=down --start-alpha=1.10 --end=1.0875 --ref0=0.006 --r1-first=0.02 --variants=none --refine --ring-fit=0.8 --compass-a5 --a6`, then `report` | planted error <= `T.BAR_PLANT`; every check passes, F14 with HMIN 0.003125 | A6b |
| A6b | A6a + `--amut=a6_hmin_default` | F14 fails (A6 True, HMIN 0.0125), nothing else | F14 must fail |
| A6c | `steps` | S1, S2, S3 pass | `steps --mutate=no_progress`: S2, S3 fail |

**A6 correction (2026-12-05, after `p5_a6` and `p5_a6_hmin_default`, before any run it governs).** Both planted controls ran (`runs/p5_a6.json`, `p5_a6_hmin_default.json`). `p5_a6` exited 1: 14 of 15
checks pass and **F14 fails** ("A6 on a P5 down chain (declared: up110, down)"), where A6a's bar says every check passes. Cause: a plant record names the plant in `zero` ("P5"; `--zero=up110` only selects the
background), so F14's scope clause `zero == up110` fails on every planted run; the HMIN clause passed (0.003125). That is an error of my check, found by the control, and the clause was not declared for plants.
`p5_a6_hmin_default` fails F14 for two reasons (HMIN 0.0125 against 0.003125, and the same scope clause), so its failure is not yet evidence that the HMIN clause can fire. Correction: `cmd_track` records
`params.ZERO_ARG` (the `--zero` argument); F14 requires `ZERO_ARG == up110` where it is recorded (every chain from `up_down5` on, planted or real) and, for the two planted records that predate it,
tests the direction only. The strength of F14 on the real chain is unchanged. The two reports are regenerated from the same jsons (no solve is repeated): the first ones stay as
`runs/p5_a6.report_before_A6fix.txt` and `runs/p5_a6_hmin_default.report_before_A6fix.txt`; the queue's rc 1 of both stays in `queue.log`. Bars after the correction: `p5_a6` all checks pass; `p5_a6_hmin_default`
F14 fails with "HMIN 0.0125 (declared 0.003125)" and no other message, nothing else fails. The ZERO_ARG clause has no mutation of its own: it is a scope guard that no control makes fire, and it is reported as untested.

**Schedule change (2026-12-05 02:55, at 5.60 h counted + 1.0 h dev bound of the 8 h cap).** The three lower-priority controls `p5_win88`, `p5_a2`, `p6_a2` moved from `lists/C.txt` (lines 16 to 18, behind `up_up`) to
`lists/I.txt`, to be run only if counted compute remains after the chains and pass 2 of the real stars; the earlier list is kept at `lists/C.before_split.txt`. Pass 2 of the down chain runs from `lists/H.txt` as the
stars are accepted (ring only where `plan` waives the box; the box after the chain ends, for the last star). Pass 2 of `up_up` is ring-only (about 1.5 min a star) except the last star and the anchor. Nothing in a bar changes.
Observed before any pass 2 of `up_down5`: Re s at 1.0750 is +4.1726e-09 and at 1.0688 is +1.0937e-07 (the same record, identity ok), so Re s along the down chain is not monotone between those two stars. The 0.0062
gap between them holds no star, and no run of this issue samples it; a sign change there would not be a bracket of accepted stars. This is reported as an open gap, not filled by an unplanned solve.

**Schedule change 2 (2026-12-05 03:23, at 6.66 h counted + 1.0 h dev bound = 7.66 h of the 8 h cap).** Pass 2 of both chains is done and `p5_win88` ran (`lists/K.txt`; it must fail F9 alone, and does). Of the two remaining controls only `p5_a2` (about 13 min, 0.22 h) fits under the cap (7.88 h), so only it runs; `p6_a2` (12.8 min) does not and is not run. c04 is not followed in either direction (cap); that is a result of the schedule, not of the zero. Bars unchanged: `p5_a2` passes every check, and its accepted roots equal `p5`'s at 1e-11 (the PAIRS line of the summary).

## Runs of record, results, amendments

**`up_down4` (2026-12-05 01:25 to 01:52, rc 1; `runs/up_down4.json`, `up_down4.report.txt`, `logs/up_down4.log`).** The real down chain from 1.10 under A5, against the bars of A5:

| alpha_0 | Re s | Im s | class, spread over 8 | compass |
|---|---|---|---|---|
| 1.1000 | +2.712884e-07 | 0.4323718535 | growing, 9.9e-13 | start |
| 1.0875 | +8.562170e-08 | 0.4655525020 | growing, 6.9e-13 | ok (shift 4.4e-14) |
| 1.0750 | +4.172553e-09 | 0.5077789700 | growing, 2.6e-13 | A5: winding +1, shift 2.01e-09 > 1e-9, secant from the ring centre |
| 1.0625 | - | - | lost (window): the attempt's guess Im 0.5591 is above the branch point's height 1 - w = 0.5462 and the ring guard 0.97 (1 - w) = 0.5298 | not run, 0 evaluations |

Bars of A5: the 1.0875 root differs from `up_down3`'s by 0.0 (bar 1e-11): met. F13 passes (2 verification rings, 1 started from the ring centre under A5: 1.0750, shift 2.01e-09). The A5 star's root meets
the root bars (|D| 1.5e-11, last step 2.7e-15, F7: 8 variants, spread 2.6e-13, sign resolved, class growing). C1 passes (max 3.9e-13), C2 fails and lists exactly the A5 star (1 of 2 accepted stars; 0 attempts
stopped by the verification ring), C3 fails (report-only; 0.3261 deg at 1.0875, 0.6648 deg at 1.0750), F4 fails (chain lost at 1.0625, as the bar allowed). **F11 fails, which the bar did not allow:** at 1.0500
(two attempts) and 1.0625 the guess already lies outside the ring guard, so the clamp of A2 bottoms at R1_MIN (0.003) and the "ring top" exceeds `wring`; those three attempts were rejected as `window` with 0
evaluations of D (F8 passes: the guard is the declared one). F11 as declared cannot pass on a record that ends in a window loss; I report it as a miss of the stated bar and do not change F11. 13 of 17 checks pass:
T1', F3, F5 to F10, P8, C1 and F13; the four failures are F4, C2, C3 and F11. The 1.0875 star is `ident ok` against `up_down3` to the last digit (the attempt is deterministic).

The chain ends with Re s still positive at 1.0750 and no sign change among the accepted stars. The step rule's smallest step is 0.0125 (the coordinator's "steps of 0.0125 or larger"), so the next star
is 1.0625, beyond the branch point's height. The finite differences of Re s (-1.86e-07, -8.1e-08 per 0.0125) do not say whether Re s reaches 0 between 1.0750 and 1.0625; that is the open question of this
chain. **Not an amendment, a request to the coordinator:** a down chain below 1.0750 with HMIN 0.003125 (H0 and everything else unchanged) would place stars between 1.0750 and the alpha_0 where the zero's height reaches the ring
guard (a few thousandths below 1.0750 by the linear predictor; the run decides). It is not run unless the coordinator allows steps below 0.0125.

**`up_down5` (2026-12-05 02:19 to 02:51, rc 1; `runs/up_down5.json`, `up_down5.report.txt`, `logs/up_down5.log`).** The real down chain from 1.10 under A5 and A6 (HMIN 0.003125). `1 - w` is the branch point's height (the ring guard is 0.97 of it).

| alpha_0 | Re s | Im s | 1 - w | 1 - w - Im s | class, spread over 8 | compass |
|---|---|---|---|---|---|---|
| 1.1000 | +2.712884e-07 | 0.4323718535 | 0.56875 | 0.13638 | growing, 9.9e-13 | start |
| 1.0875 | +8.562170e-08 | 0.4655525020 | 0.56378 | 0.09823 | growing, 6.9e-13 | ok |
| 1.0750 | +4.172553e-09 | 0.5077789700 | 0.55665 | 0.04887 | growing, 2.6e-13 | A5: shift 2.01e-09 > 1e-9, secant from the ring centre |
| 1.0688 | +1.093724e-07 | 0.5330517360 | 0.55197 | 0.01892 | growing, 3.3e-13 | ok |
| 1.0656 (guess) | +2.0144e-07 | 0.54722 | 0.54917 | 0.00195 | lost (window): guess above the ring guard 0.53269, below 1 - w | not run, 0 evaluations |

The accepted stars equal `up_down4`'s at 1.1000, 1.0875 and 1.0750 to 0.0 (bar 1e-11). Attempts after 1.0750: 1.0500 (twice) and 1.0625 (three times) and 1.0656 were rejected as `window` with 0 evaluations of D; 1.0688 was accepted
at h = 0.00625; the last attempt, 1.0656 at h = 0.0032 (the minimum 0.003125, rounded to 4 decimals in alpha_0), was rejected, so the chain is lost there. 15 of 19 checks pass: T1', F3,
F5 to F10 (F7 at four stars), F13, F14, P8, C1. The four failures: F4 (chain lost at 1.0656, as the bar allowed), C2 (1 of 3 accepted stars failed the verification ring: the A5 star at 1.0750; 1.0688 passes), C3 (report only: 0.3261 deg
at 1.0875, 0.6648 deg at 1.0750; 0.0583 deg at 1.0688 passes), F11 (the window-rejected attempts' guess lies beyond the guard, the same miss as `up_down4`, reported and not changed).
Re s is positive at every accepted star and not monotone along the chain: 2.7129e-07, 8.5622e-08, 4.1726e-09, 1.0937e-07. 1 - w - Im s falls 0.136, 0.098, 0.049, 0.019: the zero approaches the branch point and the ring guard stops the chain
0.00195 short of it by the guess. No sign change among the accepted stars. The 0.0062 gap between 1.0750 and 1.0688 holds no star (see "Schedule change").

**`up_up` (2026-12-05 01:52 to 02:59, rc 0; `runs/up_up.json`, `up_up.report.txt`, `logs/up_up.log`).** The real up chain from 1.30 to 1.51, 22 of 22 checks pass.

| alpha_0 | Re s | Im s | 1 - w | 1 - w - Im s | class, spread over 8 |
|---|---|---|---|---|---|
| 1.3000 | +1.360885e-06 | 0.2587111373 | 0.56717 | 0.30846 | growing, 7.5e-12 (start) |
| 1.3125 | +1.366070e-06 | 0.2548885478 | 0.56548 | 0.31059 | growing, 7.8e-12 |
| 1.3250 | +1.369141e-06 | 0.2513548152 | 0.56372 | 0.31237 | growing, 7.9e-12 |
| 1.3500 | +1.370109e-06 | 0.2450398939 | 0.56003 | 0.31499 | growing, 8.0e-12 |
| 1.4000 | +1.357405e-06 | 0.2348107559 | 0.55209 | 0.31728 | growing, 8.5e-12 |
| 1.4500 | +1.332706e-06 | 0.2269577039 | 0.54358 | 0.31662 | growing, 8.7e-12 |
| 1.5000 | +1.301521e-06 | 0.2208192195 | 0.53466 | 0.31384 | growing, 8.6e-12 |
| 1.5100 | +1.294811e-06 | 0.2197562919 | 0.53284 | 0.31308 | growing, 8.7e-12 |

Re s peaks at 1.3500 (+1.3701e-06) and falls by 5.5% to 1.5100; it stays about 1.3e-06 above zero, and the zero stays 0.31 below the branch point. No sign change; no extrapolation is made.

**Pass 2 (`runs/star_*.json`, `runs/verdict_up.txt`, `runs/verdict_down.txt`).** Ring winding of D about the root at rtol 1e-10 and 1e-12, the box where the declared rule asks for one (anchor, last star, |Re s| < 1e-7), class by R1 to R5. All twelve stars of the two chains
(1.0688, 1.0750, 1.0875, 1.1000, 1.3000, 1.3125, 1.3250, 1.3500, 1.4000, 1.4500, 1.5000, 1.5100) are `growing`, R1 to R5 ok, ring winding +1 at both tolerances; boxes (R, L) = (+1, 0) at both tolerances at 1.0688, 1.0750, 1.0875, 1.1000, 1.3000 and 1.5100;
boxes waived at the other six (|Re s| >= 1e-7), as declared. `verdict_down` and `verdict_up` find no bracket. The box max step is 0.785 rad (0.982 rad at 1.0750).

**Controls of this segment.** `steps` S1 to S3 pass and `steps --mutate=no_progress` fails S2 and S3 (A6c); `p5_a6` passes 15 of 15 and `p5_a6_hmin_default` fails F14 alone (A6 correction); `p5_win88` (`lists/K.txt`, WIN_FRAC 0.88, 03:15 to 03:19, rc 1) fails F9 alone, 14 of 15, as declared.
`p5_no_qref` did not fire its target C3 (10 of 10 pass); the cause is not established. `c3scale` (diagnostic, not a check) at 1.0875: the stage-1 phase fit rms is 0.0033, 0.0370, 0.333, 3.71 and 88.1 deg at ring radii 3e-4, 1e-3, 3e-3, 1e-2 and 3e-2
(successive ratios 11.1, 9.0, 11.1, 23.8 for radius ratios 3.3, 3, 3.3, 3): r^2 up to 1e-2 (r^2 would give 11.1, 9, 11.1, 9), a higher power at 3e-2; and #6's own `q` everywhere gives 0.33281 and 3.7081 deg at 3e-3 and 1e-2, the same to four digits as the dispatcher's 0.3328 and 3.7071. The C3
failures on the real stars (bar 0.20 deg; stage-1 ring radius 3.0e-3 at 1.0875, 2.8e-3 at 1.0750, 3.0e-4 at 1.0688 which passes at 0.0583 deg) are therefore the truncation of the order-1 fit at that radius, not an error of `q`; this is read from the table, not proved, and the bar was not changed.

**Not done.** c04 (both ways): the cap. `p6_a2`: the cap. The down chain from 1.0688 to 1.0125 and the open 0.0062 gap above: no star. No sign change was found, so no bracket exists on [1.0688, 1.5100].

**`p5_a2` (2026-12-05 03:23 to 03:36, rc 0; `lists/L.txt`, `runs/p5_a2.json`, `p5_a2.report.txt`).** The P5 plant at the declared window parameters (WIN_FRAC 0.97, RING_FIT 0.8): 16 of 16 checks pass, including F1 (accepted 1.10, 1.0875, 1.075, 1.05, 1.0625, max error 0.0),
F2 (bracket [1.05, 1.0625, hi]) and F9. Its accepted roots equal `p5`'s (WIN_FRAC 0.88) to 0.0 on 5 common stars (bar 1e-11), so discrepancy W did not change the planted result. The A2 re-runs of the two real anchors agree to 0.0 as well.

**Counted compute (end).** 6.87 h over 77 finished jobs, 0 running (`python3 scripts/compute_used.py`, the sum of end - start over every lane in `queue.log`), plus the declared 1.0 h bound for development runs: 7.87 h of the 8 h cap.
Nothing runs now.
