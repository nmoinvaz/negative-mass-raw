# I388-mac: G's D = 4 stall restarted a second time at t = 34 (h = 0.01, 0.005)

Machine: the coordinator's Mac (Apple M5, macOS), Mac runner `negative-mass-mac-i388-me`, 2026-11-29. Issue: https://github.com/nmoinvaz/negative-mass/issues/388
Code: negative-mass branch `wip/i388-restart2`, `notes/wormhole_evolution/settled_mass_restart2.py` (imports #284's `settled_mass_restart.py` unchanged; `MUTATIONS`, `CRIT` and every
check are in the new file). This README was written before any run of record (h = 0.01, 0.005) was read; the pilot (below) read only the bisection's lifetimes.
Python `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, two lanes (one per arm), nice 10. Input, read only: `I284-mac/runs/h<h>/c0` (`base.npz`, `tune_<arm>`, `read_<arm>`).

## Method

#284's pair for each arm (`grid`: r = mean + A Q unchanged; `resolve`: r re-solved from the ray constraint) is the pair A*_1 -/+ delta' of its final bracket (delta' = 4.5e-24, a few ulp
of the data; A*_1 and the bracket from `tune_<arm>/tune.json`). It is evolved with the same `Restart.data` and `dn.row_step` (`rays_of`) to corner 2 = the node (x+_2, x-_2) of
its own throat locus at the slice s_2 = round(34 sqrt2 / h) (the locus of `read_<arm>/locus.npz`, node by `corner_from_locus` as #284's `corner_of`). The two rays through
corner 2 (as many nodes as the first restart's rays leave, to t = 59.3 on the diagonal) and a 200 x 200 window of the continuation are kept for both members. The second restart is
#284's `Restart` unchanged on these rays: fields = mean + A_2 Q_2 with Q_2 = (b - a)/(2 delta') of the two members (so A_2 = -/+ delta' are the members), r unchanged (`grid`) or re-solved
(`resolve`). A_2 is bisected (`threshold.bisect`) on the fate of the corner's future (`dn.evolve(stop=True)` on the rectangle to t = 80) from the bracket (-delta', +delta')
(widened by 10 only if the ends do not straddle) to hi - lo <= 1e-12 x 2 delta'; the pair read is the final bracket A_2* -/+ width/2, through #284's `read_cmd`
(`throat_locus.sweep` over the triangle, the corner's t and l offsets added; locus, tau, r_th, gamma_1 on the mean profile every 0.5 in t from 4 after the corner, #255's `rdot_local`).
The fate of a rectangle is #40's event (`dn.evolve`): a trapped cell, or an anti-trapped cell with r >= 2 on the rectangle's own diagonal (the diagonal differs between corners:
the expansion event's time is not comparable between restarts, the collapse event's is).

Differences from #284's, each stated here:
1. The bisection ends at 1e-12 x 2 delta' (the data's own rounding quantum is about 1e-9 x 2 delta' at corner 2, so the last decades are below the floor, as in #284 where 1e-23 was at it).
2. The fate runs reach t = 80 (the pilot measured the lifetimes at the floor, below).
3. The bracket (-delta', +delta') need not hold the threshold of the `resolve` arm: re-solving r at corner 2 changes the data by O(h^2), whose component along the unstable mode is
   larger than the pair's own odd part (alpha* = A_2*/delta' = +40 at h = 0.02 in development, bracket widened to 100 delta'). It is reported, not gated.
4. The pair is readable as far as the first restart's rays reach (t = 59.3), not to a first-restart cap of 52.

## Runs of record

For each h in (0.01, 0.005), `scripts/run_h.sh RAW h I284-mac/runs` (13 commands, two lanes, one per arm): base, `repro2`, `tune2`, `read2`, two planted-mode tunes (+/- 0.3 delta') per arm, then
`move2` (planted moving throat through two restarts). Output `runs/h<h>/<arm>/{base.npz,base.json,repro.json,tune,read,plantp,plantm}`, `runs/h<h>/planted`, logs `logs/h<h>`.
Analysis: `python3 settled_mass_restart2.py analyze --raw=RAW --i284=I284-mac/runs` (exit 1 if a gating check fails; output `settled_mass_restart2_output.txt` in the code repository).
`pilot/` is the first bisection at h = 0.005 on the grid arm (stop condition: 90 fate runs or 3600 s), run to measure the lifetimes; `dev/` is the development set at h = 0.02
(`dev/set_a`, `dev/mut/<name>`, `dev/mut/summary.log`; not a run of record, not gating).

## Checks (all gating; canonical id `NAME` or `NAME:arm`, arms `grid` and `resolve`; h = 0.01 and 0.005 each)

| id | what | bar | development value (h = 0.02, grid / resolve) |
|---|---|---|---|
| REP2 | a member's own rays through corner 2 as restart data reproduce the first restart's continuation over the 200 x 200 window, both members | max abs difference = 0 (bit for bit) | 0 / 0 |
| REP2b | (grid arm only) data(A = -/+ delta') as restart data against the members' continuation over the window | <= 1e-9 | 5.2e-13, 3.0e-13 |
| CORNER | the corner node lies on the pair's throat locus: r(corner node) - r_th(locus at t_2) | 0 <= . <= 1e-4 (h/0.02)^2 (the node is within half a node spacing of the minimum) | +2.7e-5 / +2.7e-5 |
| REP2c | the unchanged pair (members' own rays) read from corner 2 through the same reader against the first restart's stored locus: r and t on the common slices, both members | <= 1e-12 | 0 and 1.4e-14 |
| REP2d | the unchanged members' fate runs from corner 2 against the first restart's bracket ends: fates -1, +1; the collapse event in the same cell (global indices) at the same time | time <= 1e-9 | 0 |
| TUNE1 | A_2 bisected on the fate to hi - lo <= 1e-12 x 2 delta' with no undecided fate run (`stopped` null) | as stated | 8.3e-36 in 42 fate runs / 6.4e-36 in 53 |
| TUNE2 | the collapse lifetime grows per decade of 1/\|A - A*\| over 1e-6 .. 0.5 delta' by | 1.8 .. 2.4 (ln10/1.15 = 2.0) | 2.09 / 2.10 |
| TUNE3 | median of the last 10 fate lifetimes (the rounding floor; the first restart's bar was 40 = 18 + 22) | >= 56 (= 34 + 22) | 68.9 / 59.7 |
| PLANT2-SHIFT | a mode of known amplitude +/- 0.3 delta' added to the data at corner 2: the bisected A* moves by the opposite shift | relative error <= 1e-5 | 1.2e-8, 4.2e-8 / 7.1e-8, 3.6e-7 |
| PLANT2-MOVE | a static ghost throat moving at v = 0.13 (`scaled_rays`), restarted at t = 1 and again at t = 2.5 on the first restart's own locus, read to t = 5: l = v t, r_th = 1, tau = sqrt(1 - v^2) t, f = 0 | #284's PLANT-MOVE bars: l 2.2e-4, r 1.5e-3, tau 1.2e-3, f 2.9e-3 at h = 0.02, times (h/0.02)^2 | 6.1e-5, 4.0e-4, 3.0e-4, 8.2e-4 (grid, equal to the first restart alone); 9.6e-5, 6.2e-4, 4.3e-4, 1.2e-3 (resolve) |
| PLANT-SERIES2 | a synthetic pair with a known speed at t = 40, 45, 50, 55, a known end of the readable stall (t = 56) and a known difference alpha odd_1 between two series on relabelled slices through `speeds`, `valid_end`, `common_diff` | 1e-9; end to 0.01 | 7e-17, 56.000, 1.1e-16 |
| T3 | the issue's test: the second restart's r_th(t) equals the first's (same h, same arm, same slices) for t_c + 0.5 <= t <= 36: max abs | <= 1e-5 | 5.3e-8 / 7.0e-6 |
| T3b | (grid arm only) the difference r_th(second) - r_th(first) is the removed mode, alpha* odd_1(t) with alpha* = A_2*/delta', to min(end of the first pair, 44) | <= 1e-6 | 1.0e-7 |
| END | the second pair's readable stall (\|odd\| <= 3e-4), or the reach of the first restart's rays if that is smaller, extends at least 10 past the first pair's end | >= end_1 + 10 | reach 59.3 (end_1 42.2) / 56.1 (end_1 41.0) |
| HDIFF2 | r_th(40) at h = 0.01 and 0.005 | <= 1e-4 | (one h in development; the mutation's effect is computed on h = 0.02 against itself) |

T3 is the issue's wording ("r_th(t) of the second restart equals #284's (same h, grid arm) for t <= 36 to 1e-5"); the resolve arm is gated by the same bar. T3b is not in the issue: it states
what the difference is. For the resolve arm the difference also holds the re-solve's O(h^2) change of the data, so T3b is not applied to it (reported).

Acceptance of the issue, and the checks that decide each:
1. second restart, bisected to the rounding floor, pair read to the end of its readable stall: TUNE1, TUNE2, TUNE3, END and the readings (reported below).
2. planted and reproduction before the real reading: REP2, REP2b, REP2c, REP2d, CORNER (the unchanged rays reproduce the first restart's continuation), PLANT2-SHIFT (a planted mode recovered by the
   bisection), PLANT2-MOVE and PLANT-SERIES2 (the new code path against known truth), each with a mutation (table below).
3. the issue's test: T3 (and T3b, what the difference is).
4. speed at t = 40, 45, 50, 55, r_th, gamma_1, the end of the pair, per h, with the h-difference: reported by `analyze` (HDIFF2 gates r_th(40)).
5. the graph: `plot_settled_mass_restart2.py`.

## Mutations (`--mutate=NAME`; computed in the development set before being declared; all 16 match on it)

r1-level mutations (q_scale .. no_offset, no_fprime, rp0_off) apply to the second restart only (`Unmut` keeps #284's first restart, whose data and reading the new code reuses, unmutated).

| name | what it breaks | checks that newly fire |
|---|---|---|
| q_scale | Q of the second restart normalized by delta' instead of 2 delta' | REP2b:grid, T3b:grid |
| q_10 | Q normalized by 2.2 delta' | REP2b:grid, T3b:grid |
| corner_off | the rays of the unchanged restart start one node past the corner | REP2, REP2c, REP2d (both arms) |
| corner2_label | the rays start one slice-pair past the corner whose label they carry | PLANT2-MOVE, REP2c, REP2d, T3 (both arms), T3b:grid |
| corner_shift | corner 2 three nodes off the throat along the slice | CORNER (both arms) |
| no_offset | the corner's t and l offsets not added to the sweep's (second reading) | END, PLANT2-MOVE, REP2c (both arms) |
| no_fprime | f' r' dropped from the second restart's ray constraint | T3, TUNE1, TUNE2, TUNE3, PLANT2-SHIFT, END (resolve arm) |
| rp0_off | r'(0) of the second restart's re-solve shifted by 1e-4 | T3:resolve |
| tol_loose2 | bisection stopped at 1e-5 x 2 delta' | TUNE1, PLANT2-SHIFT (both arms), TUNE3:resolve |
| fate_short | fate runs end at t = 46, before the events | TUNE1, TUNE2, TUNE3, PLANT2-SHIFT, END (both arms), T3:resolve, T3b:grid |
| plant_sign | the planted mode enters with the wrong sign | PLANT2-SHIFT (both arms) |
| t_unit | lifetimes in units of sqrt2 t | TUNE2 (both arms) |
| tau_unit | proper time in units of sqrt2 in the speeds | PLANT-SERIES2 |
| ref_arm | T3 against the other arm's first restart | T3 (both arms) |
| t3_off | the second series one slice off in T3 | PLANT-SERIES2, T3 (both arms), T3b:grid |
| hdiff_scale | r_th(40) of the first h scaled by 1 + 2e-4 | HDIFF2 (both arms) |

Run-level mutations (q_scale .. plant_sign) are rerun at h = 0.02 only (`scripts/run_muts.sh`, `PIPE` names the pipelines to rerun); the analysis-level ones (t_unit .. hdiff_scale) read the
development set (hdiff_scale: h = 0.02 against itself). No mutation fires PLANT2-SHIFT's planted mode through Q (the plant enters through the same Q): Q's normalization is held by REP2b.

## Reported, gating nothing

REP2b for the resolve arm (the re-solve changes the data by O(h^2): 4.7e-3 on the window, 7.4e-5 on the rays at h = 0.02); alpha* = A_2*/delta' and the bracket multiple per arm; the second pair's
end of the readable stall (|odd| = 3e-4), and where |odd| = 3e-4 is extrapolated if the pair is readable to the reach of the rays (growth rate of ln|odd| over the last 3 in t);
r_th, dr_th/dtau, gamma_1 and |odd| at t = 36, 40, 45, 50, 55 per arm and h, with the speed's bound 1.15 |odd| (the pair's mean may carry the unstable mode up to |odd|); the first restart's
speed at t = 36, 40; gamma_1 second minus first on the common profile slices; r_th, dr_th/dtau at t = 40 .. 55 at the two h and their difference; for the resolve arm the difference r_th(second) - r_th(first).

## Development findings (h = 0.02, `dev/set_a`, not a run of record) and the pilot

- The pair A*_1 -/+ delta' evolved to corner 2 has r(corner) a, b = 1.0253768646, 1.0253769270 (odd part 3.1e-8 at t = 34.00, grid arm). A_2 bisected in 42 fate runs (grid) to 8.3e-36, alpha* = -0.180 (inside the
  bracket); the lifetimes at the floor are 63 .. 70 (collapse 63 .. 65, expansion 68 .. 70). The resolve arm needs the bracket x100 (alpha* = +40.2, 53 runs; floor 59 .. 67): re-solving r at corner 2 changes the data
  by O(h^2), and the unstable mode's share of that change is 40 delta' (the second restart's tuned data are tuned for the re-solved r). The first design of TUNE1 required the bracket x1; changed here, before the README (item 3 of the method).
- The unchanged pair reproduces the first restart's stored locus exactly (REP2c: 0 in r on 1031 / 1271 common slices, t = 34.03 .. 48.6 / 52.0) and its collapse event in the same cell at the same time; the expansion
  member's event is the rectangle's diagonal cell, which differs between corners (T = 50.5 against 52.4 here): REP2d compares fates and the collapse event only.
- r_th(second) - r_th(first) = alpha* odd_1(t) (T3b: 1.0e-7, grid arm); max 5.3e-8 for t <= 36 (grid), 7.0e-6 (resolve: the re-solve's O(h^2) data change); grid arm r_th(40) = 1.034299, dr_th/dtau = 1.520e-3 (36),
  1.543e-3 (40), 1.555e-3 (45), 1.557e-3 (50), 1.553e-3 (55); the grid pair is readable to the reach of the first restart's rays (t = 59.3, |odd| = 2.6e-4 there, extrapolated end 59.5), the resolve pair to t = 56.1.
- The speed turns up near the end of the pair (1.570e-3 at t = 58, |odd| = 6e-5, h = 0.02): the mean carries the mode up to |odd|, its speed up to 1.15 |odd|. The reading is not an edge effect of the triangle:
  reads with t_cap = 55 and 58 give the same r_th as the full read to 0.0 for t below the cap.
- Pilot (h = 0.005, grid arm, real data, bisection only, `pilot/`): 42 fate runs in 147 s on the loaded Mac, alpha* = -0.235 (inside the bracket), no undecided run, floor lifetimes 61 .. 70 (max 70.3), so the fate runs'
  horizon t = 80 decides every run (margin 9.7). Stop condition of the pilot: 90 fate runs or 3600 s.
- Changes made in development, all before this README: TUNE1's bracket condition removed (above); T3b applied to the grid arm only (the resolve arm's difference is not only the removed mode); END counts the reach
  of the rays (the grid pair is readable to it); PLANT2-SHIFT's bar tightened from 1e-2 to 1e-5 (development value 4e-7 at most); `Unmut` (above); `TUNE1` tests the declared tolerance, not the file's; the analysis
  survives a reading with no slices (a mutated run). `run_h.sh` logged `exit 0` for every command in the first development runs (`$?` read after a command substitution): fixed.

## Results (runs of record h = 0.01 and 0.005; written after reading them; the criteria above were not changed)

All 26 commands of `run_h.sh` exited 0 (13 per h; 2.8 min at h = 0.01, 9.8 min at 0.005 wall, loaded Mac, nice 10, one numba thread each; the first development runs logged `exit 0` for every command, fixed before
these). `analyze` (output `settled_mass_restart2_output.txt` in the code repository): 51 checks, 49 pass, 2 fail (`T3:resolve` at h = 0.01 and h = 0.005), exit 1.

| check | h = 0.01 grid | h = 0.01 resolve | h = 0.005 grid | h = 0.005 resolve |
|---|---|---|---|---|
| REP2 (bit for bit) | pass 0 | pass 0 | pass 0 | pass 0 |
| REP2b (grid arm) | pass 1.1e-13, 7.2e-14 | (reported 4.1e-5) | pass 3.7e-14, 8.8e-14 | (reported 1.1e-6) |
| CORNER (r(node) - r_th) | pass +2.2e-5 (bar 2.5e-5) | pass +2.1e-5 | pass +3.8e-6 (bar 6.3e-6) | pass +5.2e-7 |
| REP2c (r, t on 1729 .. 4759 common slices) | pass 0, 1.4e-14 | pass 0, 1.4e-14 | pass 0, 1.4e-14 | pass 0, 1.4e-14 |
| REP2d (fates; collapse cell and time) | pass | pass | pass | pass |
| TUNE1 (42 fate runs, 8.3e-36, bracket x1) | pass, alpha* = +0.719 | pass, -0.129 | pass, -0.235 | pass, +0.521 |
| TUNE2 (bar 1.8 .. 2.4) | pass 2.107 | pass 2.090 | pass 2.091 | pass 2.090 |
| TUNE3 (bar 56; median of the last 10) | pass 69.2 | pass 63.7 | pass 67.9 | pass 63.7 |
| PLANT2-SHIFT (bar 1e-5) | pass 3.3e-8, 4.9e-8 | pass 5.8e-8, 5.4e-8 | pass 4.5e-9, 1.5e-8 | pass 2.1e-8, 5.8e-8 |
| PLANT2-MOVE (second = first restart alone) | pass 1.5e-5, 1.0e-4, 7.6e-5, 2.1e-4 | pass 2.4e-5, 1.6e-4, 1.1e-4, 3.1e-4 | pass 3.8e-6, 2.5e-5, 1.9e-5, 5.1e-5 | pass 6.0e-6, 3.9e-5, 2.7e-5, 7.6e-5 |
| T3 (bar 1e-5; t <= 36) | pass 1.3e-7 | **fail** 1.24e-5 | pass 2.8e-7 | **fail** 1.42e-5 |
| T3b (grid only; bar 1e-6) | pass 5.0e-8 | (reported) | pass 9.9e-8 | (reported) |
| END (>= first end + 10) | pass, ends at 59.00 (first 42.64) | pass, 55.83 (38.57) | pass, reach 59.32 (first 40.92) | pass, 55.26 (37.99) |
| HDIFF2 r_th(40) (bar 1e-4) | pass -7.3e-6 | | | pass (resolve -1.5e-5) |
| PLANT-SERIES2 | pass | | | |

The tuned member (grid arm): r_th(40, 45, 50, 55) = 1.0343351, 1.0419163, 1.0495305, 1.0571370 at h = 0.005 (1.0343278, 1.0419079, 1.0495210, 1.0571248 at 0.01);
dr_th/dtau = 1.5439e-3, 1.5564e-3, 1.5580e-3, 1.5542e-3 (1.5437e-3, 1.5561e-3, 1.5578e-3, 1.5521e-3); gamma_1 = 0.046429, 0.046083, 0.045743, 0.045411.
The second pair is readable (|odd| <= 3e-4) to t = 59.00 at h = 0.01 and to the reach of #284's rays, t = 59.32, at h = 0.005 (|odd| = 1.3e-4 there, 3e-4 extrapolated at 60.09);
the resolve arm's to 55.83 and 55.26. Tables: `settled_mass_restart2_output.txt`; figure: `settled_mass_restart2.svg` (`plot_settled_mass_restart2.py`, output `settled_mass_restart2_graph_output.txt`).

## Post hoc (after the failures; gates nothing)

`T3:resolve`: |odd_1(36)| of #284's resolve pair is 1.68e-5 (h = 0.01) and 3.22e-5 (0.005), and |r_2 - r_1| / |odd_1| = 0.74 and 0.44 at t = 36 (the grid arm: 1.8e-7 and 1.2e-6, the ratio equal to alpha*), so the resolve arm's
difference lies inside the first mean's own contamination bound, which exceeds the bar. The speed fit a + c exp(-kappa (tau - tau_0)) over t = 36 .. 56 at |odd| <= 1e-5 and the speed's maximum
(`(post hoc)` lines of `analyze`) were added to `analyze` after the runs of record were read; they change no check. A planted-mode check through the same Q cannot test Q's normalization (REP2b does).
