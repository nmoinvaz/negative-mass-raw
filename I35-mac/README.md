# I35-mac: the 1/n parity induction for the ghost test field (delta c = 0), checked symbolically

Machine: the coordinator's Mac (Apple M5, macOS, shared and loaded), runner `negative-mass-mac-i35`, issue
https://github.com/nmoinvaz/negative-mass/issues/35. Code: worktree `~/Source/negative-mass-i35`, branch
`wip/i35-parity-test-field`: `notes/wormhole_next/parity_test_field.py` (the check, its controls and mutations) and
`parity_test_field.sh` (the runner of record). Script of record: commit 50e9fa8 unless a later commit is named below.
choptuik-large-d (CLD) is read-only, the clone `~/Source/negative-mass-i34-cld` at 82e991a0: `solver/largeD_expand.py`
and `solver/inner_pert/expand_pert.py` are read and executed from their text, never edited on disk and never written
to. Python 3.14 with sympy 1.14 (`~/Source/negative-mass/.venv`), `PYTHONDONTWRITEBYTECODE=1`. One process at a time,
`nice -n 10`. The runner `parity_test_field.sh RAWDIR` writes `NAME_runNN.log`, `.err`, `.rc` here, numbers reruns and
overwrites nothing. Files named `dev_*` are the development runs that gave the effects of the mutations below.

Status: finished. Criteria declared below, before the runs of record (`run_*`, `ctl_*`). All eight runs of record
came out as declared. Script of record commit 50e9fa8 for every run; the note and its log are at ba0b615.

## What is checked

Setting. n = D - 2, eps = 1/n, x the self-similar radius, p = eps^(1/2) P, m = eps^(1/2) M, S = P + M, D = P - M,
c = 1 - sum eps^k G_k, b - 1 = B, omega = sum eps^k w_k. CLD's exact equations (README, `hp/src/model.rs`) with
G = (n-1) c B:

    E1  x c_x = G        E2  x B_x = (1+B)(p^2+m^2) - (n-1)(1+B) B
    E3  x(x-c) p_x = -x d_tau p + G p - c p + (n/2) c (p+m)
    E4  x(x+c) m_x = -x d_tau m - G m + c m - (n/2) c (p+m)

A growing perturbation e^{mu tau} f(theta) has d_tau -> mu + omega d_theta, mu = sum eps^k mu_k, f and the mu_k free.
E3, E4 are linear in (p, m) given (c, B). A massless test field on the background obeys them with the background
(c, B): the test field is the linearization with dc = dB = 0 and no E1, E2 for its own amplitude (**argued**: a second
massless field's wave equation on the same metric; E3, E4 themselves are CLD's, not rederived here). The full
linearization (CLD's `expand_pert.py`) keeps dc, dB.

Method (a re-implementation, not CLD's code with a flag). Series in eps of pairs (background, perturbation) with
eta^2 = 0; the sum and difference of E3, E4 are rederived from E3, E4 (not copied):

    sum:  x c D_x - c D = x^2 S_x + x d_tau S - ((1-eps)/eps) c B D
    diff: S = eps [x^2 D_x - x c S_x + x d_tau D] / (c (1-eps)(1+B))

At order k: B_{k+1} from E2 (algebraic), G_k from E1 (integrated from x = 1, G(1) = 0), S_k from diff, D_k from sum,
D_k = x int R_k/x^2 + x K_k(theta). A term x^0 in the E1 forcing (log x in c) or x^1 in R_k (x log x at the centre)
is a solvability condition. The test field is the same code with dB = dG = 0 forced.

Order. N = 2 is CLD's `expand_pert.py` order (the order the issue asks for). N = 3 and N = 4 are run as well, N = 4
only if its development run finishes well inside the 2 h cap.

## Criteria (declared before the runs of record)

Every run prints C1 to C5 and `FAILED: <list>`; exit 1 if any fails.

| | criterion | passes when |
|---|---|---|
| C1 | solvability | no x^0 term in any E1 forcing and no x^1 term in any R_k, background and perturbation, k <= N, with mu_k, w_k, f, F, K_k and Kt_k symbolic. The run also prints that mu_0..mu_{N-1} occur in the series, so a condition could have involved them |
| C2 | structure (the induction's hypothesis, asserted) | S_k even in x from x^2; D_k - x K_k odd from x^3; G_k, B_k even with G_k(1) = 0; dG = dB = 0 for the test field |
| C3 | exact equations in raw form | the series put into E1 to E4 as written (not the sum/difference recast), with the background (c, B) also for the perturbation, leaves residuals whose first nonzero order is eps^(N+1) for E3, E4 (background and perturbation) and eps^(N+2) for E1, E2. The nonzero order makes the check non-vacuous |
| C4 | planted truth | the background equals `largeD_expand.py` (B, G, S, D, k <= N) and `expand_pert.py` with the sign of G restored (k <= min(N,2)); in the full-linearization mode the perturbation equals `expand_pert.py` with the sign restored |
| C5 | inner limit, independent code | the top-degree part of every outer order (x^(2k+1) of D_k, x^(2k) of S_k and of G_k, background and perturbation) equals the s = r^2/(2n) series of the inner heat system Y_t = cS, S_t = c(Y_s + Y^3/4), c_s = c Y^2/4; for the test field Psi_t = c Sigma, Sigma_t = c(Psi_s + a Y^2 Psi) with a = 1/4. Dictionary: xi = sqrt(eps) x, s = xi^2 e^(-2 tau)/2, y = sqrt(s) Y, sigma = sqrt(2) s S, checked on the background first (d_1 = w^2 F'' + 3 w F' + 2 F - 2 F^3, c = 1 + F^2 xi^2, S_1 = 2 x^2 (F + w F')). The two sides share no equation, variable or expansion |

What each criterion does not do. C1 and C2 are the parity induction for N steps; the all-orders statement is the
induction argument, written out in the note, and is not run. C5 tests the identification of E3, E4 with the notes'
inner reduction at the leading power of x of each order, not the lower powers.

## Predictions (declared before the runs of record)

Test field, orders 2, 3 and 4: C1 to C5 pass. Perturbation series, first order, with L = mu_0 + omega_0 d_theta:

    dS_1 = 2 x^2 (L + 1) f,    dD_1 = x^3 [(L+1)(L+2) f - 2 F^2 f] + x Kt_1,    dG_k = dB_k = 0.

The full linearization has -6 F^2 f in place of -2 F^2 f (the cubic's 3/4 against 1/4 of the notes' section 1.5).

Controls, each run once at N = 2 with the failed criteria that must come out (computed in the development runs below
before being declared here):

| run | what is broken | must fail | must pass | first effect |
|---|---|---|---|---|
| `--planted` | nothing: the full linearization (dc != 0) against CLD and against the inner full linearization (cubic 3/4 with dc) | none (C3's perturbation part is not asked) | C1 to C5 | |
| `--mutate=dc` | the full linearization is read as the test field: C3 and C5 use the test-field references | C3, C5 | C1, C2, C4 | D_1: -6 F^2 f against -2 F^2 f |
| `--mutate=cubic34` | the inner reference is the dc = 0 linearization, whose cubic is 3/4, not the test field's 1/4 | C5 | C1 to C4 | D_1: -2 F^2 f outer, -6 F^2 f inner |
| `--mutate=mux` | the factor x dropped from the mu terms of the perturbation's sum and difference equations; the background is untouched | C1, C2, C3, C5 | C4 | condition 2 mu_0^2 f at order 1 |
| `--mutate=taunox` | the factor x dropped from every d_tau term, background included | C1, C2, C3, C4, C5 | | conditions 2 omega_0^2 F'' (background) and 2 (mu_0 + omega_0 d_theta)^2 f |

**The issue's wording.** The issue asks that "the 3/4 coefficient, or a delta c != 0 term, makes it fail". Predicted
here instead: neither makes the solvability criterion C1 fail. CLD's own `expand_pert.py` finds no condition for the
full linearization (dc != 0, cubic 3/4), and `--planted` here reproduces that. The parity induction does not see the
coefficients. These two controls fire on the identification criteria (C3, C5): the series that solves the full
linearization is not the test field. The controls that fire C1, and make a condition on mu appear, are the
parity-breaking ones (`mux`, `taunox`).

## Development runs (not runs of record)

All at N = 2 unless stated, on `parity_test_field.py` as of its first commit; scratch logs copied here as `dev_*`.

| file | what | result |
|---|---|---|
| `dev_cld_expand_pert_2.log` (+ `.time`) | CLD's `expand_pert.py 2`, unedited, 4.5 s | 0 conditions; dG_1 = 2 (x^2 - 1) F f |
| `dev_planted.log` | `--planted` | C1 to C5 pass, 20.7 s |
| `dev_dc.log` | `--mutate=dc` | C3, C5 fail; C1, C2, C4 pass; first mismatch D_1 pert x^3, outer -6 F^2 f, inner -2 F^2 f; raw residual of the test-field equations first nonzero at eps^2 |
| `dev_cubic34.log` | `--mutate=cubic34` | C5 fails (D_1, D_2, S_2 pert); C1 to C4 pass |
| `dev_mux.log` | `--mutate=mux` | C1 fails: 2 mu_0^2 f at order 1, mu_0 (2 mu_0 F^2 f + mu_0 Kt_1 + 4 mu_1 f) at order 2; C2, C3, C5 fail, C4 passes |
| `dev_taunox.log` | `--mutate=taunox` | all five fail; four conditions, background included |
| `dev_o3.log` (+ `.time`) | N = 3 | C1 to C5 pass, 114 s |
| `dev_o4.log` (+ `.time`) | N = 4 (run on the script with `mux` added) | C1 to C5 pass, 919 s, so N = 4 is run of record |

Not saved: the first run at N = 1 and the first run at N = 2, which were printed to the terminal. They found two
faults in the script, both fixed before the logs above: C3's expected order for E1, E2 used the series list length where N + 2 was meant,
and C4 as first written failed on G_1 (next section).

## Discrepancy with CLD, reported and not fixed

`solver/inner_pert/expand_pert.py` lines 128-129 integrate `rhs / x` for G_k, where `solver/largeD_expand.py` line 92
integrates `-rhs / x` (E1 gives x G_x = -[(1-eps) c B]_{k+1}). Its c = 1 - sum eps^k G_k therefore has the wrong sign of
G, breaks E1 at order 2 and differs from `largeD_expand.py` in G_1, G_2, S_2 and D_2 (the run prints these as a RECORD
line, not as a criterion). The absence of conditions it reports is unaffected (parity does not depend on the sign), and
`solver/inner_pert/pert_check3.py`, the numerical check of lambda = 2 in Proposition 5, is separate code. C4 runs
`expand_pert.py` from its text with those two integrands' sign restored, and also unedited for the record. No action
is taken in CLD.

## Results of record

`summary_01.txt`, `summary_02.txt` (runner output: declared failed set against the one that came out), logs
`NAME_run01.{log,err,rc}`, all stderr empty. Wall times at nice 10 on the loaded Mac.

| run | exit | s | failed | declared | |
|---|---|---|---|---|---|
| `run_o2` (N = 2, series printed) | 0 | 20 | none | none | as declared |
| `run_o3` (N = 3) | 0 | 118 | none | none | as declared |
| `run_o4` (N = 4) | 0 | 862 | none | none | as declared |
| `ctl_planted` | 0 | 20 | none | none | as declared |
| `ctl_dc` | 1 | 20 | C3, C5 | C3, C5 | as declared |
| `ctl_cubic34` | 1 | 20 | C5 | C5 | as declared |
| `ctl_mux` | 1 | 18 | C1, C2, C3, C5 | C1, C2, C3, C5 | as declared |
| `ctl_taunox` | 1 | 16 | C1 to C5 | C1 to C5 | as declared |

Test field: C1 to C5 pass at N = 2, 3, 4. Raw residuals first nonzero at eps^(N+1) for E3, E4 (background and
perturbation) and eps^(N+2) for E1, E2. First orders: dS_1 = 2 x^2 (L+1) f, dD_1 = x^3 [(L+1)(L+2) f - 2 F^2 f] + x Kt_1,
dG = dB = 0, as predicted. `run_o2` also printed the RECORD line on `expand_pert.py`'s sign of G.

The `dc` and `cubic34` controls of the issue do not fail C1 (no solvability condition for the full linearization), as
predicted above. A condition on mu appears with `mux` (2 mu_0^2 f = 0 at order 1) and `taunox`.

Reproduce from the worktree: `notes/wormhole_next/parity_test_field.sh RAWDIR`; the note
`notes/wormhole_next/parity_test_field.md` lists each command. N = 4 needs about 15 min.
