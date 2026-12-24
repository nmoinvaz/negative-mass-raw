# I353-dh170: replay of convergence.py with tagged variants and one printed D per variant (l = 2, 4, 5, 6)

Machine: dh170-fedora (Linux, shared with choptuik-large-d and other projects), session `negative-mass-dh170-i353-me2`.

Issue: https://github.com/nmoinvaz/negative-mass/issues/353

Status: done 2026-12-24. The design and the results are §9 of `phase2/nonradial/RESULTS.md` on
`wip/i353-convergence-tags` (design a571bebe, code 652b24b6, outputs and results 13c91914).

## Code and environment

Code: worktree `~/Source/negative-mass-i353`, branch `wip/i353-convergence-tags`, started at origin/main 3a6fc452,
`phase2/nonradial/convergence.py`. Python 3.14.10, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0
(`~/Source/negative-mass-venv314`). `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `nice -n 19`, at most 2 processes.

## Files

- `old/`: `convergence.py` and the four outputs as they are on origin/main 3a6fc452 (`git show`), the baseline of the
  comparison.
- `check_i353.py`: reads the stored partial files by itself (it shares nothing with `convergence.py` but the spread's
  definition and the number formats). `predict` prints the old and new spread per row from the stored D; `check`
  compares the new outputs with `old/`, the prediction and the partial files; `--mutate=sign|spread|block` breaks one
  input of the check.
- `predict_spread_output.txt`: output of `check_i353.py predict`, the prediction written before the run.
- `records_status_output.txt`: output of `check_i353.py records`, the results and tasks left of each stored record before
  the run.
- `rm_probe.py`, `rm_probe_output.txt`: the r_m of the five variants (the star build and `PolarProblem`, no
  evaluation), which fixed `RM_TOL = 0.01` before the run.
- `records/`: the four records the new outputs were printed from, `convergence_l{2,4,5,6}_w0.7603.partial.csv`. l = 4, 5, 6
  are the stored files unchanged (sha256 below). l = 2 is the stored `ctl_nocap` file (12 results) with the 36 results of
  the evaluation appended (48 results).
- `g0/`: control G0, the old `convergence.py` on copies of the records, `old_code_replay_l{2,4,5,6}_{stdout,exit}.txt`.
  l = 4, 5, 6 stdout equals `old/convergence_l{4,5,6}_output.txt` byte for byte.
- `runs/`: the new code, one `<name>_{stdout,stderr,exit}.txt` per run, on read-only copies of the records. The exit file's
  first line is the name, `l`, flags and the exit code; its second line is 1 when the copy's sha256 equals its source's
  after the run. Names: `g1_*` replays of complete records (exit 0), `g2_*` replays of incomplete ones (exit 2),
  `m1_notag_l5` the `--mutate=notag` control (exit 1), `eval_l2_fresh_*` the one evaluation, `NPROC=2`, l = 2, γ = 0.03,
  0.3, 1, 3, 10, 137 (36 tasks, 21:04:05 to 21:09:44 UTC, exit 0; run with the code at f72b8757, whose D block was not
  indented, so its stdout differs from `g1_l2_stdout.txt` by that indent only). Every other run is of the code at
  652b24b6. `g1_l2` is the replay of the 48-result `records/` l = 2 file, which printed `convergence_l2_output.txt`.
  Scratch paths in stderr are written `<scratch>`.
- `check_output.txt`: `check_i353.py check`, 40 of 40 pass. `check_mutate_{sign,spread,block}_output.txt`: the three
  mutations, exit 1 each.
- `readers_check.py`, `readers_check_output.txt`: `taylor_polar.py`'s `stored_rows` and `stored_block` and `l456_graph.py`'s
  `conv` give equal results on the old outputs (`old/`) and the new ones. The first block format (8c8f645f, unindented)
  made `stored_rows` raise `ValueError`; that is why the block is indented.
- `spread_table.py`, `spread_table_output.txt`: old and tagged spread of the 41 rows, from `records/`.

## Inputs (sha256)

| record | file in negative-mass-raw | sha256 |
|---|---|---|
| l = 4 (complete, 66 results) | `I4-win/convergence_l4_w0.7603.partial.csv` | `a57cc00289c7b6ee72f054a076f6bbb938de8b0a0b1ae8756216238c87a421c0` |
| l = 5 (complete, 66) | `I114-win/convergence_l5_w0.7603.partial.csv` | `ebd43bcab35366bf54a8b02d112e5c83974b013bdbbb53fc07b2af7315fff4ff` |
| l = 6 (complete, 66) | `I114-win/convergence_l6_w0.7603.partial.csv` | `e10e32600d198bc299c3f652da4081435c430dd94d575b2ebbf5086b7d2f8311` |
| l = 2 (γ = 0.001 and 40 only, 12 results) | `I114-win/ctl_nocap/convergence_l2_w0.7603.partial.csv` | `0f30ef36f16371d59a36588c61afea3565c73bbcf6f3cdacb7713d1e694dd5cb` |
| l = 5, 65 results (guard demo) | `I4-win/convergence_l5_w0.7603.partial.csv` | `0b880efeeba0f04c176a5b7d5f2bc43b8148bfdbb0d12eea10b7d94850ef2f40` |
| l = 6, 65 results (guard demo) | `I4-win/convergence_l6_w0.7603.partial.csv` | `1520dda4ad6a6580953dbadcfd939bc3c5eaf7f6e1b7583fccafa7b1342e6153` |
| l = 5 regen, 65 results (guard demo) | `I114-win/regen5/convergence_l5_w0.7603.partial.csv` | `ada533c151af6a3bdd1c53f3efe7f444a685066668b898ba54ca90c16b9fe04c` |
| l = 6 regen, 65 results (guard demo) | `I114-win/regen6/convergence_l6_w0.7603.partial.csv` | `9f9a6d79d3af3339430bc68e7a475de94a3b2715ed896359e4f5ffdd13da90c0` |
| l = 2 ctl_cap, 6 results (guard demo) | `I114-win/ctl_cap/convergence_l2_w0.7603.partial.csv` | `6bd194dec0adb67b9c2fdc0600c7c16800462b557cbde225e48bc1aab0a17d5a` |

## Commands

From `phase2/nonradial` of the worktree, each record copied to a scratch `PARTIAL_DIR` (read-only for `--replay`), with
`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 python -I`: `convergence.py <l> --replay` with
`GAMS=0.001,0.03,0.3,1,3,10,40,137,300,1000,<top>` (top = 3000, 6000, 12000 for l = 4, 5, 6) and, at l = 2,
`GAMS=0.001,0.03,0.3,1,3,10,40,137 NPROC=2 convergence.py 2` without `--replay`. `old/convergence.py` ran from a scratch
copy of `phase2/nonradial` and `phase2/boson_star.py`.
