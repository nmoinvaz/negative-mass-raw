# I431-mac: the mode-removed reading of the D = 5 small-B throat speed, declared (#431)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/431. Stored runs only: `I273-win` (B = 0.01,
0.014, 0.03 at hk 1, 2), `I393-win` (B = 0, 0.01, 0.014 at hk 3), `I392-win` (B = 0 at hk 1, 2), `I255-dh610` (B = 0.04 at hk 1, 2,
δ = 1e-10). Script `notes/wormhole_evolution/throat_drift_modefree.py` (coordinator).

## The reading and the criteria (declared now, before the script is run on stored data; the acceptance is the issue's)

- Each pair mean r(t) (#255's `pair_series`) is fitted on t ∈ [8, 14] by r = a + bτ + cτ² + α·odd(t) (least squares, #393's form);
  α·odd is removed from r over the whole series. The subtracted speed V(B, hk) is #392's `sub_speed` on the mode-removed r_B and r_0
  (B = 0 at the same hk).
- PL: a planted pair mean r = 1 + 2e-5 τ + 3e-7 τ² + 0.5·odd with odd = 1e-9 e^{1.73(τ − 8)} and the same τ(t) as a stored series,
  through the same fit: α and b recovered to 1e-3 relative.
- ORD: the observed order of V over hk 1, 2, 3 in (1.5, 2.5) at B = 0.01 and 0.014 (the B with three h).
- EXP: the exponent of V between adjacent B with error below 0.05:
  - [0.01, 0.014]: the exponent of the Richardson values (second order) from hk 1, 2 and from hk 2, 3; error their difference;
  - [0.014, 0.03] and [0.03, 0.04]: two h only (hk 1, 2); exponent at hk 2, error the difference from hk 1.
- Mutation `no_mode` (α forced to 0, #392's reading): ORD fails at B = 0.01 (#393's unremoved V had no order).
