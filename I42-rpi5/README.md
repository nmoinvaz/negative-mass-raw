# I42-rpi5: the second collapse window on the expanding side (D = 4, families S, O, S1.5), with [GGS09b]'s source

Machine: rpi5-ubuntu (aarch64, 4 cores, 7 GB, Linux 7.0.0-1024-raspi), shared with choptuik-large-d. One process at a time, `nice -n 10`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/42 (the second bullet). Worktree `~/Source/negative-mass-i42`, branch `wip/i42-second-window`, base main 3c6be2b.
Python `~/Source/negative-mass-venv314/bin/python`. `dn.py`, `threshold.py`, `settled_mass.py` and `throat_locus.py` are imported unchanged.

The design is `notes/wormhole_evolution/second_window.md`, committed and pushed at **5ad02d4** before this README and before any run of record. Everything in its
sections 2 to 7 is the declaration: the families, the amplitude grid, h = 0.01 and 0.005, X = 28, the late-collapse check, the classes and the window definition, the
controls C1 to C5, C7 and P1 to P5 with their pass criteria, and the mutations. Nothing there is changed after a run of record has been seen. A criterion that is not met
is reported as not met, and a control that fires on real data stops the work until the cause is known.

Development runs before the design (not runs of record; timings and the E0 comparison written into the design): S at A = 0.01, 0.05, 0.2, 1, -0.05, -0.2, -1 and O at
A = 0.01, 0.05, 1, -0.05, -1 at h = 0.01; S1.5 at A = +-0.001 ... +-1 at h = 0.01; S(+-0.05) with `stop=False` and a chunked scan; (3.3) E0 at h = 0.02, 0.01, 0.005.
Their scripts were kept in the session scratchpad and are not part of the record.

## Layout

| path | holds |
|---|---|
| `src/ggs09b/0806.1370.eprint` | the arXiv:0806.1370 e-print as downloaded (sha256 0c116b67de14283aefd972835bb801944aaf3f19fcc0c4342ac44a6dd7e6a3e3) |
| `src/ggs09b/tex/` | its extracted files; `phantom_num.tex` sha256 25a1d0099e022740a2c142c351516d645b14285a133e87b1abbc5fb5d7a1c541. Data, not run. Not committed to the repository. |
| `controls/` | `controls.log`, `selftest.log` (the checks and the mutations) |
| `runs/<family>_h<h>/points.jsonl` | one line per member: A, class inputs (fate, T, row, column, status, seconds), E0 |
| `runs/<family>_h<h>/late.jsonl` | the late-collapse check of the selected members |
| `analyze.log`, `map.csv` | the fate map with E0 and the classes; `map.csv` is identical to `second_window_map.csv` in the repository |
| `analyze_mutations.log` | the four `analyze --mutate=` runs (drop_point, drop_late, shift_event, flip_first), each firing its check |
| `launch_I42.sh`, `launcher.out`, `logs/`, `done/` | the queue of twelve jobs (6 scans, 6 late checks) of the runs of record, 2026-12-17 19:36 to 20:31 |
| `pilot/` | the pilot of the hardest case (S, h = 0.005 late check) before the queue |

## Result (2026-12-17)

No second collapse window in S, O or S1.5 for |A| from 1e-3 to 1 at h = 0.01 and 0.005: all 61 members with A < 0 collapse and all 89
with A > 0 expand, in every family and at both h. controls 11 of 11, selftest 12 of 12 mutations fire, analyze 13 of 13 and its 4
mutations fire. The report is `notes/wormhole_evolution/second_window.md` section 12 in the repository, branch `wip/i42-second-window`.
