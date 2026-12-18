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
