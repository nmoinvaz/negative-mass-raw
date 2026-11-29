# I298-mac-review: the coordinator's review of #298 (rerun and independent reading)

Machine: the coordinator's Mac. Issue: https://github.com/nmoinvaz/negative-mass/issues/298. Runs read: `I298-dh610` (6c0b0cd8).

## The check (declared before it is run)

- `rerun_analyze.txt`: `settled_mass_delta_d56.py analyze` (wip/i298-settled-delta-d56 5ddb6d8) on the Mac from `I298-dh610`, against
  the output of record from dh610.
- `ind298.py` imports nothing from the repository. From each stored pair locus (`member/locus.npz`) it pairs the two sides by
  slice, takes the departure at |r_a − r_b| / (r_a + r_b) = 1e-3 (first t ≥ 6, linear in t) and r_th as the pair mean there. From
  each chain (`chain/series.npz`) it takes the plateau as the mean of M over the last 1.0 in x⁺. It then fits its own quadratic
  in r_th^(n−1) over both h. Criteria:
  - READ: t_dep within 2e-3, r_th and M within 2e-6 of the printed table at all 24 (D, h, δ) of record;
  - the FUNC-b verdicts (D = 5 beyond the bar, D = 6 within) reproduced by the own fit, reported with the residuals.
- Mutation `eps10` (|odd| divided by 10, so the departure is read at 1e-2): READ fails everywhere.
