- **A2** (written **after** the sweep of record, run_06, and before the diagnostics; not part of A1 to A3 and not able to
  change their verdicts). The sweep of record broke the rule in two gated cells (W2d f64 j4, E1 f64 j4); the stress columns
  never reached a cell where the locator stops resolving a weak series (1% noise still resolves). To say whether the two
  cells are a rate or a fluke of 100 seeds, and where resolution ends, two diagnostics, both printed in the same `CELL` form
  and not gated by the verdict:
  - **D1** more seeds: seeds 101 ... 1100 (1000, disjoint from the record's) in the f64 and double-double lanes for every
    series and every column; and in quad-double the column a only (the noise is linear in delta there and the seed that is
    wrong in one column is wrong in all, see the table of wrong seeds), so one column and 1000 seeds fit the cost.
    `LOCATE_ROUNDING_SEEDS=101..1100`. The rate rule is applied to the 1000 as it is to 100 (100 wrong <= resolved).
  - **D2** the amplitudes past the stress columns, delta = 3e-2, 1e-1, 3e-1, 1 in every lane, 100 seeds, all series:
    `LOCATE_ROUNDING_EXTRA=1`, columns `x3e-2`, `x1e-1`, `x3e-1`, `x1e0`.
  The code changes for them (the two environment variables) leave the cells of the record unchanged; the first diagnostic
  re-runs W2d f64 and E1 f64 on seeds 1 ... 100 and must give the record's counts.
