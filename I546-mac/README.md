# I546-mac: the exact event horizon of #522's planted spacetime, code 1's boundary ray against it, and the bias at tiny holes

Machine: the coordinator's Mac (macOS, arm64). Issue: https://github.com/nmoinvaz/negative-mass/issues/546. Code: branch
`wip/i546-horizon`, `notes/wormhole_evolution/bh_vaidya_horizon.py` (new), which imports `bh_vaidya_planted.py` (the planted data) and,
for `ray` only, code 1 `bh_phantom_endstate.py`, both unchanged. Python `~/Source/negative-mass/.venv/bin/python`.

## Method of the exact horizon (shares the planted reference ray, none of code 1)

In ingoing Vaidya form ds² = -(1 - 2m(v)/r) dv² + 2 dv dr the ingoing rays x+ = const are v = const, so x+ labels v everywhere and the
mass function is the Misner-Sharp mass M(x+) of the reference ray x- = 0. Along that ray dr/dv = (1 - 2M/r)/2 gives
dv/dx+ = 2 r_+ / (1 - 2M/r), and the event horizon obeys dr/dx+ = (dv/dx+) (1 - 2M(x+)/r) / 2. After the dust it is r = 2 M1; it is
integrated backward from x+ = XP (DOP853, rtol 1e-13). What it shares with `bh_vaidya_planted.py`: the reference ray (r, r_+, M on
x- = 0), that is the planted data.

## Criteria (declared 2026-12-04 before any run)

- V0 (control of the v map, added here): with Q = 0, dv/dx+ = 2 lam0 KP = 2.4 (PL1's Kruskal gauge, kappa = 1/(2 lam0)) to 1e-10 on
  x+ in [0, 10]. Mutation `vfac`: dv/dx+ = r_+ / (1 - 2M/r) (factor 2 dropped) must fail.
- X (the issue's): the exact horizon of `small` reaches 2 M1 = 0.06 at x+ = 3.5 to 1e-6, and r_EH(x+) is nonincreasing on [0, 3.5].
  Mutation `sign`: Q -> -Q, compared with the unmutated 0.06, must fail.
- D (the issue's): code 1's deepest last escaping ray against r_EH(x+) for `small` at h = 0.000625, 0.0003125, 0.00015625. Reported:
  the first x+ where |r_1 - r_EH| / r_EH exceeds 1e-3 and 1e-2, and r_1 - r_EH at code 1's least radius. Pass if a named departure
  accounts for the bias rmin - 2 M1 to within a factor of 2; otherwise "not found". The same at `mid` as a control (its bias is 2e-4).
- B (the issue's, a later laptop kit): written in this README before that kit goes out.
