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

## Result (2026-11-29)

- `rerun_analyze.txt`: identical to dh610's output of record except the header (machine, paths, load) and the run time; rc 1 with the
  same 7 gating and 2 post hoc failures. The reading reproduces across machines (dh610 → Mac) to every printed digit.
- `ind298_run1.txt`: **READ fails at 21 of 24 as declared, by my definition of r_th, not by the data.** t_dep agrees to the printed
  0.001 at all 24, and the plateau M to ≤ 5e-7, which is the table's printed rounding. r_th differs by 1.3e-6 to 1.7e-4. #298's r_th is
  #266's reader, the static member fitted to the departure profile (the table's "fit rms" column, 2.7e-3 to 7.8e-2), not the locus
  pair mean that I read. My bar assumed the wrong definition.
- With my own r_th, the verdicts of FUNC-b stand: D = 5 max residual 4.42e-4 against the bar 3.24e-4 (record 4.45e-4, beyond); D = 6
  4.61e-3 against 4.73e-3 (record 4.64e-3, within, a 2.7 % margin). M / r_th^(n−1) spreads 3.0 % and 41 % (PROP fails at both D).
- `ind298_mut_eps10.txt`: the mutation fires (READ fails at every point).
