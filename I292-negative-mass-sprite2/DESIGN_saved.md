# An independent code for #272's near-cut zeros: a Leaver-type series about the throat, D = 5 and D = 4 (#292)

Driver: [ellis_qnm2.py](ellis_qnm2.py) (self-contained; does not import or copy `ellis_spectrum.py`). Output of record: [ellis_qnm2_output.txt](ellis_qnm2_output.txt)
(`python3 ellis_qnm2.py run`). Raw output: negative-mass-raw `I292-negative-mass-sprite2`. Status words as in AGENTS.md; every number is *numerical evidence*
unless marked *checked symbolically*. No sentence says a result is new. Units, W and the zeros are those of [ellis_spectrum.md](ellis_spectrum.md) (#272).

## Design

Written before the runs of record (a copy is saved as `DESIGN.md` beside the raw folder at that moment). Development runs came first; they are
listed under "Development" with what they fixed, and every bar that was set after seeing a development number is marked *(dev)*.

### What is asked

Confirm #272's near-cut zeros W = −4.2347 + 0.3743 i (D = 5, even) and −2.6187 + 0.1527 i (D = 4, even) to 1e-4 with a code that shares no machinery with its
shooting code; run the planted Pöschl–Teller overtones n = 0, 1, 2 through it to 1e-8 (the issue's two acceptance lines).

### The method

Units as in #272. n = D − 2, background r₀ with r₀′² = 1 − r₀^{−2(n−1)}, x = 1/r₀ ∈ (0, 1] on l ≥ 0, x = 1 at the throat, x = 0 at l = ∞.
The operator Y_tt = Y″ − pY′ + qY is written in x by the chain rule, x′ = −x² r₀′, with r₀′ = √(1 − x^{2(n−1)}) (the other side of the throat is the mirror, so
the sign is carried by the parity):

> x⁴ s² f″ + [(n+2) x³ s² + (n−1) x^{2n+1}] f′ + [n x² s² + (n−1) x^{2n} − W²] f = 0, s² = 1 − x^{2(n−1)}.

The coefficients are rational in x at both D (the square root of the background never appears), so r(l) is not needed.
Put Y = x^{−n/2} e^{−W/x} h and u = 1 − x. Then h solves a second order equation with polynomial coefficients in u and W; the throat is the singular point u = 0
(exponents 0 and 3/2 in u, that is Y ∼ 1 and Y ∼ l³: the even and odd solutions), and the next singular point is x = 0 (l = ∞) at u = 1, the radius of convergence.
Write h = u^s Σ a_k u^k, s = 0 (even) or 3/2 (odd), a₀ = 1. The coefficients obey a linear recurrence of 4 terms (D = 4) or 6 terms (D = 5),
E_m: Σ_d C_d(m, W) a_{m−d} = 0.

- The outgoing solution (the analytic continuation from Re W > 0 through Im W > 0, the sheet cut along the negative real axis) is the minimal solution of the recurrence:
  the incoming solution has coefficients growing like exp(2 Re √(2Wk)), which grows for every W off the negative real axis, including Re W < 0.
- A zero is a W for which the forward solution from a₀ = 1 is the minimal one. The code solves E_0 … E_{N−1} for a_1 … a_N and takes the residual F_N(W) of E_N with a_{N+1} = 0
  (the Hill determinant of the truncation, up to a factor). F_N is a polynomial in W. Its zeros converge to the quasinormal zeros as N grows.
  Near the cut the ratio of incoming to outgoing coefficients is only exp(2 Re √(2Wk)) with Re √(2Wk) = √(2|W|k) sin(δ/2) for arg W = π − δ: the zeros at δ ≈ 0.06 to 0.09
  need N of order 10³ to 10⁴ (expectation, from development; *conjecture* as a rate). The truncation also has exactly real zeros on the negative real axis (the cut, discretized).
  These are not near the targets and do not converge as N grows.
- No integrator, no contour rotation, no ray angle. The throat condition is the pure exponent (no boundary condition to impose); the outgoing condition is the minimality.

For the planted cases the same code (class `Series`, `residual`, `secant`) takes other equations: Pöschl–Teller in y = e^{−2l} (Y = y^{W/2} h, throat an ordinary point,
Y′(0) = 0 or Y(0) = 0 as a condition on a₀, a₁), and the tail plant below in x = 1/(l + a).

### What is shared with #272 and what is not

| item | shared with #272? |
|---|---|
| the background equation r₀′² = 1 − r₀^{−2(n−1)} | **shared** (derived again here from R_ab = 0 of the field equations, and checked symbolically: SYM-BG, BG) |
| the variable Y (areal radius perturbation, δφ = 0, L = Y′/r₀′ + g, N = L − nY/r₀ + c) and the operator DY | **shared** as the object (derived again from the linearized Ricci tensor, compared with the note's p and q: SYM-OP, SYM-CONS) |
| the throat condition: Y even or odd in l | **shared** (here: the exponents 0 and 3/2 of the series, checked in ENG-IND) |
| W: Y ∝ e^{Wt}, W² the eigenvalue of D; the sheet reached from Re W > 0 through Im W > 0 | **shared** |
| the Pöschl–Teller plant (V₀ = 2.5, α = 1, W_k = −(k + 1/2) + 1.5 i) and the references W² (#195's crate, read from #272's output file) | **shared** (data) |
| the independent variable and prefactor (x = 1/r₀, x^{−n/2} e^{−W/x}, against l and a ray) | not shared |
| the representation (a convergent Taylor series about the throat against numerical solutions of the ODE) | not shared |
| the outgoing condition (minimal solution of a recurrence against decay along a rotated ray) | not shared |
| the zero finder (secant on the truncated residual F_N(W), a polynomial in W, against a Wronskian along rays) | not shared |
| the continuation to the cut (none: F_N is analytic in W; against ray angle and far point) | not shared |
| arithmetic (mpmath, 15 and 40 digits, against double precision) | not shared |
| code | none read or copied; a `grep` of `ellis_spectrum.py` for the plant's constants printed about a dozen of its lines (PT_V0, PT_AL, the header of its Pöschl–Teller shooting routine, its mutation list, the exact-value line); none of its method was used |

What the two codes share can hide a common error: both rest on the same field equations and the same operator. The operator was derived again symbolically (SYM-OP), which removes a
transcription error but not a wrong physical model. Both rest on the same sheet convention, so a code error of the sheet would show against the plants, not against #272.

### Planted truth first, and the controls

All plants go through the same engine as the real data. Pass bars were written before the run of record; *(dev)* marks a bar set after a development number.

| id | what | truth from | settings (A; B) | pass rule |
|---|---|---|---|---|
| PT-n0, n1, n2 | Pöschl–Teller V₀ = 2.5, α = 1: W_k = −(k + 1/2) + 1.5 i, even, odd, even | the closed form | N = 60, 15 digits; N = 120, 40 digits | \|W − exact\| ≤ 1e-8 at both settings (the issue) |
| TAIL | a power-law tail beside a cut: Y″ = (W² + c/(l + a)²) Y on l > 0, ν = 17/10 (c = ν² − 1/4), a = 3/40, Y′(0) = κ Y(0). The outgoing solution is √z K_ν(Wz), z = l + a, principal branch. W₀ = −4.2347 + i b (0.0883 from the cut, as near as #272's D = 5 zero at 0.0873), b and κ fixed so that W₀ is an exact zero of the Robin condition (mpmath `besselk`, 40 digits) | mpmath's K_ν at complex argument, not the new code | N = 16000, 15 digits; N = 32000, 40 digits | \|W − W₀\| ≤ 1e-7 (A) and ≤ 1e-9 (B) *(dev: 1.3e-8, 8e-12)* |
| ANCHOR-D5, D4 | the unstable mode (Re W > 0), W² against #195's crate as #272's output records it (2.98495893035176, 1.39705243433351) | #195 | N = 1000, 15 digits; N = 4000, 40 digits | relative error of W² ≤ 1e-10 at both |
| BG-n2, n3 | R_ab = 0 integrated numerically from the throat (DOP853, rtol 1e-12): the first integral r′² − 1 + r^{−2(n−1)}, and at D = 4 the closed form √(1 + l²) (the plant for a background solver); and l(x) = ∫_x^1 dξ/(ξ² s) at l = 1, 5, 20 | the closed form, the quadrature | one setting | ≤ 1e-9; l(x) to 1e-8 |

Tail plant: the engine's exact-zero condition includes the Stokes behavior of K_ν at arg(Wz) near π; a code that took the dominant solution, or the wrong sheet, would miss W₀ by far more than the bar.
(Not checked: that the plant's tail is 1/l² and not 1/l⁴ as Ellis's; no closed form with a c/l⁴ tail and a known zero was found. What is tested is the treatment of an algebraic tail and its cut: the same engine, the same recurrence selection.)

Symbolic and structural checks (sympy, *checked symbolically*):

| id | check |
|---|---|
| SYM-BG-n2, n3, SYM-BG-closed | R_ab = 0 gives r₀″ = (n−1)(1 − r₀′²)/r₀ and F = r₀′² − 1 + r₀^{−2(n−1)} obeys F′ = −2(n−1)(r₀′/r₀)F, so F = 0 through the throat; R_ll = −2φ′² with φ′ = C/r₀ⁿ needs C² = n(n−1)/2; D = 4: r₀ = √(1 + l²) satisfies both |
| SYM-OP-n2, n3 | the linearized Ricci equations, with L = Y′/r₀′ + g, N = L − nY/r₀ + c (the integrals of E1tl and of the scalar equation), give Y_tt = Y″ − pY′ + qY − 2(n−1)g/r₀ with the note's p and q (difference reduces to 0 modulo r₀′² = 1 − r₀^{−2(n−1)}) |
| SYM-CONS-n2, n3 | E1tt and E1ll vanish at g = 0 once Y_tt = DY (and its l-derivative) is used |
| SYM-X-n2, n3 | the chain rule x = 1/r₀ turns the derived operator into the x-equation above (A, B, C each differ from the hand form by 0) |
| ENG-IND-n2, n3 | the indicial polynomial of the recurrence vanishes at s = 0 and 3/2 and not at s = 1, 1/2 |

### The zeros: settings and pass rules

Each zero at two settings. **A:** N = 4000 terms, 15 digits. **B:** N = 16000 terms, 40 digits (the change: 4× the series order and 2.7× the precision; the start of B is A's root).
The first root at N = 1000 starts from #272's value. References are read from `ellis_spectrum_output.txt` (5 decimals).

| id | zero | pass rule |
|---|---|---|
| ZERO-D5-even, ZERO-D4-even (the issue) | −4.2347 + 0.3743 i, −2.6187 + 0.1527 i | \|W − #272's\| ≤ 1e-4 at A and at B, and \|W_A − W_B\| ≤ 1e-6 *(dev: 1e-14, 2e-8)* |
| ZERO-D4-even-2, ZERO-D4-odd (extra) | −5.66677 + 0.24749 i, −4.13102 + 0.21485 i | the same, with \|W_A − W_B\| ≤ 1e-4 |
| ZERO-D5-odd-cand, ZERO-D4-odd-cand (extra) | the two candidates #272 could not confirm (spread over ray angles 1.8e-1 and 1.8e-2) | \|W − #272's\| ≤ #272's own spread, and \|W_A − W_B\| ≤ 1e-6 *(dev: both converged, 2e-14 and 2e-8; the engine's roots are 5.1e-4 and 4.5e-3 from #272's means)* |
| BLIND-D5-even, BLIND-D4-even | no start from #272's value: the argument principle on the box Re W ∈ [Re₀ − 0.3, Re₀ + 0.3], Im W ∈ [0.04, Im₀ + 0.3] at N = 500, 15 digits (spacing 0.015), bisected to 0.05 and polished | exactly one zero in the box, and the root within 2e-3 of the converged zero *(dev: N = 500 is off by 1.3e-5 and 1.1e-3)* |
| WIND-D5-even, D4-even, D5-odd-cand, D4-odd-cand | argument principle on a circle of radius 0.05 around the zero (80 points, N = 2000, 15 digits) | winding 1 and the largest phase step below 1.5 rad |

"To the digits both give": #272 prints 5 decimals; the report states whether both round to the same 5 decimals and the differences.

### Controls (`--mutate=NAME`), each computed in development and declared before the runs of record

| mutation | effect | checks that must fire (and only these, in the groups it runs) |
|---|---|---|
| `wrong_p` | the note's p with (n + 1) r₀′/r₀ in place of n r₀′/r₀ | SYM-OP-n2, SYM-OP-n3, SYM-CONS-n2, SYM-CONS-n3 |
| `bg_exponent` | the first integral with r₀^{−2n} in place of r₀^{−2(n−1)} | SYM-BG-n2, SYM-BG-n3, BG-n2, BG-n3 |
| `engine_B` | the engine's coefficient B × 1.01 | SYM-X-n2, SYM-X-n3, ENG-IND-n2, ENG-IND-n3 |
| `engine_q` | the engine's coefficient C × 1.01 (a 1 % error in q) | SYM-X-n2, SYM-X-n3, ANCHOR-D5, ANCHOR-D4, ZERO-D5-even, ZERO-D4-even, ZERO-D4-even-2, ZERO-D4-odd (the zeros move by 4e-3 to 5e-3; the candidates' bar is #272's spread, so they, BLIND and WIND do not fire) |
| `pt_V` | V₀ = 2.6 | PT-n0, PT-n1, PT-n2 |
| `pt_parity` | even and odd swapped | PT-n0, PT-n1, PT-n2 |
| `tail_nu` | the engine's ν = 9/5 against the plant's 17/10 | TAIL |
| `trunc` | every N divided by 50 | PT-n0..2, TAIL, all six ZERO, BLIND-D5-even, BLIND-D4-even, WIND-D4-even, WIND-D5-odd-cand, WIND-D4-odd-cand (ANCHOR and WIND-D5-even pass: the unstable mode converges fast) |
| `parity_swap` | s = 0 ↔ 3/2 | ANCHOR-D5, ANCHOR-D4, all six ZERO, BLIND-D5-even, BLIND-D4-even, WIND-D5-odd-cand, WIND-D4-odd-cand (the even-zero windings pass: the swapped search lands on a real cut zero, which winds once) |
| `wind_shift` | the circles centered 0.3 off | the four WIND checks |

A mutated run exits 1. The record is `runs/mut/` in the raw folder and the table under "Controls on the runs of record" below.

### Pass rules

Every check above exits the script with status 1 when it fails. A control that fires on real data (a check that fails with no mutation) stops the work until the cause is known; no bar is changed after the run of record.
Convergence of a zero in N (not only agreement with #272) is part of every ZERO check; the real zeros of F_N on the negative axis are the cut, and a root that moves with N is not reported.

### Development (before this section was written)

- The prototype engine reproduced the unstable modes (W = 1.727703, 1.181970) and the four zeros of #272 to 5 or more digits; secant from offsets of 0.1 landed on the real zeros of F_N (the discretized cut), which is why BLIND uses the argument principle and bisection.
- The first BLIND (a grid of secant starts) failed in development for that reason and was replaced.
- The prototype also found converged zeros at the two candidates #272 could not confirm; ZERO-…-cand and their WIND checks were added for that reason, with #272's own spread as the bar for agreement with its means.
- Precision: 6 digits changes a D = 5 zero by 6.6e-7 at N = 4000; 10, 12 and 15 digits by 1.1e-10, 7e-13 and 2.5e-14.
- First SYM-OP run failed on the sign and function-dependence of the g term of my own check (not of the operator); fixed, no bar moved.

## What the run of record has to answer (filled in below after the runs)
