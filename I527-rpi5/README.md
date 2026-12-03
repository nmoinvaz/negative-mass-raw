# I527-rpi5: s₁ at α₀ = 1.01265 and the strip 1e-6 ≤ Re s ≤ 1e-4 at 1.0125 to 1.0119 (raw output)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB; at most 2 processes, nice 10, shared with another project).
Issue: https://github.com/nmoinvaz/negative-mass/issues/527 (follows #520, main 861f872). Branch `wip/i527-crossing`.
Script: `phase2/nonradial/compact_polar_cross527.py` of that branch. It imports #520's scripts unchanged (`compact_polar_branch520_proj`,
`compact_polar_branch520`, `compact_polar_restart517`, `winding2.py` through `compact_polar_branch520_winding_proj.py`), changes the star labels
to five decimals, and adds the subcommands listed in its docstring.

This file was written before any real reading: only the star at 1.01265 had been built (S0, S0b and the `star_label` mutation, `logs/star_S0*.log`)
and the edge timing of the ray D measured (`logs/dev_edge_*.log`, no winding formed). No root of s₁ at 1.01265, no planted restart and no strip
count had been run. Every check, its bar and its `--mutate=` are declared here. A failed check is a result to report. No bar or box is changed after data is seen.

## Question

#520: s₁ (the l = 2 polar growing zero of the compact phantom star) has Re s = +2.10e-4 at α₀ = 1.0128 and −5.97e-5 at 1.0125, on the ray D
(the physical D for Re s > 0, its analytic continuation for Re s < 0). Where between them does it cross Re s = 0, and does the strip
1e-6 ≤ Re s ≤ 1e-4 at 1.0125, 1.0122, 1.0119 hold a zero that the boxes of #520 (left edge 1e-4) did not enclose?

## Inputs

`runs/src520/` holds the two track files of I520-rpi5 that are read (`real_track.json`, `refine_track.json`) and `SHA256SUMS_I520`.
`stars520/` is a copy of I520-rpi5's `stars520/` (the BVP snapshots; not committed here except the star built in this run).
`runs/down_s1_I517.json` is I520's copy of #517's track (read by #520's module at import). `runs/hist527.json` is the history of the step:
the accepted roots at α₀ = 1.0150, 1.0137, 1.0131, 1.0128 (`compact_polar_cross527.py merge`), with the sha256 of the source files.

## Layout

```
README.md          this file
scripts/           env527.sh (environment), launch_I527.sh (queue worker), run1.sh (one detached job), post and graph scripts
lists/             job lists of the queue worker (name|command)
logs/  done/       one log and one exit status per job (a log is never overwritten)
runs/              track and planted-restart records (json)
dev/               development runs (mutation effects, timing); no winding count of a strip is read there
cache_strip/       per-evaluation caches of the strip boxes (winding2 pickles)
cache_dev/         the same for the development box
graph/             plotting script and SVG of the data
```

## Method

1. Star α₀ = 1.01265: built by #512's `ensure_star` (one alpha_c step of 1.5e-4 down from #520's 1.0128 star) with the label `a1.01265`.
   The frozen code formats every label with `.4f`, which would build and load the 1.0126 or 1.0127 star under this name.
2. s₁ at 1.01265: `track --anchor=1.0128 --end=1.01265 --h0=0.00015 --hmax=0.00015 --variants=v8` (ray D with the projection, `v8` = the 11
   variants of #520, spread bar 1e-8). The anchor is re-solved from the stored root (T1'), then one step with #520's cubic predictor through the
   four stored roots, scan-and-fit and secant. The step is the smallest step (h ≤ HMIN = 0.000625: the ratio rule is off, the jump bar 0.05 applies).
3. Strip boxes: upper boxes Re s ∈ [1e-6, 1e-4], Im s ∈ [y0, y1] counted by the argument principle of `winding2.py` (projected ray D, 0.4 rad per
   step, half-step guard), with a planted zero inside whose count must be recovered on the same evaluations.

## Cut-side geometry of the strips (designed before any strip was run)

| star α₀ | Re s | Im s ∈ | planted zero (Re, Im) | expected count |
|---|---|---|---|---|
| 1.0125 | [1e-6, 1e-4] | [0.312448, 0.329616] | (5e-6, 0.325324) | 0 |
| 1.0122 | [1e-6, 1e-4] | [0.316572, 0.332014] | (5e-6, 0.328153) | 0 |
| 1.0119 | [1e-6, 1e-4] | [0.320059, 0.334505] | (5e-6, 0.330894) | 0 |

The Im ranges are those of #520's `q_s1_a<α₀>_CB` boxes, whose left edge was 1e-4: with them the union covers Re s ∈ [1e-6, 6e-4 and more]
and #520's limit 2 (left edge 1e-4) is removed. The lowest corner is 0.0016 above the branch height 1 − w, so the ray D is affordable there
(development timing below). The planted zero is at Re s = 5e-6, 4e-6 inside the left edge, at 3/4 of the box height. The expected count 0 is the
hypothesis; a nonzero count is a result.

Commands are in `lists/strips.txt` (`compact_polar_cross527.py strips --out=...`): each box runs plain, `--mutate=misplant` and `--mutate=reverse`
on one cache (`$R527/cache_strip`), under `timeout 14400` (rc 124: the box is given up and recorded, not counted).

## Checks, bars, mutations

A strip count is quoted only if its S1 check passes (the planted difference is read first). Counts are integers within 0.05.

| id | check | bar | `--mutate=` |
|---|---|---|---|
| S0 | w of the new star equals the cubic through w at #520's stars 1.0131, 1.0128, 1.0125, 1.0122 | 1e-6 (w slope 19.7: a 5e-5 label error moves w by 1e-3) | `star --mutate=star_label` |
| S0b | α_c of the snapshot equals 1.01265 | 1e-9 | `star --mutate=star_label` |
| PR1 | planted restart: root recovered, status converged, bars (|D| ≤ 1e-8, last step ≤ 1e-10) | |s − p| ≤ 1e-9 | `plant --mutate=predict_sign` |
| PR2 | planted restart: sign of Re s right (cases Re p = +3e-5 and −3e-5) | exact | `plant --mutate=plant_sign` (expected sign flipped) |
| PR3 | planted restart: secant moves the scan estimate by at most 1e-8, scan not on its grid edge | 1e-8 | `plant --mutate=scan_stop` |
| PR4 | planted restart: every qualifying fit round lands nearer the root than its grid point | ratio ≤ 0.5 | `plant --mutate=fit_sign` |
| PR5 | planted restart: star identity (α_c = label within 1e-9, w equals its follow row within 1e-6) | as stated | `star --mutate=star_label` |
| T1' | the anchor 1.0128 re-solved from the stored root equals it | 1e-8 | `track --mutate=start_offset` |
| F3 F5 F6 F8' P8 | #520's report checks (window rule, no star given up, star identity, window guard, predictor nearer than the previous root) | as in #520 | inherited, not rerun here |
| F4 | the track reaches its end 1.01265 (no star lost or given up) | exact | |
| F7 | the 11 variants at 1.01265 agree: spread ≤ 1e-8, no variant root misses the bars, class unchanged | 1e-8 | inherited |
| NP-scan, NP-fit | as PR3, PR4 on the real star. NP-scan failed at 1.0128 in #520 (|s − estimate| = 1.53e-8): the same bar 1e-8 is applied here | 1e-8, 0.5 | `track --mutate=scan_stop`, `fit_sign` |
| X1 | only if Re s > 0 at 1.01265: the old D vanishes at the ray root (ratio ≤ 1e-2) | 1e-2 | inherited |
| S1 | strip box: plain rc 0, integer count, planted difference 1; misplant: rc 1, difference 0, same count; reverse: rc 1, difference −1, opposite count | 0.05 | `misplant`, `reverse` (in the box command), `stripcheck --mutate=cb_off` (expects count 1) |

Acceptance (the issue's, each can fail):

- A: the planted strip count passes: S1's planted difference is 1 at every strip box (the first box in the queue is 1.0125; the other two counts are read only if it passes), misplant 0, reverse −1.
- B: the root at 1.01265 has a variant spread ≤ 1e-8. Its sign of Re s is reported with the bracket it leaves: (1.0125, 1.01265) if Re s > 0, (1.01265, 1.0128) if Re s < 0.
- C: each strip counts 0, or the zero it finds is polished and reported.

## Rules fixed in advance

- Planted restart (before the real star): `plant --case=pos` (Re p = +3e-5) and `--case=neg` (−3e-5) at 1.01265. p = L + c Π(α − α_i) + sh, L the
  cubic through the four stored roots, so the cubic predictor through p at the history alphas is L + sh and misses p(1.01265) by 2.15e-4, as the
  leave-one-out cubic at 1.0128 missed by 2.08e-4. Im p is 0.006 above Im L. The planted restart uses the same `R.attempt` (scan, fit, secant) as the real step.
- Real star: `track` as in Method 2, then `bracket`, then `report` and `kmin`. X1 (`xcheck`) only if Re s > 0.
- Positive control (conditional): if Re s of the root at 1.01265 is in (2e-6, 9.5e-5), the box Re ∈ [1e-6, 1e-4], Im ∈ [Im s ± 0.008] with the
  planted zero at Re 5e-6 counts 1 (`pc --track=...`); otherwise there is none.
- Polish of a nonzero strip count n (S1 passed): split the box into four quarters (plant inside each), count each, recurse on the quarters that
  count ≠ 0 until a box is ≤ 1e-6 wide in Re and ≤ 2e-3 high in Im; polish the zero with `R.attempt` from the box center (ray D, no plant), then
  report its root, bars and variant spread. If a quarter's count is not an integer or its check fails, the box is reported as unresolved.
- A star with no root after 2 h, or a strip box past 4 h, is given up and recorded. Nothing is stopped or killed because of memory use.
- Optional reading (only if time remains): the continued-sheet zero from 1.0100 to α_c = 1.0095759485 (no check beyond #520's).

## Development (no strip count and no real root of 1.01265 is read in these)

Run before any real reading (2026-12-03, job lists `lists/dev1.txt`, `lists/dev2.txt`, logs in `logs/`, exit codes in `done/`).

Planted restart, star 1.01265, p(1.01265) = ±3e-5 + 0.32721 i, predictor misses by 2.159e-4 (`runs/plant_pos.json`, `runs/plant_neg.json`):

| job | rc | result | checks that fail |
|---|---|---|---|
| `plant_neg` | 0 | root recovered exactly (error 0), 1112 s, 5 of 5 pass, |root − estimate| 1.05e-9, fit ratios 0.083, 0.050, 0.061 | none |
| `plant_pos` | 0 | root recovered exactly, 1108 s, 5 of 5 pass, |root − estimate| 1.04e-9, fit ratios 0.082, 0.050, 0.061 | none |
| `plant_pos_m_predict_sign` | 1 | wrong root at Re −2.06e-3 (1320 s, scan on its grid edge, no fit round), 1 of 5 pass | PR1, PR2, PR3, PR4 |
| `plant_pos_m_scan_stop` | 1 | root found by the secant alone (322 s), |root − estimate| 6.7e-5, 3 of 5 pass | PR3, PR4 |
| `plant_pos_m_fit_sign` | 1 | root found (1631 s), fit ratios 1.91, 2.00, 2.00, |root − estimate| 3.2e-7, 3 of 5 pass | PR3, PR4 |
| `plant_pos_m_plant_sign` | 1 | the plain restart with the expected sign flipped (1103 s), 4 of 5 pass | PR2 |

Every planted-restart mutation fires on the check it targets (PR1 for `predict_sign`, PR3 for `scan_stop`, PR4 for `fit_sign`, PR2 for `plant_sign`); `predict_sign`,
`scan_stop` and `fit_sign` break the neighbouring checks as well, which is stated here and not counted as a miss. The mutation runs used `--limit=2400`.

T1' (`dev_anchor`, `dev_anchor_m_start_offset`, anchor 1.0128 only, `--end=1.0128`, `report`): plain |s − s_517| = 1.12e-16 PASS; with `start_offset` 3.00e-8 FAIL (bar 1e-8).
The other `report` lines of these one-star tracks fail by construction (no steps) and are not read.

S1 on a development box outside the strips (`devbox_a1.0119`: star 1.0119, Re s ∈ [1e-4, 1.1e-4], Im s ∈ [0.3300, 0.3310], plant (1.025e-4, 0.33075), no zero expected; `stripcheck --dev`):

| job | rc | count | planted difference |
|---|---|---|---|
| plain | 0 | 0 | +1 (PASS) |
| `_m_misplant` | 1 | 0 | 0 |
| `_m_reverse` | 1 | −0 | −1 |

`stripcheck --dev` passes (rc 0); with `--mutate=cb_off` (expects count 1) it fails (rc 1): the check can fail. The plain box took 570 s (the strips are nearer to the branch point, `logs/dev_edge_*.log`).

## Part 2: the restart at 1.01265 did not find a root; localization boxes (declared 2026-12-03 before any box count was read)

The real step 1.0128 → 1.01265 (`runs/real527.json`, `logs/real527.log`; the `.4f` in the tracker's messages prints 1.01265 as "1.0127", cosmetic):
anchor T1' passed (|s − s_517| 1.1e-16); the scan's round 1 had its least |D| = 9.6e-5 at the predictor (Re 1.0e-4, Im 0.32106), the zero of its
linear model at Re −3.07e-4 with residual 1.01 (the model does not predict D at its own zero); round 2 stopped on the grid's edge (estimate Re −6.8e-6,
Im 0.321088); the secant from there ended NONCONV at (−5.62e-4, 0.321789), |D| 2.0e-3, last step 4.6e-5, 42 evaluations, 1487 s (scan 1116 s). This is
recorded as a failed attempt at the 2 h budget of the star (about 0.7 h used). Cause not established: either no zero lies near the predictor, or D is
too flat there for the scan-and-secant restart. The root finder cannot tell these apart, an argument-principle count can.

Boxes at 1.01265 (new wrapper `compact_polar_cross527_winding.py`, #520's projected ray D with five-decimal star labels; unpatched, 1.01265 would be filed
as "1.0127", which has no snapshot, so it fails loudly; the star's w is 0.6861522390 against 0.6861522313 from the cubic, S0 above). One box on each side of
the cut Re s = 0, because the winding integrand's trivial phase factor (principal square roots) is discontinuous across it; a zero with |Re s| < 1e-6 lies
in neither box:

| box | Re s | Im s | plant (Re, Im) | cache |
|---|---|---|---|---|
| `locR_a1.01265` | [1e-6, 2e-3] | [0.3185, 0.3235] | 5.0075e-4, 0.32225 | `cache_loc` |
| `locL_a1.01265` | [−2e-3, −1e-6] | [0.3185, 0.3235] | −1.50025e-3, 0.32225 | `cache_loc` |

The Im range holds #520's roots at 1.0128 (0.3193) and 1.0125 (0.3227) with 2.5e-3 to spare, and sits 0.0047 or more above the branch height 1 − w = 0.3138.
Each box has a plain run and the `_m_misplant` and `_m_reverse` runs on one cache (`lists/loc.txt`, from `compact_polar_cross527.py loc`).

`compact_polar_cross527.py loccheck` (`--dev` reads the development box of 1.0119 instead):
- **L0** the star is the one labeled: |w in the log's tag − w of the snapshot| ≤ 1e-8 (W_BAR; the run re-solves the snapshot at BVP tolerance 1e-10,
  development box 9.4e-11; the next star below differs by 6.4e-3). Mutation `wrong_w` compares with the star below: 6.40e-3, FAIL.
- **L1** each box passes `check3`: plain rc 0, an integer count within 0.05, planted difference 1; misplant rc 1, difference 0; reverse rc 1, difference −1.
  Mutation `need2` (expects difference 2): FAIL on the development box. Both mutations were run on the development box before any 1.01265 box was run.
- A box count is quoted only if L0 and L1 pass for it.

Reading, fixed now:
- locR 1, locL 0: Re s₁ > 1e-6 at 1.01265, crossing bracket (1.0125, 1.01265).
- locL 1, locR 0: Re s₁ < −1e-6, bracket (1.01265, 1.0128).
- both 0: no zero in |Re s| ∈ [1e-6, 2e-3] × Im ∈ [0.3185, 0.3235]; reported as it stands (a zero at |Re s| < 1e-6 or outside the box is possible), no box is moved.
- a count above 1, or 1 in both: reported, and the box is bisected (Im first, then Re) with the same checks, lines written when the count calls for them.
- a root polished from a box (a restart from its center with the scan off) needs its own planted control, declared here before its real use.

### Bisection (declared 2026-12-03 02:22, after locR and the three strips were read, before any half-box was run)

Read before this was written: the three strips count 0 (S1 passes for each); `locR_a1.01265` counts +1 with L0 and L1 passing (planted difference +1,
misplant 0, reverse −1); `locL_a1.01265` was still running. So one zero of D lies at 1.01265 in Re s ∈ [1e-6, 2e-3], Im s ∈ [0.3185, 0.3235] and, if locL
counts 0, Re s₁ > 1e-6 there (crossing bracket (1.0125, 1.01265)), provided the zero is s₁ (the one #520 followed); no other zero of the box has been
looked for beyond its count of 1.

Halving order, fixed: Im, Im, Im, Re, Re, Re (`BIS_AXES` of `compact_polar_cross527.py`; letter A the lower half, B the upper; box names `locR-<letters>_a1.01265`
from `compact_polar_cross527.py bis --root=locR --letters=<parent>`). The box of the second Re halving has Re width 5e-4 and Im width 6.25e-4 after the sixth
level 2.5e-4. Both halves are run (plain, misplant, reverse, one cache) and:
- **B1** the counts of the two halves add up to the parent's count (`biscount`). Mutation `sum_off` expects the parent's count plus one; it fires whenever B1
  passes plain, by construction, and is shown on the level-1 data after those counts were stored.
- L0 and L1 as above for every box. A half-box count is quoted only if they pass.
- The half with count 1 is halved next; a level with both halves 0, or the sum not equal to the parent, stops the bisection and is reported.

The 2 h budget of the star (brief) is read as the restart attempts: the failed attempt used 0.7 h. The localization has its own cap of 3 h wall-clock from
02:05 (the first box); the cap was set after locR was read, which is stated here and in the closing report. A root polished from the last box (the secant from the
box center, scan off) is declared, with its planted control, before its real use.

### Part 3: the moment estimate and the polish (declared 2026-12-03 04:20, before any polish run and before the level-2 counts were read)

Read before this was written: level 1 gave `locR-A` 0 and `locR-B` 1 (B1 passes). Level 2 (`locR-BA`: Im 0.3210–0.32225, `locR-BB`: Im 0.32225–0.3235) was
running. At about 04:13 a scratch script (not kept, its role is taken by `moment` below) computed the first moment of the cached contour of `locR-B`: the
zero at Re s = +2.127e-4, Im s = 0.321011 (half-sampled contour: 2.129e-4, 0.321012). That real-data look came before the controls below; the bars below were set
from the development box, which has no zero, and are not changed after any real box is read. The look also shows a number to report, not to explain: Re s of
the zero is +2.13e-4 at 1.01265, against +2.10e-4 at 1.0128 and −5.97e-5 at 1.0125 (#520), so Re s₁ is not monotone between 1.0128 and 1.01265 if this
zero is s₁. Im s fits the line through #520's two values (0.32103 at the midpoint, found 0.32101).

**`moment`** (`compact_polar_cross527.py moment --box=SPEC`, SPEC = `dev`, `strip:ALPHA` or `ROOT:LETTERS`). The argument-principle cache of a box holds D (with
a holomorphic zero-free factor) at every contour point the winding run used. With the points sorted along the four edges, (1/2πi) ∮ s dlog D is the sum of the
zeros inside (the factor adds 0), and dlog D on a step is log(D_b / D_a), the principal branch since a step is at most 0.4 rad. The step is weighted with the
chord midpoint. For a box with count 1 this is the zero; the error bar is the difference to the half-sampled contour, an estimator range, not an enclosure.
The root itself comes from the secant (`polish`), the moment only gives its start.
- **M1** the loop's winding is the box's count from `check3` (0.05). Mutation `reverse` (clockwise) fires on a count-1 box.
- **M0** a count-0 box: |moment| ≤ BAR_M. **M2** a count-1 box: the full and half-sampled moments agree to BAR_M and lie in the box.
- **M3** planted: moment of D (s − p) = moment of D + p, p at (x0 + w/4, y1 − h/4), to BAR_M. Mutation `misplant` (expected p moved by ten widths) fires.
- BAR_M = 1e-3 of the box's longer side (set before any real box was read, from the development box below).
Development box (no zero, star 1.0119, `moment --box=dev`): M1 count 0, M0 1.67e-7 (bar 1.0e-6) PASS, M3 1.82e-7 PASS. With `--mutate=misplant`, M3 1.00e-4 FAIL;
with `--mutate=reverse`, M3 6.62e-1 FAIL (M1 cannot fire on a count-0 box).

**Planted control of the polish** (`plant --case=pos|neg --noscan`): the planted zero p of the planted restart, the secant alone from p + (3.0e-5, 1.0e-5)
(at least ten times the half-sampled moment's spread at the level-1 box), scan off, `R.attempt` as the polish uses it. Its "box" is p ± twice the offset.
- **PN1** root recovered: converged, bars, |s − p| ≤ 1e-9 (BAR_PLANT). **PN2** sign of Re s. **PN3** star identity. **PN4** the root lies inside the box.
- Mutations: `start_other` starts the secant at the real zero (2.13e-4, 0.3210), which is a zero of the planted function too: PN1 and PN4 must fire. `plant_sign`
  (PN2) and `box_off` (PN4, box moved by ten widths) are applied to the saved run with `plant --recheck=JSON --noscan`.
- A planted control tests the code path, not the basin of the real D: a pass here does not say the real start converges, the real run's own bars do.

**`polish`** (`polish --moment=JSON --box=SPEC`): the secant alone from the moment of a count-1 box, then #520's 11 variants at the root.
- **P1** converged with the bars (|D| ≤ 1e-8, last step ≤ 1e-10). **P2** the root lies inside the box that supplied the start (count 1). **P3** star identity.
- **F7** (inherited) the 11 variants agree to 1e-8, no variant misses the root bars, the liveness checks of #520 pass, class unchanged.
- Mutation `box_off` on P2 (box moved by ten widths, `polish --recheck=JSON --mutate=box_off`, fires by construction on any saved run).
- A polish that does not converge is reported as it is: the root of 1.01265 is then localized (box count, sign of Re s) and not polished, and acceptance B is not met.
- The box is the smallest with count 1 at the time the planted controls have passed. The localization cap is 05:05; a polish started by then runs to its own bars.
- X1 (`xcheck`, only because Re s > 0) and `bracket` on the polish json follow.

### Part 4: the planted noscan control, the moment failures and their diagnostic (declared 2026-12-03 04:30, before the polish result was read)

**Planted noscan control (read 04:28).** `plantn_pos` and `plantn_neg` pass PN1-PN4 (root recovered to 0.0e+00 from an offset of 3.16e-5, 9 evaluations each).
`plantn_pos_m_start_other` fails PN1 and PN4 as declared (rc 1). The rechecks `plant_sign` (PN2) and `box_off` (PN4) fail as declared (rc 1 each). The mutation run
started the secant at (2.13e-4, 0.3210) and converged to s = +1.3568958792e-4 + 0.32108882572i with |D| 3.3e-18 (15 evaluations): a zero of the real D that sits
8e-5 in Re s and 8e-5 in Im s from the moment estimate of `locR-B`. It is a by-product of a mutation, so it is a hint for the start and not a reading; the real
polish below is the reading.

**Moment checks on the real boxes (read 04:24, `runs/moment527.json`).** 11 of 15 pass. M1 and M3 pass on all five boxes. M0 fails on `locR-A` (|M| 4.02e-4,
bar 2.5e-6) and on `locR-BB` (|M| 2.89e-5, bar 2.0e-6). M2 fails on `locR` (half-sampled differs by 5.69e-6, bar 5.0e-6) and on `locR-BA` (moment lies outside the box,
at Im 0.3209965 below its lower edge Im 0.3210). The bars are not changed. These are results: the moment is not a zero location to better than about 1e-4 on these boxes.
Before this section was written, a scratch script (not kept) ran the same `moment` code on the cached points of A, B, BA and BB with a synthetic function s - z0
(z0 = the moment of B, or of BA) in place of D: the winding is right everywhere and |moment - z0| is at most 3.0e-6 (A, z0 1e-5 above its edge) and at most 7.4e-8
on BB, against 4.0e-4 and 2.9e-5 for the real D. So the quadrature of a lone nearby zero on these points is not what fails.

**`momentdiag`** (`compact_polar_cross527.py momentdiag --polish=JSON --box=SPEC ...`; cached values only, no D evaluation). With z0 the polished root of `polish`:
- **D3** (planted, the control of D1): on the points of a box, the moment of (s - z0) is z0 to BAR_M when z0 is inside the box and 0 to BAR_M when it is outside.
- **D1** on a box that holds z0: the winding of D / (s - z0) is 0 to 0.05 and its |moment| is at most BAR_M, i.e. z0 is the only zero and the moment of the rest is zero.
- **D2** (descriptive, no bar): |moment(D) - z0| per box and the largest phase step and the largest |dlog D| step per edge, so that the estimator's actual error is
  reported next to the half-sampled spread (M2's error bar), which is an estimator range and not an error.
- Mutation `z0_off` (z0 moved by 1e-3 in Re s): D3 and D1 must fire. A failure of D1 on a box with count 1 is reported, not repaired.
Nothing here replaces M0-M3: they stay as read.

**Results of Part 4 (read 04:34).** `polish` (secant alone from the moment of `locR-BA`, scan off) converged in 125 s and 14 evaluations to s = +1.356895879201e-4 +
0.3210888257195i (|D| 1.6e-15, last step 5.9e-16), the root `plantn_pos_m_start_other` had reached from (2.13e-4, 0.3210): two starts 2.5e-5 apart agree to the printed digits.
The root lies inside `locR-BA` (Re 1e-6..2e-3, Im 0.3210..0.32225) and 8.9e-5 above its lower edge; P2 and the variants are read below.
`momentdiag` (`logs/momentdiag527.log`, root parsed from the log into `runs/z0_secant527.json` because `runs/polish527.json` is written only after the variants): D3 passes on
all five boxes (planted s - z0: error at most 2.1e-6 against bars 2.0e-6..5.0e-6; the largest is `locR`'s, 2.09e-6 against 5.0e-6). **D1 fails on the three boxes that hold z0**:
D / (s - z0) has winding 0 but a moment of 4.90e-4 (`locR`, bar 5.0e-6), 1.09e-4 (`locR-B`, bar 2.5e-6) and 1.06e-4 (`locR-BA`, bar 2.0e-6). The mutation `z0_off`
(`logs/momentdiag527_m_z0_off.log`) fires D3 and D1 on those three boxes (D3 1.00e-3 each) and not on A and BB.
Cache-only readings made with a scratch script (not kept; its numbers are the ones quoted here): the remainder moment of `locR-B` is +7.70e-5 - 7.76e-5i at stride 1, 7.70e-5 - 7.75e-5i at
stride 2 and 7.67e-5 - 7.74e-5i at stride 4, and that of `locR-BA` is +5.19e-5 - 9.21e-5i, +5.19e-5 - 9.21e-5i and +5.19e-5 - 9.20e-5i. It does not depend on the step. The moments add over
sub-boxes (B = BA + BB to 2e-7 in D). The count-0 boxes carry the same kind of moment: `locR-A` -4.0e-4i and `locR-BB` 2.5e-5 + 1.5e-5i (M0 FAIL). The 21 to 60 points that two
box caches share hold identical D values, so the caches carry no run-to-run evaluation noise, and they say nothing about it either.
Reading: the first moment is exact for an analytic function on these points (D3) but the cached D times its factor gives a nonzero moment on boxes of winding 0, of size 3e-5 to 4e-4 and
independent of the step. So the moment locates the zero only to about 1e-4 (it was 1.06e-4 from the polished root at `locR-BA` and 1.09e-4 at `locR-B`), and the half-sampled spread (1e-6) is not an error bar of
it. The cause is not established. Untested hypothesis: a relative error of D times its factor of order 1e-7 that varies on the scale of the box and is not analytic in s. The winding counts need only integers and
are not touched by an error that size unless a zero sits within about that relative distance of a contour; this is not shown here either.

### Part 5: results of the polish, the bracket and the accounting (read 2026-12-03 04:34 to 04:43)

**Polish** (`logs/polish527.log`, `runs/polish527.json`, rc in `done/polish527.rc`): the secant alone from the moment of `locR-BA` (+1.878531e-4 +0.320996517i, scan off)
converged in 14 evaluations to **s = +1.356895879201e-4 + 0.3210888257195i** (|D| 1.6e-15, last step 5.9e-16). P1, P2 (the root is inside `locR-BA`, count 1) and P3 pass.
**F7 passes**: the 11 variants and the base agree to a spread of 1.12e-10 (bar 1e-8), no variant misses the root bars, the liveness checks pass, class growing. The variant roots differ at
most in the tenth digit (`phi_cut` 1e-12 gives Re 1.3568965861e-4). This spread is a spread over restart variants, not an enclosure and not the moment's error.
The same root came from a second start 2.5e-5 away (`plantn_pos_m_start_other`). The moment estimate (+2.13e-4 +0.321011i) was 1.06e-4 from it: Part 4's reading stands, the moment is
a starting value and nothing more.

**Mutation of P2**: `polish --recheck=runs/polish527.json --mutate=box_off` (P2 box moved by ten widths) fires P2 (rc 1, `logs/polish527_m_box_off.log`); the plain recheck passes 4 of 4
(`logs/polish527_recheck.log`). The first `box_off` run crashed with `KeyError: 's'` because the saved json wraps the record in `stars` while the loader read it flat; the crash log is kept
as `logs/polish527_m_box_off_keyerror.log` and the loader (a two-line edit of `cmd_polish`) now accepts both. No other check or number changed.

**Bracket** (`logs/bracket527.log`): Re s at 1.01265 = +1.356896e-4 > 0, so s₁ is still on the physical sheet there and the crossing of Re s = 0 lies in alpha_0 in (1.0125, 1.01265). Acceptance B is met.
Re s is monotone in alpha_0 over #520's stars and this root (see `graph/cross527.svg` and its table): the non-monotone reading of Part 3 came from the biased moment estimate and is retracted.
Descriptive only, none of it a check, an error bar or an enclosure (printed by `graph/graph_cross527.py`): the quadratic through #520's 1.0125, 1.0128, 1.0131 predicts Re 1.0738e-4, Im 0.3210943 at 1.01265 and the root is
+2.83e-5 and -5.50e-6 from it; the line through #520's 1.0125 and the root has Re s = 0 at alpha_0 = 1.012546.

**Strips** (acceptance C): `strip_a1.0125`, `strip_a1.0122`, `strip_a1.0119` count 0, 0, 0 with S1 passing on each (`logs/stripcheck527.log`; planted difference 1, both mutations fire).
The root of 1.0125 (Re s = -5.97e-5) lies outside its strip by sign, as it should. The strips hold no zero; no zero was polished.

**Localization** (`logs/loccheck527.log`, `logs/biscount527.log`): `locR` 1, `locL` 0 (4 of 4 pass); bisection `locR-A` 0, `locR-B` 1, `locR-BA` 1, `locR-BB` 0; `biscount` passes 7 of 7 and its mutation `sum_off` fires (5 of 7,
`logs/biscount527_m_sum_off.log`). Level-3 bisection was not run: the polish localized the root.

**X1** (`logs/x1_1.01265.log`, rc 0, 04:39:58 to 05:48:23, the old-D secant took 4068 s; the label prints 1.0127, cosmetic): the old theta = 0 D vanishes at the ray root.
|ray - old| = 5.19e-10 (bar 1e-8), |old - s0| = 5.19e-10, |D_0(s0)| / |D_0(s0 + 0.001)| = 5.5e-7 (bar 1e-2). PASS. Mutations, run with `--read`: `x1_shift` fires
(|ray - old| 3.03e-8, rc 1) and `x1_ref` fires (ratio 1.0, rc 1). So the zero is on the physical sheet of k- at 1.01265, as Re s > 0 says.

**Time accounting.** Wall-clock on the 1.01265 star was above the 2 h rule: about 01:29 to 04:34 (the polish result), of which the restart with the scan took 0.7 h without a root. The localization cap (05:05) was set after `locR`
was read (Part 2), and the polish started before it. Nothing here was moved after a count was seen.

## Status

2026-12-03 05:49 all declared runs are done. Acceptance A, B, C met (A: S1 planted difference 1 at every strip box; B: spread 1.12e-10, Re s = +1.357e-4, bracket (1.0125, 1.01265);
C: strips 0, 0, 0). X1 passes, both mutations fire. Failures reported: the real restart with the scan found no root (the root is from the polish); the moment estimate fails M0 on two boxes,
M2 on two, and D1 on three (cause not established). The optional continued-sheet reading from 1.0100 to alpha_c was not run.
