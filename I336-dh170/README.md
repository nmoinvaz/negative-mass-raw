# I336-dh170: logs, readouts and figure of the planted Y_b and Y_inf through #322's solver

Machine: dh170-fedora (shared with choptuik-large-d). Issue: https://github.com/nmoinvaz/negative-mass/issues/336
Code and design: `notes/black_universe/planted_yinf.py`, `notes/black_universe/planted_yinf.md` on branch `wip/i336-planted-yinf` of nmoinvaz/negative-mass.
The check of record and the mutations ran at commit e86801b7; `dump` (graph data, series) was added at c16e6718 and only reads the readouts.
Python 3.14.10 (`~/Source/negative-mass-venv314/bin/python`), numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0, numba 0.68.1.

## Files

| file | what |
|---|---|
| `check.log` | `planted_yinf.py check --cache=...`: E0, E1, C0-C4, S1, A0-A4 of the run of record (13 of 13 pass, exit 0) |
| `mut_<name>.log` | the same under `--mutate=<name>` (h_sign, g_drop, xi_off, dF_off, I0_off, J_sign, pi_off, c2_sign); all exit 1 |
| `exit_codes.txt` | exit code and time of each of the nine check runs |
| `mutations.txt` | `planted_yinf.py mutations . mut_`: fired sets against the declared ones (7 of 8 equal, pi_off differs) |
| `a3diag_pi_off.py`, `a3diag_pi_off.txt` | A3 under `pi_off` per h and Pi, from the readouts (run from `notes/black_universe`) |
| `table.txt` | `planted_yinf.py table`: a/c2 and a/amp against the closed forms at each Pi, raw errors per h, march wall times |
| `pilot_inf.log`, `warm_coarse.log`, `warm_ref_fine.log`, `warm_b_fine.log` | wall time of each evolution (ref, b, inf at h = 0.00125, 0.000625, 0.0003125); the inf fine run is the pilot |
| `series_<ref,b,inf>.npz` | Richardson series Y_rem/R (h = 0.000625, 0.0003125) at Pi = -0.1, 0.5, 1, 2 (`V_k`, `w_k`; thinned to 4000 points) |
| `graph_data.json`, `graph.py`, `data_graphs.py`, `graph.svg`, `graph_table.txt` | the figure and its numbers (`python3 graph.py graph_data.json graph.svg c16e6718`) |

The evolved readouts (the `--cache` directory, nine npz) stay on the machine; `planted_yinf.py warm --cache=DIR` regenerates them in about 45 min on one process.

## Results (numerical evidence)

| | Pi = -0.1 | Pi = 0.5 | Pi = 1 |
|---|---|---|---|
| rho | -0.3114 | +0.6819 | +1.0000 |
| Y_inf: a/c2 | +0.296064 | -0.573712 | -0.732706 |
| closed form -J/I0 | +0.296062 | -0.573712 | -0.732706 |
| difference | +2.2e-06 | +1.3e-09 | +1.2e-10 |
| pair change (h = 0.00125, 0.000625) | -3.3e-05 | -2.0e-08 | -1.7e-09 |
| Y_b: a/amp | -0.300484 | +0.582262 | +0.743626 |
| closed form J | -0.300475 | +0.582262 | +0.743626 |
| difference | -9.1e-06 | -8.4e-09 | -1.1e-09 |

Planted zero (Y_ref): Richardson floors 2.2e-06, 2.4e-09, 4.2e-10; raw errors fall by 3.98-4.00 per halving of h. A3 (linearity) max 2.2e-09. Details in `check.log`, `table.txt`.

## Mutations (fired sets)

| mutation | fired | declared | equal |
|---|---|---|---|
| h_sign | C2, C3, E1, S1 | C2, C3, E1, S1 | yes |
| g_drop | C2, C3, E1 | C2, C3, E1 | yes |
| xi_off | C0, C2, C3 | C0, C2, C3 | yes |
| dF_off | C2, C3 | C2, C3 | yes |
| I0_off | A1, A3, A4, C4 | A1, A3, A4, C4 | yes |
| J_sign | A1, A2, A4 | A1, A2, A4 | yes |
| pi_off | A1, A2, A3, A4 | A1, A2, A4 | no: A3 also fires |
| c2_sign | A0, A1, A4 | A0, A1, A4 | yes |

`pi_off` fires A3 (max 6.5e+01 over amp, baseline 2.2e-09), which the design said it would not. The 5% shift of the read point leaves the 8-point interpolation stencil, so the Lagrange weights grow as (shift/h)^7 and amplify the 1e-9 differences of the unmutated linearity check; the largest deviations sit at small V (0.26 to 1.05) and grow as h falls (`a3diag_pi_off.txt`). The declared set is left as written.

## Cost

| item | h = 0.00125 | h = 0.000625 | h = 0.0003125 |
|---|---|---|---|
| ref march | 39 s | 144 s | 572 s |
| b march | 38 s | 145 s | 562 s |
| inf march | 34 s | 150 s | 570 s |

Data build 18, 37, 79 s per item and h. The 13-check run of record took 214 s from the stored readouts; the I0_off run re-evolved inf with 1.01 I0 at three h (957 s in all). One or two processes at `nice -n 19`, `OMP_NUM_THREADS=1`; load average 4 to 10.
