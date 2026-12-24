# I335-dh610: runs of record for #335, the static amplitude y₁ of smooth c = −1 data read from the slice at S

Machine: dh610-fedora (shared with choptuik-large-d and other projects), runner `negative-mass-dh610-i335-me2`, worktree `~/Source/negative-mass-i335` on `wip/i335-static-amp`, one process at `nice -n 19`, `OMP_NUM_THREADS=1`.
Issue: https://github.com/nmoinvaz/negative-mass/issues/335. Script: `notes/black_universe/static_amplitude.py` (imports `horizon_sector.py`, `remainder.py` and `full_slice.py` read-only).
Python: `~/Source/negative-mass-venv314/bin/python` (3.14.10, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, sympy 1.14.0, numba 0.68.1, matplotlib 3.11.2).
Written before the runs of record (`runs/`). The design is the opening section of `notes/black_universe/static_amplitude.md`.

## Question

The free coefficient y₁₁ of the V U term of Y = δr − gδφ at S (D6 of #248) is read from the evolved slice V + U = 0, and related to #322's static amplitude y₁ = bR/f₀ through y₁₁ = −G₀y₁ (f₀ = ρ + …, ρ = −G₀VU + …).
Acceptance (each can fail): y₁ from the slice equals #322's y₁ to 1e-3 (relative) on its 11 data; a wrong f₀ (#322's `f0_W`) fails. From #279: the same for #258's datum R against the constant b = −1.510e-3 of #279's class R.

## Layout

| path | holds |
|---|---|
| `runs/lines/<datum>_<h>.npz` | raw lines through S of the 13 evolved data at h = 0.00125, 0.000625, 0.0003125: δr, δφ, g on the slice V = s, U = −s (|s| ≤ 0.1) and on V = U (|t| ≤ 6h); Y is built from them at read time, so every mutation reads the same lines |
| `runs/check.log` | `static_amplitude.py check --cache=lines`: plants, references, the 13 data, datum R (the baseline) |
| `runs/mut/<mutation>.log` | the same with `--mutate=<mutation>` on the stored lines (10 mutations) |
| `runs/mut.sh`, `runs/check.exit`, `runs/mut.exits` | the launcher of the ten mutated runs and the exit codes of every run (all unit runs `nm-i335-check`, `nm-i335-mut`, nice 19) |
| `runs/mutations.log` | `static_amplitude.py mutations runs/mut ""`: fired sets against the declared ones |
| `dev/` | development runs (not of record): logs of the baseline and of the 10 mutations on the first line cache |

## Inputs read

`~/Source/negative-mass-raw/I322-mac/runs/r1/series/series_<name>.npz` (#322's fixed-Π series, 13 data) and `~/Source/negative-mass-raw/I279-negative-mass-sprite1/cache/R_<h>.npz` (#279's class R at h = 0.0025, 0.00125).
