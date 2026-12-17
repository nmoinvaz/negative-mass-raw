# I584-negative-mass-sprite4: series cache and logs for the null-pair test on #427's members

Machine: sprite4 (Fly sprite, 8 cores, at most 4 used, nice 10). Issue: https://github.com/nmoinvaz/negative-mass/issues/584

`cache/` holds #375's exact series of the eight members, built once by
`eta1_radius427.py --build-cache --procs=3 --cache=cache` (unchanged #427 code). The criteria of the run of record are added
below before that run.

## Criteria of the run of record (written before it)

Script `notes/warp/null_pair584.py` (negative-mass, worktree `~/w584`). Cap, series and members are #427's (cap = 0.95 min(lower end
of #375's R spread from 61 coefficients, lower ends of R(O+), R(O-)), the numbers in #427's last column). Grid: t_j = cap j / 400, j = 1..400,
on each side of eta = 0 (the even solution has one side). Routes: the polynomial of all computed coefficients of q = X / (leading term) ("series")
and the diagonal Pade [n/n], n = 24..34 ("Pade", 120 digits; sign and value of the median over n).

Checks (each has a `--mutate=`, run once, expected exit 1):

| check | pass criterion |
|---|---|
| `taylor` | N = 0 exactly through the order of the cached series (#375's `nser`) |
| `printed` | the first two coefficients of O+, O- equal #349's printed closed forms, exactly |
| `identity` | h, S11, w^2 of #349's `core` equal the closed forms of F, F', F'' (own code, no pair, no EB), exact rationals, coefficient by coefficient |
| `routes` | for F', h, S11, w^2 on both sides: series sign = Pade-median sign at all 400 points, no Pade order with another sign, and \|q_series - q_Pade\| <= 1e-9 (1 + \|q\|) for t <= cap/2 and <= 1e-3 + 0.05 \|q\| on the whole grid |
| `real_pair` | F' keeps the sign of its leading term (h > 0), S11 < 0, w^2 > 0 at every grid point on both routes. A point where either route has \|q\| < 1e-4 is a near-zero point: allowed only for S11 and w^2, within 3 cells of the zero of phi2 = eta F'/F + 2/((eta^2+1)(eta^2+2)), with q >= -1e-9. The majorant sum \|q_k\| t^k = 1 lies beyond the first cell |
| `sigma422` | Sigma/scale (jets of each route, #422's 7-monomial scale) <= 1e-9 at every grid point; (\|d1\| + \|q\|)/\|F\| >= 0.1 (Z1 not met) and F >= 0.1; phi2 changes sign at most once, in the same cell by both routes, and there: Sigma/scale at the Pade place and on the fine grid within 1e-9 of 0, q(S11), q(w^2) >= -1e-9, Sigma(eps) of order 2 (log10 of the ratios over eps = 1e-2, 1e-3, 1e-4 in [1.8, 2.2]); Sigma of the jets = 4 h S11 of the pair: <= 1e-8 scale for t <= cap/2 (series) and <= 1e-6 on the whole grid (Pade medians) |
| `joint` | min over the grid of max(\|O+/lead\|, \|O-/lead\|) >= 0.2 by Pade on the whole grid and by the series for t <= 0.8 cap; the two agree to 1e-3 (1 + \|q\|) there |
| `planted` | (A) in each member's own F', S11, w^2 series a zero is planted at 0.6 cap (q times 1 - x/x*), plus for w^2 a lifted double zero (no zero) and a split double zero (two zeros at x*(1 +- 1/100)): both routes find exactly the planted zeros to relative 1e-8 and nothing on the other side. (B) a polynomial shift through `core` (degree 14, exact F) with exact real roots of Sigma by sympy: both routes find the two roots to 1e-8 and `core` equals the closed forms; an even polynomial shift with Sigma < 0: no change flagged |

Bars come from scratch runs of the same code on members 1/4 and 1 and then on all eight (`dev/scratch_*`): routes worst \|dq\| / bar 0.34,
real_pair near-zero points only on the eta < 0 side of g >= 1/2, joint minimum >= 0.39 (#427: 0.39 on the even solution, 0.83 to 1.0 on the family).

Amendments before the run of record, all from scratch runs and kept in `dev/`:

- A1. The first draft compared Sigma of the jets with 4 h S11 of the pair by the series route on the whole grid with a bar of 1e-2. It failed at
  1.4e-2 .. 2.4e-2 on the eta > 0 side of g = 1, 2, 4, where the polynomial's tail is not small (the same effect that limits `routes` to 5 %
  there). The whole-grid comparison now uses the Pade medians (bar 1e-6, measured 1.3e-7); the series route keeps t <= cap/2 (1e-8, measured 3e-16).
- A2. The first planted shift through `core` was a polynomial of degree 2: a rational function of low degree makes every Pade [n/n] with n above
  its degree singular. The degree-14 tail 1/1000 (e - 2/5)^14 removes that. F' of a polynomial shift is itself a polynomial and is left to
  planted (A).
- A3. `real_pair` first required strict signs. The scratch run showed S11 and w^2 reaching 1e-8 .. 1e-6 of their leading terms on the eta < 0 side
  for g >= 1/2, at the zero of phi2 of #422. The near-zero point and the `sigma422` tangent tests were written for that.

Declared failing sets of the controls (from `dev/dev_NAME.log`, every check, members 1 and even; the controls of record run only the
target checks):

| control | declared failing set |
|---|---|
| `taylor-coef` | taylor |
| `lead-coef` | printed |
| `sigma-coef` | identity, planted (its part B compares core with the same closed form) |
| `pade-scale` | routes, real_pair, sigma422, joint, planted (every check that reads the Pade route) |
| `expect-flip` | real_pair |
| `samp-sig` | sigma422 |
| `joint-min` | joint |
| `sign-lead` | planted |

All 8 development runs exited 1 with exactly these sets.

## Amendment A4 (before the final run of record)

A first full run of record (8 checks, 8 controls, all as declared; logs in `record_v1/`) was made with the criteria above. Before the final run
one more check was added, `ode`, because the series and Pade routes share the exact coefficients and an integrated solution does not:

| check | pass criterion |
|---|---|
| `ode` | N = 0 integrated by #375's `OdeSolver` (DOP853, rtol 1e-13, F'' = the real root of the cubic nearest the series' F'') from eta = +-0.01 (the series' state there) to +-cap, at every 5th grid point from 0.012 on: Sigma/scale <= 1e-9, F' keeps its sign, \|F - F_Pade\| / (1 + \|F\|) <= 1e-6 and \|Sigma/scale - Pade's\| <= 1e-6 against the Pade medians at the same points, and the zero of phi2 on the dense output equals the series' (the `sigma422` refinement) to 1e-6 relative, none where the series has none |

Control `ode-coef` (one coefficient of the integrated ODE times 1 + 1e-4, as #375's `ode-coef`): declared failing set `ode`. `pade-scale` gains `ode`
in its failing set (the ode check compares with the Pade medians). The scratch run of `ode` on members 1 and 4 (`dev/scratch_s4_ode_1_4.log`):
|F - F_Pade| / (1 + |F|) <= 9.7e-10, |Sigma/scale - Pade's| <= 7.7e-8, zero of phi2 within 5e-14 relative of the series'. The other checks and controls are
unchanged, and the final run of record repeats all of them.

Development runs of A4 (`dev/dev_ode-coef.A4.log`, `dev/dev_pade-scale.A4.log`, every check, members 1 and even), both exit 1: `ode-coef` fails `ode`
only; `pade-scale` fails routes, real_pair, sigma422, joint, ode, planted (declared set now includes `ode`).

## Record

Final run of record (amendments A1 to A4 in force): `record/` holds `null_pair584_output.txt` (checks: 9 of 9 pass, exit 0, 184 s on 4
processes; controls: 9 of 9 fire, exit 0, about 7 minutes), `checks.rc`, `controls.rc`, `controls_stdout.txt` and `ctl_NAME.log` / `.rc` (each control exits 1).
`record_v1/` is the first full run (8 checks, 8 controls, before `ode` was added), kept as it was. `cache/` is #427's series cache (built once with
`eta1_radius427.py --build-cache --procs=3`, 69 to 126 s per member), `derived/` the cached pair series of `core`.
