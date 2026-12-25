# I257-rpi5: the null constraint of the double-null code in its flux form (D = 5, 6): runs of record

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, aarch64, Ubuntu), Python 3.14, numpy 2.5.4, numba 0.68.1, numpy longdouble = IEEE binary128.
Issue: https://github.com/nmoinvaz/negative-mass/issues/257. Code: negative-mass branch `wip/i257-constraint-flux`,
`notes/wormhole_evolution/constraint_flux.py` (imports `constraint_plateau.py` and `dn.py`, both unchanged). One process, nice 10, one thread.

The design, acceptance, controls, mutations and their expected effects are in `notes/wormhole_evolution/constraint_flux.md`
(section "Design"), committed and pushed before the runs of record. They are not repeated here.

## Files

- `list_*.txt`, `launch_I257.sh`, `status.log`, `logs/`: the queues as run, one line per job with its exit code.
- `runs/`: one `NAME.json` and `NAME.npz` per run (102).
- `controls.txt`, `controls_mutations.txt`, `plant.txt`: the checks made before the runs of record.
- `analyze.txt` (exit 1: R1, R5 per cell and K3 fail), `analyze_<mutation>.txt`: the verdicts and their mutations.
- `causes.txt`: where the failing maxima sit. Looked at after the verdicts; it decides none of them.
- `graph_I257.py`, `data_graphs.py`: the graphs, `I257_convergence.svg`, `I257_roundoff.svg`, their numbers in `graph_I257.txt`.
