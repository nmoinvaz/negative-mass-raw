# I231-dh610: event-time convergence of #213's D = 5 collapse control (normal pulse, ghost pulse, no pulse)

Machine dh610-fedora (Fedora, i7-12700, 20 threads shared with choptuik-large-d's runners, 62 GB), Python `~/Source/negative-mass-venv314/bin/python` (3.14.10, numba 0.68.1, numpy 2.5.4, scipy 1.18.1), one thread per
process, `nice -n 10`, at most 4 processes, every run a transient systemd user unit `nm-i231-*` that writes log, err, time and rc here (`scripts/run1.sh`, `scripts/launch.sh`).
Issue https://github.com/nmoinvaz/negative-mass/issues/231 ("Measure the D = 5 collapse control's event-time convergence (#213's CT)"). Worktree `~/Source/negative-mass-i231`, branch `wip/i231-ct-convergence`,
from main 756d063. Code read-only here and imported unchanged: `dn.py` (sha256 a3902d27fa294d71…), `checks.py` (3ded2bc07f28cd98…), `expansion.py` (358203be002a7156…). The new file is
`notes/wormhole_evolution/ct_convergence.py`. Raw folder I213-dh610 is read, never written (its three stored control events are the check ST). Status words as in AGENTS.md: every number is *numerical
evidence*. No sentence says a result is new.

This README is written in parts. **Part 1** (this one) says what is measured and what was seen before the criteria were written. **Part 2** (the criteria, the planted controls, the mutations with their
computed effects, the runs of record) is appended, dated, after the development runs and before any run of record; nothing declared in it is changed after the first run of record without a ruling over hc.
**Part 3** (results) is appended last.

## The question

#213 ran a positive-energy control: a Gaussian pulse (centre 3, width 0.5, A = 0.05) in a normal scalar field, mirrored (even), on the ghost Ellis wormhole, and the S ghost pulse of the other sign
(A = −0.05). Both collapse at both resolutions at D = 4 and 5. Its check CT (event times at two h within 4√2 h) was not met for the D = 5 normal pulse (|Δt| = 0.0725 against 0.040); a third h gave
3.815, 3.887, 3.914 (h = 0.00707, 0.00354, 0.00177). The issue asks for the event time at four h with the ratio of successive differences near 4 (second order) or the cause named, the event time at the
trapped tolerances 1e-2 and 1e-3 at the finest h against the resolution difference, and the ghost pulse at the same h as a control.

## Inputs (#213's `expansion.py` CRIT CT and PULSE, unchanged)

| quantity | value |
|---|---|
| model | Ellis wormhole, ghost field 0 (eps = −1), a = 1, 8πG = 1, D = 5 (n = 3), mirror-symmetric data, `expansion.normal_data` and `expansion.s_data` |
| rectangle | X = 12, x⁺, x⁻ ∈ [0, X], corner at the throat (r = 1, r_s = 0, f = 0) |
| pulse | φ-Gaussian, centre 3, width 0.5, A = +0.05 in a normal field (eps = +1, even) = **normal**; A = −0.05 in the ghost field = **ghost**; A = 0 = **static** |
| h | H0 / 2^m, H0 = 0.01/√2; the declared four: m = 0, 1, 2, 3 = 0.00707107, 0.00353553, 0.00176777, 0.000883883. Extras (reported, not part of the four-h acceptance): m = 4, 5, 6 = 0.000441942, 0.000220971, 0.000110485 |
| trapped tolerance | cell centre r₊ < −tol and r₋ < −tol (`dn.cell_class`); tol = 1e-2 (#213's) and 1e-3 (the issue's) declared; 0.1, 0.03, 0.003, 3e-4, 1e-4 recorded as a ladder |
| evolution | `dn.row_step` unchanged, excision on (rcut 0.05, fcut 25), as `dn.evolve` |

## Method

- **The sweep** (`ct_convergence.sweep`) is `dn.evolve`'s numba row sweep without the stored grid. It stops 0.03 in x⁻ after the first row with a trapped cell at tol 1e-2. Per row it keeps g, the
  minimum over the live cells of max(r₊, r₋) (trapped at tol iff g < −tol), the cell of the minimum, and for every tolerance in the ladder the first trapped cell and the number of trapped cells.
  The memory is 0.3 GB at h = 0.00177 and the cost 2 s, against 10.7 GB and 171 s for #213's stored-grid control (both pulses) at that h. Checks ST and ST2 show the sweep finds the same first trapped cell as
  #213's stored runs and as `dn.evolve`'s stored grid.
- **The event** is #213's: the first trapped cell in row order (smallest x⁻ row, then smallest x⁺), its time t = (x⁺ + x⁻)/√2 at the cell centre. It lies on the diagonal i = j (check DG), so t is quantized to
  √2 h, one row.
- **The interpolated event** (the issue's "within its row"): the event row j is the first row with a trapped cell, so g[j−1] ≥ −tol > g[j]. The crossing g = −tol is placed linearly in the row index between
  rows j−1 and j, with weight f = (g[j−1] + tol)/(g[j−1] − g[j]) ∈ [0, 1), and the x⁺ of the minimum is interpolated with the same weight; t_I = (x⁺_I + x⁻_I)/√2. It uses only quantities the sweep keeps, so
  it needs no stored grid. Its error is that of linear interpolation of a smooth g (second order in h; planted control PL1), and t_cell − t_I ∈ (0, √2 h] (check IN).
- **Order test.** For event times t_k at h_k = H0/2^k: Δ_k = t_{k+1} − t_k and the ratio r_k = Δ_k/Δ_{k+1} (second order: 4). The band is #213's order band, log₂ r ∈ [1.75, 2.25], r ∈ [3.36, 4.76]
  (`expansion.CRIT["order_lo"]`, `["order_hi"]`; it was not chosen for this data). The extrapolated time t_∞ is a Richardson fit in h² (and h⁴, h⁶) on the finest levels (`fit_powers`); the range over the
  pair, triple and quadruple estimates is reported as the spread over estimator choices, which is not a rigorous bound.
- **#213's bar** |Δt| ≤ 4√2 h of the coarser h is reported for every consecutive pair, first trapped cell and interpolated.

## Pilot

Normal pulse, h = 0.00177 (0.0017677669…), tol 1e-2: one unit, 2.3 s wall, 1 thread, 0.29 GB peak; the first trapped cell is (j, i) = (1565, 1565), t = 3.91375, #213's stored value (`pilot/`, run again with
the frozen code). It was posted on the issue before this README was written.

## What was seen before the criteria were written

The criteria in part 2 were written **after** looking at the following development output (scratch scripts `dev/explore/explore1.py` … `explore4.py`, rerun with the frozen code, logs `dev/explore/*.log`).
The normal pulse was seen at m = 0 … 5 (tol 1e-2 and 1e-3, first trapped cell and interpolated time, g(t) at fixed t, the tolerance ladder), the ghost pulse at m = 0, 1 only, the static run (A = 0) at
m = 0, 1 only. **Not seen:** the ghost at m ≥ 2, the static run at m ≥ 2, the normal pulse at m = 6. So the criteria on the normal pulse (CT4a, CT4b, FE, PRE, GAP) are not blind: their bars are #213's existing band
and round numbers, and what they were checked against is reported in part 2; GH and SEED at m ≥ 2 are blind. The one criterion expected to fail is CT4a (below); it is kept as written, not loosened.

What was seen, in words: the first trapped cell is on the diagonal at every h and tolerance; the row minimum g converges at second order at fixed x⁻ (ratios 4.0 to 4.1) although the first-trapped-cell time
does not (2.76, 3.82, then 7.3, 6.0 at m = 2, 3, 4); the interpolated time's ratios are 3.11, 3.67, 3.91, 3.98; at x⁻ ≤ 2 the |g| is ∝ h² (the static wormhole's truncation error); the static run (A = 0)
leaves the throat at t = 4.683, 5.486 (m = 0, 1), earlier than any physical collapse would at h → ∞ but later than the pulse's.

## Stops and limits

- Any single run: 2 h (`timeout 7200`), stopped and reported. The longest run planned is the normal pulse at m = 6 (about 7 min). Logs are never overwritten; a rerun is a new directory (`*.partialN` for the
  dead one).
- Only my own units are stopped, by unit name (`systemctl --user stop nm-i231-…`). Nothing of choptuik-large-d's is touched.
- Memory is not a stop condition (AGENTS.md); the sweep's peak is 0.3 GB at m = 2 and below 8 GB at m = 6.

---

# Part 2: criteria, planted controls, mutations and runs of record (declared 2026-11-28, before any run of record)

Code: `notes/wormhole_evolution/ct_convergence.py` at **60531d3** (`CRIT`, `MUTATIONS`, `MUTATIONS_SIX` there are this declaration). The development runs (`dev/`) were made at d0f6650, except `dev/mut_ghost_h`
(47252dd: the ghost's amplitude slope raised from 60 to 400 because 60 fired only ST; the first log is kept in `dev/old_d0f6650_ghost_h60/`). Between those commits and 60531d3 only that coefficient and the
`MUTATIONS` table changed. Earlier development logs (`dev/old_3a5a311/`, `dev/old_089c272/`) are superseded by code changes (the first: a missing event SKIPped instead of failing; the second: no `ghost_h`, no six-level
suite, no stored-grid check of g) and kept. The development baselines are `dev/baseline` (the reduced suite: normal m = 0..3, ghost and static m = 0, 1) and `dev/baseline6` (normal m = 0..5).

## Runs of record (each its own unit `nm-i231-*`, logs in `runs/job_*`, results `runs/ct_<kind>_m<m>.npz`)

| kind | m (h) | command |
|---|---|---|
| normal, A = +0.05 | 0, 1, 2, 3 (declared four); 4, 5, 6 (extra) | `ct_convergence.py job --kind=normal --ms=0,1,2,3` and `--ms=4`, `--ms=5`, `--ms=6` |
| ghost, A = −0.05 | 0, 1, 2, 3; 4, 5 | `--kind=ghost --ms=0,1,2,3`, `--ms=4`, `--ms=5` |
| static, A = 0 | 0, 1, 2, 3; 4 | `--kind=static --ms=0,1,2,3`, `--ms=4` |

then `python3 ct_convergence.py analyze --raw=<this folder> > ct_convergence_output.txt` (exit 1 if a check fails) and the mutation runs on the committed code (`runs/mut_*`, the same table as `dev/`, which must print
"exactly the declared set"). Expected cost: seconds for m ≤ 3, 30 s, 2 min and 8 min for the normal pulse at m = 4, 5, 6.

## Checks (`analyze`; every one can fail; "dev" is its outcome in `dev/baseline`/`dev/baseline6`)

| id | statement | bar | dev |
|---|---|---|---|
| ST | the streamed first trapped cell (tol 1e-2) is #213's stored event: normal and ghost at m = 0, 1, 2, fate collapse (read from I213-dh610, never written) | time to 1e-9 | pass |
| ST2 | the streamed first trapped cell is `dn.evolve`'s stored-grid event (`dn.events_from_grid`) at tol 1e-2 and 1e-3, and the streamed row minimum g is the stored grid's, normal and ghost at m = 0, 1 | same cell; g to 1e-12 | pass |
| DG | every first trapped cell (tol 1e-2, 1e-3) and the minimum of g in its row lie on the diagonal i = j | exact | pass |
| IN | 0 ≤ t_cell − t_I ≤ √2 h and the weight f ∈ [0, 1) | exact | pass |
| PL1 | planted: g = −tol exp(a (x⁻ − x*)), exact crossing x*, through `cell_event`/`interp_event` at the four h: \|t_I − t*\| ≤ 1.05 √2 a h²/8 | bound, a = 3.5, x* = 2.7731 | pass |
| PL2 | planted: the band accepts t_∞ + c₂h² + c₄h⁴, rejects t_∞ + c₁h; the log series t_∞ − τ ln(1 + a h²), a h0² = 0.8, fails the band at its first four-h ratio and passes from m = 2 with \|r − 4\| falling; the (2, 4) fit recovers t_∞ | to 1e-9 | pass |
| PL3 | planted: events generated by the additive-seed model agree with `seed_rows` to 1e-9, and a shift 1.6 times too large is rejected | 1e-9; 0.30 | pass |
| FE | the row minimum g(x⁻) of the normal pulse at fixed x⁻ ∈ {1.0, 1.5, 2.0, 2.5, 2.7} has both ratios of successive differences over the four h in the band | band [3.36, 4.76] | pass |
| CT4a | **the acceptance as worded**: the interpolated event time of the normal pulse at tol 1e-2 over the four h has both ratios of successive differences in the second-order band | band [3.36, 4.76] | **FAIL** (3.113, 3.670) |
| CT4b | the same at tol 1e-3 | band | pass (4.699, 4.137) |
| PRE | normal pulse, m = 0..5, both tolerances: the ratios from m = 2 on (two of them) are in the band and \|r − 4\| falls at every level | band; strict fall | pass |
| GAP | the gap t(1e-2) − t(1e-3) of the normal pulse at m = 2 and 3 agrees | 2 % | pass (1.8e-5) |
| SEED | the shift t_∞ − t_ev(h) of the normal pulse equals ln(1 + e^{−W (t_dep(h) − t_∞)})/W at every h with a static run (W = W_exact(D = 5) = 1.727703, t_∞ from the (2, 4) fit on m = 1..3, t_dep the static run's time to tol 1e-2) | 30 % | pass at m = 0, 1 (19 %, 6.6 %) |
| GH | the ghost pulse (the control that met CT) meets #213's CT at every consecutive pair of the four h, first trapped cell and interpolated | \|Δt\| ≤ 4√2 h of the coarser | pass at m = 0, 1 |

The band is #213's order band (log₂ ratio ∈ [1.75, 2.25]); the other bars are round numbers set with the development output in view (the normal pulse at m = 0..5, ghost and static at m = 0, 1 were seen,
see part 1). **CT4a is expected to fail** and is kept as written: it is the issue's acceptance read literally with the repository's own band. A failure of CT4a is reported as such. The acceptance's second branch
("or the cause of a different order named") is carried by FE (the field is second order), PRE (the ratios approach 4 as h falls), GAP and SEED (the h dependence is a time shift set by two seeds), PL2 and PL3
(the logic that judges these runs on planted series). A planted check that passes in dev is not a result.

Blind at declaration: GH and SEED at m = 2, 3 (ghost and static runs at m ≥ 2 were not seen), and every number at m = 6.

Reported without a verdict: the event time at every h and tolerance (first trapped cell and interpolated); the ratios of the first trapped cell's time; #213's pair bar per consecutive pair; t_∞ from pairs (p = 2),
triples (2, 4) and quadruples (2, 4, 6) on the finest levels, the range being the spread over estimator choices and not a bound; the tolerance gap against the resolution difference at the finest h (the issue's second
acceptance item); the tolerance ladder 0.1 … 1e-4 at every h; g at x⁻ = 1 for the normal and the static run (the static wormhole's truncation error, g/h²).

## Mutations and their computed effects (`ct_convergence.py mutate --mutate=NAME [--suite=six]`, development logs `dev/mut_*`)

A mutation "fires" a check when the check passes at baseline and fails under it; CT4a fails at baseline and is excluded (`BASE_FAIL`); PRE is evaluated only with `--suite=six`.

| mutation | what is broken | checks that fire (computed) |
|---|---|---|
| `finder_sign` (dn.py) | trapped and anti-trapped swapped | ST, ST2, DG, IN, CT4b, GAP, SEED, GH |
| `theta_coef` (dn.py) | the kernel's θ coefficient scaled | ST, IN, FE, CT4b, SEED |
| `control_ghost` (expansion.py) | the normal pulse put in the ghost field | ST, ST2, DG, IN, CT4b, GAP, SEED |
| `interp_off` | no interpolation: t_I is the first trapped cell's time | IN, PL1, CT4b |
| `interp_row` | interpolation between rows j and j + 1 instead of j − 1 and j | IN, PL1 |
| `amp_h` | A → A (1 + 20 h): a first-order error in the pulse amplitude | ST, FE, CT4b, GAP, SEED (six: and PRE) |
| `ghost_h` | the ghost A → A (1 + 400 h) | ST, GH |
| `static_pulse` | the 'static' run carries the pulse | SEED |
| `w_scale` | W of the seed model × 1.5 | PL3, SEED |
| `ratio_inv` | ratios fine over coarse | PL2, FE, CT4b (six: and PRE) |

Every check except CT4a has at least one mutation that fires it; the mutations that fire only ST, GH, PL3 or SEED (`ghost_h`, `static_pulse`, `w_scale`) are the ones aimed at them. CT4a's logic is the one
CT4b, PRE and PL2 run on passing and failing inputs; it fails on the real data.

## Hypothesis stated before the runs (what the development output suggested, to be confirmed or contradicted by the runs)

The event is the time a trajectory leaving the static wormhole along its unstable manifold (growth rate W) reaches the tolerance. The static background's own truncation error (∝ h², independent of the pulse)
seeds the mode, and so does the pulse; the two add, and the event time is a logarithm of their sum. Then (i) the field at fixed x⁻ converges at second order (FE), (ii) the event-time differences fall by less
than 4 until the truncation seed is small and approach 4 below that (PRE), (iii) the time between two tolerances does not depend on h (GAP), (iv) the shift is predicted from the static run's collapse time
without a fit (SEED). The ghost pulse seeds the mode at first order in A, so its event time depends on h much less (GH). Any of these can be contradicted by the runs.

---

# Part 3: results (2026-11-28)

Code of the runs of record: `ct_convergence.py` at 60531d3 (every `runs/ct_*.npz` records its commit). `analyze` at 60531d3 (`runs/analysis_60531d3/`) and at 9ad65d4 (`runs/analysis_9ad65d4/`, report-only lines added)
give identical check lines. Output of record: `notes/wormhole_evolution/ct_convergence_output.txt` (the `analysis_9ad65d4` log), note `notes/wormhole_evolution/ct_convergence.md`, figure `ct_convergence.svg`; branch
`wip/i231-ct-convergence`.

| run | unit | exit | wall | peak memory |
|---|---|---|---|---|
| normal m = 0 … 3 | `nm-i231-normal-m0123` | 0 | 22 s | 0.20 GB |
| normal m = 4, 5, 6 | `nm-i231-normal-m4`, `-m5`, `-m6` | 0, 0, 0 | 79 s, 294 s, 1119 s | 0.20, 0.21, 0.24 GB |
| ghost m = 0 … 3, 4, 5 | `nm-i231-ghost-m0123`, `-m4`, `-m5` | 0, 0, 0 | 19 s, 52 s, 202 s | 0.19 to 0.21 GB |
| static m = 0 … 3, 4 | `nm-i231-static-m0123`, `-m4` | 0, 0 | 36 s, 153 s | 0.20 GB |
| `analyze` | `nm-i231-analysis-60531d3`, `-9ad65d4` | 1, 1 (CT4a) | 19 s, 16 s | 2.4 GB |
| 12 mutation runs | `nm-i231-mut-*` | 0 | 18 s to 7 min | 1.8 to 2.4 GB |

The machine was shared (load 16 to 20), so the walls are upper bounds. The pilot (`pilot/`, normal m = 2) took 2.3 s on a quiet machine and 5.5 s as a unit under load.

## Verdicts (14 checks; 13 pass, CT4a fails)

| id | verdict | number |
|---|---|---|
| ST, ST2, DG, IN | pass | ST: 6 stored events reproduced; ST2: stored-grid cell and g (to 1e-12); DG: 36 events on the diagonal; IN: largest (t_cell − t_I)/(√2 h) 0.990 |
| PL1, PL2, PL3 | pass | planted interpolation, order logic and seed model |
| FE | pass | g(x⁻) ratios 4.00 to 4.02 at x⁻ = 1.0 … 2.7 |
| **CT4a** | **FAIL** (expected) | tol 1e-2, interpolated, four h: ratios 3.113, 3.670 (orders 1.64, 1.88) |
| CT4b | pass | tol 1e-3: 4.699, 4.137 |
| PRE | pass | m = 0..5: ratios 3.113, 3.670, 3.905, 3.976 (tol 1e-2); 4.699, 4.137, 4.031, 4.008 (1e-3); \|r − 4\| falls at every level |
| GAP | pass | gap t(1e-2) − t(1e-3) at m = 2, 3: 0.56559, 0.56558 (1.8e-5) |
| SEED | pass (blind at m = 2, 3) | relative errors 0.190, 0.066, 0.020, 0.010 against the bar 0.30 |
| GH | pass (blind at m ≥ 2) | ghost within #213's bar at every consecutive pair; interpolated ratios 4.04, 3.99, 4.00, 4.01 |

All 12 mutation runs (`runs/mut_*`) print "exactly the declared set".

## Reported, not judged (details in the note)

- Event times: normal tol 1e-2 interpolated 3.80612, 3.88653, 3.91236, 3.91940, 3.92120, 3.92165, 3.92177 (m = 0 … 6), limit 3.92181; tol 1e-3: 3.18058 … 3.35611, limit 3.35615; ghost: 2.96544 … 2.97478, limit 2.97478.
- At the finest of the four h (m = 3): t(1e-2) = 3.91940, t(1e-3) = 3.35382, gap 0.56558 against the resolution difference 0.00704 (80 times).
- The static run leaves the throat at 4.68317, 5.48563, 6.28805, 7.09045, 7.89283: +0.80239 per halving at the finest pair, ln 4/W = 0.80239 for W_exact(D = 5) = 1.727703 (a slope reported, not a declared check).

## What changed after the declaration

- `ghost_h` coefficient 60 → 400 before the declaration (commit 47252dd; the declaration is 60531d3). Report-only lines (the static run's slope, the seed fraction, g's h² correction, the ghost's limit) at 9ad65d4, after the runs
  of record; no check, bar or tolerance changed (identical check lines). The figure script and the note are new files after the runs.
- The slope of t_dep against h and the seed fractions were looked at after the declaration; they are not declared checks.

## Raw folder layout

`README.md` (this), `scripts/` (`run1.sh`, `launch.sh`, `dev_queue.sh`, `record_queue.sh`, `mut_queue.sh`, `rawpush.sh`), `pilot/`, `dev/` (reduced-suite baselines and mutation logs; `old_*` superseded; `explore/` the scratch scripts
looked at before the declaration, with logs in `explore_log*`), `runs/` (`ct_<kind>_m<m>.npz`, `job_*` logs, `analysis_*`, `mut_*`).
