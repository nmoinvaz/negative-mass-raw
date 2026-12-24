# I293-negative-mass-sprite2: the 30 Z boxes of #126's list recounted with the crate's `zserve` (f64 complex lane)

Machine: a Fly sprite (x86_64, 8 cores, 16 GB), shared; every run `nice -n 10`, `OMP_NUM_THREADS=1`, at most two processes.

Issue: https://github.com/nmoinvaz/negative-mass/issues/293

## Code

Worktree `~/w293` of nmoinvaz/negative-mass at 923b8f4 plus uncommitted changes (`tree.txt`: status, diffstat, sha256 of the binary, the driver and
`zserve.rs`): `phase2/nonradial/taylor_polar/src/zserve.rs` (new), `main.rs` and `polar.rs` (a module line, two dispatch lines, two `pub`),
`phase2/nonradial/recount_i293.py` (new), the section "#293: the Z boxes recounted" of `taylor_polar.md`. Build:
`cargo build --release --locked -j 2 --features complex --target-dir target/complex` in `phase2/nonradial/taylor_polar`.
Python `~/venv/bin/python` (numpy, scipy), `PYTHONDONTWRITEBYTECODE=1`.

## Inputs (read only)

`~/raw293/r` = a copy of negative-mass-raw: `I126-rpi5/jobs.txt` (lines 32 to 61: the 30 boxes), `I126-rpi5/z_<box>.log` and
`I126-rpi5/cache/zerilli_zeros_cache_<tag>.pkl`; `stars.json` here is `I274-mac/stars.json` unchanged (the crate's star for each (omega, eps)
and r_m).

## Files

- `DESIGN.md`: the design, saved before the first run of record (its first line has the time; `run_01_record.log` starts later).
- `run_i293.sh A` and `run_i293.sh B`: the runs of record (lane A: records, flat, the counter's controls, `rz_scale`, the flat controls; lane B: the
  crate's controls). `run_NN_<name>.log` and `.rc`: output and exit status of each step. Controls must exit 1 (a targeted check fails), the
  record and flat runs 0.
- `results/record/<box>.json`, `results/flat/<box>.json`, `results/<control>/<box>.json`: one file per box and run (a rerun keeps them).
- `jsonl_rec/`: every crate evaluation of the records and flat runs (`<box>.jsonl`, `<box>_flat.jsonl`; one line per s, the crate's own
  output); `jsonl_rec/<control>/` the mutated crate's.
- `results_dev/`, `jsonl_dev/`: development runs (the five-box and 30-box runs before the design); not runs of record.
- `dev/`: development scripts and logs.
- `i293_recount_output.txt` (in the repository, `phase2/nonradial/`): `python recount_i293.py --collect`.
- `tree.txt` (at the runs of record) and `tree_final.txt` (at the end): status, HEAD (923b8f4) and sha256 of the binary, the driver, `zserve.rs`. The driver changed after
  the records: the controls `mext_shift` and `real_flip`, the mode `--dd` and their collector rows (the counting path is unchanged). `code/` holds the final `recount_i293.py`,
  `zserve.rs` and the diff of `main.rs` and `polar.rs`.
- `run_05_ctl_*`: `mext_shift`, `real_flip` (run after the records). `run_06_collect_missing`: the collector on a copy with a record and a control file removed, exit 1.
  `run_07_dd`: `--dd`, the dd lane at eight stored points per box.

`mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: the record, `--flat` and `--mutate=zksign`, 30 of 30); see `phase2/nonradial/taylor_polar.md`, Coordinator's review (#293).
