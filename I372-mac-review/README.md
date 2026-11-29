# I372-mac-review: the coordinator's rerun of #372 on a second machine

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/372. Runs read: `I372-rpi5` (589b04cc).

- `rerun_checks.txt`: `conical_actual_ind.py --no-controls` at wip/i372-conical-actual 1d0dd26, no series cache (the K = 13 series
  recomputed on the Mac): 25 of 25 checks pass apart from the declared `actual_k8`. The check lines equal rpi5's output of record
  (timings aside).
- #372 is itself the independent check of #172's step: its integrator, F‴ step and N are its own. The comparison with #172's printed
  table (76 of 76 numbers) is between two codes that share only #159's series, #347's pair code and the metric.
