# I474-mac: a planted shift for RD6's end-integral cause, and RD6 at N 40, V 18 with the independent end values

Machine: the coordinator's Mac (Apple M5, macOS, 32 GB, shared and loaded; `~/Source/negative-mass/.venv`, Python 3.14, mpmath, sympy). At most 2 processes of mine, `nice -n 10`.
Runner `negative-mass-mac-i474-me` (Claude Code, account claude-me), started by the coordinator over hc.
Issue: https://github.com/nmoinvaz/negative-mass/issues/474 ("Meet #437's planted clause and test its second-order claim in the production quadrature"), a follow-up of https://github.com/nmoinvaz/negative-mass/issues/437 (on main at f812173).
Worktree `~/Source/negative-mass-i474`, branch `wip/i474-rd6-plant`. Script `notes/wormhole_largeD/omega7_g9_followups_474.py`, commit b8f996c (the commit the records run).

## What this folder holds

Logs (`*.log`, `*.rc`) and the development scripts (`dev1.py` … `dev5.py`) of the checks and their controls. Reruns have new names; nothing is overwritten. `dev*` = development (read before the checks below were written or amended, see A0), `run_*` and `ctl_*` = records.

## Task and inputs

Quoted from the issue.

- Part 1: "Build a planted case whose antiderivative is built from the grid's own cumulative end integrals, so that it cancels pointwise." Acceptance: "The plant reproduces RD6 over V = 14 … 24 at N 40 within 0.1 digit; a perturbed plant fails."
- Part 2: run RD6 at N 40, V 18 in the production quadrature with #437's independent end values (E2_ind) substituted for the grid's values, and with the grid's values. Acceptance: "RD6 at N 40, V 18 with E2_ind ≥ 40 digits (#437's NS2 bar raised to its N 48 reading's floor), and with the grid's values 28.4 as before. Stored chain only; under 30 min each on the Mac."

Inputs, all imported unmodified: `omega7_g9*.py` of #379 (chain from `I379-mac/chain_weights_cache.pkl`), `omega7_g9_followups_437.py` (end values, `fp_phi`, `sigma_F`) and `omega7_g9_followups_437_s2.py` (`e2`, `g_ind`, `consts_pi2`) of #437. No number of #315 is used.

RD6 (`omega7_g9_red.check_rd6`): digits(q1, q2), q1 = quad(I), q2 = quad(I_final) + ΣB, the smaller of Ω₇ = 0 and 1/2; grid `PanelK(N 40, w 1/2, V)`; digits(a, b) = min(dps, −log10(|a−b|/|a|)). #437: q1 − q2 = E1 + E2, E2 = Φ(θ_V; the grid's cumulative end integrals) − FP_{π/2}Φ, Φ = ΣF, I − I_final = dΦ.

## The plant, as built ("planted shift")

#437's plants (F = u·g with the generators' own node values) could not cancel pointwise, because each generator's node values and its end value are one rule's output. Here the node values of the cumulative generators K2, K3, D4, MX and (through the derivative relations) N2, N3, NL on the production grid's real I and Φ are shifted by constants:

- K2~ = K2 + e_K2, K3~ = K3 + e_K3, D4~ = D4 + e_D4, MX~ = MX + e_MX; N2~ = N2 + e_K2 θ + e_N2, N3~ = N3 + e_K3 θ + e_N3, NL~ = NL + e_K2 C/2 + e_NL.
- The offsets are chosen so the values at θ_V are g_μ = g_grid + μ (g_ind − g_grid) for g in (K2, K3, N2, N3, NL, MX, D4). μ = 0 is the production grid, μ = 1 the independent end values (`s2.g_ind`), μ = −1 the grid's end error reversed and doubled.
- The derivative relations hold exactly, so I − I_final = dΦ~ pointwise on the shifted nodes.
- **Observed**: q1 − q2 of the production code (`nd.integral(nd.valuesX(bc.I))`, `nd.integral(nd.valuesX(bc.If)) + nd.pr_value(bc.Bsum)`) on the shifted nodes. **Predicted**: E2(g_μ) by `s2.e2`, the algebra of the 190 recorded integrations by parts from the end values and the ring alone; no node value of I and no quadrature of I enter.
- J symbols (Jn2, Jn3, Jnl, Jmx): "end" = the values at θ_V (the production default, `jn = None`); "star" = the closed values at π/2 (`s2.consts_pi2`).
- **Start artifact (read in development, A0)**: a constant shift from θ = 0 makes Φ~ − Φ ≈ −c/θ near 0 (the ui powers in Φ), so the shifted integrand has a non-integrable c/θ² term. The production Gauss rule over the first panel integrates it to A = c Σ_j W_j/θ_j². A is linear in μ and independent of V. The real grid has no such term. It sets a floor of the plant: observed diff(μ) cannot go below about |μ|·2.8e-38. PA1 and PA2 test this explanation; the floor rule below leaves cells under it out of PL2/PL3.

## A0. Disclosure: what was read before the checks below were written

Development runs `dev1`–`dev5` (scripts `dev1.py`–`dev5.py`, logs `dev1_V18.log` … `dev4_V18.log`, `dev2_V14_16_20.log`, `dev2_V22_24.log`, `dev3_V22_d300.log`, `dev3_V24_d300.log`; one fresh process each) and `devA`–`devE` (the script of commit b8f996c and its predecessors, see "Amendments"). Numbers seen:

- The N 40 scan with this harness: V 14 30.47, 16 41.53, 18 28.40, 20 11.72, 22 0.0, 24 0.0 (V 22 is a development reading; the others are #437's).
- E2 with the grid's values (#437): V 14 1.09e-22, 16 9.4e-34, 18 −1.27e-20, 20 −6.1e-4. Independent (J at θ_V): V 14 1.09e-22 (equal to the grid's: the tail dominates and V 14 does not see μ), 16 9.5e-35, 18 1.19e-48, 20 2.2e-44 (140 digits), 22 6.5e-82 and 24 3.0e-101 (300 digits). E2(μ) ∝ (1 − μ)² to better than 1e-4 where above the floor.
- RD6's roundoff cap is dps − log10 u_V: 29.6 at V 18 with 100 digits, 69.6 with 140. V 22 and 24 need 300 digits; there q1 itself is wrong (q2 ≈ 0 against q1) so RD6 ≈ 0 and cells are compared by the log of the diff ratio and by RD6 alike.
- At μ = 1 the shifted-node RD6 reads 46.06 at V 18, 20, 22 and 24, with q1 − q2 = 2.77196e-38 at each V: the start artifact. c = −θ₀ (Φ~ − Φ)(θ₀) = 1.446e-42 at the first node, S = Σ W/θ² gives c·S = 2.777e-38 (0.17 % from the observed excess).
- The algebraic RD6 at μ = 1, V 18, is 56.43 (J at θ_V) and 56.49 (J at π/2).

Consequence: the checks below are declared after this, so they cannot claim to be blind to it. The plant's floor is not a quantity the issue asked for; it is reported as a disagreement with the aim "the plant reproduces RD6" at μ = 1 and explained by PA1/PA2, not repaired.

## Checks and bars (declared before the records)

Run: `python omega7_g9_followups_474.py [--mutate=NAME] [--part=all|plant|prod] [--vs=14,16,...] --chain-cache=I379-mac/chain_weights_cache.pkl`, from `notes/wormhole_largeD`; exit 1 when a check fails. N 40, w 1/2; 140 digits for V 14–20 and 300 for V 22, 24. μ lists: V 14, 16, 18: 0, 1/2, 1, 2, −1; V 20, 22, 24: 0, 1/2, 1, −1. Cell ok = |ΔRD6| ≤ 0.1 and |log10(observed diff / predicted diff)| ≤ 0.1. **Floor cell**: μ ≠ 0 and |predicted diff| < 100·|μ|·|A| (A of the first node at V of the cell); floor cells are listed and left out of PL2 and PL3.

| id | check | bar |
|---|---|---|
| PL0 | the harness at μ = 0 reproduces #437's N 40 scan | RD6 within 0.1 of 30.47, 41.53, 28.40, 11.72, 0.0, 0.0 at V 14, 16, 18, 20, 22, 24 |
| PL1 | **acceptance clause 1**: the plant at μ = 0 (the production grid): observed against predicted | every V 14–24 cell ok |
| PL2 | the plant at μ ≠ 0 above the floor: observed against predicted | every such cell ok |
| PL3 | **"a perturbed plant fails"**: predictions from (i) end values at 1.25 μ and (ii) K2's end value kept at the grid's, compared with the observed diff over the cells of PL2 with V ≥ 16 | each perturbed predictor has at least one cell with \|log10 ratio\| > 0.1 |
| PL4 | the quadratic law through the production quadrature: observed diff(μ)/[diff(0)(1−μ)²] at V 18 and 20, μ ∉ {0, 1} | within 1e-3 of 1 |
| PA1 | the start artifact explains the μ = 1 excess: (observed − predicted diff)/A at V ≥ 18 | within 0.01 of 1 |
| PA2 | the artifact is independent of V: observed diff at μ = 1, each V ≥ 18 against the first V ≥ 18 run | within 1e-3 of 1 (not evaluated, INFO, when one V ≥ 18 is run) |
| PR0 | **acceptance clause 2, grid's values**: production RD6 at V 18 | 28.40 ± 0.15 |
| PR1 | **acceptance clause 2**: production RD6 on the nodes shifted to the independent end values, J at θ_V, V 18 | ≥ 40 |
| PR1b | the same with J at π/2 | ≥ 40 |
| PR2 | RD6 implied by E2_ind (algebra, J at θ_V and at π/2), V 18 | ≥ 40 both |

INFO lines (no bar): observed minus algebraic RD6 at the independent end values; A and c per V.

Reading rule, declared now: PR1 reading ≥ 40 meets the clause for the production quadrature on the plant; if PR1 reads below 40 the clause is **not** met by the observation even when PR2 passes. PR1 at V 18 will read the plant's floor (46.06 in development), not a quantity of the real grid; that is stated with the verdict. PR2 is not an observation of the production quadrature.

### Controls (`--mutate=NAME`)

| name | what it breaks |
|---|---|
| n_low | the grid is N 32 (not 40) |
| pert_mu | the shifted nodes get 1.25 μ, the prediction μ |
| shift_k2_sign | K2's shift has the wrong sign |
| drop_k2_shift | K2 is not shifted (the carrier of the error in #437) |
| no_shift | the nodes are not shifted at any μ |
| pert_off | the two perturbed predictors of PL3 are replaced by the unperturbed one (PL3's own control) |
| dps_low | all cells at 100 digits (the roundoff cap 29.6 at V 18) |
| ind_k3 | K3(π/2) of g_ind + 1e-60 (the `ind_k3` of #437's s2) |

Firing sets from the development runs of the script of b8f996c at `--vs=18` (`devC_*`, `devD_*`; `devE_dps_low` at `--vs=18,20` for PA2). Each is a fresh process.

| control | checks that fire | checks that stay silent |
|---|---|---|
| (none) | none, 10 of 10 (PA2 not evaluated at one V) | |
| n_low | PL0, PR0, PR1, PR1b | PL1–PL4, PA1, PR2 |
| pert_mu | PL2, PL3, PL4, PA1, PR1, PR1b | PL0, PL1, PR0, PR2 |
| shift_k2_sign | PL2, PL4, PA1, PR1, PR1b | PL0, PL1, PL3, PR0, PR2 |
| drop_k2_shift | PL2, PL3, PL4, PA1, PR1, PR1b | PL0, PL1, PR0, PR2 |
| no_shift | PL2, PL4, PA1, PR1, PR1b | PL0, PL1, PL3, PR0, PR2 |
| pert_off | PL3 | all others |
| dps_low (`--vs=18`) | PL2, PL4, PA1, PR1, PR1b, PR2 | PL0, PL1, PL3, PR0 |
| dps_low (`--vs=18,20`) | PL2, PL4, PA1, PA2, PR1, PR1b, PR2 | PL0, PL1, PL3, PR0 |
| ind_k3 | PL4, PR1, PR1b, PR2 | PL0–PL3, PA1, PR0 |

Not covered by a control at V 18: PA2 only by `dps_low --vs=18,20`. PL1 and PL3 at V 14–24 are tested by the nominal run only; the mutation records run at `--vs=18` (`--vs=18,20` for the PA2 control). `ind_k3` is silent on PL2 because the observed and predicted cells use the same perturbed g_ind; it is caught by PL4 and PR1/PR2.

## Amendments made on the way, before any record

1. The first dev lane (`devA_*`, `devB_*`) ran an earlier draft of the script. Its PL3 counted perturbed cells "within the bar" and failed at the single thin cell μ = 2 under `n_low` (|log10 ratio| 0.0 for K2 dropped), and PA2 failed when one V was run. PL3 was redefined to the form above (each perturbed predictor must leave the bar in at least one cell), and PA2 made INFO at one V, before devC–devE. `devA_*`/`devB_*` logs are kept.
2. `tail_skip` (g_ind(θ_V) := g(π/2)) of #437's s2 was a planned control. In `devB_tail_skip` it fires nothing in this script (E2_ind 2.4e-49 gives RD6 57.12 ≥ 40), so it is not a control of a check here and was dropped from the list; `no_shift` and `pert_off` were added in its place.
3. The default of `--part` is `all` for every control (the first draft ran the plant part for plant controls and the production part for production controls).

## Records (planned; this section is amended after they run)

- `run_01_nominal`: `omega7_g9_followups_474.py --chain-cache=…`, V 14–24, the output of record (copied to `notes/wormhole_largeD/omega7_g9_followups_474_output.txt`).
- `ctl_<name>`: each control at `--vs=18`; `ctl_dps_low_pa2` at `--vs=18,20`.
- At most 2 processes, `nice -n 10`, one fresh process per run, new log names. The records are launched after this README is written; the first dev lanes and the tool setup were read before.

Rule of this task: a failed check is reported, not repaired; no bar is changed after seeing data.
