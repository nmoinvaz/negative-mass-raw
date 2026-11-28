# I172-mac-review: the coordinator's review of #172 (closure on the conical family's asymptotic series)

Coordinator's Mac, nice 10. Issue: https://github.com/nmoinvaz/negative-mass/issues/172. Under review: branch
`wip/i172-conical-closure` (script a4ee923, note 78b6991), raw `I172-mac` at 57fdc414.

`rerun_no_controls.txt`: `python3 notes/warp/conical_closure.py --no-controls` from the branch, exit 0, 11 of 11 checks in 259 s,
equal to the output of record apart from timings. No independent rederivation here: it needs its own factorization of R₃ into its
null pair, which is filed as #347 (target: the normalization-free product O₊O₋).
