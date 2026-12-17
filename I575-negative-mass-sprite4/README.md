# I575-negative-mass-sprite4: raw output of the #575 runs (overlap bound for x1 < x_neg(l))

Machine: negative-mass-sprite4 (a Fly sprite, 8 cores, nice -n 10, at most 4 processes).
Issue: https://github.com/nmoinvaz/negative-mass/issues/575

Holds the stdout of `phase2/ill_posed/overlap575.py` (full run and one run per mutation), the logs of exploratory
prototypes, and the mutation-driver log. The scripts live in the negative-mass repository (worktree `~/w575`).

Files:
- `overlap575_output_final.txt`: stdout of the final unmutated run (22/22 checks, exit 0), same as `phase2/ill_posed/overlap575_output.txt`.
- `run1_first_full_run_3_failures.txt`: the first full run (17/20): PL0 tightness at 3 y_0, R1 tolerance, R3 at l = 5 (see overlap575.md §5).
- `mut/mutate_<name>.txt`, `mut/mutate_<name>.exit`: one run per mutation of the final script; every exit is 1.
- `final_run.exit`: exit code of the final run (0).
