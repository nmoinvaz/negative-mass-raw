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

## A0b. Disclosure: a second look and the stage-1 controls, before the stage-2 checks were written

After the stage-1 development runs, `omega7_g9_followups_437_explore2.py` (`explore_02.log`, no bar, 140 digits, w 1/2, Ω₇ = 0) scanned the grid order. It was read **before** stage 2 below was declared. What it showed:

| N | RD6 V 16 | RD6 V 18 | RD6 V 20 | diff/u_V V 18 | diff/u_V V 20 | diff/u_V V 24 | grid end integral minus closed form at V 24 (Jmx, Jn2, Jn3) |
|---|---|---|---|---|---|---|---|
| 32 | 29.13 | 14.26 | 0.00 | 7.8e-77 | 9.6e-77 | 1.4e-76 | −8.9e-40, −8.2e-42, 3.7e-40 |
| 40 | 41.53 | 28.40 | 11.72 | −5.6e-91 | −8.4e-91 | −1.7e-90 | −8.9e-49, −1.2e-50, 2.8e-49 |
| 48 | 42.53 | 47.02 | 30.34 | −1.3e-109 | −2.0e-109 | −4.1e-109 | −4.2e-58, −9.5e-60, 1.2e-58 |
| 56 | 42.53 | 56.43 | 49.17 | 5.2e-119 | −3.0e-128 | −6.2e-128 | −1.2e-67, −3.7e-69, 2.7e-68 |

So the floor is not the same at every N (the issue's premise from #379: "hardly on N"), it falls by 14, 19, 19 decades per step of 8 in N, and RD6 at V 18 exceeds 30 at N 48 and 56. The floor of diff/u_V at V 24 is about 2e6 times the square of the end-integral error at N 40, 48, 56 (2e6, 2.3e6, 4e6). That is a reading of three points, no more. Stage 2 was written with these numbers in view, so its N-scan checks are **not blind** to them; their bars are set by the arithmetic (1e-6 per step, where the data show 1e-14 to 1e-19), and the new checks (IND, QLAW, DPS) ask what the scan cannot.

Stage-1 development runs (`dev_01_base`, `dev_02_*`, one fresh process each, chain weights from `I379-mac`):

| run | ID | H0 | PLANT | SP | LOC (V 18, 20, 22) |
|---|---|---|---|---|---|
| (none) | PASS | PASS | **FAIL** (max e_g/u_V 1.9e-28 at V 18, 1.3e-26 at V 20; bar 1e-100) | PASS | E2 (E2/diff = 1.0, E1/diff 3.9e-21 at V 18) |
| id_step | FAIL (5 monomials left) | PASS | FAIL | FAIL | E1 at V 18, 20 (E1 ≈ −E2 ≈ 2e13) |
| plant_pert | PASS | PASS | FAIL | PASS | as (none) |
| split_swap | PASS | PASS | FAIL | PASS (relative 1e-24 at V 18; 3.8e-9, 1.0e-10 at V 14, 16 where there is no bar) | as (none) |

Readings, stated as results and not repaired: (1) PLANT fails in every run by its declared bar. Planted antiderivatives F = u·g integrate with error e_g ∝ u_V·V^k, relative size 4e-41 (g = 1) to 2e-28 (g = lt⁴) at V 18, for g not closed-form in the node values (K2, K3, N2, N3, MX, NL, D3, th, lt^k) and 1e-92 to 1e-120 for g = C and lt·C. That answers the issue's first question: **an error ∝ u_V does appear for a planted integrand with the same u-growth on the same grid**, and at N 40 it is about 1e-41 relative, much larger than the real defect (5.6e-91), because the real integrand's u² coefficient cancels pointwise by ~100 digits and the single-generator plants do not. The planted case therefore cannot reproduce the V scan to a digit; this clause of the acceptance is not met by the plants. (2) E1, the quadrature error of the rule on dΦ, is −4.9e-41 at V 14–18 and does not carry the defect; the defect is E2 = Φ(θ_V) − FP_{π/2}Φ. Φ(θ_V) is formed from the grid's own end integrals (`end_values`), so E2 cannot say whether the defect is the grid's end values or the tail treatment; stage 2 separates the two. (3) plant_pert and split_swap fire no check beyond PLANT, which fails anyway: the control plant_pert moves nothing (the 1e-95 relative change of N2 at the last panel changes neither E1 nor E2 at the printed digits), and SP cannot see a swap of FP_{π/2}Φ for FP_0Φ because FP_0Φ is ~1e-30 and below SP's bar. H0 fires under no control. These are blind spots of stage 1, kept. Only id_step is seen, by ID and SP.

## A1. Stage-1 records (script commit to be named in A3)

`run_01_stage1` (fresh chain) and `ctl_stage1_<name>` (with `--chain-cache`) reproduce the table above; the firing sets are those of the table: (none) PLANT; id_step ID, PLANT, SP; plant_pert PLANT; split_swap PLANT. A run of record that differs is a failure of this task, reported.

## A2. Stages 2 and 3, declared before their records (script `omega7_g9_followups_437_s2.py`, written after this text)

Question left open by A0b: is the defect (a) the grid's own cumulative end values in Φ(θ_V), carrying the rule's accumulated error, amplified by the u-growth of Φ, or (b) the treatment of the tail beyond θ_V (FP at π/2 against the value at θ_V)? Notation: diff(N, V) = quad(I) − [ΣB + quad(I_final)] at Ω₇ = 0, u_V = √(e^{V²} − 1), RD6 = the smaller of the digits at Ω₇ = 0, 1/2 (`nm.digits`), grid N nodes per panel, w 1/2, 140 digits unless stated. g_ind denotes the **independent end values**: g(θ_V) = g(π/2) − ∫_{θ_V}^{π/2}, with g(π/2) from `mp.quad` of the defining single integral over (0, π/2) (Jn2, Jn3, Jmx from the closed forms of #438) and the tail by `mp.quad` over (0, x_V), x_V = asin(e^{−V²/2}), in the variable s = π/2 − θ. The nested generators are reduced to single integrals: N2, N3 tails = x·K(π/2) − ∫₀^x (x − y) ln^k(2 sin y) dy (k = 2, 3); NL(π/2) = −½∫₀^{π/2} lt²·C dθ, NL tail = K2(π/2) λ(x) − ∫₀^x ln²(2 sin y)(λ(x) − λ(y)) dy with λ(y) = −½ Cl₂(2y). No node value and no `cum_left` enters g_ind.

| id | check | bar |
|---|---|---|
| NS0 | the harness at N 40 reproduces #379's RD6 at V = 14, 16, 18, 20, 24 | within 0.15 of 30.5, 41.5, 28.4, 11.7, 0.0 |
| NS1 | the floor falls with the grid order: \|diff/u_V\| at V = 18, 20, 24 for N = 32, 40, 48, 56 | each step N → N + 8 lowers it by ≥ 1e6 (all three V, all three steps) |
| NS2 | **acceptance (b)**: RD6 on a grid at V 18 after the cause (the rule's order) is removed | RD6 ≥ 30 at V 18 for N 48 and N 56, and ≥ 30 at V 20 for N 56 |
| NS3 | below the floor the shortfall does not depend on N: RD6 at V = 14, 16 | N 48 and N 56 within 0.15 digits of each other |
| DPS | the floor is not roundoff: diff/u_V at N 40, V 18 and 20 at 140 and at 200 digits | relative difference ≤ 1e-3 |
| IND0 | the independent end values are right: g_ind for g ∈ {K2, K3, N2, N3, NL, MX, D4} at v = 2.5 against direct `mp.quad` of the defining integrals (nested ones by nested `mp.quad`), 60 digits | ≥ 50 digits agree for each g |
| INDA | **hypothesis (a) vs (b)**: E2 with the independent end values, E2_ind = Φ(θ_V; g_ind) − FP_{π/2}Φ, against the grid's E2_grid = Φ(θ_V; grid end integrals) − FP_{π/2}Φ, at N 40, V = 18, 20 (200 digits) | \|E2_ind\| ≤ 1e-6·\|E2_grid\| for both V |
| INDB | E2_ind does not depend on the grid: N 40 and N 48, V 18 (200 digits) | relative difference ≤ 1e-6 |
| INDC | E2_ind at V 18 is the honest tail: against diff(N 56, V 18) of the N-scan (the floor of N 56 is below 1e-9 of it by the arithmetic of A0b) | relative difference ≤ 1e-3 |
| QLAW | the response is quadratic in the grid's end error: E2(λ) = Φ(θ_V; g_ind + λ(g_grid − g_ind)) − FP_{π/2}Φ at N 40, V 18, 20 (200 digits), λ = 1/2 and 2 | E2(1/2)/E2(1) within 1e-3 of 1/4, E2(2)/E2(1) within 1e-3 of 4 |

INFO lines (no bar, printed): E2_grid, E2_ind and the share E2_ind/E2_grid at V = 18, 20 for N 32, 40, 48; E1; the end errors g_grid − g_ind per generator; the floor over the end-error squared at V 24; the generators whose end error enters E2_grid most (finite difference of E2 in each generator, λ = 1 → 0 one at a time).

Controls (`--mutate=NAME`), each run in development before its firing set is written (A3):

| name | what it breaks |
|---|---|
| n_low | the grid orders that stand for "cause removed" (48, 56) are replaced by 40 in NS1, NS2, NS3 |
| dps_low | DPS compares 140 with 80 digits |
| ind_k3 | K3(π/2) of g_ind + 1e-60 (applied inside the routine IND0, INDA, INDB, INDC, QLAW share) |
| tail_skip | g_ind(θ_V) := g(π/2), the tail dropped |
| ind_nl | NL tail without the term K2(π/2) λ(x) |

Stage 3 (removal and reintroduction): the cause is removed by raising the rule's order (NS2, N 48 and N 56 on the grid of #379 otherwise unchanged); `n_low` reintroduces it, and NS2 must fire. Rule of this task stands: a failed check is reported, not repaired; no bar is changed after seeing data. Controls of record run with `--chain-cache`; the run of record without it.

## A2b. Amendments to A2 made on review of the script, before any stage-2 run

Found by reading `omega7_g9_followups_437_s2.py` against `omega7_g9_num.py`; no stage-2 number had been produced. Where A2 and this section differ, this section governs.

1. **INDB as written in A2 cannot fail.** g_ind and the closed forms at v = V do not depend on the grid, so E2_ind of N 40 and of N 48 are the same number by construction. INDB is replaced by: E2_ind at V 18 from the N 48 grid at **260** digits (its own g_ind, its own constants at 260 digits) against E2_ind from the N 40 grid at 200 digits, relative difference ≤ 1e-6. It tests that E2_ind is a value and not roundoff, and that it does not depend on the grid or the working precision.
2. **The symbols Jn2, Jn3, Jnl, Jmx of the parameter ring** equal, in `Nodes8` with `jn = None`, the grid's own end integrals of N2, N3, NL, MX, and the same numbers enter Φ(θ_V) as generator end values. E2_grid uses the grid's values in both places; **E2_ind and QLAW put the independent value in both places** (a consistent change of the end value; the data of explore_02 are those of a consistent grid). INFO prints E2 with g_ind end values and the grid's symbols, and E2 with one generator at its grid value.
3. **IND0** runs at 80 digits (A2: 60) with the same bar, 50 digits. New check **IND0g** (bar 25 digits): the end integrals of a 3-panel grid (N 40, w 1/2, V 1.5) for K2, K3, N2, N3, NL, MX, D4 (`end_values`) against the same nested `mp.quad` values. It ties the definitions in `direct()` to `Nodes8` (K2' = lt², N2' = K2, N3' = K3, NL' = lt K2, MX' = 2C² − lt⁴, D4' = 2 D3, read in `omega7_g9_num.py` lines 55–62).
4. **Mutations.** Added `w_one` (scan group: the grid of the scan has w 1, not 1/2; fires NS0 if the harness is sensitive to the grid), `ind_hi` (K3(π/2) + 1e-60 in the 260-digit run only; INDB) and `grid_jmx` (Jmx of the 3-panel grid × (1 + 1e-12); IND0g). `ind_k3` is K3(π/2) + 1e-40 (A2: 1e-60). The mutations of the scan group (`n_low`, `dps_low`, `w_one`) run with `--part=scan`, those of the ind group (`ind_k3`, `tail_skip`, `ind_nl`, `ind_hi`, `grid_jmx`) with `--part=ind`; the firing set of a control is read over the checks of its part. The run of record without a control runs `--part=all`.
5. **DPS under `dps_low`** compares 140 with 80 digits, as A2 said (the first draft compared 200 with 80). INFO of A2 reduced to what the script prints: N 40 at V 18, 20 and N 48 at V 18 (not N 32), the floor over the end error squared at V 24 for N 40, 48, 56, the end errors, the one-generator E2.

Declared before any run, all bars of A2 unchanged: NS0 0.15; NS1 1e-6 per step; NS2 30 digits at (N 48, V 18), (N 56, V 18), (N 56, V 20); NS3 0.15; DPS 1e-3; IND0 50; INDA 1e-6; INDB 1e-6; INDC 1e-3; QLAW 1e-3 on 1/4 and 4. The reading to be tested, and not claimed: E2_grid is the grid's end-integral error, entering at second order (A0b), and E2_ind is the tail of the exact function. Prediction made from A0b and written down now: INDA, INDC, QLAW pass; a failure of any one is a result.

## A3. Firing sets of the stage-2 controls, from development runs; disclosures made before the stage-2 run of record

Scripts: stage 1 `omega7_g9_followups_437.py` (b812046), stage 2 and 3 `omega7_g9_followups_437_s2.py` (40b1944), branch `wip/i437-g9-followups`; the working tree held no change to either when the records ran (`git status`: only the two explore scripts, untracked).

**Development runs read before this section** (`dev_03_base`, `dev_04_*`, one fresh process each, `--chain-cache`). The base run passed 11 of 11 (541 s). Numbers read: NS2 RD6 47.02 (N 48, V 18), 56.43 (N 56, V 18), 49.17 (N 56, V 20); NS1 smallest step ratio 3.88e-10 (V 18, N 48 → 56, bar 1e-6); INDA 9.4e-29 (V 18), 3.7e-61 (V 20); INDB 2.6e-73; INDC 5.18e-4 (bar 1e-3); QLAW 0.25 and 4.0 at V 18 and 20; E2_ind 1.1878937e-48 at V 18. So the pass of the stage-2 checks on the base run is **not blind**; every bar was declared in A2 and A2b before that run, none was changed. The firing sets below are those of the development runs, and a run of record that differs from one of them is a failure of this task, reported.

| control | checks that fire (development run) | checks of its part that stay silent |
|---|---|---|
| (none, `--part=all`) | none, 11 of 11 | |
| n_low | NS1, NS2 | NS0, NS3 (both grids replaced by N 40: equal by construction), DPS |
| dps_low | DPS | NS0–NS3 |
| w_one | NS0, NS2, NS3 | NS1, DPS |
| ind_k3 | IND0, INDA, INDC, QLAW | IND0g, INDB (both runs perturbed equally) |
| tail_skip | IND0, INDC | IND0g, INDA, INDB, QLAW |
| ind_nl | IND0 | IND0g, INDA, INDB, INDC, QLAW (the NL end value enters E2 below 1e-115) |
| ind_hi | INDB | IND0, IND0g, INDA, INDC, QLAW |
| grid_jmx | IND0g | IND0, INDA, INDB, INDC, QLAW |

Stage 1 (A1, unchanged): (none) PLANT; id_step ID, PLANT, SP; plant_pert PLANT; split_swap PLANT.

**Order of events, disclosed.** Record lane A (`run_01_stage1`, the three stage-1 controls, then the scan-group controls `ctl_stage2_{n_low,dps_low,w_one}`) was launched at 04:25 and ran to its end before this section was written. The development runs of those three controls had finished (dev_04, 04:40) before their record logs existed (the last, `ctl_stage2_w_one`, 04:42). I then read the record check lines of the three; they equal the development lines (`diff` with the run time removed: identical for n_low, dps_low, w_one). The firing sets of the table are the development ones; the records agree. Lane B (`run_02_stage2`, fresh chain, and the ind-group controls) starts after this section is written.

**Post hoc looks, no bar** (`explore_03`, `explore_04`, scripts untracked until committed with the records): at N 56, V 18 the grid's E2 differs from E2_ind by 6.16e-52 (5.2e-4 of E2_ind: the INDC margin), the same at 140, 200 and 260 digits. The response is **linear** there: E2(1/2) − E2_ind and E2(2) − E2_ind are 0.50000018 and 1.9999985 of E2(1) − E2_ind, and K2 (5.65e-52) and K3 (5.14e-53) at their grid end values (errors −2.4e-69 and 1.5e-68) account for all of it; K2 and K3 have no J symbol. At N 48 it is quadratic (0.24986, 4.0011; K2 alone −2.72e-39 of −3.06e-39). QLAW tests N 40 only, where the quadratic term dominates; it does not claim the law at N 56.

## A4. Records, post hoc looks after A3, and one correction

Records (script commits b812046 and 40b1944; run of record without `--chain-cache`, controls with it): `run_01_stage1` exit 1, 4 checks, PLANT fails (219 s); `run_02_stage2` exit 0, 11 of 11 (643 s); eleven controls, each firing exactly the set of A1 and A3 (`ctl_stage1_*`, `ctl_stage2_*`; check lines equal the development runs with the time removed). Record lanes: A (`run_01_stage1`, stage-1 controls, `ctl_stage2_{n_low,dps_low,w_one}`) before A3 was written, as A3 discloses; B (`run_02_stage2`) and C (the five ind-group controls) after.

Post hoc looks, no bar, after A3: `explore_05` (script `omega7_g9_followups_437_explore5.py`): RD6 at V 18, w 1/2 for N 48, 56, 60 at 100 digits is 29.04, 29.35, 29.45 (100 − log10 u_V = 29.64); at 140 digits N 48 gives 47.02, N 60 gives 56.43. #379's "29.4 at N 60" (`I379-mac/diag_02_rd6_grids.log`, 100 digits) is the roundoff floor of the working precision, not an end-integral floor. `explore_03` and `explore_04` are in A3.

**Correction to A0b, reading (1):** the planted errors "4e-41 (g = 1) to 2e-28 (g = lt⁴) at V 18" are 4e-41 at V 14; at V 18 the table of `run_01_stage1.log` reads 1.3e-37 (g = 1) to 1.9e-28 (g = lt⁴). The conclusion (an error ∝ u_V appears and is much larger than the real defect, 5.6e-91) is unchanged. A0b is left as written.

The graph `omega7_g9_followups_437_rd6.svg` of the repository is drawn from `run_02_stage2.log` by `omega7_g9_followups_437_graph.py` (stdout prints its numbers).
