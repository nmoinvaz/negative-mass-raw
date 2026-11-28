# I347-mac-review: the coordinator's review of #347 (#172's closure obstruction rederived independently)

Machine: the coordinator's Mac. Under review: branch `wip/i347-closure-ind` at 0b1f170 (script f42ff1e), raw `I347-rpi5` at a6b9a149.

Criteria, written before any rerun:

| tag | what | passes when |
|---|---|---|
| B1 | the script's imports | none from the repository (only the standard library, sympy and mpmath) |
| B2 | rerun `conical_closure_ind.py --no-controls` on the Mac | every check line equals the output of record's except the timings, 11 of 11 pass |
| B3 | rerun two controls, `--mutate=b41-plus` and `--mutate=obs-sign` | each fails exactly its declared checks, as in the output of record |

## Results

| tag | verdict | number |
|---|---|---|
| B1 | pass | imports: os, subprocess, sys, time, functools, mpmath, sympy (QQ, field); nothing from the repository |
| B2 | pass | 11 of 11 checks; every check line equal to the output of record but the timings (`B2.log`) |
| B3 | pass | b41-plus fails series_resid, series_pair, obstruction, compare172; obs-sign fails obstruction; both as recorded |
