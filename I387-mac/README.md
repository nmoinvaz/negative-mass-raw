# I387-mac: #41's chain from #284's restart corner at departure times t_dep = 26 .. 38 (h = 0.01, 0.005)

Machine: the coordinator's Mac (Apple M5, macOS), Mac runner `negative-mass-mac-i387-me`, 2026-11-28. Issue: https://github.com/nmoinvaz/negative-mass/issues/387
Code: negative-mass branch `wip/i387-restart-chain`, `notes/wormhole_evolution/settled_mass_restart_chain.py` (code commit 0baa611; `CRIT`, `MUTATIONS` and every check are in that file).
This README was written before any run of record (h = 0.01, 0.005) was read. Python `~/Source/negative-mass/.venv/bin/python`, `NUMBA_NUM_THREADS=1`, two lanes, nice 10.

## Method

Inputs, read only, from #284's raw folder `I284-mac/runs/h<h>/c0`: `base.npz` (the two rays through the corner (x+_1, x-_1) of the pair p*_h -/+ 1e-11 of #267, corner at t = 18, kept to t = 52), and per arm
`tune_<arm>/tune.json` (A*, the bisected amplitude of the unstable mode on the rays; A* = +4.3e-15 at h = 0.01 and -1.27e-15 at h = 0.005, grid arm) and `read_<arm>/{locus.npz,member.json}`.
The restart data are #284's `Restart.data(A)` (`dn.Data` with `x0p = i1 h`, `x0m = j1 h`); arm `grid` is mean + A Q unchanged, arm `resolve` the ruling's re-solve of r. Both arms are run.

New here (no other method code):
1. **The chain from a corner.** `settled_mass.chain` (#41, unchanged; same F1 = 1.5, K = 20, Nc = 2 W1 / h rules as #267) is called on the restart rays with `xp0 = i1 h`, `xm0 = j1 h`
   (the chain already carries the corner's coordinates in its levels): #40's fates at A* -/+ delta' on the rectangle to t = 60 (collapse and expansion wanted), then the chain from the first
   trapped cell of the restart rectangle, sized as `settled_mass_g.run_real_g` (Np = i_ev + 12/h, nm0 = j_ev + (3 + Nc h/4)/h). The plateau M is `settled_mass_g.summary_g(...)['plat1']`, the mean over the last 1.0 of x+, as #267's.
2. **delta' for a target departure.** The pair A* -/+ delta' has the odd part delta' Q_r(t), so its departure (#267's: the first t >= 6 where |odd|/r_tun reaches 1e-3, linear interpolation between slices)
   is set by delta'. A first delta' is read from #284's final-bracket pair (`delta_law`: delta' = delta_f eps r / |odd| at the target); it is corrected by the measured departure of the pair
   read through `throat_locus.sweep` (`settled_mass_restart.read_pair`, offsets added) until |t_dep - target| <= 0.02 (at most 6 reads; development: 2 to 3). The final bracket's odd part is not delta_f Q_r (the fate fuzz
   of the floor), which is why the first guess is corrected by measurement.
3. **The member at departure** is read from the same pair as #267's (`settled_mass_b.member_at`, kind `m`: the pair's mean locus and mean profile, linear interpolation of the two profile slices that bracket t_dep), with the
   speed `settled_mass_member.speed_at`. Profile slices every 0.5 in t from target - 2 to target + 1.5.
4. **The test (the issue's).** M(t_dep) against M(1e-12) + 0.277 (r_th(t_dep) - r_th(1e-12)). M(1e-12) and r_th(1e-12) are #267's stored e12 (chain plateau and member at departure) **at the same h**
   (r_th = 1.0086 in the issue is its h = 0.005 value 1.008642 rounded; with the issue's literal 1.0086 the residual shifts by -0.277 x 4.2e-5 = -1.2e-5 and is also printed). Bar 6e-5. A t_dep is *met* if the grid arm's residual is within the bar at both h.

Runs of record: `scripts/run_h.sh RAW I284-mac H` for H in 0.01, 0.005: per arm the members at t_dep = 26, 30, 34, 38 (gating), 22, 24, 28, 32, 36 (supplementary) and the link member (t_dep of #267's e12 at this h); REPC / REPD (once per h).
Output `runs/h<H>/{repc,grid/t<T>,resolve/t<T>}`, logs `logs/h<H>`. Analysis: `python3 settled_mass_restart_chain.py analyze --raw=RAW --i284=I284-mac` (exit 1 if a gating check fails).
`dev/` is the development set at h = 0.02 (not a run of record; `dev_a/` the first, superseded dev set, kept), mutated reruns `dev/mut/<name>`, the earlier mutation pass `dev/mut_pre` (before two mutation hooks were fixed, below).

## Checks (gating unless marked; per-member checks carry [h,arm,t])

| id | what | bar | development (h = 0.02) |
|---|---|---|---|
| PLC1 | exact Schwarzschild (lam = 0.6, kp = 2, horizon x- = 5) restricted to the two rays through an interior corner (1.5, 2.0) and (2.5, 3.5), through `chain` with the corner's xp0, xm0, h = 0.02 .. 0.0025 | #41's PL1: max abs(M - 0.3) <= 1e-4 at h = 0.005, orders in (1.75, 2.25), status limit, F >= 0.5 F1 2^K | 6.0e-6, 5.9e-6; orders 1.94 .. 2.14 |
| PLC2 | the same: the horizon's x- and ln F(x+) on it against the exact values at the corner's offsets | x- 5e-5, ln F 3e-4 at h = 0.005 | 1.8e-5, 2.3e-5; 1.2e-4, 9.6e-5 (second order: 4x per halving of h) |
| PLD | a planted pair (odd part Q0 delta e^{1.15 t} r, exact static members as profile rows, `mem.planted_traj`) of half-width 1e-18: `delta_law` for t = 26, 30, 34, 38 and `member_at` return the target, r_th and gamma_1 | t_dep 2e-5, r_th 5e-5, gamma_1 1e-5 | 1.8e-6, 9e-10, 1e-10 (1e-18 and not 4.5e-24: at 4.5e-24 the planted odd part at t = 26 is 7e-13 and its float quantization 1.6e-4 moves t_dep by 1e-4) |
| PLP, PLN | planted members on the line M(1e-12) + 0.277 (r_th - 1.0086) give residual 0; a member 1.5e-4 off it is outside the bar | 1e-12; > 6e-5 | 0, 1.5e-4 |
| REPC[h] | the base member a = p*_h - 1e-11, its own rays as restart data (`member_data`), through the corner chain, against #267's stored e11 chain series: every array but the node counts c, row, edge; and first trapped cell + corner = #267's | 1e-12 | 3.6e-15 (xm = xm0 + row hm rounding); |dM| = 0 |
| REPD[h] | the grid arm's `data(A = -delta)` through the corner chain against the same series: max abs dM | 5e-5 (the roundoff scatter of the plateau, #267's RH) | 4.4e-8 (a 2e-16 data difference); first set 1e-9 was set before this was seen and was changed here, in development, to the scale of the scatter: a Q-normalization error gives 4e-4 |
| FATE[h,arm,t] | collapse at A* - delta', expansion at A* + delta' (#40's events, rectangle to t = 60) | as stated | all |
| DEPT[h,arm,t] | the pair A* -/+ delta' departs within 0.05 of the target | 0.05 | <= 0.020 (2 to 3 reads) |
| TRAJ[h,arm,t] | r_th(t_dep) of the restart pair against #284's final-bracket pair's mean r_th at the same t | 5e-5 | <= 2.8e-5 (resolve, t = 38), grid <= 1.5e-6 |
| CHL[h,arm,t] | the chain ends at #41's declared limit: status limit, F_end in [0.5, 1) F1 2^K, horizon >= Nc/8 cells from the box edges | as #41's RC5 | F_end 1.53e6 .. 1.57e6, edge >= 98 |
| CHF[h,arm,t] | first law on the horizon from the first trapped cell to F = 20, ghost and normal flux | relative 2e-2 (#41's RC4) | <= 4.9e-4 |
| CHS[h,arm,t] | M_AH settled: plateau change between the last two windows of 1.0, horizon flux over the last 0.5 | 1e-4, 1e-5 (#41's RC8) | <= 2.9e-5, 2.1e-7 |
| LINK[h,arm] | the restart member whose departure is #267's e12 (t = 21.65 at h = 0.02) against its M and r_th through the relation | residual 6e-5 | +2.2e-5 (grid), +4.5e-6 (resolve) |
| PRED[h,arm,t] | **the issue's test**: M within 6e-5 of M(1e-12) + 0.277 (r_th - r_th(1e-12)) | 6e-5 | **fails** at t_dep >= 26, as the README says before the run: -1.2e-4 (26), -3.5e-4 (30), -6.0e-4 (34), -8.9e-4 (38) (grid, h = 0.02); passes at 22, 24 |
| HDM[arm,t] | plateau at h = 0.01 and 0.005 | 5e-5 (#267's RH) | (one h in development; the mutation is computed against itself) |

Gating members: grid arm t = 26, 30, 34, 38 and the link member; resolve arm t = 26, 30, 34 and the link member (its pair at 38 ends 3 to 4 earlier: #284's resolve pair has |odd| = 3e-4 at t = 38, so r_th(38) is uncertain by 8e-5 in M).
Every other member (t = 22, 24, 28, 32, 36; resolve 38) is supplementary, post hoc, and gates nothing.

PRED is the issue's acceptance and is kept as worded although it fails in the development set (the same practice as #284's R20). What it cannot fail on is guarded by PLP and PLN (planted members on and off the line)
and by the two supplementary members that pass in development (t = 22, 24).

## Mutations (`--mutate=NAME`; computed in the development set before being declared; run-level ones rerun the whole h = 0.02 set)

| name | what it breaks | checks that newly fire |
|---|---|---|
| xp0_drop | the chain called without the corner's x+ offset (xp0 = 0) | PLC2; REPC |
| xm0_drop | the chain called without the corner's x- offset (xm0 = 0) | PLC2; REPC |
| corner_off | the base member's rays start one node past the corner (REPC's data) | REPC |
| q_scale | Q normalized by delta instead of 2 delta in the restart data | CHL (grid:30, grid:34, grid:38, resolve:26, resolve:30, resolve:34); FATE (grid:30, grid:34, grid:38, resolve:26, resolve:30, resolve:34); REPD; TRAJ (grid:26, resolve:link) |
| no_offset | the corner's t and l offsets not added to the pair read's | CHL (grid:30, grid:34, grid:38, resolve:34); DEPT (grid:26, grid:link, resolve:26, resolve:30, resolve:link); FATE (grid:30, grid:34, grid:38, resolve:34); LINK (grid:link, resolve:link); TRAJ (grid:26, grid:link, resolve:26, resolve:30, resolve:link) |
| short_limit | the chain stopped at F = 1.5 2^12 instead of 1.5 2^20 | CHL (grid:26, grid:30, grid:34, grid:38, grid:link, resolve:26, resolve:30, resolve:34, resolve:link); CHS (grid:26, grid:30, grid:34, grid:38, grid:link, resolve:26, resolve:30, resolve:34, resolve:link); LINK (grid:link, resolve:link); REPC; REPD |
| slope_off | the prediction's slope 0.2 instead of 0.277 | PLN; PLP |
| hdiff_scale | M at the first h scaled by 1 + 3e-4 | HDM (grid:26, grid:30, grid:34, grid:38, resolve:26, resolve:30, resolve:34) |
| flux_sign | the sign of the horizon flux in the first law | CHF (grid:26, grid:30, grid:34, grid:38, grid:link, resolve:26, resolve:30, resolve:34, resolve:link) |
| fate_swap | the fates of A* - delta' and A* + delta' exchanged | FATE (grid:26, grid:30, grid:34, grid:38, grid:link, resolve:26, resolve:30, resolve:34, resolve:link) |
| rth_off | r_th(t_dep) of every member shifted by 1e-4 | TRAJ (grid:26, grid:30, grid:34, grid:38, grid:link, resolve:26, resolve:30, resolve:34, resolve:link) |
| plant_off | the planted members shifted by 1e-4 off the line | PLP |
| dp_full | delta' law with the pair's full width for the half-width | PLD |
| no_zoom | the planted Schwarzschild through the chain with K = 0 (no zoom levels) | PLC1 |

Run-level mutations (xp0_drop .. short_limit) rerun the members at h = 0.02 only (`scripts/run_muts.sh`); the analysis-level ones read the stored runs. A first pass (`dev/mut_pre`) found two mutation hooks that could not fire
(`no_zoom` and `short_limit` scaled the bar of the F reach by the mutated K, where #41's RC5 uses the declared K) and one mutation (`link_ref`, the e11 pair as LINK's reference) that fires nothing,
because the slope 0.277 was measured between e11 and e12; the hooks were fixed and `link_ref` dropped before the sets below were computed. PRED has no mutation that newly fires it (it fails without one); PLN is its control.

## Reported, gating nothing

M / r_th, gamma_1, the throat speed and the local slope dM/dr_th between consecutive t_dep; #267's post hoc three-parameter relation (y = M / r_th - M_0 = 0.2300 gamma_1 + 0.272 gamma_1^2 + 0.78 rdot, M_0 = 0.223086 at h = 0.005, 0.223095 at 0.01,
coefficients as printed in its note) at the new members: M3 - M (a test of #283's relation on states it was not fitted on; post hoc, since the coefficients were suggested by the scan);
the resolve minus grid difference of M; the issue-literal residual (r_ref = 1.0086); the mode's growth rate over [t_dep - 4, t_dep]; the number of pair reads to reach the target.

## Development findings (h = 0.02, set b, not a run of record)

- The chain from the corner reproduces #267's e11 chain: the base member's own rays through the corner chain give every array to 3.6e-15 and M exactly; first trapped cell (126, 150) + corner (673, 600) = (726, 823) of #267.
- A member costs 8 s at h = 0.02 (pair reads 2 to 3, fates 1 s, chain 1 s); the first delta' from the final bracket is off by 1.5 in t at the target 30, so the correction by measurement is needed.
- M / r_th is flat to 5e-5 along t_dep = 22 .. 38 (0.23566 .. 0.23577) while r_th rises by 2.2 %: dM/dr_th falls from 0.255 (t = 24) to 0.227 (t = 38), not 0.277. PRED fails by that (residual -8.9e-4 at t = 38, grid, h = 0.02);
  the restart member at #267's own t_dep (21.65) reproduces its M and r_th through the relation to +2.2e-5 (LINK).
- The plateau has a roundoff scatter at h = 0.02 of about 3e-5 between neighbouring t_dep (increments of M per 2 in t: 6.1e-4 .. 7.0e-4); at the two h of record this is #253's scatter (2.5e-5 at 0.01, 6.6e-6 at 0.005).

## Differences from the issue's wording, each stated here and in the issue

1. The chain is not new method code beyond the call: `settled_mass.chain` carries xp0, xm0 through its levels. What is new is the sizing from the restart rectangle, delta' for a target departure, and the checks.
2. M(1e-12) and r_th(1e-12) of the prediction are #267's e12 at the same h (the issue's 1.0086 is the h = 0.005 value rounded; the literal variant is printed).
3. Two arms (#284's): grid is primary at t_dep = 38 (the resolve arm's A* has the larger floor; its pair is read to 38.0 only).

## Results (runs of record h = 0.01 and 0.005; written after reading them; the criteria above were not changed)

All 42 commands of `run_h.sh` exited 0 (21 per h; 3 min at h = 0.01, 10.5 min at 0.005 wall, loaded Mac, nice 10, two lanes). `analyze` (output `settled_mass_restart_chain_output.txt` in the code repository,
code 3def72c; the members ran on 0baa611, the later commit only adds a post hoc column): 307 checks, 165 post hoc, **14 of 142 gating checks fail (7 after dropping h): PRED at t_dep = 26, 30, 34, 38 (grid arm) and 26, 30, 34 (resolve arm)**,
the set declared above before the runs. Every other gating check passes: PLC1, PLC2, PLD, PLP, PLN, REPC (3.6e-15, M exactly), REPD (6.6e-9 at 0.005, 6.8e-8 at 0.01), FATE, DEPT (<= 0.016), TRAJ (<= 6.7e-6), CHL (F_end 1.55e6 .. 1.57e6),
CHF (<= 1.3e-4), CHS (plateau change <= 6.7e-6, flux <= 2.1e-7), LINK (-1.2e-6, -2.5e-6 at 0.005; -3.8e-6, -7.7e-6 at 0.01; grid, resolve), HDM (<= 1.3e-5).

| t_dep | M - line, h = 0.01 (grid) | M - line, h = 0.005 (grid) | M - line, h = 0.005 (resolve) |
|---|---|---|---|
| 26 | -1.37e-4 | -1.33e-4 | -1.32e-4 |
| 30 | -3.48e-4 | -3.43e-4 | -3.44e-4 |
| 34 | -6.02e-4 | -6.03e-4 | -6.02e-4 |
| 38 | -8.93e-4 | -8.89e-4 | -8.86e-4 (post hoc: its pair departs at 38.5) |

Post hoc (gates nothing): dM/dr_th between consecutive t_dep falls 0.257 (24) .. 0.2275 (38); least-squares slope over t_dep = 26 .. 38: 0.2329; M / r_th = 0.23560 (22), 0.23570 (30), 0.23564 (38); the excess dM - (M/r_th) dr_th per two units of t_dep changes sign between
30 and 32; #267's three-parameter relation at its published coefficients: M3 - M = -1.3e-5 (22) .. -5.6e-5 (38) at h = 0.005, -6.2e-5 at t_dep = 38 for h = 0.01 (`settled_mass_restart_chain_tables_output.txt`, `settled_mass_restart_chain_output.txt`).
The resolve arm at t_dep = 38 (post hoc) fails DEPT, TRAJ, HDM and PRED: its pair is readable to about 38 only.

Mutations on the runs of record: the 8 analysis-level ones fire exactly their declared sets (`mut_records/`, 8 of 8 MATCH); the run-level ones are at h = 0.02 only (`dev/mut/`, 14 of 14 MATCH, `dev/mut/verify.log`).

Corrections to this README's development text: "M / r_th is flat to 5e-5 along t_dep = 22 .. 38 (0.23566 .. 0.23577)" is wrong by arithmetic: the range is 1.1e-4 at h = 0.02 and 1.0e-4 (0.235599 .. 0.235695) at h = 0.005. The committed text above is not edited.

Figure `settled_mass_restart_chain.svg` (`plot_settled_mass_restart_chain.py`, vendored `data_graphs.py`; table printed in `settled_mass_restart_chain_graph_output.txt`).
