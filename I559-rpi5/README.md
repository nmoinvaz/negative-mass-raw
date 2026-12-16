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

1. c04 (2.42447e-09 + 0.51264 i at alpha_0 = 1.30, #518's source value [A3: this was #549's fit estimate; the reference is now #549's D root, 2.4244850154e-09 + 0.5126371321042 i]) followed down and up from 1.30 with #552's chain rules and its A6 step.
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
| P3b | `p3 --fam=c03 --alphas=1.15,1.1625` and `p3 --fam=c04 --alphas=1.30`: route 3 from 1e-11 offsets (+Re, -Im) returns the stored root (c04: #518's source value [A3: replaced by #549's D root]) | error <= 1e-12, last step <= 1e-10 | `--mutate=p3_shift` (known root moved 1e-9) |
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

## Part B: the S side and the energy (declared 2026-12-16, before the first S or E job)

Keys are `<fam>_<alpha>` (`c03_1.1500`, `c04_1.3000`), one per accepted star, from `runs/keys_<fam>.json` (`chain559.py keys`). The S
code is #554's real-axis scattering (`realaxis554_*`) through #558's `gzero558_*` scripts, which read their stars, D roots and
paths from `gzero558_lib`. `chain559_lib.py` repoints that module (keys, snapshot folder, D root = the track's accepted root,
`reg_gate` a no-op: no prediction file exists for this task, so #558's REG and PR do not apply). The wrappers `chain559_real.py`,
`chain559_star.py`, `chain559_energy.py` call #558's `main` unchanged after that; `chain559_summary.py` writes the tables.
The `hist/star_1.1812.json` is #558's stored record of the star 1.1812 (the K2 reference row), copied from `I558-rpi5/hist`.

### Tiers of S work

| tier | stars | jobs |
|---|---|---|
| S1 | every accepted star | `S0_<fam>` (S0, S0b), `T_<key>` (#554 T run: eta, spread, delay sign) |
| S2 | the ladder stars: both anchors (`c03_1.1500`, `c04_1.3000`), c03's last three accepted stars, c04's lowest and highest accepted star, both stars of every sign change of the D class or the S class | `C_<key>` (#556 `cand`: ladder, ten variants), `T_<key>_<variant>` (ten variants), `E_<key>` |
| E | c03's last three accepted stars (all below 1 - omega by the window guard), c04's two ends | `E_<key>` (#557 `energy557_real`) |

### Classes

D class: #551's `decide` as in Part A (R1 to R5). S class from the T run of the star: `growing` iff eta < 0, delay sign -1, valid
and |eta| > 3 spread; `decaying` iff eta > 0, delay sign +1, valid and |eta| > 3 spread; otherwise `undetermined`. At a ladder star the
class is that of the ladder's middle member and it counts only when the ladder is resolved (C-S) and all ten variants give the same class.
Class of a star: both codes determined and equal gives that class; both determined and different gives `DISAGREE`; one determined gives
that class marked single-code; none gives `undetermined`. Re s = -eta; growing is Re s > 0.

### Checks (S and E side), bars and mutations

Every mutation must exit 1 (a check that does not fire is reported as failed, not repaired). Lessons of #558's amendments are declared
here at the start (its P2 failed at width 1e-13, its K fired on 2 of 5 rows): P2 is gated by its ladder verdict P2-L, and K is read
through K2 and K3.

| id | what | bar | mutation (fires) |
|---|---|---|---|
| PL | #554 `realaxis554_pl.py` (planted PL1/PL2, no star) unchanged | exit 0: every row within 1 % of the planted eta, signs, delay valid | `--mutate=rate2`, `conj`, `noise` |
| P2 | #556 `plant` at the sigma of `c03_1.1500` and `c04_1.3000`: widths 1e-5, 1e-8, 1e-11, 1e-13 barred, 1e-4 and 1e-15 reported, 2 signs, 4 variants, 3 ladder guesses. Its own exit is reported, not gated (at 1e-13 it failed 8 of 384 in #558; the declared gate is P2-L) | reported | `--mutate=rate2` |
| P2-L | #556 `ellscale556_rpl.py --src=P2_none` (ladder verdict on the planted rows) | no accepted ladder is wrong at the barred widths; none is rejected at 1e-5, 1e-8, 1e-11 | `--mutate=dropagree`; `--src=P2_rate2` |
| P5 | #557 `energy557_plant.py` P1 to P3 unchanged | as #557 | `drop_cross`, `inL`, `noBW` |
| S0 | each key: `|alpha_c - label| < 1e-9`; `|w - w_L| <= 1e-5` and `|M - M_L| <= 1e-5 M`, `w_L`, `M_L` the cubic through the four nearest other snapshot stars. The cubic bar applies when two of the four lie on each side, else it is reported | as stated | `star_off` (built at label + 1e-3, filed under the label) |
| S0b | snapshot (tolerance 1e-8) against the re-solve at 1e-10 (the star D uses): `|w - w_10| <= 1e-8` | as stated | `star_off` |
| K2 | `kappa` check of #558 A1: sigma in (0.15, 0.30, 0.42, sigma_0 - 0.02), r_m = 20, max over sigma of `|S(r_far) - S(110)|` <= 1e-4 (28), 1e-5 (30), 1e-7 (34), on `c03_1.1500`, `c04_1.3000` and the reference row 1.1812 | as stated | `--mutate=kappa` (must fail a bar) |
| K3 | the mutated deviation at r_far 28 is at least 100 times the unmutated one on every row (#558 A5) | as stated | `--mutate=same` |
| C-S | `cand` at each ladder star: guesses 1e-6, 1e-9, 1e-12; members `member_ok` (eta < 0 for growing, tau_sign, valid, |eta| > 3 spread), members agree to 1 %, sigma0 within 20 |eta| + 2e-8 of the D start, ten variants (rm20, rm28, rm44, rfar80, rfar150, gauss6, gauss10, mesh_half, r00_1e-3, r00_5e-3) all `member_ok`, resolved iff |eta| > 3 x variant range | as #558 | `--mutate=ell`, `qsign` (on `c04_1.3000`) |
| CX | D and S agree at each star where both are determined: `|sigma0 - Im s| <= 20 |eta| + 2e-8` and `|-eta - Re s| <= max(2 % of Re s, 3 spread)` (T run default estimator; ladder middle member at ladder stars) | as stated; a miss is reported, not repaired | `chain559_summary.py claims --mutate=d_shift` (Re s of D x 1.1) |
| E0 | #557 checks on the mode: R0 <= 1e-6, R1 <= 1e-10, R2 <= 1e-6, RM <= 1e-6, split <= 1e-12 | as #557 | `swapab`, `c2`, `noH0p`, `noi`, `csign`, `drop_H0F`, `Ecut3`, `noBW` (first E star) |
| E1 | E < 0 and golden rule `|pred / measured - 1| <= 0.05` at each E star where C-S is resolved | as stated | `noBW` |

Reported with no bar and no registered prediction: g and eta / g^2 per family (#554 `classify_family`, reference 0), 1 - omega beside Im s
at every star, brackets with counts, compute, what the two codes share. H (Re s = L_GW / (2|E|) is proportional to g^2) is a conjecture
of #553; its use here is the P4 reading in Part A and these reported numbers.

### What D and S share

Background snapshots (`star_a<label>.npz`, `SnapBG`) and `tail_coef`, the coefficient matrix of the perturbation equations, the star's
`r_edge` rule. D integrates for complex s from the origin and counts zeros by winding and boxes; S scatters at real sigma and fits the
pole. g and eta are S outputs. The energy code takes the S pole and the same snapshot as input, so E1 is not independent of the S pole.

### Jobs and order

`scripts/make_lists.py` writes the job lines from the tracks after each chain ends: pass 2 (`parts_*`, `verdict_*`), S1, S2 and E jobs for a
family, into `lists/<fam>_pass2.txt`, and a wrapper job `<fam>_pass2` runs that list. The wrapper's own wall time is not counted (its
jobs are). Order: c03 first (anchor, chain, pass 2, S, E), c04 chains on the other lane, c04 pass 2 and S after. Dev runs of the S wrappers on
the two anchors run in `dev/` (counted in the 1.0 h dev bound).

## Amendments to Part B (2026-12-16, each before the S or E job it governs; no S or E job of record has run)

**A2 (staging, gate and readings).** The S side needs the accepted stars, which exist only after the chains. Three wrapper jobs per family run nested lists
that `scripts/make_lists.py` writes from the records at that moment (`scripts/stage.sh`, nested worker `scripts/launch_I559_budget.sh`). The wrapper is not
counted as compute (its jobs are) and its exit status is not a check. The nested worker adds one rule to the queue worker: before a job starts it reads the
counted compute (`compute_used.py`) and, if counted + 1.0 h dev bound >= 7.5 h, does not start the job (rc 5, log `budget: ...`); a skipped job is listed in
the results. The chain jobs themselves run on the unchanged workers.

| wrapper | list | content |
|---|---|---|
| `c0X_pass2` | `lists/c0X_pass2_jobs.txt` | `keys`, `plan`, `parts` per accepted star (box stars first), `verdict_<fam>`; c04 adds the six star mutations and six verdict mutations on the anchor 1.30 (`--record-in` its record; ring mutations `--box=no`, box mutations `--box=yes`) |
| `c0X_s1` | `lists/c0X_s1_jobs.txt` | c03 only: the S controls (S0 pair, K2 pair, K3 pair, PL x4, P2 pair, P2-L x3, P5 x4) and `sgate`; then `S0_<fam>` and `T_<key>` per accepted star, anchor, ends and sign-change stars first, then by distance from the anchor |
| `c0X_s2` | `lists/c0X_s2_jobs.txt` | ladder stars: `C_<key>` and ten `T_<key>_<variant>`; E stars: `E_<key>`; c03: the eight E mutations at its lowest accepted star; c04: `--mutate=ell`, `qsign` of `cand` at 1.30 |

`sgate` is `chain559.py gate --expect=lists/expected_s.json`: exit 0 only if every S control ended as declared there (PL none 0, rate2/conj/noise 1; P2-L none 0,
dropagree 1, `--src=P2_rate2` 1; P5 none 0, drop_cross/inL/noBW 1; K2 none 0, kappa 1; K3 none 0, same 1; S0 star_off 1). Every `T_`, `C_` job starts
`afterok:sgate`, so a failed control blocks the S side (rc 4) and is reported. P2 itself and `S0_anchors` are reported, not gated (P2 as in Part B; S0 is a
property of each star and is listed per star). The c04 wrappers read the same `sgate`.

Readings fixed here, before any S result: (1) "all ten variants give the same class" at a ladder star means the ten variants of `cand` and the ten `T_<key>_<variant>`
runs together (a conservative reading: it can only make a class `undetermined`); (2) P2 is run at the two anchors only (`--keys=c04_1.3000,c03_1.1500`);
(3) the eight E mutations run once, at c03's lowest accepted star (c03's last star); each is a check that must fire by E0 or E1, read from `ENERGY.md`;
(4) the star and verdict mutations of D run on `c04_1.3000` at the end of `c04_pass2` and are the first jobs the budget rule may skip; (5) `K2` and `P2` need
both anchors' keys, so a job `keys_c04_anchor` follows `c04_anchor`. `lists/expected_stage.json` holds the declared exit codes of the jobs outside the gates
(`null` = reported, read from a table); `claims_d_shift` is run by hand at the end through the queue.

**A3 (2026-12-16, after `p3_c04_w` and `start_offset_c04`; before their replacements).** `p3_c04_w` failed as declared (0 of 2: both offsets converged, root error
6.04e-10, last step 2e-15; `logs/p3_c04_w.log`), and `start_offset_c04` reported `|s - source| = 6.12e-10` (bar 1e-11), so the mutation `start_offset`
(a 1e-10 shift) fired on a miss that was already there. The premise was wrong, not the evaluation: `M.ZEROS["c04"]`, which I took for #518's source value, is
#549's fit estimate C04 (`compact_polar_follow518.py`: "I549-rpi5 needle c04"), and #549's README (lines 102 and 143) places the zero of #6's D "about 6e-10
above C04". #549's polished root of #6's D (`I549-rpi5/data/c04p/Z.json`, `variants[0].s` = 2.4244850154455852e-09 + 0.5126371321042369 i, rtol 1e-12, tol 1e-14,
last step 2.2e-16; copied to `hist/Z549_c04.json`, sha256 a4492815...f003) lies 6.039e-10 above C04 in Im s, which is the miss route 3 returned.
Change: `chain559.py` takes that root as the c04 reference of `stored()` (P3b) and of T1', and as the start guess of `track --zero=c04`. Bars (P3b error <= 1e-12,
last step <= 1e-10; T1' <= 1e-11) and mutations (`p3_shift` 1e-9, `start_offset` 1e-10) are unchanged. Reruns: `p3_c04_z`, `p3_c04_shift_z`, `start_offset_c04_z`;
`p3_c04_w`, `p3_c04_shift_w`, `start_offset_c04` move to `lists/expected_superseded.json` and the closing report lists `p3_c04_w` as a FAIL of the declared check with this
cause. What the new reference shares with the check: both run #6's D at rtol 1e-12; #549's polish used its own secant script (`vcell.py`), this one #502's `secant_fine`,
so agreement to 1e-12 tests the secant routine and the noise floor, not D. The 8-variant root spread at c04 (#549 `C4V.json`) is the scale of the reference's own error.
The c03 reference (#518's accepted star, `p3_c03_w` error 1.4e-15) is unchanged.

**A4 (2026-12-16, after the dev smoke `dev_smoke_s2` and a K2 diagnostic in `dev/k2diag/`; before any S control of record).** Two findings, both from development runs
(not results of record, logs kept).
(a) K2 at `c04_1.3000` fails its bars (r_far 28, 30, 34: 0.95, 0.45, 2.2e-2 against 1e-4, 1e-5, 1e-7; `logs/dev_smoke_s2.log`) while `c03_1.1500` (7.3e-7, 3.7e-8,
5.0e-9) and the reference row 1.1812 (9.7e-5, 3.4e-6, 9.2e-9) meet them. Cause: K2's r_m = 20 and r_far = 28 to 34 were set on stars whose `r_edge` is 19.8 (c03
anchor) and 22.5 (reference row); the c04 anchor has `r_edge` 31.47, so those radii lie inside the star's matching region (production uses r_m = r_edge + 3 = 34.5 and
r_far = 110). With r_m = 20 the deviation at c04 is 2e-7 to 2e-6 at r_far 40, 1e-9 at 50 and 1e-12 at r_far 70, 80, 150 (`dev/k2diag/k2diag.log`; no bar attached).
K2 and K3 stay as declared and are run of record on `c04_1.3000`: they fail, and that is the result (K3 on the c04 row: contrast 0.77 against 100).
(b) New controls, declared here before they run: `K2e` = `chain559_star.py kappa_e`, K2 with r_m and the three r_far moved outward by `r_edge` of the star minus that of
the reference row (c04: 9.003), bars and the reference S(110) as K2; `K3e` = K3 (contrast >= 100 at the nominal r_far 28) on K2e's rows, mutation `kappa` for K2e and
`--mutate=same` for K3e. A dev run gives K2e at c04 r_far 37, 39, 43: 1.9e-4, 1.3e-5, 8.8e-9 (bars 1e-4, 1e-5, 1e-7) and K3e contrast 93 (bar 100): both are
expected to fail; they are run of record and reported. No bar is changed.
(c) Gating. Every K job on `c04_1.3000` (K2c04, K3c04, K2e, K3e) is reported and not gated (like P2). The gated K2_none, K2_kappa, K3_none, K3_same run on
`--keys=c03_1.1500` (rows c03_1.1500 and 1.1812), which is the geometry K2 was built for and which holds for every c03 star (`r_edge` rises with alpha_0: 19.8 at
1.15, 22.5 at 1.1812, 31.5 at 1.30); declared exit codes unchanged (0, 1, 0, 1). The S side at c04 therefore rests on three things, none of them K2: the ten T variants
(rfar80 and rfar150 among them) and the ten `cand` variants agreeing, CX (D against S at each ladder star), and the r_far convergence above. This is stated in the
closing report as a gap: the declared tail check does not hold at c04.
(d) `runs/PRED.json` (REG of #556, which gates `cand` and the energy code when `E.PRED_ELLS` contains 3) is a registration of #558's predictions for its own stars.
#559 registers no prediction (H is reported with no bar), so `chain559_lib.register_modes` sets `E.PRED_ELLS = ()`; the REG check and its mutation `reg_missing` are not
part of #559. The first dev `cand` stopped at this gate with exit 3.

**A5 (2026-12-16, after `K3_none`, `K3_same`, `K3c04_*` and `K3e_*` ended rc 1 with `ModuleNotFoundError: No module named 'numpy'`; before any rerun).**
Cause: the K3 lines of `make_lists.py` call `python3` (the system interpreter, no numpy) where every other job calls `$PY` (the venv). `SUM`, which `stage_s2` uses for
`ladder_keys`, has the same fault and would have emptied the `c03_s2` and `c04_s2` lists. No K3 check ran in the six jobs: they stop at the import, and `K3_same` rc 1
equals its declared value by accident. Their logs stay (`logs/K3_none.log` and five more) and the report lists them as a launcher fault, not as K3 results.
Change: `make_lists.py` calls `$PY` for K3 and for `SUM`. The six K3 jobs rerun under new names with the same commands and the same K2 inputs (`K3b_none`, `K3b_same`;
`K3c04b_none`, `K3c04b_same`; `K3eb_none`, `K3eb_same`), inserted ahead of `sgate` in the live `c03_s1` list. `expected_s.json` takes `K3b_none` 0 and `K3b_same` 1 in place of
`K3_none` and `K3_same`; `expected_stage.json` takes null entries for the other four. Bars, mutations and declared exit codes are unchanged.

**A6 (2026-12-16, after `c04_up` and `c04_down` ended and the counted compute stood at 5.9 h; before any job named here ran).** The budget rule of Part A is unchanged
(no new job once counted compute plus the 1.0 h dev bound reaches 7.5 h, that is at 6.5 h counted). The declared work no longer fits in the 0.6 h left. From #558's
durations: the rest of `c03_s1` about 9 min, `c03_s2` about 28 min (3 ladder stars: `cand` 5 min and ten T variants 4 min each; `E_` about 0 from the cache), `c04_s1`
about 4 min, `c04_s2` about 28 min, and `parts` with a box count 17 to 20 min each (three on c04: anchor and both ends). The task says to finish c03 (P4) first, so the
order changes and nothing else: no bar, check, mutation or declared exit code is touched.
(1) The lines of `lists/c04_pass2_jobs.txt` not yet taken move to a new list `lists/c04_pass3_jobs.txt`, run by a wrapper `c04_pass3` that follows `c04_s2` in `B.txt`.
(2) The running `parts_c04_1.3000` (started 03:33:27, stopped about 4 min in) is stopped. Its log and its rc (143) stay and the report lists it as stopped for the budget, not as a
result; it reruns first in `c04_pass3` as `parts_c04_1.3000b` with the same command, and every `after:parts_c04_1.3000` in that list names `parts_c04_1.3000b`.
(3) `c04_s2` waits for `c03_s2`; `c04_s1` is unchanged (its T jobs are short).
Stated before the runs: jobs the rule skips get rc 5 and are listed in the report with what they leave open. A c04 star without `parts` has no root-rule class and no box
count, so its final class is "(S only)" from the T variants and the delay sign; with `parts` missing at all c04 stars the c04 root-rule column is empty.

**A7 (2026-12-16, after `c03_s2` and `chain559_summary.py stars --fam=c03` read "C-S resolved: no" at all three c03 stars; before the rule below was computed on any star).**
Cause: the ladder verdict `rv` of #556's `cand` (|eta of the middle member| > 3 x the eta range over ten variants, all members growing) is built inside `cand` only when
`ell in E.PRED_ELLS`; A4(d) emptied that tuple to drop the REG gate, which also dropped `rv`. So `R1_<key>.json` has no `rv`, `ladder_of` reads "not resolved", and every
ladder class is "undetermined" whatever the ladder holds. That is a gap of my own wiring, not a data result.
Change (`chain559_summary.py`, `rv_of`): when `R1_<key>.json` has no `rv`, rebuild it from the ten separate T jobs `T_<key>_<variant>` of the same star, with #556's rule:
`ok` = the ladder middle member and all ten T variants carry the same class (growing: eta < 0, delay sign -1, valid, |eta| > 3 spread; decaying: the mirror), `eta_range` =
max - min of eta over those eleven, `resolved` = `ok` and |eta of the middle member| > 3 eta_range. #556's `member_ok` is the growing half of this; no bar changes. The ten T
variants are the same ten as `cand`'s, run through `run554` instead of inside `cand`, so the substitute is not an independent check of `rv`: it is the same estimator in
another process. Used by `stars` (ladder class) and `energy` (E1's "C-S resolved"). Mutation, declared: `stars --mutate=rv_shift` adds 3 |eta_mid| to the eta of one
T variant (`rm20`) before the range is taken; it must turn "resolved" to false at every star that has ten T variants, and the S ladder class to "undetermined".

**A8 (2026-12-16 04:03; before any job named below was started).** `c04_s2` and `c04_pass3` ended with 27 jobs skipped by A6's budget rule at 6.50 h counted
(`budget-skip` lines in `queue.log`, rc 5, logs kept). The task's own cap is 8 h of compute, and the rule's 1.0 h development bound exists for jobs of unknown
length. Every job released below has a measured length from this folder (T about 0.2-0.6 min, C about 0.7 min, E at 1.2469 about 4 min, `parts` with box counts 17-20 min at
c03), so I release exactly this subset, under a stricter rule than A6's: a released job starts only while counted compute is below 7.3 h, otherwise it gets rc 5 again.
No bar, check, mutation or declared exit code changes. The jobs are rerun under the name plus `_rel` (the skipped logs stay):
- S lane (`lists/rel_S_jobs.txt`): `T_c04_1.3031_{gauss10,mesh_half,r00_1e-3,r00_5e-3}_rel` (these four variants of the ladder star 1.3031 were skipped; the other six ran),
  `E_c04_1.3031_rel` (the acceptance asks for #557's energy at both c04 ends; 1.2469 ran), `C_c04_1.3000_ell_rel`, `C_c04_1.3000_qsign_rel` (declared mutations, fire = rc 1).
- D lane (`lists/rel_D_jobs.txt`): `parts_c04_1.3000_rel` (c04's anchor with its box counts: the only c04 star that gets a root-rule class), `verdict_c04_rel` (R1-R5 on that
  record; the verdict mutations act per row, `compact_polar_touch551_cls.py` lines 90-123, so one record suffices), `V_c04_{root_last,root_far,variant_shift,cls_flip,sign_flip,
  count_split}_rel` (fire = rc 1), then `M_c04_1.3000_ring_shift_rel`, `M_c04_1.3000_ring_conj_rel` (R3, `--box=no`, fire = rc 1).
Stay skipped and are reported as such: the other six c04 stars' `parts` (so their D class is undetermined and their final class "(S only)"), the four box-count star
mutations `M_c04_1.3000_box_*` (about 18 min each; no box-count mutation has run for #559 at any family: README line 113 mutates the c04 anchor only), and the c04 bracket
statement of D. The partial record of the stopped `parts_c04_1.3000` is copied to `hist/stopped_star_c04_1.3000.json` before `parts_c04_1.3000_rel` overwrites its output.
`lists/expected_rel.json` holds the declared exit codes of the `_rel` jobs (same as the originals); `chain559_summary.py checks` reports rc 5 as "budget-skipped (A6)".
