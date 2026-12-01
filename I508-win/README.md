# I508-win: a phantom scalar pulse into a black hole, and the horizon mass (#508)

Machine: surface-laptop-4 (Windows, 4 cores). Issue: https://github.com/nmoinvaz/negative-mass/issues/508. Code: main 6df7c95 or later,
`notes/wormhole_evolution/bh_phantom_pulse.py` (the coordinator's), worktree `C:\Users\nathan\Source\negative-mass-i508`. Thresholds p*_h from
`I40-dh610` (read only). Kit by the coordinator; the coordinator does the analysis
(`python3 bh_phantom_pulse.py analyze --raw=<this folder>`).

## The setup

Family G at D = 4 (ghost pulse A = 0.95 p*_h and normal pulse B = 0.3 at x+ = 3) collapses to a black hole: its apparent horizon appears at
x+ = 2.4, mass M_AH ≈ 0.59 and drifting down as the wormhole's own phantom field falls in. A third field carries a Gaussian pulse of amplitude
C at x+ = 5.5, width 0.4: a ghost (eps3 = −1, the phantom pulse) or a normal field (eps3 = +1, the control). Each run is read against the
run without the pulse (C = 0) at the same h and x+: dM = M_AH(C) − M_AH(0) at x+ = 6.5, 7.0, 7.5; the pulse's energy E is the jump of the
Misner–Sharp mass across it on the initial ray, also against C = 0. On the Mac (h = 0.01, a development run): C = 0.03 gives E = ∓0.01319 and
dM = ∓0.0128.

## What runs

| lane | steps |
|---|---|
| 0 | h = 0.02, 0.01, 0.005: C = 0, then C = 0.01, 0.02, 0.03, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5 with eps3 = −1 and +1; then the mutation run `no_third` into `mut\` |
| 1 | h = 0.0025: the same 19 runs |

On the Mac a run takes 2 s (h = 0.005, 3.5 GB) and 9 s (h = 0.0025, 6.8 GB). Cap 2 h per step.

## Criteria (declared by the coordinator before the runs, 2026-12-01)

- PL: at the finest h, for C ≤ 0.03, the absorbed share dM / E at x+ = 7.0 is within 5 % of 1 for both signs.
- AS: at the finest h, for C ≤ 0.03, |dM(phantom) + dM(normal)| ≤ 5 % of |E| (the test-field limit is antisymmetric).
- CONV: dM at x+ = 7.0 at the two finest h (0.005 and 0.0025) agree within 1 % for every (C, sign).
- Reported, not gated: dM / E against C for each sign (the nonlinear departure); the first and last x+ with a horizon (whether a strong
  phantom pulse removes it); the area decrease r_AH(after) < r_AH(before) for the phantom side.
- Mutations: the run `no_third` (C forced to 0: E = 0, so PL cannot pass on it); analyze `--mutate=no_base` (no C = 0 subtraction: PL fails).
Prior work (the null-dust construction of Hayward & Koyama 2004, PRD 70, 101502) is in `notes/bh_to_wormhole.md`. The runner reports
numbers only.
