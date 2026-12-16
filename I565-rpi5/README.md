# I565-rpi5: c03 from alpha_0 = 1.1344 toward the branch point at Im s = 1 - omega, P4 scored, box-count mutations

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d). Issue:
https://github.com/nmoinvaz/negative-mass/issues/565. Code: `phase2/nonradial/thresh565*.py` on branch `wip/i565-c03-threshold`
(worktree `~/Source/negative-mass-i565`). Every module it imports is byte-equal to #559's tip `220aa9f`
(`git diff --quiet 220aa9f HEAD -- <file>` exit 0 for each: `chain559*.py`, `compact_polar_{upper552,follow518,touch551_cls,track502_fine}.py`,
`polar_solver.py`, `energy557_real.py`, `gzero558*`, `realaxis554*`, `ellscale556*`, `energy557*`; the only changes since `220aa9f` are the new `miss561*` files and two .md).

This file is written before any run of record. Amendments go at the end, each dated and written before the run it governs. A failed check is a
result. No bar is changed after data. Nothing in this folder was run for #565 before this file except the development runs listed in "Development notes".

## What is measured

Zeros s of #6's determinant D for the even-parity l = 3 perturbation of the compact phantom star; growing iff Re s > 0. The scalar exponent
k = sqrt(1 + (s + i omega)^2) = a + i b has its branch point at Im s = 1 - omega; D is analytic for Re s > 0.

1. The c03 zero, from #559's last accepted star alpha_0 = 1.1344 (Re s = +2.6086e-8, Im s = 0.553303 = 0.9608 (1 - omega), growing) down in alpha_0 with a
   widened window guard (below) until the window guard stops the chain, or the chain is lost. The chain cannot be asked past the guard: the
   ring around the guess must stay inside the guard (F11), and the last D evaluations near the branch point are noisy (#520: the frozen ray D is noisy within about 0.003 of 1 - omega).
2. Im s / (1 - omega) at every accepted star, and the report-only table of a = Re k, b = Im k, a^2, a b (`thresh565.py kab`).
3. At every new star: the root rule R1 to R5 (#551/#552) with the box counts (R, L) at rtol 1e-10 and 1e-12 (every new star gets a box: |Re s| < 1e-7 at every c03 star), and the
   class of the real-axis delay sign (#554's T run, sign -1 = growing).
4. #557's `energy557_real` at the last three accepted stars below 1 - omega. #554's delay sign at each new star.
5. The box-count mutation set on the anchor 1.1344, run before the chain's pass 2.

### P4, as I score it (#553's registration, unchanged from #559's reading)

#553 registered P4 as: "c03 below 1.15. Re s stays > 0 until Im s reaches 1 - omega (about 0.577)." It names no falsifier. I take P1's, as #559 did:
P4 is falsified by a bracket of Re s = 0 with box counts (1, 0) / (0, 1) on both sides (one zero inside the box) and Im s < 1 - omega at both bracket
stars; it is also falsified by a single star that D and S both class `decaying` with Im s < 1 - omega. P4 is supported (not proved) if every accepted star has Re s > 0
on the root rule and the delay sign on both codes where they are determined, down to the last accepted star.
**What is not tested.** The chain stops at the guard 0.994 (1 - omega) at the most, and the ring clamp (R1_MIN = 3e-3) makes the last acceptable star have
Im s / (1 - omega) <= about 0.9875. P4 is therefore scored up to that ratio; the stretch from the last star to 1 - omega, and everything above it (the region where
the scalar channel opens), is **untested** and is reported as untested. Re s saturates near 3e-8 on the three stars of #559 and D cannot resolve a crossing
at the branch point itself (a, b small). No star above 1 - omega is expected and none is claimed.

### Why 0.994, and the fixed step

#559's guard 0.97 (1 - omega) stopped the chain at 0.9608. #520's `s1` of l = 2 crossed Re s = 0 at Im s about 1.008 (1 - omega), bracketed in alpha_0 in (1.0125, 1.0128) (#520's note; the task
text attributes this to #512, which ended at 1.0575: reported as a discrepancy), so the l = 2 zero crossed 1 - omega in alpha_0 before Re s did, and the l = 3 chain needs the guard as close to 1 as D can be trusted.
0.994 leaves 0.003 of Im s, the width of #520's noisy zone, between the guard and 1 - omega at the last accepted star. The step is fixed at h = 0.0015625 (A6's 0.003125 halved; `--hmax=--h0=` that value and
`U.A6_HMIN` set to it, F14 reads it): with the ring clamp the last accepted star lies at ratio <= 0.9875, so a coarser step leaves one or two stars in the last 0.04 of the ratio; this one leaves four.
No other chain parameter of #552's rules changes (A5, ring fit 0.8, compass, `R1_MIN`, ratio and jump rules, refine).

## Stars and inherited inputs

`stars559/snap/`: snapshots of #559's folder (the folder keeps its name because `chain559_lib` reads `$R559/stars559/snap`; `R559` is this folder in every environment of #565: `scripts/env565.sh`, `scripts/launch_I565.sh`).
Stars off the grid are built by #502's `ensure_star` (tolerance 1e-10, the star D uses) into `stars559/mid/` and copied into `stars559/snap/`.
Inherited from #559-rpi5 (same code, same snapshots; sha256 of every copy equals the original: `hist/FROM_I559.sha256`, 70 files): the records of the stars 1.1500, 1.1375, 1.1344
(`runs/star_c03_*.json`, `runs/R1_*`, `runs/E_*`, `runs554/*`), `hist/c03_down_559.json` (#559's chain: the seeds and the source value at 1.1344), `hist/c03_anchor_559.json`, `hist/Z549_c04.json` and
`hist/keys_c04_559.json` (loaded by `chain559` at import, unused), `hist/star_1.1812.json`. The 1.1344 record is **not** recomputed: the anchor of #565 (`c03_anchor`) re-solves the start and T1' compares it with the source value;
the three records stay #559's. The S-side controls of #559 (`S0_star_off`, K2, K3b, PL, P2L, P5, 16 exit codes) are inherited, not rerun: `hist/S_controls_559.json` holds their exit codes (read from #559's `done/`),
`lists/expected_s.json` the declared ones, and the control `sgate_inherited` (`thresh565.py sgate`) compares them (mutation `--mutate=flip` reverses one). K2's geometry (r_m = 20, r_far 28 to 34 against
`r_edge`) was built on c03_1.1500 (`r_edge` 19.8); That K2 geometry is assumed for the new stars (#559's A4(c)); it is not re-tested here.

## Wrappers (the only new code)

- `thresh565.py` (imports `chain559 as X`, which imports `compact_polar_upper552`, #518, #551, #502 fine): sets `R559 = R565`; declares `U.DECL` = 0.994 / 0.60 / 0.994 (`WIN_FRAC`, `WIN_CAP`, `WIN_RING`; #559: 0.97 / 0.58 / 0.97), `U.A6_HMIN = 0.0015625`, `X.A6_ZEROS = ("c03_1344",)`,
  the zero `c03_1344` (the stored root at 1.1344, `hist/c03_down_559.json`; `stored565`), the plant P10, the box mutation `box_w_tight` (W = |Re s| / 2; target R4), `cmd_sgate`, `cmd_guard`, `cmd_kab`, and the subcommands of #559's `chain559.py`
  (`track`, `report`, `parts`, `plan`, `keys`, `verdict`, `qcheck`, `selftest`, `synth`, `p3`, `gate`).
- `thresh565_lists.py`: the job lists (`lists/A.txt`, `lists/B.txt`, the expected exit codes) and the nested stages `pass2`, `s1`, `s2`, from the records that exist then.
- `scripts/`: `env565.sh`, `run_track.sh` (track then report; exit status the track's, else the report's), `run_verdict.sh`, `stage.sh`, `launch_I565.sh` (queue worker: 1-minute load below 4, `after:`/`afterok:`, budget skip rc 5), `compute_used.py`.

## Chain parameters (declared)

`--zero=c03_1344 --dir=down --start-alpha=1.1344 --ref0=0.0232 --r1-first=0.0043 --hmax=0.0015625 --h0=0.0015625 --ring-fit=0.8 --compass-a5 --a6` (the window options default to the declared guard: 0.994 / 0.60 / 0.994).
`ref0` and `r1-first` are #559's own values at its last two stars (|move| between 1.1375 and 1.1344, and the first ring radius used there). `--seed=1.15,1.1375` (#559's stored roots: three roots for the Lagrange predictor).

| chain | call | notes |
|---|---|---|
| `c03_anchor` | `track ... --end=1.1344 --seed=1.15,1.1375` | the start star alone; T1' |
| `c03_down` | `track ... --end=1.10 --seed=1.15,1.1375 --start-json=runs/c03_anchor.json --refine` | `--end=1.10` is a stopping bound: the chain stops at the window guard or at a loss; F4 and F11 report it |

Step sequence on a smooth zero (`guard` G3, planted P10): 1.1344, 1.1328, 1.1313, 1.1297, 1.1281, 1.1266, 1.1250, ... (`target_of_a6` snaps to multiples of h).

### Declared stop and the expected failing set

`c03_down` is expected to end with status `window` at the first attempt whose ring leaves the guard. On the real chain I expect F4 (does not reach `--end`) and F11 (the stopping attempt: the ring gap is below R1_MIN, the ring is clamped to 3e-3 and its top
passes the ring guard) to fail and `c03_down` to end rc 1; C3 (stage-1 phase fit rms <= 0.20 deg) failed in #559 at 0.2099 deg and may fail again. Any other failing check is a result and is reported. The bars stay.

## Pass 2 and the tiers

`plan` writes `parts` per accepted new star; every new star has |Re s| < 1e-7, so every one gets the box. The anchor 1.1344 keeps #559's record (not rerun). Per star: ring (winding +1 at rtol 1e-10 and 1e-12), 8 variants, box (counts R and L at both tolerances); `decide` applies R1 to R5. About 17 to 20 min per star in #559.
Priority (declared): T1 controls and gate; T2 anchor and chain; T3 box mutations (lane B, concurrent), pass 2, S (T at every new star, ladder stars, E); T4 summary, the graph and the closing report.
A tier is skipped, not thinned, when the budget ends; what was not run is listed in the results.

The last stretch is reported with Im s / (1 - omega) at every star.

## Checks, bars and mutations (declared before any run)

Every check has a mutation that must fire (exit 1). A mutation that does not fire is a failed check, reported, not repaired. `lists/expected_fast.json` (before the gate), `lists/expected.json` (at the gate) and `lists/expected_mut.json` hold the exit code of every control
(0 unmutated, 1 mutated); the jobs `gate_fast`, `gate`, `gate_mut` (`thresh565.py gate`) exit 1 unless all match. `c03_anchor` starts `afterok:gate`, `c03_down` `afterok:c03_anchor`, the box mutations `afterok:gate_fast`.

| id | check | bar | mutation (must fire) |
|---|---|---|---|
| G1 | `guard`: the declared window and ring guard fractions at 1.1344, 1.1313, 1.1250 are 0.994 (1 - omega); `F.WIN_IM` and `wring` equal them | exact | `--mutate=win_old` (#559's 0.97) |
| G2 | `guard`: the ring of each of #559's rejected attempts (clamp as in F10) fits under the declared ring guard at 1.1313 (3 attempts, top 0.5696 <= 0.5720) and does not at 1.1250 (2 attempts) | as stated | `win_old` |
| G3 | `guard`: twelve steps of h from 1.1344 follow the grid above, each between 0.4 h and 1.6 h, with progress (A6 step rule at h = 0.0015625) | exact | `--mutate=no_progress` |
| G4 | `guard`: planted k to s to (Re k, Im k) relative error <= 1e-9 (worst 4.6e-13), the model behind the `kab` table | <= 1e-9 | `--mutate=ab_swap` |
| W1-W4 | `selftest`: the box waiver reads the root's side | all PASS | `waive_all`, `no_waive` |
| Q1/Q2 | `qcheck --alpha=1.1344` (#559 ran 1.30 and 1.15): Q1 `q_ref` independent of the start; Q2 #6's `q` equals `q_ref` for Re s >= -2e-3 | Q1 <= 1e-9, Q2 <= 1e-4 | `q_short` (Q1), `no_V` (Q2) |
| S1-S4 | `synth`: 120 planted zeros through ring, scaled box and `decide` (as #559) | all 120 | `synth_mirror` (S1), `synth_jitter` (S2), `synth_nospread` (S3), `synth_offsetroot` (S4), `box_shift`, `box_conj`, `box_coarse`, `box_w_fixed`, `box_w_tight` (S2) |
| P3b | `p3 --alphas=1.1375,1.1344`: route 3 from 1e-11 offsets (+Re, -Im) returns the stored root | error <= 1e-12, last step <= 1e-10 | `p3_shift` |
| P10 | `track --zero=c03_1344 --plant=P10 --dir=down --start-alpha=1.1344 --end=1.1281 ...` (the chain's call, `--variants=none --refine`), then `report`: F1 sequence 1.1344, 1.1328, 1.1313, 1.1297, 1.1281, no rejection (`M.simulate`), F2 no bracket, planted error <= 1e-9, F3, F4, F9 to F11, F14 | all pass | `p10_old_guard` (window options 0.97 / 0.58 / 0.97, `--end=1.1313`: F9, F1), `p10_hmin_default` (`--amut=a6_hmin_default`, `--end=1.1328`: F14) |
| P10s | the same with `--end=1.1250` (job `p10_stop`): the chain must stop at the guard; F4 and F11 fail (and F1, which expects `simulate`'s sequence to 1.1250) | exit 1 | none: this is the declared stop, a control of the stop rule |
| T1' | in `report`: the start root equals the source value (`c03_anchor`; control `start_offset_c03`: `--end=1.1344 --mutate=start_offset`) | \|s - source\| <= 1e-11 | `start_offset` |
| F1-F13 | #518/#552's chain checks in `report` (as #559) with F9 reading the declared 0.994 / 0.60 / 0.994 | as #518/#552 | their tracker mutations (tracker unchanged, not rerun) |
| F14 | the smallest step of every record is the declared one: 0.0015625 (A6) on `c03_1344` down | exact | `p10_hmin_default` |
| R1-R5 | `parts` then `verdict` per new star (#551's rule through #552's `decide`): R1 root converged, last <= 1e-10; R2 8 variants converged, one side, spread <= 1e-8 and < \|Re s\|/10; R3 ring winding +1 at both tolerances; R4 box counts integer, steps <= pi/3, equal at both tolerances, (R, L) = (1, 0) or (0, 1); R5 class of the root = class of the boxes | as stated | the box-count mutations below, on the anchor |
| BR | a sign change between two classified stars is a bracket with the box counts of both stars and its Im s / (1 - omega) | reported with counts on both sides | none |
| P4 | as scored above | as scored above | none (a falsification is the result) |

### The box-count mutations (task acceptance), on the anchor 1.1344

Run as `parts --track=hist/c03_down_559.json --alpha=1.1344 --box=yes --record-in=runs/star_c03_1.1344.json --mutate=<m>` (it reruns the ring and the box on the inherited record; target R4), declared exit codes in `lists/expected_mut.json`:

| mutation | change | declared exit | why |
|---|---|---|---|
| `box_shift` | both boxes moved by +1e-6 in Re s | 1 (fires) | with W = 1.04e-7 both shifted boxes lie at Re s >= 8.96e-7, the zero at Re s = 2.6e-8 is in neither: counts (0, 0) |
| `box_conj` | the winding of conj(D) | 1 (fires) | the count changes sign |
| `box_coarse` | `max_dphi` 3.0 for the boundary steps (bar pi/3) | 1 (fires) | the step bound of R4 is exceeded |
| `box_w_fixed` | W fixed at 1e-7 (`BOX_FLOOR`) | **0 (does not fire)** | the rule is W = max(1e-7, 4 \|Re s\|) = 1.0434e-7 at this star: 4 % apart, the zero is inside both boxes, counts (1, 0) |
| `box_w_tight` (new) | W = \|Re s\| / 2 | 1 (fires) | the box is narrower than the zero's distance to the contour in Re s: count (0, 0). The substitute for `box_w_fixed` here |

`box_w_fixed` cannot fire on the anchor by construction: W = max(1e-7, 4 \|Re s\|) differs from the floor 1e-7 only when \|Re s\| > 2.5e-8, and the anchor's is 2.6086e-8 (W = 1.0434e-7, the zero at 2.6e-8 is inside either box). On a star with larger \|Re s\| (the planted zeros of `synth`) it fires. The task acceptance "each box-count mutation fires" is therefore **expected NOT MET for `box_w_fixed`**, stated here before the run;
`synth --mutate=box_w_fixed` (S2, planted zeros with \|Re p\| up to 1e-6) fires it and `box_w_tight` fires the width rule on the star. If a prediction above is wrong the result stands and is reported with its counts.

## The chain a, b model (report only, no bar)

a = Re k, b = Im k with k = sqrt(1 + (s + i omega)^2); a^2 - b^2 = 2 g - g^2 + ... (g = 1 - omega - Im s) and a b = Re s (Im s + omega). #559's three stars (`thresh565.py kab`, `dev/kab_559`):

| alpha_0 | Re s | Im s | Im s / (1 - omega) | a | b | a^2 |
|---|---|---|---|---|---|---|
| 1.1500 | +8.8979e-09 | 0.523803 | 0.9076 | 0.32229 | 2.6135e-08 | 0.10387 |
| 1.1375 | +2.1496e-08 | 0.546980 | 0.9493 | 0.23995 | 8.6969e-08 | 0.05758 |
| 1.1344 | +2.6086e-08 | 0.553303 | 0.9608 | 0.21122 | 1.2071e-07 | 0.04461 |

a^2 is about linear in alpha_0 (slope 3.80 over the last three stars), so a^2 = 0, the branch point, is at alpha_0 = 1.12265 by that extrapolation. Prediction, scored as supported or not and not a gate: a^2 at each new star
lies within 20 % of 0.04461 - 3.7984 (1.1344 - alpha_0). That gives 0.0385 at 1.1328, 0.0328 at 1.1313, 0.0267 at 1.1297, 0.0206 at 1.1281. a^2 is concave in the two intervals of #559 (slopes 3.70, 4.18), so I do not expect the line to hold to 20 % at the last star.

### P10 and the guard distances (development run, `dev/`, numbers from `U.star_w` at the declared guard)

P10: a planted zero `0.05 + i (0.5533 + 2.0 d + 14 d^2)`, d = 1.1344 - alpha_0 (Re constant, no crossing; Im on #559's trend, which rises 1.86 to 2.03 per unit alpha_0), simulated sequence (`M.simulate`) 1.1344, 1.1328, 1.1313, 1.1297, 1.1281, [1.1266, 1.1250], no rejection, no bracket.
The plant multiplies the real D by (s - p), so Re p = 0.05 keeps it that far from the real c03 zero (Re about 3e-8 on the same Im trend), as P5 and P9 keep 0.05 from the real zeros. P10 tests only the rules that read Im (window, ring guard, ring clamp, step grid, F9 to F11, F14), not the sign of Re s.

| alpha_0 | 1 - omega | guard 0.994 | guard 0.97 | P10 Im s | Im s / (1 - omega) | gap to guard 0.994 |
|---|---|---|---|---|---|---|
| 1.1328 | 0.575679 | 0.57222 | 0.55841 | 0.55654 | 0.9667 | 0.0157 |
| 1.1313 | 0.575495 | 0.57204 | 0.55823 | 0.55963 | 0.9724 | 0.0124 |
| 1.1297 | 0.575287 | 0.57184 | 0.55803 | 0.56301 | 0.9787 | 0.0088 |
| 1.1281 | 0.575068 | 0.57162 | 0.55782 | 0.56646 | 0.9850 | 0.0052 |
| 1.1266 | 0.574851 | 0.57140 | 0.55761 | 0.56975 | 0.9911 | 0.0017 |
| 1.1250 | 0.574608 | 0.57116 | 0.55737 | 0.57334 | 0.9978 | -0.0022 |

At 1.1266 the gap is below R1_MIN (3e-3): the ring there is clamped to 3e-3 and tops the ring guard (F11), so the chain stops at or before 1.1266 on a zero like P10. P10 with end 1.1281 is the pass case; end 1.1250 is the declared stop (P10s).

## Part B: the S side and the energy

Keys `c03_<alpha>` from `runs/keys_c03.json` (`thresh565.py keys`; the three inherited stars from #559's chain, the new ones from `c03_down`). S code, classes, ladder rules, CX, E0 and E1 are #559's Part B, unchanged and with the same bars
(the README of #559-rpi5, section "Part B", is the definition; `chain559_summary.py` computes them; its A7 rule for the ladder verdict `rv` when `R1_<key>.json` carries none applies from the start: rebuilt from the ten T variants, `PRED_ELLS` empty as in #559's A4(d); and A5, every job calls `$PY`).

| tier | stars | jobs |
|---|---|---|
| S1 | every new star | `S0_c03` (S0, S0b: `chain559_star.py build`), `T_<key>` (#554 T run: eta, spread, delay sign) |
| S2 | the ladder stars: the three lowest alphas and both stars of every sign change of the D class or S class (1.1500, 1.1375, 1.1344 keep #559's records) | `C_<key>` (#556 `cand`), `T_<key>_<variant>` (ten variants), `E_<key>` |
| E | the three lowest accepted stars (all below 1 - omega by the window guard; if fewer than three new stars exist, the inherited 1.1344 and 1.1375 records stand in) | `E_<key>` (#557 `energy557_real`), eight mutations at the lowest star: `swapab`, `c2`, `noH0p`, `noi`, `csign`, `drop_H0F`, `Ecut3`, `noBW`, all declared to fire (rc 1) |

Prediction from #559's run (same code, same mode): `swapab`, `c2`, `noH0p`, `noi`, `csign` fire; `drop_H0F`, `Ecut3`, `noBW` do not. Declared as must-fire as in #559; the three that do not are reported as missed, not repaired.
CX, E0, E1 and the S class are reported per star as in #559. The delay sign at each new star is `T_<key>` (`classify`: growing iff eta < 0 and delay sign -1, valid, |eta| > 3 spread).

### What D and S share (recorded, as in #559)

Background snapshots (`star_a<label>.npz`, `SnapBG`), `tail_coef`, the coefficient matrix and the star's `r_edge` rule. D integrates for complex s from the origin and counts zeros by winding and boxes; S scatters at real sigma and fits the pole. They share no solver, root finder or match condition.
#557's E takes the S pole and the same snapshot as input, so E1 is not independent of the S pole. g and eta are S outputs. The a, b table is computed from D's root (the s of the chain), not from S.

### Declared exit codes of the later stages

`lists/expected*.json` hold every declared code; `chain559_summary.py checks` merges them all. The 16 names of `expected_s.json` are #559's S-side controls: they are not jobs here and show `not run` in that table; their inherited codes are checked by `sgate_inherited`.
`lists/expected_s2_mut.json` is written by `thresh565_lists.py s2` when it writes the S2 list, before any job of that stage runs: every `E_<lowest star>_<mutation>` is declared rc 1 (fired). `verdict_c03` and `parts_c03_<alpha>` carry no declared code: their results are the R1 to R5 tables.
A job exit other than 0 or 1, or rc 5 (budget), is reported as a crash or a skip, not as a result of the check.

## Order of work, lanes, compute

Lane A (`lists/A.txt`): fast controls and `gate_fast`; P3b; P10 control set; `gate`; `c03_anchor` (T1'); `c03_down`; then the nested stages `c03_pass2`, `c03_s1`, `c03_s2`. Lane B (`lists/B.txt`): the five box mutations after `gate_fast`, then `gate_mut`; when B ends, a second worker on the nested pass-2 list.
The stage `c03_pass2` follows `c03_down` and `gate_mut` (`after:`, not `afterok:`: a failed prediction in `gate_mut` is a result, not a block). Then the summary (`chain559_summary.py p4|stars|energy|checks`, `thresh565.py kab`), the graph (`thresh565_graph.py`, SVG beside the data), the note `phase2/nonradial/thresh565.md` with proposed text that is **not applied**.

Cap 8 h of compute: the summed wall time of all jobs in `queue.log` (`scripts/compute_used.py`) plus a 1.5 h bound for dev runs (`dev/`; the 1.0 h first written here was exceeded, A1), at most 2 jobs at once, nice 10, one BLAS thread each, 1-minute load below 4 for a start. No new job starts once counted plus 1.5 h reaches 7.5 h (rc 5, logged) except
`verdict_*`, `keys_*`, `gate*`, `sgate*`, `final_*`; at 8.0 h the task stops and reports what exists. Expected total from #559's durations (parts with a box about 17 to 20 min, `c03_down` 40 min, T 0.3 min, `cand` 0.9 min, E 2 s, plants 4 min): about 5 h. The machine is shared with choptuik-large-d and none of its processes is touched. Nothing stops or kills a process because of its memory use.
Raw output stays in this folder: `logs/`, exit codes in `done/`, job lists in `lists/`, records in `runs/` and `runs554/`.

## Development notes (before the declaration was final)

Development runs (counted in the 1.5 h bound, logs in `dev/`): smoke of `selftest`, `guard` and mutations, `sgate`, `qcheck --alpha=1.1344`, `synth` with `box_w_tight`, the offline star builds of 1.1328, 1.1297, 1.1281, 1.1266 (the table above; `ensure_star`, about 2.5 min each; they stay in `stars559/snap/`), `kab` on #559's track, and a dev run of the P10 control (`dev/p10_dev_*`). No run of record exists yet.
The P10 dev runs of the corrected plant: `dev/p10b_dev_1.1281.*` (end 1.1281): track rc 0, report rc 0, 16 of 16 checks pass, accepted 1.1344, 1.1328, 1.1313, 1.1297, 1.1281 with no rejection (equal to `M.simulate`), smallest ring margin 0.0017; `dev/p10b_dev_1.1250.*` (end 1.1250): track rc 0, report rc 1, accepted to 1.1281 and the attempt at 1.1266 stopped with status `window` (the ring top 0.5728 is above the guard 0.5714); F1, F4 and F11 fail, 13 of 16 pass. Both are the declared outcomes of `p10` and `p10_stop`.
My first P10 had Re p = 3e-8, on top of the real c03 zero. Its dev run (`dev/failed_p10_re3e8/`) lost the first step at 1.1328 (nonconv: the plant and the real zero form a near double zero, stage-0 error 5.6e-3 against a ring of 4.3e-4); the design was wrong, not the tracker. The plant was moved to Re p = 0.05 before any run of record.
My first guard-table script called `F.simulate`; the function is `M.simulate` (#518's `follow518`). It was a typo in the dev script, not in the declared code.

## Discrepancies to report (found before the run)

1. The task text says the l = 2 zero crossed 1 - omega "as in #512"; #520 (`s1` crossed Re s = 0 at Im s about 1.008 (1 - omega), bracketed in (1.0125, 1.0128)) is the crossing, #512 ended at 1.0575 growing.
2. `box_w_fixed` cannot fire on the anchor (above); the acceptance line is expected not met for it.

## Amendments

A1 (before any run of record). Dev wall time was measured: the failed P10 run 16.7 min, the corrected P10 runs 44.6 process-minutes (two at once), the smokes and offline star builds before them about 25 min, so about 1.5 h in all against the 1.0 h I declared. The bound for dev runs in the budget rule is 1.5 h (`scripts/launch_I565.sh`, `scripts/compute_used.py`). Nothing else changes: the cap stays 8 h, the stop 7.5 h.

A2 (before any run of record). The jobs `p10` and `p10_stop` are not rerun. They are the dev runs `dev/p10b_dev_1.1281.*` and `dev/p10b_dev_1.1250.*`, which ran the identical call (`dev/dev_p10.sh`, code as committed for the record) with the final plant; the code is deterministic, a rerun would repeat them and cost 0.75 h of the budget.
`scripts/import_dev.sh` copies them to `runs/p10.json`, `runs/p10.report.txt` and `runs/p10_stop.*` with the dev exit codes (p10: track 0, report 0, exit 0; p10_stop: track 0, report 1, exit 1), and prints the sha256 of the track file. The plant itself was changed once after a dev run (Re p 3e-8 to 0.05, above); no bar was changed after seeing data.
The mutated controls `p10_old_guard` and `p10_hmin_default` do run, ended earlier (`--end=1.1313` and `--end=1.1328`) because the checks they target (F9 and F1 at the first window exit; F14 on the recorded parameters) do not depend on the later steps.

A3 (after `gate_mut`, before `c03_pass2` produced a number). Result of the anchor box-count mutations (logs `logs/M_c03_1.1344_*.log`): `box_shift` 1, `box_conj` 1, `box_w_tight` 1 (fired as declared), `box_w_fixed` 0 (as declared), `box_coarse` 0 where 1 was declared. `gate_mut` therefore exits 1 (4 of 5 as declared) and the acceptance item "each box-count mutation fires" is NOT MET for `box_coarse`; no bar changes.
Cause, read from the log: `K.box_winding` starts from 8 nodes per side, and at a simple zero in a box of half-width 1e-7 the phase turns uniformly, so the base steps are pi/4 = 0.785 (printed `max_step`) and the refinement that `box_coarse` (`max_dphi` 3.0) switches off never runs. Where it fired earlier (I551 star 1.2000 and I558 U0) the unrefined max step was 1.50 and 1.57, above pi/3; here it is pi/4. I552's star at 1.1000 fired with max step 0.785 too, for a reason I did not look into.
Added control, declared here before its run and not replacing the failure: `box_n4` (`n0 = 4` nodes per side and `max_dphi` 3.0), max step 1.107 > pi/3 = 1.047 on a toy planted simple zero at the anchor's offset in the anchor's box (`thresh565_boxn4.py`, planted check before the run; the margin is 0.06), so R4 is predicted to fire (exit 1), job `M_c03_1.1344_box_n4`, run only if the counted compute is below 6.0 h when the stages end. It is implemented in the separate file `thresh565_boxn4.py` (a wrapper of `thresh565.py`; no script that a job imports is edited while jobs run), queue file `lists/C.txt`.


A4 (after `c03_s2`, before this run). The CX check of `chain559_summary.py claims` (D and S agree at each star) gets its mutation job, as in #559 where it ran by hand at the end: `claims_d_shift` runs `chain559_summary.py claims --mutate=d_shift` (moves Re s of D by 1.1) and must exit 1 (fires), queue file `lists/D.txt`. `claims` itself, run without the mutation, exits 0 with CX PASS at all 7 stars.

Results: REPORT.md (written after the runs; nothing above was edited for it except the amendments A1-A4).
