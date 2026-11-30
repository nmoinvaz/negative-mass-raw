# I417-mac-review: the coordinator's review of #417 (series starts against #180's certified solutions)

Machine: MacBook Air M5 (the coordinator's). Issue: https://github.com/nmoinvaz/negative-mass/issues/417. Branch `wip/i417-starts` at b039918,
raw `I417-rpi5` at 15cb725f.

## Independent check (criteria declared before it ran, 2026-11-30)

`notes/warp/conical_params_starts_ind.py` (main): for five (pair, start) points, integrate N = 0 (det_classify.conical_N) inward in t = ln eta
from the series state at eta_big = 100 L (conical_global.series_mp, through eta^-17), by the coordinator's own Gragg-Bulirsch-Stoer in mpmath
at 70 digits, F'' from N = 0 by Newton at each evaluation. Then at L: d = |mine - S17|, tau = |S17 - S15|, r = d / (tau + 1e-30 |S17|) per
component (F, F', F''), the issue's definition. The solution through the series at 100 L is #180's solution by uniqueness (Theorem E); the series
error there, carried to L by the eta^-4 mode, is below 1e-28 of tau(L).
Points: the largest r of class scan (F 0.01, C -1000, L 51200), F 0.002, C 30, L 12800; the largest r of class planted (F 5, C = the dd value
-6256764444071811/35184372088832, L 200); class outside (F 8, C -3000, L 200); and F -128, C -1e8, L 51200 (negative F).
- IND: at every point, max_c |r_mine - r_stored| <= 0.01 and r_mine <= 1.
- STEP: the same integration with half the macro step changes every r_mine by <= 1e-3 (the integration error is resolved).
- Mutation `shift_C` (C + 1e-20 |C| + 1e-20 at the start): IND fails at the scan points.
Shared with #417's code: N (det_classify.conical_N), the series coefficients (conical_global's sympy table) and mpmath. Not shared: #180's germ,
the reduced system, the GBS code, the comparison code.

Amendment A1 (2026-11-30, after the first development run): at eta_big = 100 L with 40 and 80 macro steps the integration was not converged
(STEP failed by 2e15; one GBS step of 0.1 in t leaves 4.5e-21 relative in F', scaling as H^17.6, and the inward eta^-4 mode amplifies it by
(eta_big/L)^4). The method is changed to eta_big = 10 L (series error at L below 1e-14 of tau) and 184 and 368 macro steps (H = 0.0125 and
0.00626). The bars are unchanged. The failed run's r values at the first point were seen (8.5, 2e10, 2e10 against stored 0.0098, 0.0088, 0.0059).

## Result (2026-11-30)

- Rerun of `conical_params_starts.py` (the report) on the Mac: 27 of 28 checks, `start_rule` fails 4 of 6109 as recorded, 11 of 11 controls on
  target; every PASS/FAIL line equal except `prec`'s reported worst difference (1.42e-35 here, 3.09e-36 on the Pi; bar 1e-28).
- Independent check (`conical_params_starts_ind_output.txt` on main): IND passes at all five points. Where both resolve r (planted F 5,
  outside F 8, scan F -128) r agrees to 5e-15, 1e-10 and 6e-9. At F 0.01 (L 51200) and F 0.002 (L 12800) the stored r in F (0.0098, 0.0094)
  is the 44-digit floor; the 70-digit integration gives <= 2e-5 and 1e-4. IND passed there only because the bar 0.01 sits above the floor.
  STEP fails at F 0.01 (184 against 368 macro steps: 1.74e-3, bar 1e-3); post hoc, the error falls about 2^17 per halving, so the 368-step
  value is resolved. `shift_C` fires IND (3.8e5).
