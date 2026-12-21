# I108-rpi5: metric perturbation of the exact modes against Ψ̂ (statement F)

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB). Issue: https://github.com/nmoinvaz/negative-mass/issues/108

Scripts are in the negative-mass repository, branch `wip/i108-metric-transfer`, directory `phase2/ill_posed/`:
`metric_transfer.md` (the design, fixed before the run, and §9 the result) and `metric_transfer.py` (`--mutate=NAME`, `--suite`).
Run from that directory with `OMP_NUM_THREADS=1 nice -n 10 ~/Source/negative-mass-venv314/bin/python -u metric_transfer.py`.

## What is here

| path | what | commit of the script |
|---|---|---|
| `run/metric_transfer_output.txt`, `run/rows.jsonl` | run of record, exit 0 (`run/main.exit`), 133 of 133 checks, 108 s | 661eb92 |
| `run/metric_transfer_output_4206b00.txt` | the same run before the table of C was added to the printout; only that table differs | 4206b00 |
| `run/metric_transfer_suite_output.txt` | the unmutated run and 16 mutations, each in its own process, exit 0 (`run/suite.exit`), 17 of 17 as required, about 28 min | 4206b00 |
| `run/rows_db5e94b.jsonl` | rows of the run before the last fix, byte-identical to `run/rows.jsonl` | db5e94b |
| `run1/` | first run (output, rows, exit code), rows identical to `run/rows.jsonl`; it lacks the table of local exponents for every series | 70c51cd |
| `graph/rho_vs_l.svg`, `graph/graph_rho.py`, `graph/data_graphs.py` | ρ against l from `run/rows.jsonl`; `python graph_rho.py` prints the table | 661eb92 |

`run/*.stderr` are empty. 4206b00 changed only what a mutated run does (norms are skipped on a row where C6 has failed, and a mutated run covers l = 2 and 3);
661eb92 only added the table of C to the full run's printout, a branch the suite does not run. The rows are unchanged by both.

## Result in short

Verdict on the primary series ρ_U1 (state data, dx): *polynomial*, p between −0.1013 and +0.1044 over the fit choices F1–F7 (a spread over fit choices,
not an interval or an enclosure), ρ(40)/ρ(12) = 1.006. The lower ratio is at least 1.778 at every row. The velocity series (ρ_U2, ρ_U3) are
*undetermined* by the fixed rule; their local exponents are 3.05 and 4.06 at l = 32→40, from the exact factor ω ∝ l⁴. No series is exponential.
Details and status words: `metric_transfer.md` §9.

Checks: planted PL1, PL1m, PL1e, PL2, PL2n, PL2v, PL3a and C8 pass; C1–C9 exact where exact and 10⁻²⁰ for quadratures; C2s and C3s are for all l.
