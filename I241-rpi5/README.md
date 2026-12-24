# I241-rpi5: the end state on the A > A* side of #217's black universes

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB; one core for this task), negative-mass-rpi5-i241 and -i241-me2.
Issue: https://github.com/nmoinvaz/negative-mass/issues/241
Worktree `~/Source/negative-mass-i241`, branch `wip/i241-endstate`. Python 3.14 (`~/Source/negative-mass-venv314`), numpy 2.5.4, numba 0.68.1,
`nice -n 10`, `OMP_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`.

Design: `notes/black_universe/evolve_endstate.md`. Every evolution result is *numerical evidence*.

## Layout

- `dev/`: development scripts and logs from before the design was posted. **Not of record**: no number in the note or the issue
  rests on them unless the note says so and names it a development run. The column scripts are `dev10_cols.py`,
  `dev16_cols.py` (c = −1), `dev11_look.py`, `dev17.py`; the controls tried are `dev13_planted.py`, `dev14_mut.py`, `dev15_k2.py`.
  Their npz outputs are not kept; the runs of record store theirs.
- `dev/dev19_k0.py` and `dev/dev20_k0_cause.py` (with their `.out`): the failure of the design's K0 and its cause. Cited on the issue.
- `dev/dev21_*` to `dev24_*`: K1 failing bit for bit, its cause (the x- ray ends at 25, #217's at 50), the tested fix, and the size of delta-hat. Cited on the issue.
  The first ran while another job paused it, so its time column is wall time.
- `dev/dev25_gauge.out`: `evolve_endstate.py gauge` (script at 630702c): delta-hat of #217 changes by a coordinate part with h, and the runs
  agree in M(r) on rays of equal min r. `dev26_gauge_pot101.out`: the same with b's potential scaled by 1.01. `dev27_cross.py` to
  `dev30_match.py`: the exploratory scripts behind it. `dev31_report.out`: `report()` on the development cases (h = 0.02, 0.01).
- `logs/controls_a.log`: the first control batch (script f7196c787fae), where P1 failed. `logs/controls_b.log`: K3, P2, P3, P4 with the matching
  rule of amendment 3 (script cd88bf43aeeb, commit 4209a92), where P2 failed. `logs/controls_b_match_x.log`: P4's mutation.
- `dev/dev32_*` to `dev38_*` (with `.out`, script at 4209a92): the causes of the P1 and P2 failures. `dev32` columns of the planted member,
  `dev33` its error by radius, `dev34` which x+ are usable, `dev35` the proposed columns and `pot101` on them, `dev36` h = 0.02 against 0.01
  on the real slices by radius, `dev37` and `dev38` the b = 1.2 columns of P2. Cited on the issue. They import the worktree's script by path.
- `cols/`, `rho/`, `delta/`: cached cases, ingoing-ray offsets and delta-hat of the control runs.
- `dev/dev39_p5diag.py`: #269's data at three h with fourth-order interpolation and no ray matching: the ratio is 4, and linear x+ between
  columns 0.02 apart gives 1.75. `dev40_p5cells.py`: which cells of the finest run have no partner in P5. `dev41_cover.py`: the same count on
  the stored h = 0.02 and 0.01 columns (development runs). Each has its `.out`; they import the worktree's script by path (commit 4afb2db).
- `logs/controls_a4.log`: the nine controls after amendment 4 (script 5423c02b10d2). `logs/controls_a5.log`: the same after amendment 5's
  code, identical details. `logs/controls_p5.log`: P5's first run (an uncommitted script, linear in x+). `controls_p5_cubic.log` and
  `controls_p5_order1.log`: P5 and its mutation with the cubic order check (script of commit 4afb2db).
- `dev/dev42_p5out.py`: P5's compared cells outside the band, all within 0.15 % of min r. `dev43_p5reach.py`: P5's cells without a partner lie
  above the reach of the cubic's lowest column. Both at commit 4afb2db.
- `logs/xinterp.log`: `evolve_endstate.py xinterp` (amendment 6, condition 3; script of commit 7ebecae): M on matched rays linear
  against cubic in x+. The pilot was stopped by its PID for this run, 04:39:47Z to 04:40:44Z on 2026-12-24 (UTC).
- `logs/controls_p5_86.log` and `controls_p5_86_order1.log`: P5 and its mutation under amendment 6 (script of commit bfddd8c). The pilot
  was stopped by its PID for these and for a smoke test of the verdict code: 04:44:11Z to 04:45:54Z, 04:46:36Z to 04:47:03Z and
  04:47:18Z to 04:47:44Z on 2026-12-24 (UTC).
- `logs/controls_v1.log`, `controls_v1_noguard.log` and `controls_v1_unknown_inf.log`: the control on the verdict rules and its two
  mutations (script of commit 163dcd8). `dev/dev44_v1_unfixed.out`: V1 on the rules before commit c806730, failing on two NaN cases.
  `dev/dev45_smoke_inf.py` and `.out`: the verdict code on the development columns after the change to infinite differences; its
  numbers and verdicts equal those before it (the printed #269 min r shows `-` where no beta was fitted). The pilot was stopped by its
  PID for these and the earlier V1 runs: 04:51:10Z to 04:51:11Z, 04:51:20Z to 04:51:22Z, 04:51:47Z to 04:51:49Z, 04:59:47Z, 04:59:50Z
  to 04:59:56Z, 05:00:11Z to 05:01:55Z and 05:02:14Z to 05:02:19Z on 2026-12-24 (UTC).
- `logs/controls_exact_*.log` and `dev/dev46_exact_vs_scan.py` and `.out`: the exact candidate fits (commit 38e1db1): S2, V1, P3 and the
  mutations named by the files, and the scan of commit a078395 against the exact family-b fit on the development columns.
  `controls_exact_p1.log` ran before the last two text edits of that commit (a usage line and one printed message). The pilot was stopped
  by its PID for these runs and their trials, on 2026-12-24 (UTC): 05:18:53Z to 05:18:55Z, 05:19:00Z to 05:19:10Z, 05:19:14Z to
  05:19:30Z, 05:19:33Z to 05:23:55Z, 05:24:41Z to 05:25:13Z, 05:25:19Z to 05:29:29Z, 05:30:19Z to 05:31:47Z, 05:31:59Z to 05:34:19Z,
  05:37:01Z to 05:37:53Z and 05:37:53Z to 05:38:13Z.
- `dev/batch.sh`: after the pilot, runs the pre-run controls, each of their mutations, `planted`, `runs`, `record`, the two later
  mutations and `gauge`, one process at a time, and stops at the first unexpected result. Logs: `logs/final_*.log`, `runs.log`,
  `record.log` (`batch.log` is its timeline). The development cases in `rho/` and `cols/` are reused by `runs`: the code reached from `case()` has not changed since
  the commits that made them.
- `logs/record.log` (with `logs/batch.log`): `evolve_endstate.py record` at script 3a41f16454b7 (commit b66c19a). 13 of 14 checks pass and
  **R1 fails**, so the batch stopped there: the `gauge217` and `Vp_sign` mutations and `gauge` did not run. Coordinator's ruling on
  the issue: R1 stays not met as declared, `record` keeps exit 1, and its verdicts are reported with R1 shown failed (note §10).
- `dev/dev47_r1.py` and `.out`: why R1 fails. Ratios per band, sign changes of the residual, a second march of the three finest
  A - A* = 1e-5 cases with E + (W - S) in place of E + W - S (stored in `dev/dev47_r1/`), and `Vp_sign` on three pairs.
- `dev/dev48_r1.py` and `.out`: the same reorder on the finer run of all six finest pairs, and a preview of one remedy put to the
  coordinator (a band counts only if its finer residual moves by < 10 % under the reorder). Nothing of record changes by it.
- `logs/final_mut_gauge217.log` (R0 fires, exit 1) and `logs/final_gauge.log` (`gauge`, exit 0): the two steps of `dev/batch.sh` after
  `record` that do not depend on R1, run by hand. The `Vp_sign` mutation through `check_R1` has not run, since R1 fails without it.
- `logs/final_reorder.log`: `evolve_endstate.py reorder` (script 65ac975a7339, commit 3eb2314), exit 0, 889 s. Post hoc, gates
  nothing. Its numbers for the six finest pairs equal those of `dev/dev48_r1.out`.
- `graph_endstate.svg`: M against x- on the rays x+ = 40, 80 and 119.5 at A - A* = 1e-4, against the static member.
  `graph_endstate.py` draws it from `cols/`; run it from this folder with the venv's Python. `data_graphs.py` is an unchanged copy of
  the drawing helper it imports.
