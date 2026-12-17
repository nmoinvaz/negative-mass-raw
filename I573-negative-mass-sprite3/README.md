# I573-negative-mass-sprite3: logs of the independent review of #348's Theorem B′ and the O± leading terms

Machine: Fly sprite `negative-mass-sprite3` (8 cores, Linux 6.12 x86_64, Python 3.14, sympy 1.14.0, mpmath 1.3.0), nice 10.
Issue: https://github.com/nmoinvaz/negative-mass/issues/573

Written after the first launch of a full run, not before it. Two earlier full runs were superseded when checks were
added (the F → −F symmetry, the log-degree and ℓ_max checks, then the boundary solutions `edge`); they are kept in
`old_run/` and are not the run of record.

| file | what it is |
|---|---|
| `review_run_checks.txt` | stdout of `python3 notes/warp/review_theoremB348.py --no-controls` (the checks); `review_run_checks.time` has `exit N` and the wall seconds |
| `review_run_controls.txt` | stdout of `python3 notes/warp/review_theoremB348.py --controls-only` (every control, each run in its own process with `--mutate=NAME --only=TARGETS`); `review_run_controls.time` has `exit N` and the wall seconds |
| `ref348_nocontrols.log` | `python3 notes/warp/theoremB_deriv348.py --no-controls` (the note's own nine checks), `exit N` on the last line |
| `ref348_mutate_box-c0.log` | `python3 notes/warp/theoremB_deriv348.py --mutate=box-c0` (one of the note's own controls), `exit N` on the last line |
| `old_run/` | the superseded full run with the 8-check version of the script (its 11 controls fired, exit 0, 580 s) |

`notes/warp/review_theoremB348_output.txt` is `review_run_checks.txt` followed by `review_run_controls.txt`.
The review's code is `notes/warp/review_theoremB348.py`; the note is `notes/warp/review_theoremB348.md`.
Scratch work that led to the script (own Ricci tensor, staged series solver, Laurent-series O pipeline, own
integrator) is not kept here; its results are in the script's checks.
