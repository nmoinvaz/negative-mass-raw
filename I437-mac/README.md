# I437-mac: cause of #379's RD6 shortfall at cutoff V >= 18

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, shared and loaded; `~/Source/negative-mass/.venv`, Python 3.14, mpmath, sympy). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i437-me` (Claude Code, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/437 ("Find the cause of #379's RD6 shortfall at cutoff V >= 18"), a follow-up of https://github.com/nmoinvaz/negative-mass/issues/379.
Worktree `~/Source/negative-mass-i437`, branch `wip/i437-g9-followups` (from origin/main e56e5c7, which carries #379).

## What this folder holds

Logs (`*.log`, `*.err`, `*.rc`) of the checks and their controls. Reruns are numbered (`dev_NN`, `run_NN`, `ctl_*`, `explore_NN`); nothing is overwritten.

## Task and inputs

Quoted from the issue: plant an integrand with a known integral and the same u-growth at the cutoff on the same grid and see whether the error ∝ u appears; then test the tail treatment of the Laurent integrand. **Acceptance: the planted case reproduces the V scan to a digit, OR RD6 ≥ 30 on a grid at V 18 after the cause is removed; a mutation that reintroduces the cause fires.**
Inputs, all from #379 (imported, read-only): `omega7_g9*.py` (chain, Laurent integrand I in u = tan θ, the 190 integrations by parts F with I_final = I − dΣF, the boundary terms B[F] = FP_{π/2}F − FP_0F, `check_rd6`), `PanelK` of `order8.py`, and `I379-mac/chain_weights_cache.pkl` (the chain's weights only).
RD6 of #379: quadrature of I against ΣB + quadrature of I_final at Ω₇ = 0 and 1/2, grid N 40, w 1/2, cutoff V (u_V ≈ e^{V²/2}), 140 digits. #379's scan (digits, N 40, w 1/2): V 8: 5.8, 10: 12.0, 12: 20.3, 14: 30.5, 16: 41.5, 18: 28.4, 20: 11.7, 24: 0.0. From V 16 the difference is ∝ u_V, with a coefficient that does not depend on the working precision up to 300 digits and hardly on N (29.4 at N 60).
No number of #315 is used.

## A0. Disclosure: two looks at the data before this README's checks

Before the checks below were written, two exploratory scripts read the integrand's node values at the last nodes of the RD6 grid (no check, no bar). Their logic is `omega7_g9_followups_437_explore.py`; its rerun is `explore_01.log`. What they showed, for the record:

- I has 321 monomials, net power of u from −2 to 2; I_final has 76 and no u. Node values at V 18 (N 40, w 1/2, 140 digits): I/u² ≈ −5.1e-91 … −5.7e-91 at the last four sampled nodes; quad I − (ΣB + quad I_final) = −1.27e-20, so diff/u_V = −5.6e-91. At V 20: I/u² ≈ −7.7e-91 … −8.5e-91, diff/u_V = −8.4e-91. At V 16: diff/u_V = 2.4e-89 (not the value of I/u² at the last node, 4e-91).
- At V 18 the monomials of net power u² sum, at the last node, to the whole value of I there (−2.9e50); their largest single terms are ~6e150, so they cancel by 100 of 140 digits.
- So at the last nodes I ≈ c·u² with c ≈ −5e-91 where the analytic I/u² should be far smaller, and ∫c u² dθ = c u_V. The cause of c is **not** known: a node-value error of a generator, the tail treatment, or the quadrature are all open.

Consequence for this task: the planted checks below are declared **after** having seen this, so they cannot claim to be blind to it. They are written to separate the candidates, with bars set from the arithmetic of the grid (a node error of c ~ 1e-91 is what we ask them to see or not see), not from the data.

## Stage 1 checks and bars (declared before the stage-1 script is run)

Script `notes/wormhole_largeD/omega7_g9_followups_437.py`, run from that directory; `--mutate=NAME` for controls; exit 1 when a check fails. Grid as #379's scan: N 40, w 1/2, 140 digits, Ω₇ = 0 unless stated.

| id | check | bar |
|---|---|---|
| H0 | the harness reproduces #379's V scan: RD6 digits (the smaller of Ω₇ = 0, 1/2) at V = 8, 10, 12, 14, 16, 18, 20, 24 | each within 0.15 of 5.8, 12.0, 20.3, 30.5, 41.5, 28.4, 11.7, 0.0 |
| ID | I − I_final = d(ΣF) over the 190 recorded steps, as an exact identity of polynomials in the generators (`ibp.deriv`) | difference has no monomial |
| PLANT | planted antiderivatives F = u·g, g ∈ {1, lt, lt², lt³, lt⁴, th, C, lt·C, D3, K2, K3, N2, N3, MX, NL}, I = dF through `ibp.deriv`, valued and integrated by the same `valuesX` and `integral` as the real I on the same grid; the known integral is F(θ_V) − F(0) with F(0) = 0 (u = 0); error e_g(V) = quad(I) − F(θ_V), shown as e_g/u_V at V = 14, 16, 18, 20 | \|e_g/u_V\| ≤ 1e-100 for every g at V = 18 and V = 20 (the real defect is 5.6e-91 at V 18) |
| SP | split of the real defect: diff(V) = E1(V) + E2(V), E1 = quad(I − I_final) − [Φ(θ_V) − FP_0Φ], E2 = Φ(θ_V) − FP_{π/2}Φ, Φ = ΣF over the recorded steps (Φ at the nodes by `valuesX`, FP by `Kit.fp`), V = 14, 16, 18, 20, 22 | identity: \|E1 + E2 − diff\| ≤ 1e-6·\|diff\| at V = 18, 20, 22 |
| LOC | reading, no bar on the data: at V = 18, 20, 22 the share \|E1\|/\|diff\| and \|E2\|/\|diff\|. Declared reading: E1 carries the defect if \|E1\| ≥ 0.9\|diff\| (node values or quadrature); E2 carries it if \|E2\| ≥ 0.9\|diff\| (tail treatment); otherwise both | printed, not pass/fail |

Controls (`--mutate=NAME`), each run in development before its declared firing set is written (A1):

| name | what it breaks |
|---|---|
| id_step | the recorded step 7 of ΣF scaled by 2 (as `rd_step` of #379) |
| plant_pert | the node values of N2 at the last panel multiplied by 1 + 1e-95 before the planted values are formed |
| split_swap | E2 formed with FP_0Φ in place of FP_{π/2}Φ |

Rule of this task: a failed check is reported, not repaired; no bar is changed after seeing data. Stages 2 (which generator, which term) and 3 (remove the cause, rerun RD6 at V 18, a mutation that reintroduces it) are declared in amendments **before** their readings, and they depend on what stage 1 shows.
