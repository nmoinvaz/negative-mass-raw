# I375-mac-review: the coordinator's review of #375 (rerun and own radius estimators)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/375. Runs read: `I375-rpi5` (1275d97e).

## The check (declared before it is run)

- `rerun_checks.txt`: `conical_series_radius.py --no-controls --dump=dump` (wip/i375-series-radius b7ff11a) on the Mac; the radius
  section is compared line by line with the output of record (rpi5), timings aside.
- `ind375.py` imports nothing from the repository. It reads the 60 (even: 120) exact coefficients from the Mac's own dump and
  estimates the radius by its own code:
  - g = 2, 4: a least-squares fit of the coefficient ratio a_k/a_{k−1} = −(1/R)(1 − (1 + α)/k + c/k²) over k = 30 … 60, giving R
    and α. Criterion IND-R: R inside the record's L1 range ([0.252, 0.25308] and [0.12527, 0.12534]).
  - every member: the smallest root modulus of the denominator of the [n/n] Padé approximant (mpmath, 60 digits, own call),
    n = 22 … 29, its range over n. Criterion IND-P: the median within 0.02 (the record's tolerance) of the record's R_eta.
- Mutation `drop_last`: a₆₀ set to 0. IND-R fails at g = 2 and 4.
