# I203-dh370: the 126 kappa-curve ends of #183, classified by #185's desingularized flow and continued below the curve

Machine dh370-fedora (12 cores, 31 GB, shared with other projects' jobs). Issue
https://github.com/nmoinvaz/negative-mass/issues/203. Worktree `~/Source/negative-mass-i203`, branch
`wip/i203-kappa-ends`. The design, criteria, controls and mutations are section 12 of `notes/warp/conical_offgrid.md` at
commit f7f0ebb of that branch (code `notes/warp/conical_kappa_ends.py` at 6ced21b), written before the run of record.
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

- `controls.log`, `mutations.log`: the controls and each mutation's output.
- `rows_*.jsonl`: one line per record, written as it finishes (classification, y_inf, the numbers of the rule, the continuation and its checks).
- `pilot.log`, `progress.log`: the pilot record and its cost projection; the hourly posts' cpu and memory.
- `table.md`: the tables of `--table` (all 126, the ten of #207, the counts).

## Resources

`nice -n 19`, `OMP_NUM_THREADS=1`, `RAYON_NUM_THREADS=1`, one or two processes (two while the 1-minute load is below 11), detached
with `systemd-run --user --unit=nm-i203-...` so a session restart does not end them. Memory is only reported, nothing stops on it.
