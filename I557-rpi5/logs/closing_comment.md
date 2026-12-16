**Result.** E of the real-axis eigenfunction is negative at all 21 modes and sits in the phantom scalar (kinetic plus gradient/potential parts 0.75 to 1.00 of E), and the golden rule Re s = -4 L_out / (2|E|) reproduces the known Re s to 0.8 % at all 21 modes (0.9999 to 1.0079). For the four l = 3 modes at 1.30, Re s = 2 f Q with f = L_out/|W|^2 = sigma^2 (l+2)!/(l-2)!/(512 pi) rising x167 from n1 to n4 and Q = |W|^2/|E| (squared radiated amplitude per unit energy) falling x2.9e6, so the rates fall because the radiative amplitude per unit energy collapses with node count faster than sigma^2 grows. Why Q falls is not derived here.

| item | bar (declared before the runs) | result |
|---|---|---|
| Current: Noether pair, d_t e + d_r j + u_t (P u) = 0 | exact, sympy | holds (*checked symbolically*); `drop_H0F` fails it |
| Identity gate 2 Re s E + F = 0, five radii | 1e-4 | 9.4e-8 (l = 2 s1), 7.8e-8 (l = 3 c01), 2.7e-5 (l = 3 c03, Re s 3.05e-8); `drop_H0F` 0.11 to 1.0, `swapFG` 1.8, `noH0p` 0.80 all fail |
| Planted toy, exact complex rate | P1 1e-8, P2 5 %, P3 signs | P1 1.4e-14; P2 1.75 % at g0 = 0.05; signs met; `drop_cross`, `inL`, `noBW` fail |
| Real-axis checks R0, j_H, R2, RM, split at 21 modes | 1e-6, 1e-10, 1e-6, 1e-6, 1e-12 | max 1.2e-7, 0, 3.2e-10, 8.4e-9, 1.2e-15; `swapab`, `c2`, `noH0p`, `noi`, `csign` fail |
| A1: ratio in [1/3, 3], E < 0, E settled, at 11 of 12 known l = 2, 3 modes | 11 of 12 | 11 of 12 (met at the limit) |
| O: order of the four 1.30 l = 3 rates | order | met: predicted 4.21e-5, 1.36e-6, 3.05e-8, 2.42e-9 against 4.18e-5, 1.36e-6, 3.05e-8, 2.42e-9 |
| `Ecut3`, `noBW` must fail A1 | fail | 6 of 12, 0 of 12 |
| Sign report (21 modes) | - | kin, grad, E negative at 21; metric negative at 20 (positive at 130l2n1); cross negative at 11 |

l = 4, 5 (read after the acceptance was declared): 9 modes, ratio 0.9999 to 1.0033, E negative, none below the floor.

**What ran** (rpi5, nice 10, one BLAS thread, two lanes, under 1 h of compute of the 8 h cap; exit codes in `logs/exit_codes.txt`)

| run | exit |
|---|---|
| `energy557_plant.py` nominal / `drop_cross` / `inL` / `noBW` | 0 / 1 / 1 / 1 |
| `energy557_gate.py` at 130l2n1, 130l3n1, 130l3n3 | 0, 0, 0 |
| gate mutations: `drop_H0F` (3 zeros), `swapFG`, `noH0p` (130l3n1) | 1 each |
| `energy557_real.py` at 21 modes | 0 each |
| real-axis mutations `swapab`, `c2`, `noH0p`, `noi`, `csign` (130l3n1) | 1 each |
| `energy557_summary.py` nominal / `Ecut3` / `noBW` / `drop_H0F` | 0 / 1 / 1 / 0 |

Raw: negative-mass-raw `I557-rpi5`, commit e40c00bc (README with every check, bar and mutation, written before the runs; logs, toy, gate,
real, `real/collect.txt`, `real/table_none.txt`). Code and note: `wip/i557-energy-balance` 367c03f (`phase2/nonradial/energy557*`, note
`energy557.md` with proposed text, not applied).

**Failures and disagreements (bars unchanged)**
1. A1 is met at its limit. The 12th known mode, 110l2n3, has ratio 1.0000 and fails only the settled test (spread over R_E + (-3, 0, 3, 6) is
   16 against 10 %): E(<R) is constant to 3e-5 from R = 32.8 to 48.1 and moves at R_E + 3, +6, where the outward carry degrades for
   kappa = 0.104. The probable cause (roundoff-grown partner of the faster sideband) was not tested. 130l4n4, also near threshold, has spread 1.0e-2.
2. A1 does not see `drop_H0F` (ratios 0.999 to 2.095, 11 of 12); only the identity gate catches the dropped cross term. It was declared as a sensitivity run.
3. Toy golden rule: the first P2 (L_out alone) gave 1/4 of the rate. The factor 4 (emitted amplitude 2 W_out on the real axis) and the falloff
   rule were written after toy data and before any real-axis run. The error 4.4, 1.75, 1.09 % at g0 = 0.1, 0.05, 0.025 falls more slowly than g0^2;
   the cause is not identified.
4. The three zeros polish to Re s 9.92681e-5, 4.18044e-5, 3.05387e-8, which differ from the stored values by 2.6e-6, 1.2e-6, 1.5e-6 relative in Re s. The secant polish stops at |D| 1e-9 to 1.6e-8 (8 to 10 steps).
5. Flux constant L_out/(|W_in|^2 sigma^2 (l+2)!/(l-2)!) = 1/(512 pi) at all 21 modes to 4e-10. This equals Martel and Poisson's
   (1/64 pi)(l+2)!/(l-2)! |Psi_dot|^2 (arXiv gr-qc/0502028, Eq. 6.16, read at ar5iv) with time average 1/2 and |W_in| = 2|A_out|, if #554's Z is their Psi_even. That identification is not checked.
6. Disclosure: `energy557_real.py` and the R_E rule (r_edge + max(12, ln(1e3)/(2 kappa))) were developed on 130l3n1 only; a blind pass over 21 modes
   printed the five checks (all met) and no E, L or ratio. The ratio near 1 at every mode is a consistency check of the energy balance (E, F, flux),
   not a test of the origin of the sign; it does not explain why Q falls.

**Recommended tasks**
1. Compute Q(n) from the cavity eigenfunction: the overlap of the scalar mode with the l-pole source against node count, to derive the collapse (x7.6e-4, 1e-2, 4.5e-2 per step at 1.30, l = 3).
2. Replace the outward carry by a method without a roundoff-grown partner (Riccati or exterior series) so E is settled at near-threshold modes (110l2n3, 130l4n4).
3. Find the toy's golden-rule error floor (1 % at g0 = 0.025): second-order term in the S-matrix slope against a cavity-tail energy.
