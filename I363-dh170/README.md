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
