# I46-rpi5: outcome map of regular-centre normal plus ghost data in 1+1 spherical collapse (#46)

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, shared with choptuik-large-d), at most 3 processes while
choptuik-large-d is idle and 1 otherwise, nice 10, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/46
Python: `~/Source/negative-mass-venv314/bin/python`. Code and design: `notes/ghost_admixture/` of branch
`wip/i46-outcome-map` of this project's repository (design `outcome_map.md`, driver and classifier `omap.py`, solver
`admix.py` unchanged from #45, checks `check_omap.py`).

Written 2026-12-18, before the first run of record. The design is pushed first (its commit hash is in the issue).

## Layout

```
I46-rpi5/
  README.md        this file
  dev/             coarse-dx scans that fixed the grid (none is a run of record), launcher scripts, logs
    B*_dx2e-3.*    scan at dx = 2e-3, B = 0 ... 2, classifier of commit e995482 (readable-snapshot rule)
    v1_nofiller/   first scan at B = 0 ... 1.0 with the classifier before the readable-snapshot rule; superseded
    cfl_probe/     12 points at dx = 2e-3 at CFL 0.15, 0.3, 0.45 (cflprobe.py, cfl_probe_dx2e-3.txt)
```

More folders (controls, pilot, map) are added when they are made; this README is updated with them.
Each jsonl line is one evolution (`cfg`, then `eval` lines). A restart replays finished lines. Memory use is only
reported, nothing is stopped because of it.
