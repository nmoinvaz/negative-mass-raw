# I29-rpi5: raw output of the charged pair's merge-limit derivation (premise check, scaled problem, finite-D comparison)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores), worktree `~/Source/negative-mass-i29` on `wip/i29-merge-limit`,
2026-12-17.
Issue: https://github.com/nmoinvaz/negative-mass/issues/29

Task: derive the leading-order merge limit e* = lim eps2*(D-2)^2 of the symmetric charged wormhole's two real growth
rates. Scripts are in `notes/wormhole_largeD/general/` of that branch and run with
`~/Source/negative-mass-venv314/bin/python`, one at a time, `nice -n 10`, `OMP_NUM_THREADS=1`.

Contents; each log's last line holds its exit code and wall time where the launcher wrote one.

| Files | What |
|---|---|
| `premise_*` | premise check of step 1 (shift probe, series, lower branch at D = 10, D = 4 zero-mode branch) |
| `merge_scaled.log`, `merge_scaled_mutate_*.log`, `master_verify.log` | the scaled problem at large D with e fixed (39 checks), its 8 mutations, the cross-check against the exact master equation |
| `merge_roots_planted.log`, `merge_roots_planted_mutate_notsquared.log` | planted extraction of the merge zero and its mutation |
| `merge_roots_merge.{log,csv}` | the six merge readings, D = 10 to 80 |
| `merge_roots_pairs*.{log,csv}` | real pairs on the scaled branches, D = 10 to 60, e = 0.3 to 0.9 |
| `merge_roots_repeat.{log,csv}` | repeat readings with moved stage-2 points (`--scale2`), D = 20 and 80 |
| `merge_fit.log`, `merge_fit_mutate_{plantE,wrongE}.log` | R2 to R6, the planted check P, the post hoc block, and two mutations |
| `merge_roots_nanprobe.log` | the scipy-warning probe of the D = 60, e = 0.3 pairs scan |
| `*.done` | launcher markers |

