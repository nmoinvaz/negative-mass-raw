# I585-negative-mass-sprite1: independent review of #435 (corner theorem, area sum rule): script logs and criteria

Machine: sprite1 (Fly sprite, 8 cores, slow), run under `nice -n 10`, at most 4 processes.
Issue: https://github.com/nmoinvaz/negative-mass/issues/585

Script: `notes/warp/review_planar435.py` (own code; does not import or read `planar_phi435.py`).
Criteria, written before the first run (also in the script's docstring):

| check | criterion |
|---|---|
| geo, ham, parts, late, flux (sympy) | every residual exactly 0 |
| geo_num | affine-time geodesic ODE vs l-form: max rel diff of 1/pdot against sqrt2 e^{2 Phi} <= 1e-9; constraint <= 1e-9 |
| lemma1 | max abs(2 l - 2 sigma) <= M and max abs(l) <= 2 sup abs(J) TV(H), 200 geodesics, amplitude 1.5 |
| loc | 8 random points near the corner (h1, j0): Lemma 2 root found, all three localization inequalities hold |
| focus | dP/dp0 < 0 somewhere for sets A and D at amplitude 1.5 |
| corner | sets A-D, amplitudes 0.5 and 1.5, x = 0.3, 0.5, 0.8: signs as predicted by the theorem, premises as listed, Phi = 0 / dH dJ outside the window to 1e-12, three routes agree to 1e-6 relative |
| area | variational vs central difference <= 1e-6; abs(B - rhs)/scale <= 1e-8 at 150 and 250 panels, q_f = 0.7, 1.5, 3.5 |
| h1h2 | e^x - 1 >= x with strict excess on the data; planted H with H1's condition and not H2's hypothesis |

Every check has a `--mutate=NAME` control run once; it must exit 1.

## Amendments before the run of record (development runs, `dev/`)

- Steps changed from exp(-1/x^2) to exp(-1/x) (the flatter step left the corner values at 1e-16, below ODE noise; the
  integrator stalled).
- ODE rtol 1e-10 (1e-12 and 1e-11 stalled in the corner check). With rtol 1e-10, Phi - dH dJ at the corner (h0, j1) of set D
  at amplitude 1.5 is a difference of numbers of size 1, so two routes agree only to 1.6e-6 of it: the corner check's
  route criterion is now max(1e-6 |value|, 10 rtol (1 + |dH dJ|)) and |value| > 100 times that floor.
- Focusing needs a K <= 0 data set: set N (H = a S(p), J = -a S(q)), amplitude 0.8 (set D never focused up to amplitude 3).
  area: q_f = 0.7, 1.5, 2.5; panels 300 and 500.
- Premise tests of one-sign use a tolerance 1e-12 max |f| (the step's derivative has rounding noise where it is ~0).
- geo_num ODE at rtol 1e-13 (at 1e-10 the constraint drifted to 4.5e-9 over tau = 30).
- The listed premises per set in `EXPECT` were wrong in the first draft (I forgot that (i) and (iii) have no condition
  on dH, dJ): A has (i), (iii), (iv); B has (i), (ii), (iii). The first corner run found every predicted sign as
  predicted and failed only on this list. The theorem was not at fault.
- The criterion "Phi = dH dJ outside the window to 1e-12" was an error: at rtol 1e-10 the ODE value of Phi on the
  s >= s_TL side (size |dH dJ|) is good to about 1e-11. Criterion now: route 1 on the s <= s_BR side <= 1e-20 (it is exactly 0); every route on both sides
  <= 10 rtol (1 + |dH dJ|) (routes 2 and 3 have a difference of size ~1 on the s <= s_BR side too; seen 2e-12). Found by run_01 of the full script (corner failed on this alone).
