# I570-negative-mass-sprite1: logs of the independent review of #569's energy theorems

Machine: Fly sprite `sprite1` (Linux 6.12, slow, `nice -n 10`, `~/venv/bin/python`).  Issue: https://github.com/nmoinvaz/negative-mass/issues/570

Holds:
- `logs/`: stdout of `energy569_identity.py --cache=/tmp` and `energy569_toy.py`, nominal and with every listed `--mutate=`,
  and `logs/exitcodes.txt` with each exit code and run time.  `runall.sh` is the driver.
- `review_energy569_check.py` and `review_energy569_check_output.txt`: the reviewer's own closed-form check (nominal, five
  mutations, `--probe`), copies of the files in `phase2/nonradial` of the worktree.
- `energy569_rows.pkl`, `energy569_toy_current.pkl`: the symbolic caches the scripts wrote to /tmp.
The papers read (FS1978a, KM2014, with extracted text) are in `~/out570/papers/`, not in this folder.
`energy569_star_mirror.py` was not run (no access to the snapshots from `I560-rpi5`).
