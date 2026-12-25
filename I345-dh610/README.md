# I345-dh610: the continuation of the conical ODE below its crossing of F² = η² + 1 (plants, three crossing states, Taylor-walk reference)

Machine: dh610-fedora (Fedora 45, Linux 7.3.3, Intel i7-12700, 20 threads), shared with choptuik-large-d and other projects.
Every run is one process at `nice -n 19`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/345
Worktree: `~/Source/negative-mass-i345`, branch `wip/i345-conical-below` (base main 3a6fc452). Python
`~/Source/negative-mass-venv314/bin/python` (3.14.10, mpmath 1.3.0, sympy 1.14.0, numpy 2.5.4); rustc/cargo 1.100.1 for the
crate `notes/warp/conical_global` (#167) that gives the crossing states.

This folder holds the per-run logs and outputs of `notes/warp/conical_below.py`. What the runs compute and the criteria they are
held to are fixed in the opening section of `notes/warp/conical_below.md` (design), committed and pushed before the first run
of record. The script's stdout is committed beside the note as `conical_below_output.txt`.

Contents are added below as the runs finish.

- `plants.sh`, `plants/`: the plants of record (P1, P2n and P2c at eps = 1e-2 and 1e-3, all five computations), run from commit
  4c6595bb of `wip/i345-conical-below` from `notes/warp` (`P1.txt`, `P2.txt` are the stdout; one JSON per case and method).
  P1 9 of 9 and P2 30 of 30 checks pass (P1 in 89 s, P2 in 3107 s, one process, load 27 to 33).
- `controls.sh`, `controls/`: the mutation controls, run from commit 73265406 (adds the `rank-A` mutation, which 4c6595bb lacked).
