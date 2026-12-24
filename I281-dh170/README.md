# I281-dh170: the expanding throat's exponent off the mirror symmetry (one-sided data, D = 4, 5, 6)

Machine: dh170-fedora (Fedora 45, Linux 7.2, 8 cores, 31 GB), shared with choptuik-large-d and other projects. At most 2 processes, one thread each, `nice -n 19`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/281.
Worktree `~/Source/negative-mass-i281`, branch `wip/i281-asym-throat`, base main a0aa8dd (`dn.py`, `throat_scaling.py`, `throat_locus.py`, `expansion.py` unchanged). Python
`~/Source/negative-mass-venv314/bin/python` (3.14.10, numpy 2.5.4, scipy 1.18.1, sympy). The design is `notes/wormhole_evolution/asym_throat.md` section 0 at **59f2c59**, committed and pushed
before this README and before any run of record. Everything declared (members, predictions, readers, bars, mutations) is in that section; nothing there is changed after a run of record has been seen.
A criterion that is not met is reported as not met. A control that fires on real data stops the work until the cause is known. Status words as in AGENTS.md. No sentence here says a result is new.

Layout:

- `dev/` the development runs behind the design (scratch scripts `d1.py` to `d6.py`, `cf5.py` the symbolic check, `pred.py` the prediction table, the logs `d4`..`d9`). Dev runs only; no gate was read from them.
- `runs/` the stored runs of record (npz from `throat_locus.save_run`), `logs/` the logs of the runs of record and of the controls and mutations.
- `graph/` `asym_throat_graph.py` (reads `runs/` through the note's `asym_throat.py`), `data_graphs.py` (the arriba graph-data primitives, vendored unchanged), `asym_throat_k_c.svg` and the numbers it was drawn from, `asym_throat_graph_output.txt`.
- `logs/noise.log` and `logs/mut_noise_off.log` the post hoc planted-noise control (`asym_throat.py noise`, criteria NZ1 to NZ3 committed before its first run) and its mutation.

All 28 runs of record finished with exit 0 (`logs/queue_*.txt`); the verdicts and their reading are `notes/wormhole_evolution/asym_throat.md` section 2 and `asym_throat_output.txt` on branch `wip/i281-asym-throat`.

`mac_review/`: the coordinator's rerun on the Mac (`run_review.sh`: `all` on the stored runs, `--mutate=offset_in`, and M9 at h = 0.01 from scratch, whose npz is not kept); see `notes/wormhole_evolution/asym_throat.md`, Coordinator's review.
