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
