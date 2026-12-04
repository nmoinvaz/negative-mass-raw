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

## Results, part 1 (2026-12-04; logs in `logs/`, rays in `D_*.json`)

| id | result | verdict |
|---|---|---|
| V0 | max \|dv/dx+ - 2.4\| = 5.4e-14 (bar 1e-10); `vfac` 1.2, exit 1 | PASS, mutation fires |
| X | small: r_EH(3.5) = 2 M1 to 1.7e-13, nonincreasing (mid 1.9e-14); `sign` exit 1 | PASS, mutation fires |
| D, small | first x+ with \|r_1 - r_EH\| / r_EH > 1e-3 at 3.135, 3.187, 3.202 and > 1e-2 at 3.236, 3.303, 3.311 (h 0.000625, 0.0003125, 0.00015625) | reading |
| D2, mid | code 1's offset from the exact horizon at x+ = 2.5, 2.8 or 3.0, carried by the exact outgoing-ray equation, gives its bias to ratio 0.999 to 1.006 | within 2 |
| D2, small | the same carry gives 2.11 to 2.40 times code 1's bias at the three h, from any of the three starts | outside 2: **D not met** |
| D2 mutation | `nocarry`: started on the exact horizon, the carry gives a bias of 1e-10 | fires |

The exact horizon of `small` is 0.06076 at x+ = 3.36 and 0.06013 at 3.40. Code 1's ray lies 2.95e-7 to 1.27e-6 above it at x+ = 2.5
(1e-6 to 3e-6 relative), and the gap grows roughly exponentially as the hole shrinks. Rays outside a horizon move away from it at a rate
of about (dv/dx+) / (4 m). That rate grows as m falls, so an early offset δ of the numerical horizon reaches the least radius amplified:
bias / δ is about 40 for the hole that halves and about 1e4 for the one that shrinks tenfold. For mid this accounts for the bias to 1 %.
For small the exact amplification is 2.1 to 2.4 times larger than code 1's own, so code 1 also errs in the strong-field phase. Its sign
there opposes the offset's.

Disclosure: the carry (D2) was chosen after the first D readings; D's bar (a named departure within a factor of 2) was declared before.

## Criteria, part 2 (B; declared 2026-12-04 before any run of the tiny cases, development runs included)

The bias found in part 1 is an early offset of the horizon amplified while rays sit near the shrinking hole. So it depends on how long
the shrink lasts relative to the final hole, not only on the final size. #523's spacetime is not Vaidya: on its initial ray the pulse
takes the Misner-Sharp mass from 0.525 to -0.672, while a horizon survives. Two ratios are matched (coordinator's estimate, computed from
code 1's initial ray at h = 0.000078125 with `pulse523.py`, kept in this folder):

- the shrink: #523's floors 0.00176 (w3 = 0.00625) and 0.00300 (w3 = 0.0125) against the C = 0 hole 0.99, applied to lam0 = 0.6, give
  2 M1 = 0.00107 and 0.00182;
- the duration: (dv/dx+) x (RMS width of the energy density) / r_min. For #523 dv/dx+ = 1.23 at x+ = 5.5. The phantom pulse's energy
  density (d phi)^2 has RMS width 0.866 w3; the dust bump (1 - u^2)^4 has 0.3015 wd; the planted ray has dv/dx+ = 2.4. Matching gives
  wd = 0.0056 (2 M1 = 0.00107) and wd = 0.0112 (2 M1 = 0.00182).

Cases (dust at xd = 3.0; XP 10, YM 2.9, R 16, 6 levels as #522; rcut 0.0003; Q solved to the target M1): `a` 2 M1 = 0.00107 at
wd = 0.0028, 0.0056, 0.0112, and `b` 2 M1 = 0.00182 at wd = 0.0056, 0.0112, 0.0224. That is the matched width and a factor of 2 either side.
Each runs at h = 0.000078125 and 0.0000390625 (#523's h).

- B0 (control, each case, before the kit): `ref` as RF1 (M before lam0/2 to 1e-12, after constant to 1e-11, M1 = target to 1e-10), and the
  exact horizon reaches 2 M1 at the dust's end to 1e-6 (X). Mutation: `sign` fails both.
- B1 (reported per case and h): the bias (rmin - 2 M1) / 2 M1, its change between the two h, and the exact amplification A = d(least r) /
  d(offset at xd - wd) from the exact ray equation (offset 1e-9).
- B2 (the decision, as the issue put it): #523's ruling-out stands if the `a` bias at the finest h is below +30 % at all three widths. It is
  withdrawn if the bias is at or above +30 % at all three. Otherwise it is undecided, with the width at which the bias crosses 30 %.
  Mutation `shift`: the `a` cases read against 2 (M1 + 0.0004) must fail B2's "stands".
- Amendment (2026-12-04, before any tiny-case run, no data seen): the `shift` mutation as first written (target 2 (M1 + 0.0004)) lowers
  the bias and could never fail "stands". It reads instead against 2 M1 - 0.0004, which raises the `a` bias by about 60 %.

## Part 2 before the kit (2026-12-04; code 7a55ec8)

- The first B0 attempt (`B0_0.00107_0.0028.log` passed; `B0_0.00107_0.0056.log` stopped by me) took about 10 min a case. The
  reference ray's own M carries roundoff near 1e-12 after the dust, and at 2 M1 ~ 1e-3 the stiff backward horizon march crawled
  through it (9e6 evaluations). Outside the dust m(v) is constant in Vaidya, so `ray_fields` now uses lam0/2 before and the
  ray's mean M1 after. Part 1 rerun with it: X and V0 unchanged (`v3_*`), and the carry gives the same ratios (2.235 and 0.999).
  X is now exact after the dust by construction. Its monotonicity and the `sign` mutation (`v3_exact_small_mut_sign`, exit 1)
  still test it.
- Control added before the tiny runs: `int2`, the piecewise reference integrator against #522's on `small`, 3.0e-15 (bar 1e-11);
  mutation `q` (Q x (1 + 1e-9)) gives 5.5e-10 and fails.
- B0 (`v3_B0_*`): all six cases pass, RF to 2.7e-14 and X to 5.1e-11; `sign` fails.
- Development (not of record): `a` at wd = 0.0056, h = 0.0003125 reads +47.8 % (`dev/`). The exact amplification A at offset
  1e-9 is 215, 776, 4883 for `a` (wd 0.0028, 0.0056, 0.0112), 254, 1180, 10620 for `b`, and 7.7e4 and 54 for #522's small and
  mid (`logs/dev_amplification.log`).

## Results, part 2 (2026-12-04; laptop data `I546-win` aafd467f; `logs/checkB*.log`)

| 2 M1 | wd | bias, h 7.8125e-5 | bias, h 3.90625e-5 | exact A |
|---|---|---|---|---|
| 0.00107 | 0.0028 | +29.9 % | +16.6 % | 215 |
| 0.00107 | 0.0056 | +41.2 % | +24.7 % | 776 |
| 0.00107 | 0.0112 | +13.4 % | +22.1 % | 4883 |
| 0.00182 | 0.0056 | +33.8 % | +14.5 % | 254 |
| 0.00182 | 0.0112 | +7.9 % | +11.4 % | 1180 |
| 0.00182 | 0.0224 | +47.5 % | +20.5 % | 10620 |

B2: **#523's ruling-out stands** under the declared rule (the `a` biases at the finest h are 16.6, 24.7 and 22.1 %, all below 30 %).
`shift`: withdrawn (86 to 99 %), exit 2, so the mutation fires. The margin is thin and the bias is not converged: it changes by up to 27
points between the two h, in both directions. The bias does not follow A, so the amplification estimate does not predict it.
