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

## Status

2026-12-03 development runs done, every check fires on its mutation. The real restart at 1.01265 failed (Part 2); localization boxes declared. Strips in progress (1.0125 passes S1, count 0).
