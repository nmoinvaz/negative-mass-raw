# I33-rpi5: second mu_inf estimator, planted-truth test, mutations and the D-range stage

Machine rpi5-ubuntu (Raspberry Pi 5, aarch64, 4 cores shared with other projects), nice 10, OMP_NUM_THREADS=1, one or
two processes. Issue https://github.com/nmoinvaz/negative-mass/issues/33 . Worktree `~/Source/negative-mass-i33`, branch
`wip/i33-mu-inf-estimator` (off f4dc890), script `notes/wormhole_next/mu_inf2.py`, design note
`notes/wormhole_next/mu_inf2.md` (design commit b3657a4, committed before any candidate ran). Python 3.14, numpy, scipy
1.18.1, mpmath.

Result: no candidate passes the planted test (round 1: 14 candidates, round 2: 4 candidates and the held-out plants), so
the real records were not used and no mu_inf is quoted. See `notes/wormhole_next/mu_inf2.md` section 12.

Contents. Every log is a copy of the file of the same stem in `notes/wormhole_next/` of the repository (`mu_inf2_<name>.log`).

- `noise.log`, `diagnose.log`: the noise model and the diagnosis of the old estimator.
- `plants_round1.log`, `plants_round2.log`: the planted test of round 1 (C0 to C7) and round 2 (R1 to R4, with the held-out plants).
- `range.log`, `range_v.log`: the D-range stage on the extended grids G0 to G3, and the held-out plants on the same grids.
- `bias.log`: noiseless error, noisy mean and spread per candidate on the weighted out-of-class plants.
- `real_gate.log`: `--stage=real --candidate=R3`, refused by the gate (exit 1), no estimate printed.
- `mut/`: the planted test once per `--mutate=` on the final script (`plants_r<round>_<mutation>.log`), with
  `exits.txt` (all nine exit 1). Not in the repository. `run_mut.sh` is the launcher.
