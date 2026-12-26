# I363-dh170: design, planted-truth reproduction and raw output of the light-cone selection for the test field

Machine: dh170-fedora (8 cores, Fedora). Issue: https://github.com/nmoinvaz/negative-mass/issues/363

Session: negative-mass-dh170-i363-me2. Worktree `~/Worktrees/negative-mass/wip-i363-light-cone`, branch
`wip/i363-light-cone`, from origin/main 600c4470.

## Environment

| item | value |
|---|---|
| python | 3.14.10 (`~/Source/negative-mass-venv314/bin/python`) |
| sympy | 1.14.0 |
| numpy | 2.5.4 |
| mpmath | recorded by each script |
| choptuik-large-d (read only) | f72e324ee61cc67e0266926eea10beafdca55f3a, clone `~/Source/negative-mass-i363-cld` |
| negative-mass base | 600c4470 |

Processes: sympy is single threaded. At most 2 at a time, at `nice -n 10`.

## Contents

| file | what |
|---|---|
| `design.md` | Stage 1 design for review (posted on the issue) |
| `bg_transport.py` | my own derivation of CLD's Proposition 3 transport for the background, with `--mutate=` |
| `bg_transport_output.txt` | its output, unmutated |
| `bg_transport_test_field.txt` | `--field=test` with symbolic mu (exploratory; repeated in Stage 2) |
| `bg_transport_mut_<name>.txt` | output of the full field at mu = 0 under each mutation |

## Controls declared before the first run

Each is a `--mutate=` of `bg_transport.py`. The effect is declared here; the run follows.

| name | what it changes | declared effect |
|---|---|---|
| `phi` | the WKB profile, Phi' = 1/(x(1+x^2)) in place of 1/(x(1-x^2)) | R1 fails: the leading 2x2 system has a non-zero determinant at that Phi', so A = B = 0 is forced |
| `nexp` | the exponent n Phi becomes (n-1) Phi | R1 and R2 pass (leading order does not see it). R5 fails: the order-1 combination leaves a non-zero remainder proportional to A, so its ratio to the transport target is not -2/(1+x) |
| `dcord` | delta b, delta c enter at eps^{1/2} instead of eps^{3/2} | R6 fails: beta and gamma appear in the order-1 combination (they must be absent) |
| `gsign` | the sign of G in E3, E4 flips | R0 passes (G is not an input of the test field at this order). R6 passes. Stated so that a failure to fire is not read as a fault: G first multiplies the perturbation one order beyond the transport |

Pass rules (a check that fails exits non-zero):

| id | check | pass |
|---|---|---|
| R0 | background c0, b0 satisfy E1, E2 at O(eps), with c(1) = 1 | identically zero residual |
| R1 | leading 2x2 system, det = 0 | nonzero roots of Phi' are exactly 1/(x(1-x^2)) and 0 |
| R2 | leading null vector | B = A (1-x)/(1+x) |
| R3 | half-integer orders (h^1, h^3 of h^2 E3, h^2 E4) | identically zero |
| R4 | delta b, delta c leading orders | E1, E2 at their lowest orders fix (beta, gamma) uniquely, no lower-order forcing |
| R5 | order-1 combination (1+x) E3 - (1-x) E4 | a1, b1 absent; equals -2/(1+x) times the transport target, exactly |
| R6 | beta, gamma in the order-1 combination | absent |
| R7 | closed form along characteristics | satisfies the transport equation identically |

### Two more controls, declared before they were run

| name | what it changes | declared effect |
|---|---|---|
| `bgc` | the background c0 has twice the O(eps) coefficient, c0 = 1 - 2 eps F^2 (1-x^2) | R0 fails: E1 at h^2 leaves the residual -x^2 F^2 · 2 (non-zero) |
| `char` | the characteristic shift flips sign, theta0 = theta + omega ln(1-x^2) | R7c (numerical evidence) fails: the residual of the transport equation at the closed form is O(1), not 10^-20 |

R7 is split: R7a (checked symbolically) the chain rule, the transport operator x(1-x^2) d_x - 2 omega x^2 d_theta is
x(1-x^2) d/dx along theta = theta0 + omega ln(1-x^2); R7b (checked symbolically) the closed form solves the ODE along
that curve for any integral Q'; R7c (numerical evidence, mpmath, 30 digits) the closed form with a chosen F and A0
solves the PDE at random points, to 10^-20.

## Stage 2, declared before the Stage 2 script was run (coordinator approved c18951e09 with conditions)

Script: `notes/wormhole_next/light_cone_test_field.py` in the worktree. Output goes to `ls_*.txt` here.

### Step 4 and the full linearization, stated before it runs

The test field's n^-1 terms are the h^4 coefficients of h^2 E3 and h^2 E4. a2 and b2 drop out of
(1+x) E3 - (1-x) E4 as a1 and b1 do at h^2. With a1 = A1 (free) and b1 = (1-x)/(1+x) A1 + b1p(A), the combination is
kappa (T_mu[A1] + S_mu[A]), kappa = -2/(1+x), the same operator T_mu as at h^2. S depends on A, its derivatives, F, mu, and
the unknown background corrections c2, b3, m3 (they first enter here, from the h^4 residual of E1, E2). Prediction: no
condition on mu. T_mu has the leading coefficient x(1-x^2) of A1_x, which is non-zero on 0 < x < 1, so the equation is a
first order linear ODE along the same real characteristics, solvable for every mu by variation of constants.

The full linearization keeps delta b = h^3 beta, delta c = h^3 gamma, beta = 4(x-1)AF. By hand, they enter the h^4
terms only through -delta G p0 (E3) and +delta G m0 (E4), both equal to -x F beta. So the h^4 combination of the full
linearization differs from the test field's by exactly

    Delta = (1+x)(-xF beta) - (1-x)(-xF beta) = -2 x^2 F beta = 8 x^2 (1-x) F^2 A,

which is derivative free, free of mu, a1, b1, and non-zero. In kappa-normalized form it adds -4x^2(1-x^2)F^2 A to S, and
leaves T_mu and the condition structure unchanged.

### Checks

| id | check | pass |
|---|---|---|
| R0-R7 | as Stage 1, on the test field (delta b = delta c = 0), mu symbolic | as Stage 1; R5 target now has the -2x^2 mu A term |
| F1 | Frobenius exponent of exact E3 at x = 1, from c = 1 - 2 eps F^2 u, expanded in 1/n | equals the closed form's n/2 - 1 - mu + <F^2> through O(1); the difference is O(eps) |
| F2 | m on the singular branch is u^(Lambda+1) | the (n/2) m term does not enter the indicial equation |
| N0 | a1, b1 parametrization solves the h^2 equations on the transport | zero residual |
| N1 | h^4 combination: a2, b2 absent; A1 enters as kappa T_mu[A1] exactly | difference from kappa T_mu[A1] independent of A1 |
| N2 | the coefficient of A1_x is kappa x (1-x^2), non-zero on (0,1) | exact |
| N3 | full minus test h^4 combination | equals 8x^2(1-x)F^2 A exactly, and is non-zero |
| D0 | F = 0 shape: the exact solution with exponent Lambda at x = 1 against the WKB mode x^(2-n)(1-x^2)^(Lambda), built from the transport's own mu coefficient | ratio varies by less than 15% over x in {0.5, 0.65, 0.8} at n = 100.7, s = 1.37 |
| D1 | F = 0: C computed by my own route (my ODE for y = p - m from E3, E4 at c = 1, Frobenius series at z = 0 and z = 1 in mpmath, matching at z = 1/2) against CLD's closed form Gamma((n+1)/2)Gamma(s+1-n/2)/(Gamma((1+s)/2)Gamma((2+s)/2)) | relative difference below 1e-40 at (n, s) = (18.5, 0.6), (18.5, -0.5), (18.5, -2.3), (40.3, 0.7), (7.3, -1.2), (100.7, 0.2) |
| D2 | scan of my C for n = 18.5 and 40.3, s in [-4.5, 2] on a grid of step 0.0371 | every sign change is classified by the rule below; zeros are -1, -2, -3, -4 and poles are n/2 - 1 - j, each to 1e-12, no other |
| D3 | my zeros against #34's heat-equation zeros -1, -2, -3 | within 1e-11 |
| D4 | my ODE for y equals CLD's x^2(1-x^2)y'' + x(n-2-2(s+1)x^2)y' - (n-2+s(s+1)x^2)y = 0 | identical |

Classification rule for D2 (fixed now). A sign change between adjacent grid points a, b is bisected 80 times on the
sign. With m the final midpoint, it is a zero if |C(m)| < 1e-10 min(|C(a)|, |C(b)|), a pole if |C(m)| > 1e10
max(|C(a)|, |C(b)|), otherwise unclassified, which fails the check. Working precision 120 digits.

### Mutations, declared effect (`gsign` of Stage 1 fires nothing by design and is not counted as a control)

| name | change | fires |
|---|---|---|
| `phi`, `nexp`, `dcord`, `bgc`, `char` | as Stage 1 | as Stage 1, and N0, N1 where they depend on the h^2 result |
| `mux` | mu left out of the linearized time derivative | R5 (the target keeps mu), and D0 (the transport's mu coefficient is read from the combination, so the WKB shape loses (1-x^2)^(-s)) |
| `frob` | Frobenius uses x - c = -u(1 + g) in place of -u(1 - g) | F1 |
| `null` | b1 = (1+x)/(1-x) a1 in the parametrization | N0 |
| `dc` | the "test field" combination is computed with delta b, delta c kept | N3 (the difference is then zero) and the check that the test field has no beta, gamma at h^4 |
| `cwrong` | Gamma((1+s)/2)Gamma((2+s)/2) -> Gamma(s/2)Gamma((1+s)/2) in the closed form | D1 at every sample, and D2 and D3 against the shifted set |

Stops: a sympy run past 20 min of wall time is stopped by PID, and the step recorded as not finished; expansions cap
at h^4.

### Addendum to the Stage 2 declarations (written before the Stage 2 script was run)

CLD's large-n form of C (LARGE_D.md, "−2πi 2^(−s−1/2)/(Γ(α)Γ(β)) (n+1)^(s+1/2) e^(−iπΛ)") is stated for complex s = iμω. The
real-s scan here is a different regime (the factor 1/sin(πΛ) replaces e^(−iπΛ)), so the form is not tested. A real-s
statement is derived instead from C = Γ((n+1)/2) Γ(−Λ) 2^s/(√π Γ(1+s)) and Γ(−Λ) = −π/(sin(πΛ) Γ(1+Λ)):

    C = −√π 2^s Γ((n+1)/2) / (sin(πΛ) Γ(1+Λ) Γ(1+s)),   |C| sin(πΛ) Γ(1+s) / (√(π/2) n^(s+1/2))  →  1  as n → ∞,
    with deviation −(s+1/2)²/n + O(n^-2).

| id | check | pass |
|---|---|---|
| D5 | my C at s = 0.6 and n = 100.7, 400.7, 1600.7: r = −C sin(πΛ) Γ(1+s) / (√(π/2) n^(s+1/2)) | \|r − 1\| < 0.03 at n = 100.7, and n·(r − 1) within 10% of −(s+1/2)² = −1.21 at n = 1600.7 |
| D6 | my C at s = 0.6, 0.6 + 0.37i... real s only: C changes sign at each simple pole and zero and nowhere else | covered by D2 (classification) |

D6 is dropped (no separate check). New mutation: `ode` (E4's c·m term sign flipped in the exact F = 0 equations). Declared
to fire D4 (my ODE differs from CLD's), D1 at every sample, D2/D3 (the zero set moves) and D5.

### Addendum 2: working precision of D (written after a test run of D, before the recorded runs)

A test run of Part D with the declared flat 120 digits returned r = −9.4e112 at n = 1600.7 and failed D5 there. The
cause is precision, not physics: the regular solution at z = 1/2 holds the singular branch at a relative size of
2^−Λ ≈ 10^−240 at n = 1600.7, which a 120-digit work space cannot resolve. The pass rules of D1 and D5 are unchanged.
The work space is now 120 + 0.4 n digits (120 at n ≤ 0, 280 at n = 400.7, 760 at n = 1600.7). A test run at n = 100.7 and
smaller (D1, D2, D3, D4) was unaffected: D1 differences were below 1e-90.

| id | check | pass |
|---|---|---|
| D5p | my C at s = 0.6, n = 400.7 and 1600.7, computed at d and at d + 60 digits | relative difference < 1e-30 |

New mutation `lowdps`: the flat 120 digits of the first test run. Declared to fire D5p at n = 1600.7 and D5 at n =
1600.7. It must not fire D1, D2, D3, D4, since those have n ≤ 100.7.

Also corrected before the recorded runs: D0's WKB shape took log of a negative number for x < 1 (a complex Φ); it now
uses log|·|, a constant offset that does not enter the spread.

### Addendum 3: a second ODE control (written after the first recorded mutation runs, before the run it describes)

The recorded run of `ode` (E4's c·m term sign flipped) fires D4 as declared, and then stops at D1's precondition: the
flipped system does not give an ODE with polynomial coefficients of degree ≤ 2 in x, so D1, D2, D3 and D5 were not
evaluated for it. They were declared to fire and did not run. That leaves no control that shows D1 failing through my
own chain. New mutation `ode2`: the coupling (n/2) in E3 and E4 becomes ((n+1)/2), everything else unchanged. The ODE
then keeps the polynomial form, with n replaced by n+1 in CLD's, so C_mine(n, s) = C_CLD(n+1, s).

Declared effect of `ode2`: D4 fails (my ODE is CLD's with n+1), D1 fails at every sample, D2 fails (the poles move to
(n+1)/2 − 1 − j), D5 fails at n = 1600.7. D3 and the zero part of D2 do not fire: the zeros s = −1, −2, … do not depend
on n. The run of the unmutated script is repeated after the edit that adds the flag, so that the script of record is the
one that produced its output.

## Results (Stage 2, recorded 2026-12-25)

Script `light_cone_test_field.py` (copy here, same bytes as worktree commit 41e58fd8 of branch `wip/i363-light-cone`).
Unmutated recorded run `ls_output.txt`: 54 PASS, 0 FAIL, exit 0, 583.2 s on one core at `nice -n 10`, with a second job
running (the `ode2` run) and load 8 to 12 from other sessions on the machine. RSS 81 to 123 MB. The earlier run of the
script before the `ode2` flag took 514 s with the same 54 PASS; the two outputs are equal line for line apart from
timings.

| mutation | elapsed | declared | fired | file |
|---|---|---|---|---|
| `phi` | 530 s | R1, R2, R5 | R1, R2, R5, N0–N3, D0 | `ls_mut_phi.txt` |
| `nexp` | 33 s | R5 | R5, N0, N1, N3 | `ls_mut_nexp.txt` |
| `dcord` | 13 s | R4, R5, R6 | R4, R5, R6, N raised IndexError | `ls_mut_dcord.txt` |
| `bgc` | 50 s | R0, R5 | R0, R5, F1, N0, N1, N3 | `ls_mut_bgc.txt` |
| `char` | 41 s | R7c | R7c, R7d | `ls_mut_char.txt` |
| `mux` | 458 s | R5, D0 | R5 (both fields), N0, N1, N3, D0 | `ls_mut_mux.txt` |
| `frob` | 33 s | F1 | F1 (both parts) | `ls_mut_frob.txt` |
| `null` | 41 s | N0 | N0 | `ls_mut_null.txt` |
| `dc` | 31 s | N3, no-β/γ check | N3, no-β/γ check | `ls_mut_dc.txt` |
| `cwrong` | 429 s | D1, D2, D3 | D1 (worst relative difference 9.0), D2b at both n; D2 and D3 did not fire | `ls_mut_cwrong.txt` |
| `ode` | 160 s | D4, D1, D2/D3, D5 | D4, D1's polynomial-form precondition; D1's comparison, D2, D3, D5 not evaluated | `ls_mut_ode.txt` |
| `ode2` | 467 s | D4, D1 at every sample, D2, D5 at n = 1600.7, not D3 | D4, D4b ×2, D1 (all six samples differ), D2 and D2b at both n, D5 at n = 100.7 and 1600.7, D0; D3 did not fire | `ls_mut_ode2.txt` |
| `lowdps` | 415 s | D5p and D5 at n = 1600.7 only | D5p and D5 at n = 1600.7 only | `ls_mut_lowdps.txt` |

Deviations from the declarations, reported and not fixed: `cwrong` did not fail D2 and D3, which scan my own C and do not
use the closed form. `ode` stopped at D1's precondition, so four declared checks never ran for it; `ode2` was added for
that, declared in Addendum 3 before it ran. `bgc`, `char`, `phi`, `mux`, `dcord` fired more than declared (the extra
checks depend on the same input). Mutations other than `ode2` were run on the script before the `ode2` flag was added;
the edit adds one flag to the part D derivation, and the unmutated output is unchanged (diff above), so they were not
rerun.

`graph_c_scan.py` (with the vendored `data_graphs.py`) draws `c_scan_n18p5.svg`: C(n, s) at F = 0 and n = 18.5 from
CLD's closed form, zeros at s = −1 … −4 and poles at s = n/2 − 1 − j. The closed form stands in for my chain, which
agrees with it to 1.8×10⁻⁹² (D1).
