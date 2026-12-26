# I330-rpi5: the floor of p*_h split into the data's and the evolution's rounding

Machine: rpi5-ubuntu (aarch64, 4 cores, 7 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/330

Code: `notes/wormhole_evolution/floor_split.py` of branch `wip/i330-floor-split` (design and criteria in `floor_split.md`);
`extended_bisect.py`, `dn.py`, `threshold.py` unchanged. Python 3.14.10, numpy 2.5.4, numba 0.68.1, scipy 1.18.1.
Records reused from `I227-rpi5` (binary128 and float64 p*_h and their brackets).

- `runs/` bisections and controls, one folder per job
  - `R` reproduction, `controls`, `plant_D4`, `mut_*`
  - `dq_D*`, `qd_D*` the two partial offsets, `rq_D4` diagnostic
  - `u64_s*`, `u128_s*` one-ulp moves of the rounded binary128 data; `v64_s*`, `v128_s*` of the float64 data
- `floor_split_offsets.svg` and `.txt` from `scripts/graph_floor.py`
- `scripts/` queue launcher (`launch_I330.sh`), `graph_floor.py` with `data_graphs.py`
- `lists/`, `done/`, `logs/`, `queue.log` the queue's state
- `commit.txt` the commit each group of runs used
