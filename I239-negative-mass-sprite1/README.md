# I239-negative-mass-sprite1: the c = -1.5 floor of #217: design, development probes, runs of record, checks and mutations

Machine: Fly sprite "negative-mass-sprite1" (x86_64, Linux 6.12.119-fly, 8 cores shared), worktree `~/w239` at 229b849 (main), Python 3.14.4, numpy 2.5.4, scipy 1.18.1, numba 0.68.1
(`~/venv`), `nice -n 10`, `OMP_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`, at most 4 processes, `PYTHONDONTWRITEBYTECODE=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/239 (the floor of #217's c = -1.5 black universe). Note: `notes/black_universe/evolve_floor.md`; code `evolve_floor.py`;
output of record `evolve_floor_output.txt` (assembled from `post/` and `runs/`).

Layout
- `DESIGN.md`: the design (hypotheses, controls with mutations, grids, pass rules) as saved before the runs of record. The note's amendments (A1 to A7) are listed in the note, Sec. 1.7.
- `probe/`: development runs before the design: `check.log` (evolve.py check 10 of 10), `mut_vterm_sign.log`, `rep_c-1.5_h0.01/` (the job of #217 rerun with evolve.py unchanged; equal to
  `I217-mac/runs/c-1.5_h0.01` bit for bit), `probe1` to `probe4` (the path Y(t) at the stored A*, the spatial structure, the mode content, the linearity in A).
- `runs/`: runs of record, one `.log` (first line = the command, last line = `rc=`) and `.err` per run, plus `T*.jsonl` (one record per run) and the series directories `T1_bal_h0.01`,
  `T1_bal_h0.005`, `T6_reorder_h0.01` (`points.jsonl`, `summary.json`). `v1/`: the first T2 and T3 runs (one refinement of A_inf), superseded by amendment A3. `T15_prediction.txt` was written before T15.
- `post/`: `check_plain.log`, `mut_*.log` (the seven mutations), `evolve_check.log`, `evolve_mut_vterm_sign.log`, `post.log` (every table and rule; `post rc=1` because four rules are not met, as the note says).
- `scripts/`: `evolve_floor.py` as run, the shell drivers `runs*.sh`, `final_checks.sh`.

Reproduce (from `notes/black_universe`): `python evolve_floor.py check`, `... post --raw=<this folder>`; the runs by the commands on the first lines of `runs/*.log`.
The extraction cache (`FLOOR_CACHE`, `ext_h*.npz`) is rebuilt by the code when absent; the stored jobs of #217 are read from `FLOOR_STORED`.
