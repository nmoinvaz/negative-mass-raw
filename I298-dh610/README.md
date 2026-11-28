# I298-dh610: G's settled mass against delta and its stall member at D = 5, 6

Machine: dh610-fedora (Fedora, 20 cores, 62 GB, shared with a choptuik-large-d run). Issue: https://github.com/nmoinvaz/negative-mass/issues/298
Code: negative-mass branch `wip/i298-settled-delta-d56` (worktree `~/Source/negative-mass-i298`), `notes/wormhole_evolution/settled_mass_delta_d56.py`.
Python `~/Source/negative-mass-venv314/bin/python`. #246's raw folder `I246-dh610` is read only.

**Status (2026-11-28, before dh610 is moved): development only. The criteria are NOT declared and no run of record has started.** Pass 1 (development) is complete: 48 of 48 jobs rc 0.

## Coordinator's changes to the issue

- delta = 1e-11, 1e-10, 1e-9, 1e-8, 1e-6, 1e-4 at both D (at least 10 times the roundoff floor of p*_h, #227: 2e-13 at D = 5, 1e-12 at D = 6), not 1e-12 to 1e-4.
- h: #246's finest two per D: D = 5: 0.0035355 (k = 1), 0.0017678 (k = 2); D = 6: 0.0025 (k = 1), 0.00125 (k = 2). p*_h from #246 (`runs/pstar/pstar_D<D>_G_k<k>.json`, copied by the `pstar` command; D = 6, k = 2 is the one #246 bisected).
- One D = 6, h = 0.00125 chain at a time (10 to 14 GB each; ruling 2026-11-28). Nothing is stopped for memory; never touch another project's process.

## What is run (per D, k, e with delta = 10^-e, e = 11, 10, 9, 8, 6, 4)

- `job`: #246's chain unchanged (`settled_mass_d56.job_cmd`: fates at p*_h -/+ delta, then #41's chain to e^{-f} = 4.0e8, K = 28, dxp = 14) at A = p*_h - delta. Output `<root>/D<D>_G_k<k>/e<e>/chain/{series.npz,summary.json}`.
- `member`: #266's `member_cmd` at ND = n (the pair p*_h -/+ delta through `throat_locus.sweep`, tcap 34, slices every 0.5 in t), then #267's departure reading (the unstable mode's part of the pair reaches 1e-3 of r_th; the member fitted on the pair's mean profile) and the throat's speed (#255). Output `.../member/{locus.npz,member.json,summary.json}`.
- `scripts/run1.sh KIND N K E OUTROOT PSTARDIR` runs one job (log, err, rc in `.../logs/`, 2 h `timeout`, finished runs skipped, an earlier unfinished log kept as `.run<i>`, D = 6 k = 2 chains serialized by a lock); `scripts/lane.sh QUEUE OUTROOT PSTARDIR` runs a queue (`scripts/queue_lane0..3.txt`, the pass-1 queues). Units: `systemd-run --user --unit=nm-i298-<name> --working-directory=<dir> nice -n 10 scripts/lane.sh ...`, NUMBA_NUM_THREADS=1 set in run1.sh.

## Controls so far

- The member reading on #267's D = 4 run (delta = 1e-8, h = 0.01): t_dep 13.61485, r_th 1.00287748, gamma_1 0.04831510 against the printed 13.615, 1.002877, 0.048315: within half a unit of the last digit (`scripts/ctl_member_d4.py`).
- The pair path rerun at D = 4, h = 0.02 here against #267's stored (Mac) run: not bitwise (another machine): t_dep differs by 1.7e-6, r_th by 4e-9 relative, gamma_1 by 2e-10 (`scripts/ctl_pair_d4.py`, `dev/ctl_pair_d4`; declared pass: 1e-4, 1e-6, 1e-6).
- The chain at delta = 1e-8 and 1e-6 is bit-identical to #246's at both D and both h (REP).

## Pilot and pass 1 (development)

- `dev/pilot`: D = 6, h = 0.0025, e = 8, 11 (posts/01_pilot.md). `dev/pass1`: all 48 jobs, 4 lanes, about 50 min. Analysis `dev/analysis_pass1_1.log` (exit 1, 10 of 20 checks fail). Chain 66 to 385 s, 1.2 to 13.1 GB; pair 120 to 600 s, 0.3 GB.
- One OOM event at 14:13 local killed another project's rustc, not mine (posts/02_oom.md). Pass-1 note: posts/03_pass1.md.
- Findings: M single valued and smooth in r_th at departure for the five delta with a defined member (FUNC-a pass; FUNC-b D = 5 residual 3.67e-4 vs bar 3.24e-4 fails, D = 6 4.39e-3 vs 4.73e-3 passes); M/r_th^(n-1) not constant (2.7 %, 41 %: PROP fails); delta = 1e-4 has no stall (t_dep at the floor t = 6.0: SIX fails); two-h agreement of the member fails HST (D = 5: r_th 1.1e-4 to 1.5e-4; D = 6: 1e-3); D = 6, delta = 1e-11 ends with "columns exhausted" at e^{-f} = 3.4e8 with dxp = 14 (SETT-6 fails; needs dxp about 18).

## What pass 2 (the runs of record) still needs

1. Coordinator's ruling on: delta = 1e-7 added so that six delta have a defined member; D = 6, e = 11 with `--dxp=18` (both h; the `job` command needs a `--dxp` option, or pass it through `d56.job_cmd(..., dxp=18.0)`); optionally k = 0 (#246's coarsest h) for the order in h.
2. Planted Tangherlini through the chain at the delta range: `planted` command (PT0, PT1 for the G-like cases and two new wide cases W: D = 5 lam 0.79, kp 1.74; D = 6 lam 1.43, kp 1.45, from the delta = 1e-11 runs; add them to `d56.PLANTED` in `planted_cmd` and pass `cases`), about 4 runs of an hour, one process each.
3. Mutation effects on the development set (the `--mutate=` names are in the driver: rc_fake short_limit rep_shift t_floor h_off g_off e_swap n_exp prop_exp rth_side eps_dep fa_nosign pmem_sign dep_eps mass_exponent tang_kappa; `MUTATIONS` in the driver is empty and is to be filled from those effects, after the dxp change so that the baseline failures match the record).
4. This README rewritten with the declared criteria (bars, the six delta, the checks above, the planted cases and the mutation effects), then "criteria declared" on #298, then pass 2 into `runs/` (same queue format; the runs equal pass 1 bit for bit except the changed ones), `analyze`, the note `notes/wormhole_evolution/settled_mass_delta_d56.md` with output, the closing comment (running removed, issue left open), hc to the coordinator.
