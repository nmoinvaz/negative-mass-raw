# I529-rpi5: independent static-star solver for the alpha_0 = 1.30 and 1.10 backgrounds: checks, bars, mutations, independence record

Machine: rpi5-ubuntu (Raspberry Pi 5, 4 cores, 8 GB, shared with choptuik-large-d; one process of mine at a time, nice 10).
Issue: https://github.com/nmoinvaz/negative-mass/issues/529 (re-solve the alpha_0 = 1.30 and 1.10 backgrounds with a static-star
solver that shares no code with #6 to #520; follows from #501's recommended task 2).
Code: `phase2/nonradial/indep_star529*.py` on branch `wip/i529-background`, commits 6c48d9c, 3115bb3, b5f4819 (the launcher writes
the commit it ran into `logs/code_commit.txt`). Environment: Python 3.14.10, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0.
Everything below is **numerical evidence** unless marked *checked symbolically* (a sympy identity, exact).

Layout: `scripts/` (copies of the four code files and `launch_I529.sh`), `logs/{eqs,planted,real,compare}/` (the official
runs, none overwritten), `logs/exit_codes.txt` (exit code and wall time of every official command), `logs/stderr.txt`,
`logs/dev/` (development runs, see Disclosures; not evidence), `data/` (`real_<alpha>.json` result of record,
`real_<alpha>_N8000.npz` the finest solution, `real_<alpha>_mut_<m>.json` mutated solves), `data/dev/` (development).

## Declaration (written before the real stars were solved and before the snapshots at 1.10 and 1.30 were opened)

### The code

```
indep_star529_eqs.py   Einstein tensor and T_ab from the action with sympy; first-order system in (psi, u, m, nu), the
                       central series; checks E1, E2, E3; generate() writes indep_star529_gen.py
indep_star529_gen.py   generated: rhs, Jacobian (16 d f/d y, then 4 d f/d omega), series coefficients
indep_star529.py       params, mapped mesh, Newton with analytic sparse Jacobian (SuperLU), observables, Richardson
indep_star529_run.py   the checks below; `--run={eqs,planted,real,compare} --alpha --mutate`
```

Model: V(z) = z/2 - Lam z^2/4 + mu z^3/6, z = |Phi|^2, Lam = 10240, mu = Lam^2/4.8, Q = 8 pi eps with eps = -1 (phantom),
Phi = phi(r) exp(-i omega t), metric -A dt^2 + B dr^2 + r^2 dOmega^2, A = exp(nu), B = 1/(1 - 2 m/r). State (psi = ln phi,
u = psi', m, nu). Left boundary r0 = 1e-3 with the first central series (u0 = r0 c/3, m0 = Q rho r0^3/6); right boundary
u(R) = -k - 1/R, k = sqrt(1 - omega^2), and nu(R) = ln(1 - 2 m(R)/R). Closure: nu(r0) = 2 ln alpha_c (alpha_0 = the central
lapse), omega the eigenvalue. Discretization: global trapezoid collocation in a uniform mapped variable s on N cells;
the error is even in the step, so Richardson over N = 1000, 2000, 4000, 8000 gives the tableau of orders 2, 4, 6 (R3 in the
logs is the order-6 entry, R2 the order-4 entry). omega and M = m(R) are reported as the order-6 value.

**What an error bar is here.** `|R3 - R2|` is the spread between two extrapolation orders of this one discretization. It is
neither a rigorous bound nor a spread over fit choices. The snapshots are `scipy.integrate.solve_bvp` outputs on the same
equations, limited by their tolerance; D1 and D2 estimate that error by polishing, which is also not a bound.

### Independence record

Allowed by the task and done: the equations and constants of `phase2/nonradial/background.py` and `phase2/boson_star.py` were
read (LAM, MU, eps = -1, the static-star variables and the boundary conditions in its `bcs`); nothing was imported or copied
from them, from any star solver of #6 to #520, or from `indep_polar501_bg.py` (only its `bgq` and `bglam` definitions were
read, by grep, and agree with the mutations here: bgq is Q -> -Q, bglam is Lam -> 0). `phase2/mass_check/RESULTS.md` and
`iso_star_output.txt` were read for the planted references (printed numbers only; the isotropic-coordinate code was not read).
`indep_polar501.md` and `I501-rpi5/README.md` were read for the task. The snapshot files `I6-mac/stars/snap/star_a*.npz` were
opened: their keys, and the arrays at alpha_0 = 1.15, 1.20 and 1.25 (development stars); at 1.10 and 1.30 only `R` and the
central lapse. The auto-memory index loaded at the start of the session names the #501 handover; it holds no omega or M of
these stars.

**What the two background codes share.** The model and its constants; the formulation as a first-order system in
(psi, u, m, nu) with the central lapse as the closure and omega as the eigenvalue; the left boundary convention (first central
series at r0 = 1e-3) and the right boundary form (u = -k - 1/R, nu from m), which I took from reading `bcs`; the equations
being the same equations, so a common mistake in the stated problem (not in the transcription) would be shared. **Not shared:**
the derivation (own sympy Einstein tensor and T_ab from the action, checked against a hand form by E1 and against the
theta-theta equation by E2), the code, the discretization (global collocation with Richardson against solve_bvp's collocation),
the Newton solve, the mesh, the observables (a Komar mass as a second route to M). R8 and D1/D2 use `solve_bvp`, the method that
made the snapshots, on my equations; they test the discretization, not the model.

### Disclosures (what was known or seen before this declaration)

- Development runs at alpha_0 = 1.15, 1.20 and 1.25 were compared with their snapshots before the bars below were written;
  the gaps seen are in the table under "Prediction". Those runs used earlier versions of the run script; their logs are in
  `logs/dev/scratch_dev529{a..e}` and are not evidence. `logs/dev/{real,compare}_*` (1.15, 1.20, 1.25) predate the R3 fix, so
  their R3 line is the vacuous one; `scratch_dev529e` holds the last development runs, after it.
- A coarse development run (N = 1500) at alpha_0 = 1.10 printed omega = 0.431260 and M = -0.95036 before the declaration.
- The table of alpha_0, omega, M printed in `phase2/mass_check/RESULTS.md` was read at the start, so the target values of both
  stars were known to the printed digits.
- During development R3 (outer radius) was found to be vacuous: it printed an exact shift of 0.0 because the mesh keywords
  carried the old R. Found from the zero, fixed in the run script, and `r_short` now makes it fire. The check names below
  are those of the final script. Unknown `--mutate` names now exit with an error instead of running clean.
- C1 and C2 originally compared only the clean star; with a solve mutation they now compare the mutated own star, so the four
  solve mutations can fire them.
- The bars were set after the development runs. They were not changed after the planted or real runs below.

### Checks, bars, mutations

Dev effect = what the mutation did in a development run (alpha_0 = 1.20 unless stated), computed before this declaration.
Every check below that is not marked otherwise must pass on a clean run (exit code 0); a mutated run must exit 1 on the
checks named.

| ID | check | bar | mutation | dev effect of the mutation |
|---|---|---|---|---|
| E1 | derived system minus hand form, 4 components, `simplify` (*checked symbolically*) | exactly 0 | `hand_q` (Q -> -Q in the hand nu') | nu' component nonzero |
| E2 | theta-theta equation after the system holds (*checked symbolically*) | exactly 0 | `kg_half` (Lam -> Lam/2 in the Klein-Gordon row) | residual Q Lam r^3 u (...)/16 |
| E3 | central series solves the system, 13 orders (*checked symbolically*) | exactly 0 | `a2` (a2 x 1.001) | 4 orders nonzero |
| E4 | generated rhs, Jacobian, series vs sympy at 6 random states | worst relative <= 1e-11 | `gen` (nu' x (1 + 1e-6)) | 1.0e-6 (clean 4.1e-13) |
| P1, P2 | planted stars, Lam != 0: eps = +1, omega = 0.75 and eps = -1, omega = 0.7603; phi_c = 0.019720373, M = 0.0146260 and phi_c = 0.019664245, M = -0.0145805 (isotropic code, printed) | relative phi_c <= 1e-5, M <= 1e-4 | `bgq`, `bglam` | bgq: P1 no convergence, P2 phi_c rel -1.65e-3, M rel -1.95; bglam: no convergence |
| P3 | flat space (Q = 0, omega = 0.75, R = 30): collocation phi_c vs DOP853 single shooting with bisection | relative <= 1e-9 | `shoot_mu` (mu x 1.001 in the shooting only); `bglam` also fires | shooting bracket does not straddle (clean 9.2e-12) |
| P4 | planted: Komar mass minus m(R) | absolute <= 1e-9 | `komar_half` | -7.3e-3 / +7.3e-3 |
| P5 | planted: `|R3 - R2|` of phi_c and M | relative <= 1e-9 | `n_coarse` (levels 30, 60, 120, 240) | 2.3e-8 / 2.3e-7 |
| R1 | `|R3 - R2|` of omega and M | absolute <= 2e-10 | `rich_odd` (factor 2 per halving, not 4) | 3.4e-11 / 1.1e-9 |
| R2 | Komar mass minus m(R) | relative <= 1e-9 | `komar_half` | 1.6 |
| R3 | outer radius R + 20: shift of omega and M | absolute <= 5e-10 | `r_short` (R - 30) | 2.5e-3 / 4.3e-2 |
| R4 | other mesh family (hw 0.4, hb 1.5, q 1.2, sig x 1.25): shift | absolute <= 5e-10 | `n_coarse` (levels 60 to 480 on it) | 6.1e-10 / 1.4e-8 |
| R5 | perturbed seeds (psi +-0.02, nu +0.02) at N = 4000: at least 2 of 3 converge, shift | absolute <= 1e-10 | `seed_big` (0.6) | 1 of 3 converge |
| R6 | first law dM = eps omega dN by finite differences in alpha_c, delta = 0.0025 and 0.00125 | relative <= 1e-5 at 0.00125; ratio of the two residuals in 3 to 5 (delta^2) | `fl_sign` | residual -2.0 |
| R7a | scaling (phi, Q, Lam, mu) -> (c phi, Q/c^2, Lam/c^2, mu/c^4), c = 2: residual at the scaled solution | max abs F <= 1e-11 | `scale_q` (Q / c) | 5.3e-3 |
| R7b | same with c = 1.02: Newton from the unscaled seed, shift of omega, M, ln phi_c | absolute <= 1e-9 | `scale_q` | omega 7.5e-4, M 4.2e-2 |
| R8 | `solve_bvp` tol 1e-10 on my equations from my solution | absolute <= 2e-9 in omega and M | `bvp_q` (Q -> -Q there) | status 2, d omega 42 |
| M1 | solve with a mutated equation set from the clean seed: shift of omega and M; passes only if it equals the clean star | each <= 1e-8 | `bgq`, `bglam`, `qeps` (Q x (1 + 1e-6)), `lameps` (Lam x (1 + 1e-6)) | bgq, bglam: no star near the clean one (norm of F 2.9e-2, 4.4e-2); qeps: omega +3.78e-8, M +2.13e-6; lameps: omega -3.04e-6, M -1.68e-5 |
| C1, C2 | omega and M of the snapshot minus own (C1, C2 of the issue) | absolute <= 1e-8 each | the four solve mutations of M1 (the mutated own star is compared) | qeps: -3.8e-8, -2.2e-6; lameps: 3.0e-6, 1.7e-5; bgq, bglam: no star, FAIL |
| D1 | `solve_bvp` at tol 1e-8 from the snapshot nodes leaves the snapshot in place (diagnostic of cause, not an acceptance criterion) | status 0 and shift <= 0.1 of the gap or 1e-10 | the four solve mutations | bgq, bglam: status 1, 2; qeps, lameps: shifts as M1 |
| D2 | `solve_bvp` at tol 1e-10 from the snapshot nodes lands on the own value (diagnostic) | status 0 and <= 5e-9 | the four solve mutations | as D1 |

Each bar passes the development stars by at least a factor 2 and is crossed by its mutation in the development run (R4 and
P5 by a factor of 1.2 and 100 or more); C is the issue's 1e-8, taken as absolute and also reported relative; D1 and D2 were
set from the development gaps.
C1 and C2 apply at each of the two stars; the acceptance criterion "omega and M within 1e-8 of each snapshot" is MET only if
all four pass.

### Prediction (written before the real stars were solved)

Snapshot minus own at the development stars (no pre-registered bar; same code, no mutation):

| alpha_0 | omega gap | M gap | M gap, relative | D1 | D2 | snapshot nodes |
|---|---|---|---|---|---|---|
| 1.15 | 8.3e-11 | -3.7e-9 | -1.9e-9 | pass | pass (8.3e-11) | 5128 |
| 1.20 | 2.1e-10 | -3.5e-8 | -1.1e-8 | pass | pass (3.2e-10) | 4983 |
| 1.25 | 4.9e-10 | -1.3e-7 | -2.8e-8 | pass | pass (3.7e-10) | 4568 |

The snapshots are fixed points of `solve_bvp` at tol 1e-8 (D1) and polishing at 1e-10 lands on my values (D2); the M gap
grows by a factor 9.6 then 3.8 per 0.05 in alpha_0. Predicted: omega passes C1 at both stars (gap about 1e-9 at 1.30);
M at 1.10 passes C2 (gap of order 1e-9 or less); **M at 1.30 fails C2 at the literal absolute bar of 1e-8**, with a gap of
about 5e-7 (range 3e-7 to 1e-6), and D1 and D2 pass. The acceptance criterion is then NOT MET for M at 1.30, and the closing
comment says so; the bar is not moved and no run is repeated with other settings to change the gap. If the prediction fails
(M at 1.30 inside 1e-8, or D1 or D2 failing), that is reported as it is.

### Run order (`scripts/launch_I529.sh`, one detached unit `nm-i529-suite`, nice 10)

1. `--run=eqs` clean, then `--mutate=hand_q`, `kg_half`, `a2`, `gen`. A clean failure stops the suite.
2. `--run=planted` clean, then `--mutate=bgq`, `bglam`, `komar_half`, `shoot_mu`, `n_coarse`. A clean failure stops the suite
   and is reported (planted first).
3. `--run=real --alpha=1.10` and `1.30` clean (no snapshot is read), then at each alpha the mutations `qeps`, `lameps`,
   `bgq`, `bglam`, `fl_sign`, `scale_q`, `bvp_q`, `komar_half`, `rich_odd`, `r_short`, `seed_big`, `n_coarse`.
4. `--run=compare --alpha=1.10` and `1.30` (first read of the two snapshots' omega and M), then the four solve mutations.

Expected exit codes: clean runs 0, except `compare` at 1.30 (1, predicted C2); every mutated run 1 on the checks of the table.
A mutated run that exits 0 is a check that cannot fire and is reported as such.

## Results

Suite `nm-i529-suite` (one detached unit, nice 10, one process at a time, load 1.0 to 1.4), 2026-12-03 05:19:37Z to
05:27:54Z, 47 runs, code commit in `logs/code_commit.txt`. Every number below is in `logs/`; `phase2/nonradial/
indep_star529_record.sh` prints them (`indep_star529_output.txt` in the code repository). Status word: *numerical
evidence*.

### Acceptance criteria of the issue

| criterion | verdict | numbers |
|---|---|---|
| planted star with Lam != 0 passes first (P1 to P5) | met | eps = +1 and -1 at Lam = 10240: phi_c rel 7.8e-8 and 7.6e-8, M rel 2.9e-6 and 2.3e-7; Komar minus m(R) 1.3e-15; flat-space shooting 9.2e-12; 5 of 5 mutations exit 1 |
| omega within 1e-8 of the snapshot (C1) | met at both stars | 1.10: -3.7e-10; 1.30: +2.0e-10 |
| M within 1e-8 of the snapshot (C2) | **NOT MET at both stars** | 1.10: -2.72e-8 (relative -2.9e-8); 1.30: -4.95e-8 (relative -7.6e-9) |
| bgq and bglam shift omega or M beyond the bar | caught, shift not measurable | no star near the clean one: Newton from the clean seed stops at max abs F 3.5e-2 (bglam), 4.4e-3 (bgq) at 1.10 and 5.9e-2, 3.7e-2 at 1.30; solve_bvp from the snapshot nodes status 2. The 1e-6 relative mutations qeps and lameps shift omega, M by 5.8e-8, 6.8e-7 and -2.7e-6, -4.1e-6 at 1.10, 3.0e-8, 4.2e-6 and -3.3e-6, -3.7e-5 at 1.30 |
| what the two codes share is recorded | met | below |

### Own values

| alpha_0 | omega (R3) | R3 - R2 | M (R3) | R3 - R2 | snapshot omega | snapshot M | snapshot nodes, R |
|---|---|---|---|---|---|---|---|
| 1.10 | 0.4312526775443 | 2.8e-13 | -0.9503982480637 | 1.0e-12 | 0.431252677178 | -0.950398275307 | 1973, 60 |
| 1.30 | 0.4328271210967 | 5.9e-15 | -6.501539941048 | 1.9e-13 | 0.432827121298 | -6.501539990528 | 4492, 72.43 |

The own values agree with the digits printed in `phase2/nonradial/compact_polar_output.txt` (omega to 9 digits, N to 6, M to
7 at both stars). R1 to R8 pass at both stars (R2: Komar mass minus m(R) -6.0e-11 and 8.7e-13 relative; R8: `solve_bvp`
at tol 1e-10 on my equations from my solution, 6.4e-11 and 3.3e-14 in M).

### Cause of the C2 failure (diagnostics D1, D2; not acceptance criteria)

D1 passes at both stars: `solve_bvp` at tol 1e-8 from the snapshot nodes leaves it in place (shifts 4.6e-14 and 0). D2
passes: `solve_bvp` at tol 1e-10 from the snapshot nodes lands on my values within 1.1e-10 (1.10) and 2.3e-10 (1.30), the
largest of omega and M. The snapshot is a tol-1e-8 solution of these equations, and its M is off from the converged value by
2.7e-8 and 4.9e-8, which is the order of the tolerance. This is the same operation as `compact_polar.py`'s "T10" (a re-solve
at 1e-10 from the snapshot), run on my equations; T10 itself was not run. The omega gap (3.7e-10, 2.0e-10) is 74 and 246 times smaller than the M gap;
the reason was not tested.

### Prediction against result

| prediction | result |
|---|---|
| omega passes C1 at both stars | hit: 3.7e-10, 2.0e-10 |
| M at 1.10 passes C2 (gap 1e-9 or less) | **missed**: 2.7e-8 |
| M at 1.30 fails C2, gap about 5e-7 (3e-7 to 1e-6) | fails as predicted; gap 4.9e-8, a factor 6 below the range |
| D1 and D2 pass | hit at both stars |

The prediction extrapolated the gap of the three development stars, which grows with alpha_0 (3.7e-9, 3.5e-8, 1.3e-7). It does
not grow monotonically: the stars at 1.10 and 1.30 sit at 2.7e-8 and 4.9e-8. The 1.10 snapshot has 1973 nodes against 4492
to 5128 at the other four stars; whether the mesh explains the gap was not tested.

### Exit codes

Expected and found for all runs except two: `compare --alpha=1.10` exits 1 (C2; predicted 0), and
`real --alpha=1.10 --mutate=rich_odd` exits 0 (predicted 1).

| stage | runs | exit 0 | exit 1 | note |
|---|---|---|---|---|
| eqs | 5 | clean | 4 mutations | E1 to E4 |
| planted | 6 | clean | 5 mutations | bgq, bglam, komar_half, shoot_mu, n_coarse |
| real, 1.10 | 13 | clean, rich_odd | 11 | `rich_odd`: R1 not fired, M spread 1.7e-10 against the 2e-10 bar; R1 is shown able to fire only at 1.30 |
| real, 1.30 | 13 | clean | 12 | `rich_odd` fires R1 (3.5e-9), R3, R4 |
| compare | 10 | 0 | 10 | clean C2 FAIL at both stars; all eight solve mutations FAIL C1, C2, D1, D2 |

### What the two codes share

The model and constants (V(z), Lam = 10240, mu = Lam^2/4.8, Q = 8 pi eps), the formulation (first-order system in
(psi, psi', m, nu), lapse closure, omega as eigenvalue), the left and right boundary conventions (read from the snapshot
solver's `bcs`), and the snapshot files as the reference. Not shared: the derivation (sympy from the action, E1 to E3
against a hand form), the code, the discretization (global trapezoid collocation with Richardson to order 6, analytic
sparse Jacobian, SuperLU), the mesh, the Newton solve and the observables (M from m(R) and from the Komar integral). R8, D1
and D2 use `solve_bvp`, the snapshot's own method, on my equations. The solver sources named in the independence rules were
not imported; their equations and constants were read.
