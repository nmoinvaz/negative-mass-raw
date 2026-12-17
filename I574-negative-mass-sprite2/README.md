# I574-negative-mass-sprite2: raw output of the independent review of #109's overlap lower bound

Machine: sprite2 (Fly sprite, Linux 6.12, 8 cores, run with `nice -n 10`, one process at a time).
Issue: https://github.com/nmoinvaz/negative-mass/issues/574

Files:
- `review_overlap109_output.txt`: full output of `python3 -I review_overlap109.py` (all parts, exit 0).
- `review_overlap109_mutations_output.txt`: output of `python3 -I review_overlap109.py --run-mutations`.
- `my_derivation_before_reading_note.md`: the reviewer's own derivation of the Riccati comparison and of
  psi_max^2 >= 1/(x_e + 1/(2w)), written before `overlap109.md` or any `overlap109*` file was opened.
- `K_grid_sensitivity_output.txt`: K(6) against the grid ratio of the staircase.

The scripts are `phase2/ill_posed/review_overlap109.py` and its `_output.txt` in the repository checkout.
