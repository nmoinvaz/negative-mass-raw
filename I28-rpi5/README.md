# I28-rpi5: reruns of the wip/wormhole-general scripts and the left-out mac logs

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores), worktree `~/Source/negative-mass-i28` on `wip/i28-wormhole-general`,
2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/28

Task: write up the asymmetric and charged wormholes of `origin/wip/wormhole-general` (head be0c147) as
`notes/wormhole_largeD/general/RESULTS.md` on a fresh branch from main. Scripts run with
`~/Source/negative-mass-venv314/bin/python`, one at a time, `nice -n 10`, `OMP_NUM_THREADS=1`.

Contents:
- `rerun/`: the output of each rerun (`<name>.out`, with its exit code and wall time on the last line; `*.rc` the exit
  code of the job). The comparison with the committed logs is `rerun_compare.log` in the repository
  (`notes/wormhole_largeD/general/`), made by `rerun_compare.sh` with `compare_logs.py` (copy here).
- `csv/`: the csv files the reruns wrote (charged scans, clouds, roots, complex continuations, start pairs).
- `leftout/`: the wip/wormhole-mac logs that are not imported, with their blob ids (`leftout_blobs.txt`; old-form
  D = 12, 16, 20 roots that were noise).
- `jobs_a.txt` to `jobs_d.txt`, `run_jobs.sh`, `queue.log`: the job lists, the load-gated launcher and its log.
- `committed_logs/`: copies of the logs this task committed in `notes/wormhole_largeD/general/` (branch
  `wip/i28-wormhole-general`, ce5d549), including `rerun_compare.log`, `rerun_times.log` and `mutations.log`.
- `rerun_compare.sh`, `rerun_times.py`, `mutations.sh`, `check_results.py`: copies of the scripts (the committed ones are
  the record).
- `mutations.log`: the output of `mutations.sh` (every control and `--mutate=` flag, expected and observed exit codes).
- `closing_comment.md`: the closing comment posted on the issue.

Result: see `notes/wormhole_largeD/general/RESULTS.md` on branch `wip/i28-wormhole-general`.
