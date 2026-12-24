# I276-negative-mass-sprite1: logs of record for the horizon law of δr at the extremal Simpson–Visser black bounce (a = 2M)

Machine: Fly sprite `sprite1` (Linux 6.12, 8 cores, slow), run for the negative-mass coordinator. At most 4 processes, `nice -n 10`,
`OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, `~/venv/bin/python` (numpy, scipy, sympy, mpmath, numba 0.68).
Issue: https://github.com/nmoinvaz/negative-mass/issues/276

Code: `notes/black_universe/extremal_horizon.py` of the worktree `~/w276` (negative-mass main at 4fb06c1 plus the files of this task).
The design (cases, controls, pass rules, mutations with predicted effects) is the opening section of `notes/black_universe/extremal_horizon.md`; a
copy saved at the moment it was written is `DESIGN.md` of the report folder (written 2026-12-24 04:45 UTC, before any run of record).

Contents (every log is the stdout and stderr of one command; exit codes in `exit_codes.txt`; the driver is `run_records.sh`, at most 4 jobs at a time; `code_sha256.txt` is the hash of `extremal_horizon.py` taken before the runs):

| file | command |
|---|---|
| `derive.log` | `extremal_horizon.py derive` |
| `check.log` | `extremal_horizon.py check` |
| `table.log` | `extremal_horizon.py table` |
| `long.log` | `extremal_horizon.py long` |
| `time.log` | `extremal_horizon.py time` |
| `mut_<name>.log` | `extremal_horizon.py derive --mutate=<name>` (D-series) or `check --mutate=<name>` (N-series) |
| `dev/` | development runs (before the runs of record), kept for the record |
| `mutations.log` | `extremal_horizon.py mutations <this folder>` (exit 0): fired sets against the declared ones |
| `DESIGN.md` | the design as saved 04:45 UTC |

The session was cut off at about 05:17 UTC; the runs it lost are listed in amendment 9 of the note and were rerun. `dev/` holds development logs, including those of the lost runs' reruns.

`mac_review/`: the coordinator's rerun on the Mac (`check`, 9 of 9, and `check --mutate=k_cross`, exit 1); see `notes/black_universe/extremal_horizon.md`, Coordinator's review.
