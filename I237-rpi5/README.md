# I237-rpi5: double-null evolution of the sourced black bounce at m = 0.3

Machine: rpi5-ubuntu (Raspberry Pi 5), 1 process, `nice -n 10`, 1 thread.
Issue: https://github.com/nmoinvaz/negative-mass/issues/237

Code: `notes/black_universe/bounce_evolve.py` on branch `wip/i237-bounce-evolve`. Design and results:
`notes/black_universe/bounce_evolve.md`. The checks, pilots and run logs are also in `bounce_evolve_output.txt` there.

## Contents

| path | what | code |
|---|---|---|
| `record/` | runs of record (`analyze.log`, 4 of 4 pass), the four mutation logs, the series in `runs/` | 6121a35 |
| `record.sh` | made `record/`; usage `record.sh OUTDIR` | |
| `pilot/` | first pilot, full-field form: the noise gate fails | 8c55f77 |
| `pilot_departure/` | pilot in the departure form: the gates pass | 6121a35 |
| `pilot_full_field/` | the failed gate repeated with `--mutate=full_field` | 6121a35 |
| `pair_in_time.svg` | throat observable against time, S and Ellis | |
| `pair_in_time_graph.py` | draws the graph from `record/runs` (standard library, with `data_graphs.py`) | |

Each `.npz` holds `t0, Y0` (throat) and `t1, Y1`, `t2, Y2` (tortoise positions -3, +3), named
`<case>_h<h>_Ap<A_p>[_exact|_full_field].npz`.

## From the graph script

| quantity | value |
|---|---|
| fitted amplitude C of Y e^(-Re W t), S at h = 0.005 | 7.9053e-13 |
| largest \|Y e^(-Re W t)/C - #223's mode\| in [12, 46], amplitude and phase the only fitted constants | 3.72e-05 |
| largest \|Y\| in [0, 46] | 7.102e-05 |
| Ellis: spread of Y e^(-1.18197 t) about its mean in [8, 18] | 2.42e-04 |
