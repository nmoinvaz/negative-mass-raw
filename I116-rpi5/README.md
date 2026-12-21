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
