# I116-rpi5: logs, caches and counts of #116's near-axis strips (0 < Re s < 0.01 next to the imaginary axis) on the Taylor crate's complex lane

Machine: rpi5 (rpi5-ubuntu, Raspberry Pi 5, aarch64, 4 cores, 8 GB, shared with choptuik-large-d).

Issue: https://github.com/nmoinvaz/negative-mass/issues/116

## Code and environment

Code: worktree `~/Source/negative-mass-i116` on branch `wip/i116-near-axis` from main 3a0bc2a, pushed by
`git push origin HEAD:refs/heads/wip/i116-near-axis`. The crate is `phase2/nonradial/taylor_polar/` (multishoot 5.0.0 and multidouble 6.1.0
from crates.io), built here with `python taylor_polar.py --complex --build` (feature `complex`, `target/complex`). Python is
`~/Source/negative-mass-venv314/bin/python`. Every crate run of record passes `--features=complex`.

## Plan

1. The crate's checks and controls (`taylor_polar.py --complex`) on aarch64, against `taylor_complex_output.txt` (I188-mac's runs of record).
2. The design of the strips, committed before any run of record.
3. Controls through the strips' code path, then the counts for l = 2 and 3.

The folder is filled as the work goes; the commands of record are the first lines of each log.

## Layout of the runs of record

- `queue_i116_a.txt`, `_b.txt`, `_c.txt`, `_strips.txt`: job lists (`NN|name|title|command`); `runrec.sh` runs one list in order,
  `poolrec.sh` runs a list with several workers (a job is claimed with `mkdir run_NN_name.lock`, done when `run_NN_name.rc` exists).
  `run_NN_*.log/.err/.rc`: the command and output, `time -v`, exit code. `strip_job.sh BOX NPTS [ctl]` runs one strip box's count,
  its dd and Zerilli-start evaluations, and with `ctl` its mutations.
- Jobs 70-85: Mini BS I counts (f64, dd), mirror, mutations, #188's box in the crate. 90-92: #274's comparison with scipy. 95-97: #188's
  three-way comparison. 100-123: the strip boxes. 130-139: the pole count (`zerilli_zeros.py --axis`) per strip, its flat-space control and two
  mutations. 140: secant polish of Mini zeros 5 and 6 on scipy's D.
- `results/` (counts, E and comparison records), `jsonl_rec/` (the crate's evaluations), `c188/` (scipy's count of #188's box).

## Aborted jobs (`dev/aborted_jobs/`)

- `run_130_poles_A2`, `run_131_poles_A3`, `run_132_poles_B2`: exit 1, `FileNotFoundError` writing the cache in `zz/`, which did not exist.
  Rerun after `mkdir zz`.
- `run_0.143347_`: an empty job. The strip queue was edited in place (a line inserted above the worker's position) while a worker was
  reading it, so the worker read a fragment of a line. Nothing ran. Lists are appended to only while workers run.
