# I343-mac-review: the coordinator's review of #343 (P4 refit over all 24 settled-mass members, leave one route out)

Machine: the coordinator's Mac, issue https://github.com/nmoinvaz/negative-mass/issues/343. Under review: branch `wip/i343-refit-24`
at ba31087 (`notes/wormhole_evolution/settled_mass_refit24.{py,md}`, output), raw `I343-mac` at 9d685854.

Criteria, written before any rerun or any run of `ind343.py`:

| tag | what | passes when |
|---|---|---|
| A1 | rerun `settled_mass_refit24.py analyze --part=record` in the runner's worktree, `NUMBA_NUM_THREADS=1`, nice 10 | its stdout equals `settled_mass_refit24_output.txt` byte for byte after the first line (which carries the date) |
| K1 | `ind343.py lsq`: from the 24 REF readings as printed in the output (γ₁, r_th, ṙ_th, M, 6 to 8 digits), its own least squares of y = M/r_th − M₀ on (γ₁, γ₁², ṙ_th), M₀ = 0.223086, for the 16 REF fits (ALL, X21 and the seven LO, with and without e12) | coefficients within 3e-5 of the printed ones; in-sample maximum, leave-one-out maximum (|M − predicted|, M-space) and every printed predicted residual within 1e-6 of the printed value (the readings' printed precision moves the residuals by up to about 3e-7) |
| K2 | `ind343.py minimax`: the smallest largest |M − predicted| over the ALL and X21 sets (REF, with and without e12) by Lawson's iteratively reweighted least squares, which shares no code with a linear program or an active-set search | within 1e-6 of the printed minimax (7.003e-5, 4.211e-5, 5.066e-5, 3.421e-5) |

Mutations (effects computed before any run): `nor` drops r_th from M − predicted (residuals scale by 1/r_th, X2's by 1.6 %, 2.9e-6):
K1 fails; `m0` uses M₀ = 0.2231 (y moves by 1.4e-5 at every member): K1 and K2 fail.

Reported, not gated: e12's in-sample and leave-one-out residuals against #285's measured roundoff scatter of e12's P4 residual
(9.6e-5 at h = 0.005, `settled_mass_rn.md`).

## Amendment A1 (after the first K1, K2 and mutation runs; no bar changed)

- K1 failed on its coefficient part: the 16 fits' coefficients differ from the printed ones by up to 7.2e-5 (bar 3e-5), while every
  in-sample maximum, leave-one-out maximum and predicted residual agrees within 5.6e-7 (bar 1e-6). The bar was mine and too tight
  for readings printed to 6 decimals (γ₁ to 1e-6 moves b, the γ₁² coefficient, most). Kept as a failure. Post hoc test of that
  cause (`ind343.py rounding`): 200 draws of each printed reading moved uniformly within half a unit of its last digit, the spread
  of the ALL.with coefficients.
- `m0` was declared to fail K2 by reasoning, not by a computed run, and it does not: the minimax moves by less than 1e-6 under a
  1.4e-5 shift of M₀ (`ind343_minimax_mut_m0.log`). The declaration was wrong. Added for K2, before running it: `iters1` (Lawson
  stopped after one iteration, which is plain least squares; its maximum is the least-squares in-sample maximum, 9.92e-5 for ALL
  with e12, against the printed minimax 7.003e-5): K2 fails by construction.

## Results

| tag | verdict | number |
|---|---|---|
| A1 | pass, but for one line | the rerun's stdout equals the output of record after the first line except the elapsed time on the last line (122 s against 57 s), which the criterion did not exclude; exit 1 as recorded (33 gating outcome checks fail in both) |
| K1 | **fail (coefficients), pass (residuals)** | coefficients within 7.2e-5 (bar 3e-5); every in-sample maximum, LOO maximum and predicted residual within 5.6e-7 (bar 1e-6) (`ind343_lsq.log`); post hoc, rounding the printed readings spreads b by 1.7e-4 and c by 1.2e-4 (`ind343_rounding.log`), so the coefficient differences are the printed precision; A1 reproduces the full-precision coefficients |
| K2 | pass | Lawson's minimax within 5.1e-8 of the four printed values (`ind343_minimax.log`) |
| mutations | `nor`, `m0` fail K1 as declared; `iters1` fails K2; `m0` does not fail K2 (its K2 effect was reasoned, not computed: A1) |

Reported: e12's in-sample residual in ALL.with is the largest, 9.93e-5, and its LOO 1.18e-4. #285 measured the roundoff scatter of
e12's P4 residual at 9.6e-5 (h = 0.005), so e12's pull is about one roundoff standard deviation, and a fit that includes e12 is
limited by roundoff at that member. Without e12 the least-squares in-sample maximum is 5.99e-5, 1e-7 inside the bar.
