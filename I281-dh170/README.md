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
