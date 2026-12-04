# I539-mac-review: coordinator's rerun and out-of-sample test of #539's moment correction P-X

Machine: Mac (coordinator). Issue: https://github.com/nmoinvaz/negative-mass/issues/539. Code under review: branch
`wip/i539-moment` 59e5a1e. Raw: `I539-rpi5` 2b78dfa0.

## Criteria (declared 2026-12-04, before any rerun or new evaluation below)

P-X (q_X = Re G - lg + I~) was declared after #539's first acceptance (P-B, P-N) failed, and its form was suggested by data read
first; its held-out evidence is two count-0 boxes of the same star. The main test here is therefore out of sample: a count-1 box on
another star, chosen here and not seen by the runner.

| id | what | pass | mutation (must fail) |
|---|---|---|---|
| RR1 | `compact_polar_moment539.py real --px --quad comp` on the Mac over the stored contours `I539-rpi5/rec539` | X0b, X5, X1, X2 PASS, "7 of 7"; each box's P-X ratio and correction error equal to `logs/real539y_none.log` to 3 significant digits (Gfac re-solves the star here) | none (rerun) |
| RR2 | `compact_polar_moment539.py planted` on the Mac | 10 of 10 | `--mutate=drop_factor` exit 1 |
| O1a | new contour, box B575 = Re s in [1e-6, 2e-3], Im s in [0.3213, 0.32255] at alpha_0 = 1.012575 (star `I538-rpi5/stars520/snap/star_a1.012575.npz`, #538's environment), evaluated here with `compact_polar_moment539_winding.py`; #538's root z0 = +5.470688369e-5 + 0.321930809859i | winding count +1 and planted difference +1 | none (a count) |
| O1b | R_s recorded by the winding run against Gfac's R_s rebuilt from the star | max relative difference <= 1e-9 | none |
| O1c | the test has power: observed bias obs = \|M - z0\| of the plain moment against the analytic floor of the box's nodes | obs > 4 floor; otherwise O1d is reported as floor-limited and does not count as a pass | none |
| O1d | P-X on B575: ratio \|Delta_X\| / obs and corrected error \|M_X - z0\| | ratio in [0.5, 2] (the issue's factor 2) and corrected error <= bar_M = max(0.1 obs, 2 floor) (#539's X1 rule) | `x_off` (P-N in place of P-X) and `z0_shift` (z0 + 5e-5) each fail O1d |

O1 shares with #539 the reader (`mom`, `delta_nodes`, `Gfac`, `Itil`), the winding wrapper and #6/#520's D. It is independent
in its data only: another star and box, fixed here before the contour was evaluated. It tests the prediction, not the code.
