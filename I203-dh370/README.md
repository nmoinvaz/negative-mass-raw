# I203-dh370: the 126 kappa-curve ends of #183, classified by #185's desingularized flow and continued below the curve

Machine dh370-fedora (12 cores, 31 GB, shared with other projects' jobs). Issue
https://github.com/nmoinvaz/negative-mass/issues/203. Worktree `~/Source/negative-mass-i203`, branch
`wip/i203-kappa-ends`. The design, criteria, controls and mutations are section 12 of `notes/warp/conical_offgrid.md` at
commit f7f0ebb of that branch, written before the run of record; the amendments (0d90987, d758caf) and the module of the run (`notes/warp/conical_kappa_ends.py` at 3215a33) are on the same branch.
Everything numerical is **numerical evidence**; no enclosure is computed.

## The question

#183's scan ended 126 points at the curve kappa = F^2 - eta^2 - 1 = 0 (kind `a3->0`). For each: is it a crossing of the
curve (y_inf = lim (F' - eta/(2F)) nonzero, y_inf/(c sqrt(kappa_z)) within 2e-3 of 1, F'' within 1e-3 of -c eta/sqrt(kappa_z))
or another kind of end (then y_inf = 0 and the C1 rule of the issue applies)? For each crossing, where does the solution
continued below the curve end: `F->0`, `fold`, another `a3->0`, `floor`, or a regular crossing of eta = 0?

## What is run

- Records: `I183-rpi5/dump_run_03a/offgrid_*.jsonl` with arguments `scan --prec dd --mode conserve`, kind `a3->0`: 126 records
  (committed as `notes/warp/conical_kappa_ends_records.json`).
- Per record: offgrid walk (double-double) to eta* + 1e-4 max(1, eta*); the flow of `conical_eta0.py` at 50 digits, RK4,
  h = 0.02 and 0.01; the rule of 12.1 (criteria sign, ratio 2e-3, F2 1e-3, step 1e-6, N 1e-30, gate 1e-8, y0 1e-2);
  for each crossing the continuation (Dormand-Prince 5(4), rtol 1e-12 and 1e-14, nearest root of N to the extrapolated F'') with the
  end labels of 12.1, and the crate's `walkstate` as the independent check of an `a3->0` end.
- Controls first (`--controls`, a1 ... d6), then the six mutations on their targets (12.2). A control that fails unmutated stops the work.

## Files (written as the work goes)

- `controls_f7f0ebb.log`, `controls_0d90987.log`, `controls.log`: the controls on the module at f7f0ebb, at 0d90987 and at 3215a33 (the run of record); `mutations.log`: each mutation's output.
- `pilot.log`, `rows_pilot.jsonl`: the pilot record (1.5, 1e4) and its cost projection.
- `rows_a_attempt1.jsonl`, `run_a_attempt1.log`: the first attempt's rows (the pilot and four more), stopped after the crate check failed on (1.5, 3e4) (the cause is in section 12.4 of the note).
- `rows_a_nostate.jsonl`, `run_a_nostate.log`: the 14 rows of a run on d758caf that I stopped and restarted on 3215a33, so that the rows carry the crate check's start states.
- `rows_a.jsonl`, `run_a.log` (records 0 to 62) and `rows_b.jsonl`, `run_b.log` (records 63 to 125): the run of record on 3215a33, one line per record, written as it finishes (classification, y_inf, the numbers of the rule, the continuation at both tolerances, the crate start states and the crate's end).
- `rtol_disagreements.md`: the 37 records on which the two DP5 tolerances (1e-12, 1e-14) end differently, with the end of each.
- `rtolcheck/`, `rtolscan/`, `rtolwindow/`: the diagnostic of the 37 (`notes/warp/conical_kappa_ends_rtolcheck.py`, `..._window.py`): full continuations at other tolerances, digits and step caps (one `FI_C_RTOL_DPS[_capX].txt` per run, with the root rank of the followed root and its captures at 100 ... 3e5 d0), the rtol 1e-12 reruns of 32 of them, and the per-step root windows near the crossing.
- `rtol_compare.md`: the ends of every `rtolcheck/` run per record, grouped by agreement within 1e-9; `branch_check.md`: F'' at the crate check's 100 d0 start against the crossing's own prediction for the 123 rows that store one, and the first change of root rank of every `rtolscan/` and `rtolcheck/` run (`conical_kappa_ends_branch.py`).
- `diagq*.log`: the queues that ran the diagnostic.
- `controls_followers.log`, `mutations_followers.log`: the controls (a1 ... e3) and the nine mutations on the rank-continuity follower (12.6, 12.7).
- `rtolcheck/*_1e-18_60_cap0.0002.*`: the B references at 1e-18, 60 digits, cap 2e-4 for (1.5, 1e4), (16, 1e6) and (64, 1e6); the other three are in the same folder at their own tolerances.
- `rows_amended_pilot_8083a22.jsonl`, `run_amended_pilot_8083a22.log`: the amended follower on (16, 1e6) at 8083a22 (the pilot; its first crossing is the start state's sign change, ignored from d1bb5e9 on).
- `rows_amended_six.jsonl`, `run_amended_six.log`: the amended follower on the six records at d1bb5e9, both tolerances, written as each record finishes.
- `bar.md`: the six's bar tables (12.6) and the 20 records drawn for the 1e-14 subset (b) of 12.8, `random.Random(203)`, drawn before any run on them.
- `controls_06ac388.log`: the controls (a1 ... e3) on the frozen module of 06ac388 (12.8), which the 126 run on.
- `order_step1.log`: step 1 of `conical_kappa_ends_order.py` (the crate's first step at 100 d0 of the hardest record, orders 30 down to 6): the order k of the second amendment.
- `rows_p12.jsonl`, `run_p12.log`: the 126 records at rtol 1e-12 on the amended follower (`conical_kappa_ends.py --run --follower=rank --rtols=1e-12`, frozen copy of 06ac388), one row and one log line per record, written as they finish.
- `projection_p12.py`, `projection_29.txt`: the projection of that pass at 29 of 126 records (time per record, projected end).
- `mirror_pairs.md`: the F_inf = 2 records against the F_inf = -2 records at -C (`conical_kappa_ends_rtolcheck.py --mirror rows_p12.jsonl`, commit 78041fa).
- `order_step23.log`, `order_full.log`, `order_output_094d1af.txt`: the crate check at order 17 (`conical_kappa_ends_order.py`, 094d1af): steps 2 and 3, the whole run, and its output.
- `eqcoeff.log`, `eqcoeff_output_094d1af.txt`: `conical_kappa_ends_eqcoeff.py` at 094d1af, what the crate's `eq-coeff` mutation does to the end check.
- `rows_p14.jsonl`, `run_p14.log`: the rtol 1e-14 pass to the first crossing (`--follower=rank --rtols=1e-14 --stop-cross`, frozen copy of 06ac388), one row and one log line per record: batch 1 (b), batch 2 (a) less (b), the six and F_inf = 2, batch 3 F_inf = 2.
- `projection_p14.py`, `projection_p14.txt`: its subset (119 records) and projected cost.
- `cal_stopcross.log`, `rows_cal_stopcross.jsonl`: `--stop-cross` at rtol 1e-12 on (1.5, 3e4) and (4, 3e4), against the full runs of `rows_p12.jsonl`: the share of the steps before the first crossing.
- `first_cross_batch1.md`: batch 1's 20 records, the first crossing of kappa = 0 at rtol 1e-12 (`rows_p12.jsonl`) against rtol 1e-14 (`rows_p14.jsonl`) and the bar 1e-9 of the 1e-12 distance (`conical_kappa_ends_rtolcheck.py --first-cross rows_p12.jsonl,rows_p14.jsonl`, commit 7c3096e; `--mutate=shift` gives 20 misses).
- `first_cross_batches12.md`: the same for the 111 records of batches 1 and 2 (`conical_kappa_ends_rtolcheck.py --first-cross rows_p12.jsonl,rows_p14.jsonl`, commit 7c3096e; `--mutate=shift` gives 111 misses).
- `first_cross_all.md`: all 125 records with both tolerances: the 119 of `rows_p14.jsonl` and the six of `rows_amended_six.jsonl` (`conical_kappa_ends_rtolcheck.py --first-cross rows_p12.jsonl,rows_p14.jsonl,rows_amended_six.jsonl`, commit 7c3096e; `--mutate=shift` gives 125 misses).
- `mirror_pairs_p14.md`: the F_inf = 2 records against F_inf = -2 at -C at rtol 1e-14, to the first crossing (`conical_kappa_ends_rtolcheck.py --mirror rows_p14.jsonl,rows_amended_six.jsonl 1e-14`, commit 66f7be1; `--mutate=mirror` and `--mutate=count` give 9 and 8 misses). The pair at C = 3e4 compares the first crossing and the row values only, since the six's run goes to the end.
- `identity_six.md`: the six records' runs at rtol 1e-12 in `rows_p12.jsonl` against `rows_amended_six.jsonl` (d1bb5e9) (`conical_kappa_ends_rtolcheck.py --identity rows_p12.jsonl rows_amended_six.jsonl`, commit 7c3096e; `--mutate=identity` gives 6 misses).
- `progress.log`: cpu, memory and counts at each hourly post.
- `table.md`: the output of `conical_kappa_ends.py --table-amended=rows_a.jsonl,rows_b.jsonl --rows12=rows_p12.jsonl --rows14=rows_p14.jsonl,rows_amended_six.jsonl --order-output=conical_kappa_ends_order_output.txt` (commit 62fe4da7), the same as `notes/warp/conical_kappa_ends_output.txt` on the branch: part I the run of record as run (all 126, the ten of #207, the counts), part II the second label set (first crossing of kappa = 0, 12.8), the mirror pairs counted once.
- `default_order.log`, `default_order_conical_global.log`, `default_order_ctl/`, `default_order_ind183.log`, `controls_final.log`: the default-order outputs of the crate after the `--order` option (`conical_global.py --nobuild`, `ind183.py --wt=<worktree>`, and `conical_kappa_ends.py --controls` on the final module), run detached as `nm-i203-dflt` at nice 19 on 2026-12-27.
- `mutations_final.log`: `conical_kappa_ends.py --mutations` on the final module (62fe4da7), run detached as `nm-i203-mut`: each of the nine mutations fires on its target, exit 0.

## Resources

`nice -n 19`, `OMP_NUM_THREADS=1`, `RAYON_NUM_THREADS=1`, one or two processes (two while the 1-minute load is below 11), detached
with `systemd-run --user --unit=nm-i203-...` so a session restart does not end them. Memory is only reported, nothing stops on it.
