# I284-mac: G's D = 4 stall followed past the pair's roundoff floor by restart (h = 0.01, 0.005)

Machine: the coordinator's Mac (Apple M5, macOS), Mac runner `negative-mass-mac-i284-me`, 2026-11-28. Issue: https://github.com/nmoinvaz/negative-mass/issues/284
(the coordinator's method ruling: https://github.com/nmoinvaz/negative-mass/issues/284#issuecomment-7249491569).
Code: negative-mass branch `wip/i284-restart`, `notes/wormhole_evolution/settled_mass_restart.py` (code commit 9ffdae4; `MUTATIONS`, `CRIT` and every
check are in that file). This README was written before any run of record (h = 0.01, 0.005) was read. Python `~/Source/negative-mass/.venv/bin/python`,
`NUMBA_NUM_THREADS=1`, two lanes, nice 10.

## Method (the ruling, and where this run differs from its wording)

Base: the pair p*_h -/+ 1e-11 of #267 (family G, D = 4, B = 0.1, p*_h from `I267-mac/runs/G_B0.1/h<h>/pstar`), evolved with `dn.row_step` row by row
(the sweep of `throat_locus.py`, and `dn.evolve`, use the same call) to the corner (x+_1, x-_1) of the pair's throat locus at the slice s_1 = round(18 sqrt2 / h)
(the node of the minimum of r on that slice, from #267's stored locus). The two rays through the corner, to t = 52, are kept for both members
(`Sp_a, Sm_a, Sp_b, Sm_b`), with a window G[q, i1 + i, j1 + j], i, j <= 200 of the continuation. The restart data are `dn.Data(x0p = i1 h, x0m = j1 h)`:
fields q >= 1 are mean + A Q with Q = (b - a)/(2 delta) of the two members, and r is re-solved from the ray constraint
r'' + f' r' + (S/n) r = 0 (S = sum eps phi'^2) by RK4 from r(0), r'(0) of mean + A Q (r'(0) by the fourth-order one-sided stencil), with phi' and f' from a quintic
spline of the ray values. A is bisected (`threshold.bisect`, bracket (-delta, +delta), widened by factors of 10 only if the ends do not straddle) on the fate of the
restart's future (`dn.evolve`, #40's events) to hi - lo <= 1e-23. The pair read is the final bracket (A_lo, A_hi), through `throat_locus.sweep` (the triangle to t = 52, with
the corner's t and l offsets added) and #266's/#267's readers (locus, tau, r_th, gamma_1 on the mean profile every 0.5 in t from 4 after the corner, #255's `rdot_local`).

Differences from the wording of the ruling, each stated here and in the issue:
1. delta = 1e-11 and t_1 = 18 (inside "delta = 1e-10 or 1e-11", "t_1 about 16 to 18"): the pair's odd part there is 1.6e-4 of r. At t_1 = 17 with 1e-10 the floor's lifetime
   is shorter by about 2 in t (checked in development).
2. The ruling's constraint r'' + (S/n) r = 0 is the form for f = 0 on the ray. The evolved rays have f != 0, so the re-solve keeps f' r'. Its planted truth (PLANT-EXACT) has f != 0.
3. delta' of "A -/+ delta'" is the half-width of the final bracket (about 5e-24, a few ulp of the data): a wider pair has an odd part that reaches 3e-4 earlier
   (its odd part is delta' Q(t_1) e^{1.15 (t - t_1)}), so it would end the readable stall before t = 40.
4. A comparison arm, `grid`, is added: the same restart with r = mean + A Q unchanged (not re-solved). The re-solve changes the data on the window rays by 7.5e-5 at h = 0.02
   (the grid solution's own constraint residual, O(h^2)), more than the 1e-6 of R20; the grid arm changes them by 4e-16. Both arms are gating. `resolve` is the ruling's data.
5. The base grid is not stored (`dn.evolve(store=True)` to t = 20 would hold only 2 units of the rays): the two rays and a window are kept from the same rows, and REP shows the
   continuation from them is the base's, bit for bit.

## Runs of record

For each h in (0.01, 0.005), `scripts/run_h.sh RAW h` (14 commands, two lanes): base pair (c = 0), the two planted shifts (c = +3e-12, -3e-12: the base pair is p*_h + c -/+ 1e-11),
`tune` and `read` for both arms at c = 0, `tune` for both arms at c = +/-3e-12, `repro`, `resolve_exact`, `move`. Output `runs/h<h>/{c0,cp,cm,planted}`, logs `logs/h<h>`.
Analysis: `python3 settled_mass_restart.py analyze --raw=RAW` (exit 1 if a gating check fails; output `settled_mass_restart_output.txt` in the code repository).
`dev/` is the development set at h = 0.02 (not a run of record; not gating): `dev/runs/h0.02`, the mutated reruns `dev/mut/<name>` (their `base.npz` removed, rerun by `scripts/run_muts.sh dev`),
`dev/mut/summary.log`, `dev/baseline_fail.json`.

## Checks (all gating; each canonical id is `NAME` or `NAME:arm`, arms `resolve` and `grid`; h = 0.01 and 0.005 each)

| id | what | bar | development value (h = 0.02) |
|---|---|---|---|
| REP | a member's own rays as restart data reproduce the base continuation over the 200 x 200 window, both members | max abs difference = 0 (bit for bit) | 0 |
| REPb | the grid arm's data(A = -/+ delta) as restart data against the members' continuation over the window | <= 1e-9 | 1.7e-12, 2.2e-13 |
| PLANT-EXACT | r re-solved on exact static data in another gauge (`throat_locus.gauge_rays`, f != 0, length 20), against the exact r | <= 2e-6 | 6.6e-7, 1.8e-7 |
| PLANT-MOVE | a static ghost throat moving at v = 0.13 (`scaled_rays`), restarted at t = 1 from its rays, read to t = 5: l = v t, r_th = 1, tau = sqrt(1 - v^2) t, f = 0 | l 2.2e-4, r 1.5e-3, tau 1.2e-3, f 2.9e-3 at h = 0.02, times (h/0.02)^2 | 6.1e-5, 4.0e-4, 3.7e-4, 8.2e-4 (grid); 8.8e-5, 5.8e-4, 4.8e-4, 1.2e-3 (resolve) |
| PLANT-SHIFT | the base pair planted at p*_h + c, c = -/+ 3e-12: the bisected A* moves by -c | relative error <= 1e-2 | 2.6e-3, 2.1e-3 |
| PLANT-SERIES | a synthetic pair with a known drift (residual 3e-4 at t = 30 against the extrapolation) and a known end of the readable stall (t = 36) through `ext_eval` | residual to 1e-9, end to 0.01 | 3.00e-4 (exact), 36.001 |
| TUNE1 | the bisection ended at hi - lo <= 1e-23, fate(lo) = collapse, fate(hi) = expansion | as stated | 9.1e-24 in 43 fate runs |
| TUNE2 | the collapse lifetime grows per decade of 1/|A - A*| over 1e-18 .. 1e-12 by | 1.8 .. 2.4 (ln10/1.15 = 2.0) | 2.03, 2.04 |
| TUNE3 | median of the last 10 fate lifetimes (at the rounding floor; the original pair's floor is t = 22) | >= 40 | 47.4 (grid), 50.8 (resolve) |
| R20 | the restart pair's r_th(t) against #267's e12 pair (same slices), from t_c + 0.5 to 20: max abs | <= 1e-6 | **fails**: 1.2e-6 at t = 20 (grid), 6.7e-6 (resolve) |
| R20c | the same after removing the reference's own offset eps Q_r(t) (one fitted number, Q_r = odd/delta of the e11 pair) | <= 1e-6 | grid 1.9e-8 (eps = -7.7e-15); **resolve fails** 5.5e-6 |
| G1 | gamma_1 of the restart's mean profile against #267's e12 rows, slices up to t = 24 where both use all five radii | <= 1e-5 | 4.4e-6, 6.4e-6 (4 slices) |
| EXT | r_th(30) - [r_th(20) + 1.26e-3 (tau_30 - tau_20)] (restart's own r_th(20), tau), and the readable stall (|odd| <= 3e-4) reaches t = 30 | <= 5e-4 | +3.1e-4 (resolve), +3.3e-4 (grid); the stall is readable to t = 41.0, 42.2 |
| HDIFF | r_th(30) at h = 0.01 and 0.005 | <= 1e-4 | (one h in development; the mutation's effect is computed on h = 0.02 against itself) |

R20 is the issue's wording ("reproduces #267's r_th(t) to 1e-6 for t <= 20"). It is kept as worded although it fails in the development set: the e12 pair carries its own
offset of the unstable mode, eps Q_r(t) with eps = -7.7e-15 (reported below), which is 1.2e-6 at t = 20 and grows by e^{1.15 t}; the restart, tuned to the rounding of its data, does not.
R20c states what is left once that one number is fitted. The issue's acceptance "the method reproduces #267's r_th(t) to 1e-6 for t <= 20" is read from R20 and R20c together,
per arm; what fails is reported as failing.

Acceptance of the issue, and the checks that decide each:
1. "r_th(t) at two h against the extrapolation r_th(20) + 1.26e-3 (tau - tau_20), within 5e-4 at t = 30, or the change of speed reported": EXT, per h and arm, with the table of
   dr_th/dtau at t = 18 .. 36 (reported) and its fit; an EXT failure is met by the reported change of speed, as the issue allows.
2. "reproduces #267's r_th(t) to 1e-6 for t <= 20": R20, R20c, G1.
3. "a planted case with a known mode and drift goes through the same restart": PLANT-SHIFT (a known amplitude of the unstable mode on the data), PLANT-MOVE (a known drift of the
   throat, r_th = 1), PLANT-EXACT (the re-solve against the exact r), PLANT-SERIES (a known drift and mode through the estimator).

Checks that fail in the development set without a mutation (R20 both arms, R20c resolve) cannot newly fire under a mutation; the mutation sets below are the newly failing checks.

## Mutations (`--mutate=NAME`; computed in the development set before being declared; all 12 match on it)

| name | what it breaks | checks that newly fire |
|---|---|---|
| q_scale | Q normalized by delta instead of 2 delta | PLANT-SHIFT (both arms), REPb |
| q_10 | Q normalized by 2.2 delta | PLANT-SHIFT (both arms), REPb |
| corner_off | the rays of the unchanged restart start one node past the corner | REP |
| no_offset | the corner's t and l offsets not added to the sweep's | PLANT-MOVE (both), EXT (both), R20c:grid |
| no_fprime | f' r' dropped from the ray constraint | PLANT-EXACT, EXT:resolve, G1:resolve, PLANT-SHIFT:resolve, TUNE1:resolve, TUNE2:resolve |
| rp0_off | r'(0) of the re-solve shifted by 1e-4 | PLANT-EXACT, PLANT-MOVE:resolve, G1:resolve |
| tol_loose | bisection stopped at hi - lo = 1e-14 | TUNE1, TUNE2, TUNE3, EXT (both arms) |
| t_unit | lifetimes in units of sqrt2 t | TUNE2 (both) |
| tau_unit | proper time in units of sqrt2 in EXT | EXT (both), PLANT-SERIES |
| speed_off | the extrapolation's speed 0.8 x 1.26e-3 | EXT (both), PLANT-SERIES |
| ref_off | #267's e11 pair as the reference instead of e12 | G1 (both) |
| hdiff_scale | r_th(30) of the first h scaled by 1 + 2e-4 | HDIFF (both) |

Run-level mutations (q_scale .. tol_loose) are rerun at h = 0.02 only (`scripts/run_muts.sh`); the analysis-level ones (t_unit .. hdiff_scale) read the stored runs.
REPb and HDIFF fire only by the mutations above; R20 has no mutation that fires it newly (it fails without one).

## Reported, gating nothing

REPb for the resolve arm (its data differ from the members' on the window by the re-solve: 7.5e-5 at h = 0.02) and the continuation's difference; the offset
(r - r_e12)/Q_r at t = 19.5 .. 21 (a constant means one offset of the reference's parameter: -7.7e-15 at every t in development); dr_th/dtau at t = 18 .. 36 and its fit
a + c exp(-kappa (tau - tau_0)) on t = 24 to the end of the readable stall (development: a = 1.58e-3, kappa = 0.14 on the grid arm, so the speed does not stay at 1.26e-3);
gamma_1 at t = 24 .. 40; r_th at 40 and |odd| there; resolve minus grid of r_th at t = 20, 25, 30, 35 (the systematic of the data construction: 4e-6, -1.5e-5, -2.3e-5, -2.7e-5
at h = 0.02); the end of the readable stall (|odd| = 3e-4) per arm and h.

## Development findings (h = 0.02, set a, not a run of record)

- The restart carries the stall from t_1 = 18 to the rounding floor: A* = 5.4e-15 (grid) and 3.2e-13 (resolve) in units of the base parameter, bracket 9.1e-24, 43 fate runs; the
  lifetime T of the bracket's two ends at the floor is 41 .. 54 (collapse 41 .. 46). The pair's odd part is 3e-10 (grid) and 1.3e-9 (resolve) at t = 30, 2.6e-5 and 1e-4 at t = 40.
- r_th(30) = 1.01956 (resolve), 1.01958 (grid); r_th(40) = 1.0342; dr_th/dtau rises from 1.04e-3 (t = 20) to 1.52e-3 (t = 36).
- The re-solved r differs from the grid's r on the rays by O(h^2): 6e-6 at s = 1, 2e-4 at s = 10 (h = 0.02).
- An earlier development set (delta = 1e-10, t_1 = 17) gave the same picture with A* = 1.2e-13 (grid) and 1.1e-12 (resolve) and a floor lifetime about 2 shorter; the numbers above are
  the rerun with the final code (set a), which is the one the mutations were computed on.

## Results (runs of record h = 0.01 and 0.005; written after reading them; the criteria above were not changed)

All 28 commands of `run_h.sh` exited 0 (14 per h; 4 min at h = 0.01, 10 min at 0.005 wall). `analyze` (output `settled_mass_restart_output.txt` in the code repository): 45 checks, 37 pass, 8 fail, exit 1.

| check | h = 0.01 resolve | h = 0.01 grid | h = 0.005 resolve | h = 0.005 grid |
|---|---|---|---|---|
| REP (bit for bit) | pass (0) | | pass (0) | |
| REPb (grid arm, window) | | pass 9.7e-14 | | pass 6.5e-14 |
| PLANT-EXACT | pass 3.8e-8 | | pass 2.3e-9 | |
| PLANT-MOVE | pass | pass | pass | pass |
| PLANT-SHIFT (bar 1 %) | pass 0.6 %, 0.5 % | pass 0.6 %, 0.5 % | **fail** 0.2 %, 4.1 % | **fail** 0.2 %, 4.1 % |
| TUNE1, TUNE2, TUNE3 | pass | pass | pass | pass |
| R20 (bar 1e-6) | **fail** 1.55e-6 | pass 8.5e-7 | **fail** 7.9e-6 | **fail** 7.6e-6 |
| R20c (bar 1e-6) | **fail** 1.40e-6 | pass 1.9e-8 | pass 3.5e-7 | pass 1.8e-8 |
| G1 (bar 1e-5) | pass 7.0e-6 | pass 7.4e-6 | **fail** 3.8e-5 | **fail** 3.8e-5 |
| EXT (residual, bar 5e-4) | pass +3.4e-4 | pass +3.4e-4 | pass +3.4e-4 | pass +3.5e-4 |
| HDIFF (bar 1e-4) | pass 9.4e-6 (resolve) | pass 5.0e-6 (grid) | | |
| PLANT-SERIES | pass | | | |

The tuned member: r_th(30) = 1.01960, r_th(40) = 1.03436 (h = 0.005, grid), gamma_1(40) = 0.04643, dr_th/dtau = 1.04e-3 (t = 20), 1.45e-3 (30), 1.52e-3 (36); the pair is readable (|odd| <= 3e-4)
to t = 38.6 and 42.6 (h = 0.01 resolve, grid) and 38.0 and 40.9 (h = 0.005). Tables: `settled_mass_restart_tables_output.txt`; figure: `settled_mass_restart.svg` (`plot_settled_mass_restart.py`, output `settled_mass_restart_graph_output.txt`).

## Post hoc (after the failures; gates nothing)

`scripts/run_scatter.sh`: 12 further planted shifts (their `base.npz` are not kept, rerun by the script in 20 s each) c = +/-1e-14, 3e-14, 1e-13, 3e-13, 1e-12, 6e-12 of the base pair per h (grid arm tuned), `runs/h<h>/scat/`; `settled_mass_restart_post.py` (output
`settled_mass_restart_post_output.txt`). A*(c) = -1.0002 c - 1.9e-14 (h = 0.01) and -1.0106 c + 4.6e-14 (h = 0.005) over 15 bases; the scatter of A* + c is sd 1.3e-14 and 3.8e-14 (PLANT-SHIFT's bar is 3e-14),
so the failure at h = 0.005 is the rounding realization of the base evolution (the c = -3e-12 base is +7.6e-14 from the mean). R20's failures are the reference's own offset (R20c fits one number: -5.4e-15 at
h = 0.01, +4.9e-14 at 0.005, constant over t = 19.5 .. 21); G1's is the same offset (gamma_1 moves by -0.036 .. -0.038 per unit of r_th difference at the four slices).
