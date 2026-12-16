# I559-rpi5: c04 both ways from alpha_0 = 1.30 and c03 below 1.15, with the root rule and the real-axis delay sign

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/559. Code: `phase2/nonradial/chain559*.py` on branch `wip/i559-c04-c03`
(worktree `~/Source/negative-mass-i559`), imported tools unchanged from #552, #554, #556, #557 and #558.

This file is written before any run of record. Part A (this part) declares the controls, the chains, the pass-2 schedule and the bars.
Part B (the S and E side, "Part B" below) is added and committed before the first S or E job of record. Amendments go below it, each
dated and written before the run it governs. A failed check is a result. No bar is changed after data.

## What is measured

Zeros of #6's determinant D for the even-parity l = 3 perturbation of the compact phantom star, s = Re s + i Im s, growing iff Re s > 0.
The branch point of k is at Im s = 1 - omega.

1. c04 (2.42447e-09 + 0.51264 i at alpha_0 = 1.30, #518's source value) followed down and up from 1.30 with #552's chain rules and its A6 step.
2. c03 (stored root at 1.15, 8.8979e-09 + 0.52380 i, #518's `track_c03_down.json`) followed down from 1.15 until the chain is lost or stops
   at the window guard.
3. At every accepted star: 1 - omega beside Im s, the class from the root rule (#551 R1 to R5 as #552 runs them) and the class from the sign of
   the real-axis delay (#554's S code, sign -1 = growing with a pole at sigma0 + i eta, eta < 0). A star is `undetermined` for a code when its rules fail.
4. A sign change of Re s between two classified stars is a bracket, with box counts (R, L) on both sides.
5. #557's `energy557_real` at the last three accepted c03 stars before c03 reaches 1 - omega and at c04's two ends.

### P4, as I score it

#553 registered P4 as: "c03 below 1.15. Re s stays > 0 until Im s reaches 1 - omega (about 0.577)." It names no falsifier. I take P1's:
P4 is falsified by a bracket of Re s = 0 with box counts (1, 0) / (0, 1) on both sides (one zero inside the box) and Im s < 1 - omega at both bracket
stars; it is also falsified by a single star that D and S both class `decaying` with Im s < 1 - omega. P4 is supported (not proved) if every accepted
c03 star has Re s > 0 on the root rule and the delay sign on both codes where they are determined, down to the last accepted star.
The chain stops at the window guard min(0.58, 0.97 (1 - omega)), so P4 is scored only up to Im s = 0.97 (1 - omega); the last 3 % to the branch point
is untested and is reported as untested. If c03 is lost before the guard, P4 is scored up to the last star and the loss is reported. I expect (not data)
a short c03 chain, because Im s = 0.524 at 1.15 against the guard 0.56.

## Stars

`stars559/snap/`: the 32 snapshots of the earlier stars that the chains and the S side can use (copied from I551/I552/I558 raw folders; `stars559/SHA256SUMS`
lists them with `follow.jsonl`, #551's follow record). `stars559/mid/`: the 21 re-solve directories of #551/#552. A chain star off the grid is built by #502's
`ensure_star` into `cache/` (tolerance 1e-10, the star D uses); the S side builds a snapshot for it at tolerance 1e-8 (Part B).

## Wrappers (the only new code)

- `chain559.py` (imports `compact_polar_upper552` and through it #518, #551): registers zeros `c03_115` and `c04` and plants P5, P7b and P9
  for the tracker; replaces #552's F14 (A6 only on the declared chains); `plan` (declared pass-2 schedule), `keys`, `gate` (reads exit codes against
  `lists/expected.json`); sets every raw-folder variable to this folder. P9 is `p9(al) = 1e-6 (1.42 - al) + i (0.31 - 0.1 (al - 1.30))`, a planted zero
  whose Re crosses 0 at 1.42 going up, at least 0.05 from the upper zero and from c03 in Im.
- `scripts/`: `env559.sh`, `run_track.sh` (track then report; exit status the track's, else the report's), `launch_I559.sh` (queue worker, 1-min load
  below 4 gate, `after:`/`afterok:`), `compute_used.py`.

## Independence record

D (#6: collocation determinant of the l = 3 system, Zerilli start at r_m, determinant of the match) and the S code (#554: shooting with a QR chain, no
determinant, real s = i sigma) share the star snapshot, `SnapBG` (`indep_polar501_bg`), `tail_coef`, the coefficient matrix `indep_polar501_coef` and the star
`E`/`r_edge` rule. They share no solver, no root finder and no match condition. #557's energy code shares the S code's Star and chain and nothing with the six
perturbation equations it tests. g and eta are outputs of the S code. #557's E and L_out take the S pole as input. The c03 start root at 1.15 is #518's,
reached by #518's route, not by route 3; the start check T1' below tests it against route 3.

## Chain parameters (declared)

All chains: `--ring-fit=0.8 --compass-a5 --a6 --win-frac=0.97 --win-cap=0.58 --win-ring=0.97 --refine`, `--variants=v8` (the default), one process, nice 10.

| chain | call | anchor first |
|---|---|---|
| c03 down | `track --zero=c03_115 --dir=down --start-alpha=1.15 --seed=1.175,1.1625 --end=1.10 --ref0=0.03 --r1-first=0.02 --start-json=runs/c03_anchor.json` | `c03_anchor`: `--end=1.15` (the start star alone) |
| c04 down | `track --zero=c04 --dir=down --start-alpha=1.30 --end=1.10 --ref0=0.007 --r1-first=0.02 --start-json=runs/c04_anchor.json` | `c04_anchor`: `--end=1.30` |
| c04 up | `track --zero=c04 --dir=up --start-alpha=1.30 --end=1.51 --ref0=0.007 --r1-first=0.02 --start-json=runs/c04_anchor.json` | same anchor |

`--end=1.10` for c03 and c04 down is a stopping bound, not a target: both chains stop earlier at the window guard or at a loss (F4, C1, C2 report it).
The seeds of c03 are #518's stored roots at 1.175 and 1.1625 (as #552's A1 does), so the first guess is #518's Lagrange predictor.
The A6 step (smallest step 0.003125 with the progress guard) is declared on the chains c03_115 down and c04 down and up, and on nothing else (F14 below).

## Pass 2 (ring, 8 variants, box) and the tiers

`plan` writes the pass-2 jobs from the finished tracks: `parts` per accepted star, with the box (counts R and L at rtol 1e-10 and 1e-12) where the schedule says
so and the ring only otherwise. The root rule R1 to R5 (#551/#552) decides; a star without the box is classed by R1 to R3 and the root, and reported
`undetermined (no box)` if |Re s| < 1e-7 (the box waiver of #552 holds only at |Re s| >= 1e-7).

| family | box at | ring only at |
|---|---|---|
| c03 | every accepted star with |Re s| < 1e-7, the anchor 1.15, the last star | the rest |
| c04 | the anchor 1.30, the last star of each chain, both stars of every sign change of Re s | the rest |

Priority of compute (declared; c03 first because P4 is the registered prediction):
T1 controls and gate, T2 c03 anchor and chain, T3 c03 pass 2 and S, T4 c04 anchor and both chains, T5 c04 pass 2 at the box stars and S at the anchor, the two
chain ends and any bracket, T6 the other c04 S runs and the variants. E: c03's last three accepted stars and c04's two chain ends. A tier is skipped, not thinned,
when the budget ends, and what was not run is listed in the results.

## Checks, bars and mutations (declared before any run)

Every check has a mutation that must fire (exit 1). A mutation that does not fire is reported as a failed check, not repaired. `lists/expected.json` holds the exit
code of every control (0 unmutated, 1 mutated, 2 a crash); the job `gate` (`chain559.py gate`) exits 1 unless all match, and every anchor and chain starts
`afterok:gate`.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| W1-W4 | `selftest`: the box waiver reads the root's side; W1 box counts rule at |Re s| >= 1e-7, W2/W3 not waived below, W4 no box at Re s = -2e-7 gives decaying | all PASS | `--mutate=waive_all`, `--mutate=no_waive` |
| Q1/Q2 | `qcheck --alpha=1.30` and `--alpha=1.15`: Q1 the compass's reference `q_ref` does not depend on the start; Q2 #6's `q` equals `q_ref` for Re s >= -2e-3 (22 points) | Q1 <= 1e-9, Q2 relative difference <= 1e-4 (as #552) | `--mutate=q_short` (Q1), `--mutate=no_V` (Q2), both at 1.30 |
| A6s | `steps`: the A6 step snapping equals #518's where #518's makes progress, and makes progress at h = 0.00625, 0.003125 | S1 to S3 PASS | `--mutate=no_progress` |
| S1-S4 | `synth`: 120 planted zeros (holomorphic and cone D, both signs, |Re p| 1e-6 to 1e-13) through the ring, the scaled box and `decide`; S1 never the wrong sign; S2 the planted sign at |Re p| >= 1e-11; S3 undetermined at |Re p| <= 3e-13; S4 root to 1e-12 where |Re p| >= 1e-11 | all 120 | `synth_mirror` (S1), `synth_jitter` (S2), `synth_nospread` (S3), `synth_offsetroot` (S4), `box_shift`, `box_conj`, `box_coarse`, `box_w_fixed` (S2) |
| P3b | `p3 --fam=c03 --alphas=1.15,1.1625` and `p3 --fam=c04 --alphas=1.30`: route 3 from 1e-11 offsets (+Re, -Im) returns the stored root (c04: #518's source value) | error <= 1e-12, last step <= 1e-10 | `--mutate=p3_shift` (known root moved 1e-9) |
| P5a6 | `track --zero=c03_115 --plant=P5 --dir=down --start-alpha=1.10 --end=1.0875 --ref0=0.006 --r1-first=0.02 --variants=none --refine --ring-fit=0.8 --compass-a5 --a6`, then `report`: P5's checks F1 to F6, F8, P8, C1, C2, C3, F9 to F11, F14 (A6 on c03_115 down) | all pass | `--amut=a6_hmin_default` (A6 asked, the default step used: F14 fails) |
| P7b | `track --zero=c04 --plant=P7b --seed=1.325,1.3125 --dir=down --start-alpha=1.30 --end=1.2625 --ref0=0.04 --r1-first=0.03 --hmax=0.0125 --variants=none --refine --win-ring=0.39 --ring-fit=0.8` (#552's `p7b` call; `zero` is only a label for a plant), then `report`: the ring clamp A2 is needed and works (F10, F11, F12) | all pass | `--rmut=ring_off` (F12/F11 fail) |
| P9 | `track --zero=c04 --plant=P9 --dir=up --start-alpha=1.30 --end=1.46 --ref0=0.004 --r1-first=0.02 --variants=none --refine --ring-fit=0.8 --compass-a5 --a6`, then `report`: a planted zero whose Re crosses 0 at 1.42 going up is followed through the crossing and the bracket is refined; F1 recovered with the declared sequence (simulation: 1.30, 1.3125, 1.325, 1.35, 1.40, 1.45, 1.46, then the refine stars 1.425, 1.4125; bracket [1.4125, 1.425]), F2 bracket, planted error <= 1e-9 | all pass | `--mutate=sign_flip` (the class read with Re s negated: F2 fails) |
| T1' | in `report`: the start root equals the source value (the anchors `c03_anchor`, `c04_anchor`; control `start_offset_c04`: `track --zero=c04 --dir=down --start-alpha=1.30 --end=1.30 --ref0=0.007 --r1-first=0.02 --variants=none`) | |s - source| <= 1e-11. The stored 1.15 root of c03 is #518's, not route 3's; a failure at `c03_anchor` is a result and the bar stays | `--mutate=start_offset` (the source value shifted by 1e-10), on `start_offset_c04` |
| F1-F13 | #518/#552's chain checks in `report` (F1 sequence, F2 bracket, F3 step rule, F4 loss, F5, F6, F7 including the 8-variant spread <= 1e-8, F8 guard recomputed from the record, F9 window parameters 0.97/0.58/0.97, F10/F11 ring clamp, F12, F13 compass A5), C1 to C3 and P8 | as #518/#552 | #518's and #552's tracker mutations, not rerun (tracker imported unchanged) |
| F14 | the smallest step of every record is the declared one: A6 (0.003125) on c03_115 down and on c04 down and up, the default 0.0125 elsewhere | exact | P5a6's `a6_hmin_default` |
| R1-R5 | `parts` then `verdict` per real star (#551's rule through #552's `decide`): R1 root converged, last <= 1e-10, within the start radius; R2 8 variants converged, one side, spread <= 1e-8 and < |Re s|/10; R3 ring winding +1 at rtol 1e-10 and 1e-12; R4 box counts integer, steps <= pi/3, equal at both tolerances, (R, L) = (1, 0) or (0, 1); R5 class of the root = class of the boxes | as stated | star: `ring_shift`, `ring_conj`, `box_shift`, `box_conj`, `box_coarse`, `box_w_fixed` on the anchor 1.30 (`parts`); verdict: `root_last`, `root_far`, `variant_shift`, `cls_flip`, `sign_flip`, `count_split` on c04's anchor record |
| BR | a sign change between two classified stars is a bracket with the box counts of both stars (`verdict`, `report`) | reported with counts on both sides | P9's `sign_flip` |
| P4 | as scored above | as scored above | none (a falsification is the result) |

Error bars: the spread over the 8 variants is a spread over solver choices (`phi_cut`, rtol, order, window), not an enclosure. Ring and box counts are
windings of D, not enclosures. A bracket's width is the refine bound 0.0125, not a root of Re s; a crossing quoted inside it is an extrapolation.

The star mutations and verdict mutations are run on c04's anchor (1.30), after `c04_anchor` and `parts_c04_1.3000`. The anchor 1.15 of c03 is not mutated again.

## Order of work

1. Controls (lists `A.txt` and `B.txt`, two lanes): W, Q, A6s, S, P3b, P5a6, P7b, P9 with their mutations; then `gate`.
2. Lane A: `c03_anchor`, c03 down chain, then c03 pass 2 (`plan`). Lane B: `c04_anchor`, c04 down, c04 up, then c04 pass 2. The anchors and chains start `afterok:gate`.
3. Part B (S and E) after the chains, from `runs/keys.json`.
4. Summary (`chain559_summary.py`), note (`chain559.md`).

## Compute

Cap 8 h of compute, counted as the summed wall time of all jobs in `queue.log` (`scripts/compute_used.py`) plus a declared 1.0 h bound for dev and smoke
runs (`dev/`), at most 2 jobs at once, nice 10, one BLAS thread each, load gate below 4. At 7.5 h counted no new job starts except the summary; at 8.0 h the
task stops and reports what exists. The machine is shared with choptuik-large-d and none of its processes is touched. Nothing stops or kills a process
because of its memory use. Raw output stays in this folder; logs in `logs/`, exit codes in `done/`, job lists in `lists/`.

## Development notes (before the declaration was final)

- `selftest`, `steps` and their mutations were run once in `dev/` before this declaration (rc 0, 1, 1 and 0, 1): `smoke_selftest*.log`, `smoke_steps*.log`.
- The step sequence of P9 above comes from #518's `simulate` (no D evaluations), run before the declaration.

## Amendments (each written before the run it governs; the failure that prompted it stays in `logs/`)

**A1 (2026-12-15, after `p3_c03`, `p3_c03_shift`, `p3_c04`, `p3_c04_shift`; before their reruns).** All four exited 1 with status `window` at 0 evaluations
(`logs/p3_*.log`, `done/p3_*.rc` = 1). The two mutated runs therefore fired for the wrong reason: the unmutated run did not run. Cause (a defect of my wrapper,
found from the log): `p3` calls #502's `secant_fine`, whose window guard `F.WIN_IM` is the module default 0.5, and the roots at c03 1.15 (Im s 0.5238) and
c04 1.30 (Im s 0.5126) lie above it. #552's `p3` ran at stars with Im s <= 0.46. The chains set the guard at each star to min(0.58, 0.97 (1 - w)) themselves
(`attempt`); `parts` takes the root from the track record and evaluates D on rings and boxes without the secant guard, so neither path is affected.
Change (in `chain559.py`, imported code untouched): `p3` sets that same guard after it builds each star. Reruns `p3_c03_w`, `p3_c03_shift_w`, `p3_c04_w`,
`p3_c04_shift_w` with the declared bars (error <= 1e-12, last step <= 1e-10) and the same mutation. The first four runs stay as superseded
(`lists/expected_superseded.json`); the gate reads the `_w` names (`lists/expected.json`). Bars and mutations are unchanged.
