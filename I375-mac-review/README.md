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

## Result (2026-11-29)

- `rerun_checks.txt`: 8 of 8 checks pass. The radius section equals the record's line for line, timings aside. The planted sections
  differ only in rounding-level digits (spreads 1e-14, integration 3.13e-13 against 3.16e-13).
- `ind375_run1.txt`: **IND-R passes** at g = 2 and 4: own ratio fit R = 0.25231 and 0.12530, α = +0.515 and +0.500, equal to the
  record's L1 to the printed digits. **IND-P fails at g = 3/4** (median 0.63161 against 0.68724) and passes at the other seven.
  The failure is my estimator's: the smallest pole at each n includes spurious pole-zero pairs (the n ranges reach 0.017 to 0.51),
  while #375's L2 takes a pole stable across n.
- Post hoc, after run 1 (`ind375_posthoc.py`, `ind375_posthoc.txt`): with poles within 1e-8 of a numerator zero dropped, all eight
  medians lie within 0.02 of the record (g = 3/4: 0.68569 [0.68269, 0.69563]; even: 0.92816).
- `ind375_mut_drop_last.txt`: the mutation fires (IND-R fails at g = 2 and 4).
