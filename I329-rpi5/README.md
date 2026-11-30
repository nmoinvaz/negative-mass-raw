# I329-rpi5: the roundoff floor of p*ₕ at the finest h of D = 5 and 6 (h = 0.0025/√2 and 0.00125), family S

Machine: rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores, 8 GB, shared with choptuik-large-d; `np.longdouble` is IEEE binary128, nmant 112).
Issue: https://github.com/nmoinvaz/negative-mass/issues/329 (follows #227, #226, #40). Coordinator: t2x. At most 2 processes, nice 10, one thread each.
Code: negative-mass `notes/wormhole_evolution/extended_bisect_fine.py` on `wip/i329-floor-fine`; it imports #227's `extended_bisect.py` unchanged.
Status words as in AGENTS.md: every result is *numerical evidence*.

This README is extended before each part is read: the pilot (cost only, no check) first, then the declared criteria, planted cases and mutations before any real reading.

## Pilot (cost only; no check is read from it)

Commit of the script: the first commit of `extended_bisect_fine.py` on `wip/i329-floor-fine` (the `point`, `f64point` commands). Started 2026-11-30 03:56 (rpi5-ubuntu local time), `nice 10`, one thread, `/usr/bin/time -v`, stop condition 4 h.

| run | A | fate, T, event row | wall | peak RSS | per cell |
|---|---|---|---|---|---|
| binary128, variant F, D = 6, h = 0.00125, row cap 13028 (tmax0 = 19) | 6.93955343786e-05 (#40's lo + 4.5e-15) | +1 (expansion), 17.0015, 9617 | 882 s (data 6.8 s, sweep 875.5 s) | 150 MB | 5.32 µs (1.64e8 cells) |
| float64 (numba `threshold.point`), D = 6, h = 0.00125 | 6.93955343786e-05 | -1 (collapse), 13.148, 7437 | 35 s | 200 MB | |
| float64, D = 5, h = 0.0017677669529663686 | 1.8020931233877496e-05 (#226's p*) | +1, 20.09, 8036 | 32 s | 180 MB | |

The binary128 run lies on the expansion side at an amplitude where float64 collapses: the binary128 p* is below float64's at this amplitude (float64 minus binary128 > 0, as at #227's h).
The cost of a binary128 run is rows to the event times the column cap Nc (the sweep stops when the event row is complete, diagonal `best + Nc + 1`); Nc follows the longest lifetime seen. Raw: `pilot/`.
