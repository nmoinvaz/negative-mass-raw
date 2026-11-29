**G's settled mass is a single-valued, smooth function of the stall member's throat radius at departure over δ = 1e-6 to 1e-11 at both D, but it is not proportional to the member's scale r_th^(n−1). A quadratic in r_th^(n−1) describes it to the declared bar at D = 6 (by 2 %) and not at D = 5 (4.45e-4 against 3.24e-4). The member does not agree at the two h to the declared 1e-4 (r_th: 0.8e-4 to 1.5e-4 at D = 5, about 1e-3 at D = 6; second order in h).**

| acceptance (issue #298) | verdict | numbers |
|---|---|---|
| M_settled is one function of r_th(dep) for six δ, or the failure with the residuals | **single valued: met** (FUNC-a); **quadratic in r_th^(n−1): met at D = 6, not at D = 5** (FUNC-b); **proportional: not met** (PROP) | r_th 1.0815 → 1.2698 (D = 5), 1.288 → 2.018 (D = 6) and M 0.2350 → 0.3150 a², 0.5674 → 1.4624 a³ from δ = 1e-6 to 1e-11; FUNC-b residual 4.45e-4 (bar 3.24e-4), 4.64e-3 (bar 4.73e-3); M / r_th^(n−1) varies by 3.0 % and 40 % |
| the member at departure agrees at two h to 1e-4 relative | **not met** (HST-r, HST-g, both D) | r_th 0.8e-4 to 1.5e-4 (D = 5), 0.8e-3 to 1.2e-3 (D = 6); γ₁ 1.7e-5 to 1.1e-4, 1.1e-3 to 2.4e-3; observed orders in h 2.0 to 2.3 |
| each check has a `--mutate=` whose effect was computed first | **met** | 20 mutations; 40 of 40 mutated runs match their declared sets on the record |
| planted truth first (#246's planted Tangherlini through the chain) | **met** | G-like and wide W-like cases, D = 5, 6: error at the finest h 3.4e-6 to 7.0e-6, orders 1.92 to 2.08; planted members, departure time and function tests pass |

Also: the pair's mean throat radius is one curve in time for every δ (to 1e-7), so M(δ) = F(t_dep); the throat speed at departure tends to +0.0255 at D = 5 (#255's 0.026) and falls from 0.093 to 0.062 at D = 6; the static member's fit leaves 3e-3 (D = 5) and 3e-2 (D = 6), so γ₁ is a poor label of a drifting member.

**What ran (exit codes).** 72 jobs of record (D = 5, 6; h = #246's finest two plus its coarsest for the order only; δ = 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11; a chain and a pair each), all rc 0, four lanes at nice 10 (about 55 min), one D = 6, h = 0.00125 chain at a time (7 to 15 GB). `analyze` exit 1 (22 checks, 7 gating failures: HST ×4, FUNC-b-5, PROP ×2; the post hoc ORD-ph ×2 also fail), as in the development set; `planted` exit 0 (11 of 11); 40 mutated runs match. The record equals the development set bit for bit (chains and pairs 36 of 36; D = 6, δ = 1e-11 differs in dxp by ruling). Controls: dxp = 18 against 14 at D = 6, δ = 1e-8 is bit for bit equal (15 arrays); the reading reproduces #267's printed D = 4 values; the chain at δ = 1e-8, 1e-6 equals #246's bit for bit.

**Raw folder:** negative-mass-raw `I298-dh610`, content commit 6c0b0cd8 (pushed at 749f9689); criteria README at 25026f33, before any run of record. **Code, note, outputs, figure:** branch `wip/i298-settled-delta-d56` at 5ddb6d8 (code of the runs and checks 0e2a8ae): `notes/wormhole_evolution/settled_mass_delta_d56.{py,md,svg}`, `settled_mass_delta_d56_output.txt`, `settled_mass_delta_d56_planted_output.txt`. The note holds proposed text for `settled_mass_d56.md`, `critical_ghost.md` §1.3 and Paper V (none applied).

**Graph:** [M against r_th at departure, M / r_th^(n−1) against δ, and r_th along the stall](https://github.com/nmoinvaz/negative-mass-raw/blob/main/I298-dh610/figures/settled_mass_delta_d56.svg) (script `scripts/plot_settled_mass_delta_d56.py` beside the raw data it reads; I could not view the dark mode, only the light render).

**Failed or disagrees.**
- HST (both D), FUNC-b-5 and PROP (both D) fail as declared; no bar was moved. ORD-ph (post hoc) fails at δ ≤ 1e-10: the roundoff of p*ₕ (2.9e-12 at D = 5, h = 0.0071, 29 % of δ = 1e-11) and of the pair enters.
- The effect first declared for the mutation `rth_side` came from an analysis that stopped at a failed least-squares fit (no speed in the collapse-side reading); fixed in 5d0e911, effect recomputed on the development set and the record (no gating verdict changes), corrected in the README. The same commit adds a printed Richardson block; no check or bar changed.
- 1e-4 was replaced by 1e-7 (no stall at 1e-4: the departure sits at the floor t = 6.0) and D = 6, δ = 1e-11 ran with dxp = 18 (dxp = 14 ends the chain at 84 % of the limit): both by the coordinator's ruling.
- Two OOM kills on dh610 (14:13 rustc, 33 GB; 16:36 python `form_s.py`, 26.8 GB), both another project's, none of mine; recorded above with the journal lines.
- Stale text: `settled_mass_d56.md` ("*Conjecture, not tested here:* the settled mass follows the stall member's size", recommended task 1), `critical_ghost.md` §1.3 "Update from #246" last bullet, Paper V's limits bullet on the threshold mass.

**Recommended tasks** (full text with acceptance criteria in the note).
1. A second route at D = 5, 6, blind (width or centre of the normal pulse; #283 at D = 4): separates r_th, γ₁, ṙ_th, which B and δ do not here. Depends on #298, #283.
2. The stall member as a drifting state: fit the departure state with a moving throat; the static fit leaves 3e-3 and 3e-2. Depends on #298, #255.
3. The finest-h member at D = 6: h/2 for r_th(dep) at δ = 1e-8; HST fails by 12 times. Depends on #300.
4. δ = 1e-12 and below: M rises 0.22 per decade at D = 6 and no limit is seen (needs new method code, a ruling). Depends on #298, #227.
