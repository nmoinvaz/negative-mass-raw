# I37-rpi5: synthetic test of whether faster ghost-sector modes shift the fitted D = 5 decay rate

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, shared). Issue: https://github.com/nmoinvaz/negative-mass/issues/37

Branch `wip/i37-d5-faster-modes` of negative-mass. The design is `notes/wormhole_next/d5_faster_modes.md`, committed and
pushed before any run. The script is `notes/wormhole_next/d5_faster_modes.py`.

## Contents

| Path | What |
|---|---|
| `src/eprint.tar.gz` | MGM26 (arXiv:2609.17207) e-print from arxiv.org, not committed to the repository |
| `src/eprint/` | its extracted TeX source (`4p1chargedcollapse_submit.tex` is the paper) |
| `logs/` | stdout and stderr of every run, with exit codes |
| `results/` | the jsonl of fitted rates, the summary tables, the graph script and SVG |

## Source hashes (sha256)

```
1ff4691a6387aff75140117352c92dd712ca6d4f909277eda8f47811f85bc3bd  src/eprint.tar.gz
8a83bd1db03698b4c27d716da597d0311087b5b91baf2b3592ca52d67e183eb6  src/eprint/4p1chargedcollapse_submit.tex
```

## Declared criteria (before the run)

Controls, tolerances, amplitude grid, windows, readings, and the outcome and "explains" rules are in the design note's
sections 4 to 7. The run is judged against them. No threshold changes after the first run.

## Files after the run

| Path | What |
|---|---|
| `logs/checks.log` | the checks before the run (exit 0): C0 to C4, P1, P2, Z |
| `logs/checks_dev1_R6_edges_snapped.log` | the first `checks` run, which failed for R6 (band edges snapped to the grid), kept as found |
| `logs/mutations.log`, `logs/mutations_final.log` | the nine mutations (all fire), before the run and on the final script |
| `logs/run.log` | the main run: checks, 15,876 fits, report (script at 6cf0c01), exit 0, 59 s, 122 MB |
| `logs/report.log` | `report` regenerated from `results/fits.jsonl` with the final script (adds the R2 and R3 agreement line) |
| `logs/scan.log` | the post hoc finer r0 scan (58,752 fits, 220 s, 162 MB), exit 0 |
| `logs/graph.log` | tables printed by the graph script |
| `logs/verdictcheck.log`, `logs/verdictcheck_swap.log` | planted check of the verdict rule, and the same with wrong expectations (must fail) |
| `results/fits.jsonl` | the declared grid, one fit per line |
| `results/scan.jsonl` | the post hoc scan |
| `results/d5_faster_modes_graph.py`, `results/data_graphs.py`, `results/d5_faster_modes.svg` | the graph |

Rerun, from `notes/wormhole_next` of the repository at b78b606 (the graph from this folder's `results`):

```
python d5_faster_modes.py report <raw>/I37-rpi5/results/fits.jsonl
python d5_faster_modes.py scanreport <raw>/I37-rpi5/results/scan.jsonl
python d5_faster_modes.py verdictcheck <raw>/I37-rpi5/results/fits.jsonl
python -I d5_faster_modes_graph.py
```
