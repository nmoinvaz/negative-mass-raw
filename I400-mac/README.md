# I400-mac: #387's chain from #388's second corner, and #267's relation read blind (#400, #402)

Machine: the coordinator's Mac (Apple M5, macOS), Mac runner `negative-mass-mac-i400-me`, 2026-11-29. Issues: https://github.com/nmoinvaz/negative-mass/issues/400 and https://github.com/nmoinvaz/negative-mass/issues/402
Code: negative-mass branch `wip/i400-chain-corner2`, `notes/wormhole_evolution/settled_mass_restart_chain2.py` (f9f36d5; imports #387's `settled_mass_restart_chain.py` and #388's `settled_mass_restart2.py`, and through
them #284, #266, #267, #41, #40, #39, unchanged; `CRIT`, `MUTATIONS` and every check are in the new file). Python `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, two lanes, nice 10.
Inputs, read only: `I388-mac/runs/h<h>/grid` (base.npz = the first restart's pair evolved to corner 2, tune/tune.json = A_2*, read/ = its locus), `I284-mac/runs/h<h>/c0/read_grid` (the first pair's locus),
`I387-mac/runs/h<h>/grid/t<T>` (the members and chains compared with), `I266-mac` (M_0). This README was written before any run of record (h = 0.01, 0.005) was read. Before it were: the development sets at h = 0.02
(`dev/set_a` first code, `dev/set_b` final code, `dev/mut`), and a pilot at h = 0.005 (below) that read the departure states of t_dep = 50 and 54, their fate events and the ray lengths, and no plateau.

## What is tested

#388's second restart gives, at the corner (x+_2, x-_2) of the first pair's own throat locus at t_2 = 34, two rays carrying the pair's mean fields plus A_2 times the pair's normalized odd part Q_2; A_2 was bisected on the
fate to the rounding of the data (A_2*; grid arm, the record). The member A_2* - delta'' (collapse side) departs at t_dep when |odd| = 1e-3 r_th of the pair A_2* -/+ delta'' (#267's definition, #387's reader).
Here: (1) the chain (#41, unchanged, from #387) is run from corner 2 on A_2* - delta'' for t_dep = 38 .. 54, and M(t_dep) is compared with #387's (corner 1, t = 18) where they overlap; (2) #267's three-parameter
relation M = r_th (M_0 + 0.2300 g1 + 0.272 g1^2 + 0.78 rdot) is frozen, evaluated on each member's departure state (r_th, g1, rdot_th) read from its pair, committed and pushed to this repository, and only then are the
chains run (#402).

Choices, each made before the runs of record:
- **Grid arm only.** #388's record is the grid arm; its resolve arm fails T3 (its first pair's floor is higher, readable to t = 55.8 / 55.3 only, and its A_2* needed a bracket x100 at h = 0.02). Not run.
- **Overlap with #387.** The issue asks for t_dep = 34 and 38 from corner 2 and 30, 34 from both corners. A member that departs at t_dep needs the pair's mean profile on rows around t_dep, and the first rows with a profile
  fit are 3.0 after the corner (3 radii of the 5), with all 5 radii 4.5 after (t = 38.5). t_dep = 30 comes from no corner at t = 34. t_dep = 34 departs at the corner itself: the pair has no slice before it. So the overlap
  made is **t_dep = 38 (gating)** and t_dep = 36 (supplementary: its gamma_1 does not exist, and #387's member there is supplementary), at both h. t_dep = 38 has 4 radii on its rows (gamma_1 off by about 4e-5, M_pred by
  1e-5; it is not a new t_dep for the blind test). The corner-1 members of #387 beyond t_dep = 38 carry the first restart's mean offset (alpha*_1 odd_1, 2.5e-5 in r_th at t = 40, h = 0.005; #388) and are not
  rerun; the comparison beyond 38 is by the trend (dM/dr_th, M / r_th) only.
- **Members.** Gating: t_dep = 38, 42, 46, 50, and 54 iff its departure is read within 0.05 of the target at both h (decided from dep.json, before the prediction). Supplementary (reported, gate nothing): 36, 40, 44, 48,
  52, 56 (56: its delta'' is about 100 times the data's rounding floor 1e-9 x 2 delta' = 9e-33; 58 would be 10 times and is not run). New t_dep for the blind test: 42, 46, 50, 54 (#387's members end at 38).
- **Prediction.** `predict` computes M_pred = r_th (M_0(h) + 0.2300 g1 + 0.272 g1^2 + 0.78 rdot_th) with M_0(h) the B = 0 plateau at that h (#267: 0.223095 at h = 0.01, 0.223086 at 0.005: the post hoc column of #387)
  and also with the issue's single M_0 = 0.223086 (identical at h = 0.005, 9.5e-6 r_th lower at 0.01); the gate is M_0(h). Inputs: dep.json only (t_dep, r_th, g1, rdot_th at the departure of the pair, #387's reader).
  gamma_1 is read on the pair's mean profile at the rows that bracket t_dep (#266's `member_at`); no prediction where it is undefined (t_dep = 36).
- **Order.** README (this file) -> `scripts/run_depart.sh` (both h, 11 targets) -> `predict` -> commit and push `blind/prediction.json` -> `scripts/run_chain.sh` (refuses to run unless the file equals its pushed
  commit's content; records the commit in member.json) -> `analyze`. The analysis checks the recorded commit (BLINDORD) and that the prediction was made on the stored departure states (PREDREP).
- **Pilot** (h = 0.005, before this README, `pilot/`): `depart` for t_dep = 54 took 47 s in 3 reads (first guess misses by +0.54), t_dep = 50 25 s in 2 reads (+0.28); fate runs 8 s; the chain would need 5840 (54) and 5223 (50)
  of the 7161 nodes of corner 2's rays. Stop condition: 6 reads per member (`max_iter`), `gtimeout 3600`. No plateau was read.

## Checks (all gating unless marked; canonical id `NAME` or `NAME:t`, t the target t_dep; per h = 0.01 and 0.005)

| id | what | bar | development value (h = 0.02, t_dep = 36 .. 42) |
|---|---|---|---|
| PLC1P | exact Schwarzschild (M = 0.3, `settled_mass.schw_exact`) on the rays through corner 1 = (1.5, 2.0), evolved by `rays_of` to corner 2 = (2.5, 3.5) and run through the corner chain from there: M, orders over h = 0.02 .. 0.0025, limit reached | max abs(M - 0.3) <= 1e-4 at h = 0.005, orders in (1.75, 2.25), status limit, F to >= half the limit (#387's PLC1) | 6.0e-6; orders 2.02, 2.14, 1.98 |
| PLC2P | the same: the horizon's x- and ln F(x+) on it | 5e-5, 3e-4 (#387's PLC2) | 1.8e-5, 1.2e-4 |
| PLD2 | planted pair from a corner at t = 34 (the first pair readable to 42.5): `delta_law2` from the first pair's odd part, then #387's loop and reader, targets 38 .. 54 | first guess within 0.1 of the target; loop converges in <= 6 reads to 0.02; reader returns the planted r_th and gamma_1 at the measured t_dep to 5e-5, 1e-5 | first guess off <= 5.7e-6; 1 read; 3.4e-12, 3.4e-12 |
| PLB1 | planted members whose M is the frozen relation's value at their departure state | residuals 0 to 1e-12 | 0 |
| PLB2 | a planted member 1.5e-4 off the relation is outside the bar, the others inside | > 6e-5, <= 1e-12 | 1.5e-4 |
| PLG | the chain's gate opens only when the file equals its pushed commit's content (equal and pushed: open; edited, absent or unpushed: closed) | exact | as stated |
| REPC2 | #387's member t_dep = 38 (grid, A_1* - delta') as the first restart's data, evolved to corner 2 and used unchanged in the chain from corner 2: every array of the series but the node counts against #387's chain, M, first trapped cell (+ corner) | 1e-12, 1e-12, equal | 7.1e-15, 0 (exactly), equal |
| FATE | collapse at A_2* - delta'', expansion at A_2* + delta'' (#40's events on the rectangle to t = 80, #388's) | as stated | all |
| DEPT | the pair A_2* -/+ delta'' departs at the target (reads <= 6, loop tolerance 0.02) | <= 0.05 | <= 1.0e-2 (1 read at 36 .. 42) |
| TRAJ | r_th(t_dep) of the pair against #388's final-bracket pair's r_th at the same t (the pairs' means differ by the second-order even part and the floor's mode content) | <= 2e-5 | -1.0e-6 .. -1.3e-6 |
| CHL | chain ends at the declared limit: status limit, F in [0.5, 1) x 1.5 2^20, horizon >= Nc/8 from the box edges (#387's) | as stated | F_end 1.53e6 .. 1.56e6 |
| CHF | first law on the horizon from the first trapped cell to F = 20 | 2e-2 | 3.4e-4 .. 4.6e-4 |
| CHS | M_AH settled: plateau change, horizon flux | 1e-4, 1e-5 | <= 7.5e-6, 2.1e-7 |
| PREDREP | the state (t_dep, r_th, g1, rdot, delta'') in dep.json is the one the committed prediction was made on, and the relation recomputed from it equals the committed M_pred | exact state, 1e-12 | equal, 0 |
| BLINDORD | member.json records a prediction commit; the file at that commit is the file used; the commit is on a pushed branch and is a proper ancestor of the commit that first adds the member's output | as stated | pass |
| **BLIND** (#402) | M within 6e-5 of the committed prediction, at each new t_dep (42, 46, 50, 54); t_dep = 38 and the supplementary ones reported, gate nothing | 6e-5 | **fails at 42 at h = 0.02** (+7.4e-5; M_0(0.02) = 0.223143, the relation's coefficients are h = 0.005's): the test can fail |
| **CIND** (#400) | M of the corner-2 member against #387's (corner 1, grid) at the same t_dep and h: t_dep = 38 gating, 36 supplementary | 3e-5 (the issue's) | +9.1e-6 (38), +2.7e-5 (36) |
| CINDr | r_th(t_dep) against #387's | 2e-5 | -4.3e-7 (38), +1.5e-7 (36) |
| HDM | plateau at the two h agree | 5e-5 (#387's) | (one h in development; mutation on h = 0.02 against itself) |

Verdicts: **#402 is met** iff BLIND passes at every gating new t_dep at both h; otherwise it is **not met and the first failing t_dep per h is reported** (the output prints it). **#400**: CIND (t_dep = 38) and the
chains to t_dep = 50 (CHL, CHF, CHS) gating; M(t_dep), r_th, M / r_th and dM/dr_th between consecutive t_dep are reported. The graph is `plot_settled_mass_restart_chain2.py`.

## Mutations (`--mutate=NAME`; each computed in the development set before it was declared; all 19 match, `dev/mut/verify.log`)

Run-level mutations (rerun of the departure reads, chains and REPC2 at t_dep = 38 and 42 in `dev/mut/<name>`, `scripts/run_muts.sh`): the others are analysis-level (`scripts/verify_muts.sh`).

| name | what it breaks | checks that newly fire |
|---|---|---|
| corner2_label | the rays of the first restart's member taken one slice-pair past the corner whose label they carry | PLC2P, REPC2 |
| xp0_drop, xm0_drop | the corner's x+ (x-) offset not passed to the chain | PLC2P, REPC2 |
| short_limit | the chain stopped at F = 1.5 2^12 | CHL, CHS (38, 42), CIND:38, REPC2 |
| q_scale | Q of the second restart normalized by delta' instead of 2 delta' | CINDr:38, PREDREP (38, 42), TRAJ:42 |
| no_offset | the corner's t and l offsets not added to the sweep's | FATE, CHL (38, 42) |
| corner_off | the unchanged member's rays start one node past the corner | REPC2 |
| flux_sign | the horizon flux of the first law with the wrong sign | CHF (38, 42) |
| no_zoom | the chain without its zoom levels (planted) | PLC1P |
| dp_full | delta'' first guess from twice the first pair's half-width | PLD2 |
| gate_off | the chain's gate always open | PLG |
| coef_off | the relation's rdot coefficient 0.70 for 0.78 | PLB1, PLB2, PREDREP (38, 42) |
| no_gate_record | no prediction commit recorded in member.json | BLINDORD (38, 42) |
| fate_swap | the fates' signs swapped | FATE (38, 42) |
| rth_off | r_th of the member + 1e-4 | CINDr:38, TRAJ (38, 42) |
| m_off | M + 1e-4 | CIND:38 (BLIND:42 already fails in the development set) |
| dep_off | t_dep of the member + 0.1 | DEPT, TRAJ (38, 42) |
| ref_off | #387's M + 5e-5 | CIND:38 |
| hdiff_scale | M of the first h scaled by 1 + 3e-4 | HDM (38, 42) |

Blind spots, known: q_scale does not fire CIND or DEPT (the loop re-finds the departure for any normalization of Q; the change is in delta''); no mutation fires BLIND in the development set (it already fails at 42 there:
the relation belongs to h = 0.005), so BLIND's ability to fail rests on that failure and on PLB2.

## Development findings (h = 0.02, not runs of record)

- The first guess for delta'' from the first pair's odd part (`delta_law2`; #387's guess from the final bracket missed by +1.0 .. +2.7) departs within 0.01 of the target up to t_dep = 48 and misses by +0.3 .. +0.66 at 50 .. 54
  (the growth rate falls from 1.126 to 1.099 over t = 36 .. 54); 1 to 3 reads.
- All 11 members read; gamma_1 from 3 radii at 36 (rows at 35.5 have none: undefined), 4 at 38, 5 from 40. Rays: the chain needs 1466 of 1792 nodes at t_dep = 54 (h = 0.02).
- REPC2 reproduces #387's t_dep = 38 chain to 7.1e-15, M exactly. The corner-2 member at 38 differs from #387's by +9.1e-6 in M, -4.3e-7 in r_th; at 36 by +2.7e-5, +1.5e-7 (a decaying difference, not explained).
- First dev set `dev/set_a` was made with a prediction file that hashed dev.json (timing fields): changed to the state (PREDREP) and the planted corner2_label label before `dev/set_b` and the mutation sets; M_0(0.02) = 0.223143
  (#266's B = 0 chain at h = 0.02, `summary_g`) for development only.
- Changes made in development, all before this README: the first guess (above); PLD2's planted amplitude 1e-30 -> 1e-27 (the planted odd part was at double precision); TRAJ and CINDr bars 5e-5 -> 2e-5 (development values 1e-6);
  rows with fewer than 3 radii carry no profile fit (no crash, no prediction); t_dep = 56 added as supplementary.

## Runs of record

Per h in (0.01, 0.005): `scripts/run_depart.sh ROOT H I388 I284` (11 departure reads, two lanes), `predict --raw=ROOT --out=ROOT/blind/prediction.json` (both h in one file), commit and push, then
`scripts/run_chain.sh ROOT H I388 I284 I387 PRED COMMIT` (REPC2 and 11 chains, two lanes). Analysis: `python3 settled_mass_restart_chain2.py analyze --raw=ROOT` (from `notes/wormhole_evolution`; exit 1 if a gating
check fails; output `settled_mass_restart_chain2_output.txt` in the code repository). `ROOT/runs/h<h>/t<T>/{dep.json,pair.npz,rows.json,member.json,series.npz}`, `runs/h<h>/repc2`, `blind/prediction.json`.

(Results are written below after the runs.)

## Results (runs of record h = 0.01 and 0.005; written after reading them; the criteria above were not changed)

Order, with commits: README `6669de6b` (criteria) -> 22 departure reads of record, all exit 0 (4 min wall, loaded Mac, nice 10, one numba thread each) -> `blind/prediction.json` committed and pushed in `53ca6dd8` ->
22 chains and REPC2 at both h, all exit 0 (`run_chain.sh`, each refused to run without the pushed prediction; <= 4 s at h = 0.01, <= 13 s at 0.005), committed in `3df6df39`. `analyze` (code `41d8612`; output
`settled_mass_restart_chain2_output.txt` in the code repository): 225 checks (120 post hoc), 205 pass, 20 fail, exit 1.

| check | h = 0.01 | h = 0.005 |
|---|---|---|
| PLC1P, PLC2P, PLD2, PLB1, PLB2, PLG | pass (6.0e-6; 1.8e-5, 1.2e-4; first guess <= 5.7e-6, 1 read; 0; 1.5e-4; as stated) | (planted: h-independent) |
| REPC2 (#387 t_dep = 38 through corner 2) | pass, 1082 columns, max abs 7.1e-15, M exactly, event equal | pass, 2168 columns, 7.1e-15, exactly, equal |
| FATE, CHL, CHF, CHS (gating) | pass; F_end 1.55e6 .. 1.57e6, first law <= 1.2e-4, plateau change <= 9.1e-6, flux <= 2.1e-7 | pass |
| DEPT (gating) | pass, <= 0.012 | pass |
| TRAJ | pass, -1.3e-6 .. +4.6e-6 (gating); t_dep = 56 FAILS (+3.1e-5, post hoc) | pass, -1.7e-6 .. -1.2e-6 (56: -1.7e-5, pass) |
| PREDREP, BLINDORD (22 members each) | pass | pass |
| **BLIND** (42, 46, 50, 54; bar 6e-5) | **FAIL** +6.04e-5, +6.65e-5, +7.58e-5, +7.24e-5 | **FAIL** +6.22e-5, +6.73e-5, +7.23e-5, +7.61e-5 |
| **CIND** (38; bar 3e-5) | pass +9.1e-6 (36: -4.6e-7) | pass -1.3e-6 (36: -2.0e-6) |
| CINDr (38; bar 2e-5) | pass +2.0e-5 (bar 2e-5: inside by 2e-7; #387's t_dep(38) = 37.9913) | pass -5.9e-6 |
| HDM (bar 5e-5) | pass, <= 1.8e-5 (all 11), <= 1.4e-5 gating | |

The 8 gating failures are BLIND at t_dep = 42, 46, 50, 54 at both h; the first failing t_dep is 42 at both h. Post hoc failures (12): BLIND at 36, 38, 44, 48, 52 (both h) and 56 (h = 0.005), TRAJ at 56 (h = 0.01).
Corrections to the text above: gamma_1 at t_dep = 36 exists at the runs of record (3 radii; the development set at h = 0.02 had none), so a prediction was made for it (post hoc, not new).
Mutations on the runs of record: the 12 analysis-level ones (`mut_records/analyze_<name>.log`) fire the declared checks at every gating t_dep (the declared sets list the two t_dep of the development set); m_off fires CIND:38 only
(BLIND already fails). The 7 run-level ones were run in the development set only.
Added after the runs of record were read, in the code (post hoc, gate nothing): the post hoc summaries (straight-line fits of M against t_dep, r_th and log delta'', the relation's residual over t_dep = 42 .. 54) and the table at the
gating t_dep. Post hoc: dM/dt_dep = 3.417e-4 (h = 0.005), 3.419e-4 (0.01) over t_dep = 38 .. 54, rms 1.7e-6, 3.1e-6; dM/dlog10(delta'') = -7.11e-4; the residual of the relation over 42 .. 54: mean +7.0e-5, +7.1e-5,
slope +1.1e-6, +1.3e-6 per unit t_dep. Graph: `plot_settled_mass_restart_chain2.py` and `settled_mass_restart_chain2.svg` (printed table in `settled_mass_restart_chain2_graph_output.txt`).
