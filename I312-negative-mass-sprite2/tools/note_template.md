### The first law and the Smarr-type relation of #301 against Bardeen–Carter–Hawking and Iyer–Wald (#312)
Read 2026-12-24 for #312. Code [first_law_lit.py](black_universe/first_law_lit.py), output of record
[first_law_lit_output.txt](black_universe/first_law_lit_output.txt); the sources, queries and logs are in negative-mass-raw
`I312-negative-mass-sprite2` (the PDFs and sources are third-party content and are not committed). Equations below are quoted
from the source text (TeX or PDF text layer) in the form the source prints them, with the number printed in the PDF.
References were checked against the INSPIRE and arXiv API records (raw `queries/`); [DLXC25]'s arXiv record prints "2005" in its
journal reference for volume 85, INSPIRE gives 2025. Status words as in AGENTS.md. No sentence here says a result of the project is new. Text in a source addressed to an AI
agent: none found (Q5, Sec. 5).

{{DESIGN}}

**Changes after the design** (all before the runs of record; none moves a pass rule written above).
- Checks added: S4a (the identity with only the Killing relations, no field equation), S6 split into S6a to S6c with S6n (the
  closed forms of #212 at c = −1, −1.5, −0.3, mpmath), S6d (the dependence of the potential on c), S7 (the scalar's share of the
  surface term at infinity), D1 (the formula printed by Ding et al. against their own T, S, M, mpmath), Q5 (the AI-text scan).
  S6n's bars (1e-30, 1e-14, 1e-12) were set from the size of the neglected tail at the upper limit 1e8 (O(1e-16)) before the run
  of record; the first development run of S6n failed (a 30-digit cancellation at ρ = 1e12 and nested numerical derivatives) and
  was rewritten with the closed derivative.
- P2: the first grid gave 32 points where the design says at least 40 (the Π filter of #303's `pi_ok` removes slices); the s list
  was widened to 16 values on the 4 slices of the design, giving 50 points. The bar 1e-8 was not touched (both grids read 8e-13).
- Mutation sets: the sets declared in Sec. 1.2 were reasoned, not computed; 5 of 15 equal the fired sets (table in Sec. 5). Extra
  checks fire where they share the mutated code: S4a with S4; S2 with Θ (m_thphi, m_thgr); S1 with S0's field equations (m_pot); S5
  and P1 with Φ (m_alpha, m_gam, m_noN); S6b with Q (m_q2); S6c is the group "S6" of the design (m_S6). **Misses:** P1 does not fire
  m_thgr or m_noxth. Dropping ξ·Θ, or the second term of Θ, changes P1 by less than 1e-50, so for the Schwarzschild mass variation
  ξ·Θ vanishes at the 14 points: P1 tests the normalization of Q, the orientation and δξ = 0, not Θ. The Θ terms are tested by S1,
  S3, S4, S5 and P2. The declared sets above are not edited.
- Five launches of the mutation runs were stopped and discarded because the script was edited during or just after them (quotes
  added; S6d, Q5 and `q5_plant`; IW's (117)–(118); removal of unused names; removal of a tool name from Q5's pattern list, which now
  equals the design's); the logs of record are from one launch of an unchanged file (md5 in `runs/md5.txt`); the discarded ones
  are in `runs/dev_aborted*/`. `q5_plant` (the scan of Q5 must be able to fail) is not in the design's mutation list.
- The INSPIRE title-field syntax of the first two query batches returned almost nothing (Sec. 5, search record); the third batch uses the abstract
  field. All three are kept.

#### Answer
1. **Φ is the spherically reduced δQ_ξ − ξ·Θ(δg) of ξ = ∂_t, up to the factor −κ/(4π)**, for the choice of Θ and Q below:
   4π f = −κ Φ, where 4π f = ∫_{S²}(δQ_ξ − ξ·Θ) and Φ is #303's. *Checked symbolically* (S4, S4a), also at ε = +1. The
   identity holds with only V r_V = U r_U, V F_V = U F_U, V p_V = U p_U (static background): no field equation is used, so it
   holds off shell. With the field equations f is constant (S3), which is IW's closedness statement (77) in these variables.
   On pure gauge both vanish (S5). Planted: for the Schwarzschild mass variation 4π f = δM to 5e-51 at 14 points and
   4π f = −κΦ (P1); for the exact mass mode of #259 4π f = 1/π = κ c₁ to 8e-13 at 50 points of slices w ≠ 0 (P2). The choice:
   Θ of IW (62) plus the scalar part −(ε/8π)∇^dφ δφ (derived in S1), Q of IW (64), δξ = 0. Other choices of Θ and Q
   (IW's ambiguities (43) and (59) of their text) were not examined. The reading of #303's "(unverified)" can be changed to
   *checked symbolically* for this choice.
2. **The first law.** IW's Theorem 6.1 states κ/2π δS = δ𝓔 − Ω δJ (94) for any asymptotically flat solution δφ of the
   linearized equations about a stationary black hole with a bifurcate Killing horizon, not necessarily stationary. For
   Einstein gravity with a minimally coupled scalar, ξ = ∂_t of unit norm at infinity and static, 𝓔 → M_ADM + (ε/2) q δφ_∞ (S7)
   and ∫_Σ Q[ξ] = κ A/8π (S6b; IW's S = A/4 (118) holds for matter without curvature coupling), so the law reads
   δM_ADM = κ δA/8π when δφ_∞ q = 0. κ and M match #301's (table below);
   δA_S = 8π r_S c₁ is the same statement at the bifurcation sphere S of the unperturbed solution. The exact mass mode
   and the evolved classes of #301 have δφ_∞ = 0. BCH itself was **not read**: the statement of its law is second-hand
   (Wald's review, eq. (5): δM = κ δA/8π + Ω δJ, derived in BCH for stationary perturbations).
3. **The Smarr-type relation κ r_S² + ρ_h = K = 3M** follows from IW's identity and Wald's (28)–(29): J = dQ with J = −ξ·L
   gives M = κ r_S² − ∫_{ρ_h}^∞ V R² dρ (S6a–S6c, *checked symbolically*; S6n at c = −1, −1.5, −0.3 to 1e-17) and the (θθ)
   equation integrates to 2M − ρ_h. Neither IW nor Wald prints a Smarr formula. Ballesteros & Ortín print the same
   structure, M = 2ST − (1/8πG)∫ι_k⋆V (4.20). Ding et al. print T = (3M − ρ_h)/(2π(p² + ρ_h²)) for the [BF06] family, which
   is κ r_S² + ρ_h = 3M (D1, 1e-42), and then a Smarr formula M = 2TS + (2M − ρ_h) that fails with their own T, S, M by −0.594
   (c = −1.5) and −2.108 (c = −0.3); the sign-flipped form holds to 1e-41. **Discrepancy**, Sec. 3. They conclude that "the first
   law cannot be constructed"; their appendix does not vary anything.
4. **Not established.** What BCH itself prints (normalization, units, the form of the matter terms, the proof). The sources
   do not treat the phantom sign or a Killing horizon at an extremum of r; IW's hypotheses are met there (bifurcate Killing
   horizon, κ ≠ 0, one asymptotically flat end) but no source applies them.

| acceptance of the issue | result |
|---|---|
| each equation quoted from the source read | {{NQ}} quotes in 8 sources, each a substring of the stored text (Q1); each appears in this section (Q1n); the number printed in the PDF is given. BCH: no equation quoted, not read |
| match or mismatch of κ and M normalization stated for each | table in Sec. 2; BCH: *not stated* (not read), its law as printed in [LR] matches |
| #303's Φ against δQ_ξ − ξ·Θ | 4π f = −κ Φ, residual exactly 0 (S4, S4a); planted P1 5e-51, P2 8e-13; 15 mutations (Sec. 5) |

#### 2. Normalization of κ and M against #301
#301: G = c = 1; κ = A′(ρ_h)/2 is the surface gravity of ∂_t with A → 1 at infinity (Schwarzschild κ = 1/4M); M = M_ADM = the
Misner–Sharp mass at infinity; δA_S = 8π r_S c₁; δM_ADM = κ r_S c₁ = κ δA_S/8π; S0 fixes G = 1 in the action
(1/16π)∫√−g[R − ε(∇φ)² − 2V] (the normalization of φ is the one of the project's equations).

| source | κ | M | G, A, S | match with #301 |
|---|---|---|---|---|
| IW94 | κ of ξ = t + Ω_H φ (91), t "with unit norm at infinity"; "the surface gravity of the black hole" (after (94)); its defining equation is in W93 (1) | 𝓔 (83) = M_ADM for vacuum GR (89); "additional contributions" from long-range matter (after (89)) | L = R/16π (61), so G = 1; S (93) = 2π∫X^{cd}ε_cd; S_dyn = Area/4 (118) for general relativity "with matter present, provided only that the matter does not have an explicit coupling to the curvature" (after (118)); S6b gives ∫_Σ Q[ξ] = κ A/8π | κ: match. M: match without scalar tail; with a tail, 𝓔 ≠ M_ADM by (ε/2) q δφ_∞ (S7), zero for δφ_∞ = 0. A, S: match (S = A/4, (118), for a minimally coupled scalar of either sign) |
| W93 | ξ^a∇_aξ^b = κξ^b (1); ξ of unit surface gravity gives Q̃ (24) and S = 2π∫Q̃ (26) | 𝓔 "ADM mass of general relativity plus possible additional contributions" (after (20)) | not stated beyond S (26) | κ: match. M: as IW94 |
| BCH73 | not read | not read | not read | *not stated*. Second-hand: [LR] (5) δM = κδA/8π + ΩδJ has the same coefficients as #301's δM = κδA/8π |
| LR01 | not defined in the passage | M of the stationary black hole, not defined in the passage | G = 1 not stated in the passage | coefficients match; definitions *not stated* |
| GKK96 | T = κ/2π "where κ is the surface gravity" (before (1)) | ADM mass M | S = A/4 (text before (1)) | match (the coefficient of dA in (1) is κ/8π) |
| BO24 | not stated in the passages read; T and S enter M = 2ST | M with ½M at infinity from the Komar charge | G_N kept explicit | structure matches (4.20); signs of V depend on their conventions, mapped by hand only |
| DLXC25 | T printed (C4); with 2πT = κ, κ = (3M − ρ_h)/(p² + ρ_h²) | M the mass of f = 1 − 2M/ρ + … (C2) | S = A/4, A = 4π(p² + ρ_h²) (4.11 at ℓ = 0) | match: their κ equals #301's at c = −1.5, −0.3 (D1: T − f′(ρ_h)/4π ≤ 1e-42, ρ_h = 0.339617, −0.926754 as in #301) |

#### 3. The Smarr-type relation
S6a: from G_tt, G_ρρ, G_θθ of ds² = −A dt² + dρ²/A + R²dΩ² and the scalar stress tensor, V R² = 1 − ½(A(R²)′)′ (exact).
S6b: Q_{θφ}[∂_t]/sin θ = R²A′/16π, and dQ = J = −ξ·𝓛 on shell (𝓛 = V/8π on shell). Integrating between the horizon (A = 0,
A′ = 2κ) and infinity (A → 1 − 2M/ρ) and using ∫V R² dρ = [ρ − ½A(R²)′] = 2M − ρ_h gives (S6c)

```
M/8π − κ R_h²/8π = −(2M − ρ_h)/8π     ⟹     κ r_S² + ρ_h = 3 M,      M = κ r_S² − ∫_{ρ_h}^∞ V R² dρ,      r_S = R_h
```

(conditional on A = 1 − 2M/ρ + o(1/ρ) and ½A(R²)′ = ρ − 2M + o(1)). S6n: from the closed A(ρ) of #212 at c = −1, −1.5, −0.3, the
residual of κ r_S² + ρ_h − 3M is 0, 0, 7e-52; M read from ρ(1 − A)/2 at ρ = 1e8 agrees with K/3 to 4e-18, 6e-18, 1e-18; the
integral of V R² to ρ = 1e8 equals 2M − ρ_h to 9e-18, 1e-17, 3e-18. ρ_h enters through the origin of ρ (R² = 1 + ρ² fixes it
for the Ellis profile); the relation is not a statement about r_S, κ and M alone. S6d: V(φ = 0) = −c at the throat, so the
potential of each member depends on c: along the family c the theory changes and the first law of IW does not apply; the mass
mode L of #269 keeps V fixed, and #301's first law is along L.
Where the sources stand: [W93] (28), (29) and [IW94] (75), (77) contain the identity that S6 integrates (Wald's (29):
𝓔 − Ω𝒥 − ∫_Σ Q = −∫_C ξ·L − ∫_∞ t·B), with no scalar example. [BO24] (4.20) is the same integral for a canonical scalar with a
potential and (4.22) its form with a dimensionful coupling α (V = α ∂V/∂α, M = 2ST + 2αΦ_α). By hand, with their ι_k⋆V of
(4.23) and V_there = −2V_here for the action above, (4.20) reads M = 2ST − ∫R²V dρ, which is S6's; the mapping of their
conventions was not run. [DLXC25]: see the discrepancy below.

**Discrepancy (D1).** [DLXC25] print, for the black universe of [BF06] (their (C1)–(C4), p = b, M = the mass), the Komar
integrals (C7) (M − 2M) at infinity and (C8) (2TS − ρ_h) at the horizon, and from them (C9) M = 2TS + (2M − ρ_h), "very strange
to us". With their (C4) T and S = π(p² + ρ_h²) one has 2TS = 3M − ρ_h, so (C9) holds only for ρ_h = 2M (Schwarzschild).
At c = −1.5 (M = 1/π) and c = −0.3 (M = 1/(5π)) (C9) misses by −0.5940 and −2.1082; the
S6 form M = 2TS − (2M − ρ_h) holds to 1e-41. Equating their (C7) and (C8) as printed gives 2TS = ρ_h − M, not their
(C4) value; I did not locate the step in their Killing-potential term g(ρ)ω^{ab} that differs. Their (C4) alone is #301's
relation. Their conclusion that the first law cannot be constructed rests on (C9); no equation of their appendix varies M, S or
a charge. Not changed in #301: #301's κ r_S c₁ = δM_ADM and dM = κ dA/8π along L (to 2e-31, the coordinator's review) are
variations at fixed V, which (C9) does not address.

#### 4. Entries
{{ENTRIES}}

#### 5. Checks and mutations
{{CHECKS}}

{{MUTTABLE}}

*Search record (#312).* {{SEARCH}}
