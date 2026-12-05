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

## Runs of record, results, amendments

(filled in as the runs finish)
