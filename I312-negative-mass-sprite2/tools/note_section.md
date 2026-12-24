### The first law and the Smarr-type relation of #301 against Bardeen–Carter–Hawking and Iyer–Wald (#312)
Read 2026-12-24 for #312. Code [first_law_lit.py](black_universe/first_law_lit.py), output of record
[first_law_lit_output.txt](black_universe/first_law_lit_output.txt); the sources, queries and logs are in negative-mass-raw
`I312-negative-mass-sprite2` (the PDFs and sources are third-party content and are not committed). Equations below are quoted
from the source text (TeX or PDF text layer) in the form the source prints them, with the number printed in the PDF.
References were checked against the INSPIRE and arXiv API records (raw `queries/`); [DLXC25]'s arXiv record prints "2005" in its
journal reference for volume 85, INSPIRE gives 2025. Status words as in AGENTS.md. No sentence here says a result of the
project is new. Text in a source addressed to an AI
agent: none found (Q5, Sec. 5).

#### 1. Design (written before any run of record; saved to ~/out312/DESIGN.md at the same time)

State when written (2026-12-24): the sources of Sec. 2 are downloaded and the TeX of Iyer–Wald and Wald is read (equations are
quoted from it in Sec. 4, checked by script). No symbolic computation of Sec. 1.2 has been run. Machine: a Fly sprite, at most
4 processes, `nice -n 10`, one thread each, `PYTHONDONTWRITEBYTECODE=1`, `~/venv/bin/python` (sympy, mpmath, numpy).

**1.1 Literature part**

**Sources and depth.** Read in full from the arXiv TeX source (v1 is the only version of each): Iyer & Wald, PRD 50 (1994)
846, gr-qc/9403028; Wald, PRD 48 (1993) R3427, gr-qc/9307038. Bardeen, Carter & Hawking, CMP 31 (1973) 161: the only copies on
the permitted sites are Project Euclid and the publisher, and both answered a bot challenge (Euclid) or HTTP 503 (Springer) on
one try each. No attempt to get past a challenge is made. If BCH is not read, its entry says so, its equations are not quoted
as BCH's, and any statement of BCH's law is recorded as *second-hand* from the paper that makes it (Wald's review
gr-qc/9912119; Behiel, arXiv:2603.25171, which names BCH's Eqs. (32)–(34)), with *(unverified)* for BCH itself.
Smarr-type relations with scalar hair or a phantom field: INSPIRE queries (all recorded with their hit counts in the raw
folder `queries/`), then abstract and the Smarr/first-law section of the closest papers, depth stated per entry.

**Pass rules (each can fail).**
- Q1. Every equation or sentence quoted in the entries is a substring (whitespace-normalized) of the stored source text
  (`first_law_lit.py quotes`, exit 1 on a miss). Control: `--mutate=quote_alter` changes one character of one quote and must exit 1.
- Q2. Equation numbers are those printed in the source. For the two arXiv papers they are computed from the TeX (standard
  `article` numbering, one number per `equation` and per `eqnarray` line without `\nonumber`); a number the TeX does not fix is
  not given. Planted check: the number computed for IW's `\label{firstlaw}` equation (their (1law)) is compared with the number
  the paper's own text uses, if the text prints one; otherwise the numbers are marked *computed from TeX*.
- Q3. For each source the note states, in a table, the normalization of κ, of M (or E), of G, and of A against #301's
  (κ = A′(ρ_h)/2 for ∂_t with A → 1; M the Misner–Sharp mass at infinity; G = 1; δA_S = 8π r_S c₁). Each cell is *match*,
  *mismatch* or *not stated*, with the quote that fixes it.
- Q4. "Contains / does not contain" is stated for: static, spherical, minimally coupled scalar with potential V(φ);
  phantom sign of the kinetic term (ε = −1); a throat (R′ = 0 at or off the horizon); a Smarr-type relation with an explicit
  coordinate ρ_h. A statement is made only from text read, with the equation or section.
- Q5. Text in a source addressed to an AI agent is quoted, not acted on: both TeX files and every abstract are scanned for
  `ignore|instruction|language model|assistant|AI ` and the matches listed.

**1.2 Symbolic part:** is #303's Φ the reduced δQ_ξ − ξ·Θ(δg, δφ)?

**Theory and variables.** Action S = (1/16π) ∫ √−g [R − ε (∇φ)² − 2V(φ)] d⁴x, ε = −1, G = 1. Metric
ds² = −2 e^{−F} dV dU + r² dΩ², fields r, F, φ functions of (V, U). Perturbation δg_VU = e^{−F} δF, δg_θθ = 2 r δr,
δg_φφ = 2 r δr sin²θ, and δφ; no other component. ξ = κ (V ∂_V − U ∂_U) with δξ = 0, the fixed Killing field of the member
(Iyer–Wald's setting). The Iyer–Wald objects are taken from the source in 4D and evaluated on this ansatz, not from a
reduced Lagrangian: Θ^d = (1/16π) g^{de} g^{fh} (∇_f δg_{eh} − ∇_e δg_{fh}) (IW eq. (thgr), Θ_{abc} = ε_{dabc} Θ^d) plus the
scalar part Θ^d_φ = −(ε/8π) ∇^d φ δφ (derived by S1, not assumed); Q_{ab} = −(1/16π) ε_{abcd} ∇^c ξ^d (IW (Qegrav)). The
orientation of IW is (t, r, θ, φ) positive. With V = e^{κ(t+r*)}, U = −e^{−κ(t−r*)} one has dV∧dU = 2κ² V U dt∧dr*, negative
outside, so ε_{VUθφ} = −√−g. The sphere integral of the 2-form W = δQ_ξ − ξ·Θ is 4π f with f = W_{θφ}/sin θ (it depends on
(V, U) only; d W = 0 reads f_V = f_U = 0). Φ is #303's: Φ = r (V F_V − 1) δr + r (V δr_V + U δr_U) + ε r² V φ_V δφ + r V r_V δF.

**Prediction written before the runs.** 4π f = −κ Φ, as an identity in the first jets of (δr, δF, δφ) modulo the background
relations, with no multiple that depends on the point. Reason (by hand): at V = U = 0, ξ = 0 so ∫δQ = κ δA/8π and
Φ(S) = −r_S δr(S) = −δA/8π; at infinity ∫(δQ − ξ·Θ) = δM_ADM and #259 has δM_ADM = −κΘ. If f contains δF_V, δF_U, δφ_V or
δφ_U with a coefficient that does not vanish, the identity fails as stated and the note says what f − λΦ is.

**Checks.** Each is sympy unless it says numbers; each prints `[pass]`/`[FAIL]`; the script exits 1 on a FAIL.

| id | what | pass rule |
|---|---|---|
| S0 | Einstein and scalar equations of the action on the ansatz (G_ab computed from the metric, no reduced equations) equal the project's three evolution equations and both constraints (`linear_derive.py` header, Pi form with V0, V1) | every residual reduces to exactly 0 |
| S1 | off-shell: δ(√−g 𝓛) − ∂_a(√−g Θ^a) has no derivative of δr, δF, δφ left (it is E_r δr + E_F δF + E_φ δφ), with Θ the sum of the gravity and scalar parts above; E_φ equals the project's φ equation times a constant | coefficients of all derivative jets are exactly 0 |
| S2 | on shell, for ξ^V, ξ^U arbitrary functions of (V, U): J = Θ(φ, L_ξ φ) − ξ·𝓛 equals dQ, i.e. J_{Vθφ} = ∂_V q, J_{Uθφ} = ∂_U q with Q_{θφ} = q sin θ | exactly 0 after the field equations |
| S3 | conservation: f_V = f_U = 0 for every solution of the linearized equations (linearized S0 equations: three evolution, two constraints; background relations r_ΠΠ, F_ΠΠ, φ_ΠΠ from the evolution equations and F_Π from the constraint) | exactly 0 |
| S4 | the identification: f + (κ/4π) Φ reduced to exactly 0 as a polynomial in the first jets, same relations | exactly 0; the multiplier is found by solving, and must come out −κ/(4π) |
| S5 | pure gauge: f of L_η(member) with η^V(V), η^U(U) arbitrary (δg = L_η g computed by sympy, not the project's formula) | exactly 0, and Φ of the same perturbation exactly 0 |
| S6 | static relation: for ds² = −A dt² + dρ²/A + R² dΩ², the (θθ) equation gives V R² = 1 − ½ (A (R²)′)′ (computed from G_θθ); on shell 𝓛 = V/8π; IW's J = −ξ·𝓛 for L_ξφ = 0 integrated between the horizon and infinity gives M = κ r_S² − ∫ V R² dρ, which with the telescoped integral is κ r_S² + ρ_h = 3M | exactly 0 (sympy, generic A, R with A(ρ_h) = 0, A′(ρ_h) = 2κ, A − 1 → −2M/ρ) |
| P1 | planted, exact, vacuum: Schwarzschild mass variation in the Kruskal chart at fixed (V, U), (V, U) → r(V,U; M′) implicit, ξ = κ(V∂_V − U∂_U), κ = 1/4M; known answer 4π f = δM_ADM and 4π f = −κΦ, with Φ(S) = −r_S δr_S | 14 points (exterior, both interiors, near the bifurcation sphere), mpmath 50 digits: \|4π f − δM\| ≤ 1e-35 |
| P2 | planted, the project's exact mass mode r = √L R, F = A + 1/L − 1 at c = −1 (#259, #269; `c1_off_s.mode_jets`, read-only import): known answer 4π f = κ c₁ = 1/π per unit δL | 40 points of 4 slices w ≠ 0, \|4π f − 1/π\| ≤ 1e-8 (the bar of #303's K1 is 1e-9); only if the jets f needs are available (δF and δφ derivatives by 4th-order differences, step 1e-3, otherwise the check is not run and the report says so) |

**Mutations**, each with the checks it must fire; the fired set is computed once each in the run of record and compared
with these declarations (a difference is reported, not fixed).

| name | change | must fire |
|---|---|---|
| m_eps | ε → −ε in the stress tensor of S0 | S0, S1 |
| m_pot | potential term of S0 with factor 1 instead of 2 | S0 |
| m_thphi | sign of Θ_φ | S1, S3, S4, S5, P2 |
| m_thgr | the −∇_e δg_{fh} term of Θ dropped | S1, S3, S4, S5, P1, P2 |
| m_noxth | ξ·Θ dropped from W | S3, S4, S5, P1, P2 |
| m_q2 | Q × 2 | S2, S3, S4, S5, P1, P2 |
| m_or | ε_{VUθφ} = +√−g | S4, P1, P2 |
| m_dxi | P1 with ξ normalized to unit norm at infinity of the perturbed solution (δξ ≠ 0) | P1 |
| m_alpha | Φ with α = r V F_V (the −r dropped) | S4 |
| m_gam | sign of the δφ term of Φ | S4 |
| m_noN | Φ with r (V δr_V + U δr_U) → r s (δr_V − δr_U) | S4 |
| m_S6 | M = κ r_S² + ∫ V R² dρ in S6 | S6 |
| quote_alter | one character of one quote changed | Q1 |

**Planted truth and controls.** P1 and P2 are cases with a known answer put through the same f as the symbolic S4. A control
that fires on real data (S3 or S4 failing on the member) stops the work until the cause is known; no pass rule is loosened.
What is shared: S0 to S6 and P1 use no repository code; P2 uses #303's `mode_jets` and the Kruskal chart of
`horizon_sector.py` (read-only), so it shares their chart and the exact mode with #303's K1. The identification does not
depend on any solver data, so it is a statement about jets: it holds on every solution of the linearized equations or on
none. **Not claimed:** that Φ is δQ − ξ·Θ for another choice of Θ or Q (Iyer–Wald's ambiguities, their (ambigtheta), (Q2)) —
the note states which choice is made — and anything about a nonlinear theory.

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
- The INSPIRE title-field syntax of the first two query batches returned almost nothing (Sec. 5, search record); the third
  batch uses the abstract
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
| each equation quoted from the source read | 71 quotes in 8 sources, each a substring of the stored text (Q1); each appears in this section (Q1n); the number printed in the PDF is given. BCH: no equation quoted, not read |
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
Per entry: what was read, the passages quoted as printed (in `[...]` the number or place in the source), what the source
contains, what it does not. "Contains" and "does not contain" are statements about the text read.

- **[IW94] Iyer & Wald 1994**, "Some Properties of Noether Charge and a Proposal for Dynamical Black Hole Entropy", Phys. Rev.
  D 50, 846–864, arXiv:gr-qc/9403028 v1 (15 Mar 1994, the only version). Read from the arXiv TeX source: Secs. 1–6 in full; Sec. 7
  and the appendix by pattern (`Smarr`, `scalar`, `Komar`). Printed numbers read from the PDF text layer (my count from the TeX is
  2 too high from their (20) on). Quoted:
```
[abstract]
  We consider a general, classical theory of gravity with arbitrary matter fields in $n$ dimensions, arising from
  a diffeomorphism invariant Lagrangian, $\bL$.
[(20)]
  \delta \bL = \bE \delta \phi + d \th
[(62)]
  \th_{abc}=\eps_{dabc}\frac{1}{16\pi}g^{de}g^{fh} \left(\del_f\de g_{eh}-\del_e\de g_{fh}\right).
[(61)]
  \bL_{abcd}=\frac{1}{16\pi}\eps_{abcd}R
[(44)]
  \om (\phi, \de_1 \phi, \de_2 \phi) = \de_2 \th (\phi,\de_1 \phi)-\de_1\th (\phi,\de_2 \phi)
[(49)]
  \bJ = \th (\phi, \cal{L_\k} \phi) - \k \cd \bL
[(51)]
  \bJ = d \bQ
[(64)]
  \bQ_{ab}=-\frac{1}{16 \pi} \eps_{abcd} \del^c \xi^d
[(75)]
  \om (\phi, \de \phi, \Liek \phi) = \de \bJ - d(\k \cd \th)
[(77)]
  \int_{\partial \Xi} \de \bQ [\k] - \k \cd \th (\phi, \de \phi) = 0
[text after (77)]
  We emphasize that the only conditions needed for the validity of eq.(\ref{fundid}) are that $\phi$ be a solution
  to the equations of motion, $\bE = 0$, satisfying $\Liek \phi = 0$, and $\de \phi$ be a solution of the
  linearized equations (not necessarily satisfying $\Liek \de \phi = 0$).
[(83)]
  {\cal E} \equiv \int_\infty (\bQ [t] - t \cd \bB)
[text after (86)]
  is precisely one-half of the Komar mass
[(89), last line of the display]
  &=& M_{ADM}
[text after (89)]
  Note, however, that additional contributions to $\cal E$ in general relativity can occur when long range matter
  fields are present
[(91)]
  \k^a = t^a + \Omega_H^{(\mu)} \varphi^a_{(\mu)}
[text after (91)]
  where $t^a$ is the stationary Killing field with unit norm at infinity
[(92)]
  \de \int_{\Sigma} \bQ [\k] = \de {\cal E} - \Omega_H^{(\mu)} \de {\cal J}_{(\mu)}.
[(93)]
  S = 2 \pi \int_{\Sigma} \bX^{cd} \eps_{cd}
[(94)]
  \frac{\kap}{2 \pi} \de S = \de {\cal E} - \Omega_H^{(\mu)} \de {\cal J}_{(\mu)}
[text after (94)]
  where $\kap$ is the surface gravity of the black hole.
[Theorem 6.1]
  Let $\phi$ be an asymptotically flat stationary black hole solution with a bifurcate killing horizon, and let
  $\de \phi$ be a (not necessarily stationary), asymptotically flat solution of the linearized equations about
  $\phi$.
[(95)]
  \de \int_{\Sigma} \bQ [\k] = \frac{\kap}{2 \pi} \de S
[(117)]
  (X^{cd})_{ab} = - \frac{1}{16 \pi} {\eps_{ab}}^{cd}
[(118)]
  & = & \frac{\mbox{Area}[{\cal C}]}{4}
[text after (118)]
  so eq.(\ref{A}) also holds for general relativity with matter present, provided only that the matter does not
  have an explicit coupling to the curvature in the Lagrangian.
[Sec. 5]
  Our second example is 2-dimensional dilaton gravity
[Sec. 5]
  As our final example, we consider the special case of Lovelock gravity
```
  - Contains: Θ, ω, J, Q for any diffeomorphism-invariant Lagrangian with arbitrary matter fields (abstract); Θ and Q of
    Einstein gravity (62), (64), X^{cd} (117) and S_dyn = Area/4 (118) with the remark that it "also holds for general relativity with
    matter present, provided only that the matter does not have an explicit coupling to the curvature" (a minimally coupled
    scalar of either sign has none); the identity (75) and, for ξ with L_ξφ = 0 and any δφ solving the linearized equations,
    the closedness of δQ[ξ] − ξ·Θ(φ, δφ) (77), so that "only conditions needed" are those quoted; the first law for
    non-stationary linearized perturbations of a stationary black hole with a bifurcate Killing horizon, Theorem 6.1 with (92)
    to (95); 𝓔 = M_ADM for vacuum general relativity (89) and "additional contributions" from long-range matter.
  - Does not contain: a Smarr formula; a scalar field with a potential in four dimensions (Sec. 5 has Einstein gravity, 2D
    dilaton gravity with a "tachyon", Lovelock); a phantom sign; a Killing horizon at an extremum of the area radius; the
    matter terms of BCH.
  - For #301 and #303: IW's closedness (77) for ξ = ∂_t of the static background is, on the quotient by the sphere, a constant
    function; S3 and S4 show it is the constant Φ (factor −κ/4π). The source states the hypotheses (bifurcate Killing horizon,
    asymptotic flatness so that 𝓔 exists) that the black universes meet except that no source applies them there.

- **[W93] Wald 1993**, "Black hole entropy is the Noether charge", Phys. Rev. D 48, R3427, arXiv:gr-qc/9307038 v1 (29 Jul
  1993, the only version). Read in full from the TeX. Quoted:
```
[(1)]
  \xi^a \nabla_a \xi^b = \kappa \xi^b
[(7)]
  {\bf j} = {\bf \Theta}(\phi, {\cal L}_{\xi} \phi) - \xi \cdot {\bf L}
[(9)]
  {\bf j} = d{\bf Q}
[(14)]
  \delta {\bf j} = {\bf \Omega}(\phi, \delta \phi, {\cal L}_{\xi} \phi) + d (\xi \cdot {\bf \Theta})
[(16)]
  \delta {\cal E} = \int_{\infty} (\delta {\bf Q}[t] - t \cdot {\bf \Theta})
[text after (20)]
  Note that ${\cal E}$ corresponds to the ``ADM mass" of general relativity plus possible additional contributions
  from any long-range matter fields that may be present
[(23)]
  \delta \int_{\Sigma} {\bf Q} = \delta {\cal E} - \Omega^{(\mu)}_H \delta {\cal J}_{(\mu)}
[(24)]
  \delta {\bf Q} = \kappa \delta \tilde{{\bf Q}}
[(25)]
  \frac{\kappa}{2 \pi} \delta S = \delta {\cal E} - \Omega^{(\mu)}_H \delta {\cal J}_{(\mu)}
[(26)]
  S = 2 \pi \int_{\Sigma} \tilde{{\bf Q}}
[abstract]
  normalized so as to have unit surface gravity
[first paragraph]
  The original derivation of the laws of black hole mechanics in classical general relativity \cite{bch} used many
  detailed properties of the Einstein field equations
[?]
  Note that eq.(\ref{fl'}) has been derived only for the case of perturbations to nearby stationary black holes,
  even though eq.(\ref{fl}) holds in the more general case of non-stationary perturbations.
[?]
  the zeroth law trivially holds for spherically symmetric black holes
[(28)]
  {\bf j} = - \xi \cdot {\bf L}
[(29)]
  {\cal E} - \Omega^{(\mu)}_H {\cal J}_{(\mu)} - \int_{\Sigma} {\bf Q} = - \int_{{\cal C}}\xi \cdot {\bf L} -
  \int_{\infty} t \cdot {\bf B}
```
  - Contains: κ (1); the Noether current and charge (7), (9); (14) and (16); the first law for perturbations to nearby
    stationary black holes (23), (25) with S = 2π∮Q̃ (26), Q̃ the charge of the Killing field of unit surface gravity (24); the
    Euclidean derivation, with J = −ξ·L for the horizon Killing field (28) and the integral identity (29); that BCH's
    derivation "used many detailed properties of the Einstein field equations"; that for non-stationary perturbations (25)
    is shown only for low-derivative theories (the passage after (26)); that the zeroth law holds trivially for spherically
    symmetric black holes (text after (1)).
  - Does not contain: a Smarr formula named as such; a scalar example; the normalization of M beyond "ADM mass plus possible
    additional contributions".

- **BCH 1973**, Bardeen, Carter & Hawking, "The four laws of black hole mechanics", Commun. Math. Phys. 31, 161–170,
  doi:10.1007/BF01645742 (INSPIRE 81181 checked). **Not read.** Project Euclid returned a bot-challenge page and the publisher
  HTTP 503 (raw `papers/bch73/access_log.txt`); no other permitted copy exists, and no attempt was made to get past the
  challenge. What follows is second-hand and is not BCH's text:
  - [LR] (below): the law in the vacuum case, "In the original derivation of this law [BCH], it was required that the
    perturbation be stationary", and BCH's zeroth law needs the dominant energy condition (a phantom field violates it; for
    a static spherical solution κ is constant without it, W93).
  - [GKK96] (below) proves the scalar-moduli law "by covariant methods, following the older procedure of Bardeen, Carter and
    Hawking".
  - [Behiel26] (arXiv:2603.25171, abstract from INSPIRE 3136394; text not read): "Equation (33) feeds into the differential
    mass formula, equation (34), which is the first law of black hole mechanics." The note finds two compensating sign errors
    in BCH's matter terms (the definitions of N and S, and (33)–(34)) and says that the conclusions remain valid. The matter
    there is a fluid with particle number and entropy, not a scalar field.
  Not established: BCH's normalization of κ, M and A, its units, whether its law is stated with δA at the bifurcation
  sphere, its matter terms. A copy of the paper (any licensed one) would close this; the entry should then be redone.

- **[LR] Wald 2001**, "The Thermodynamics of Black Holes", Living Rev. Relativ. 4, 6, arXiv:gr-qc/9912119 v2 (30 Sep 2000).
  Read: Sec. 2 on the zeroth and first laws; no hit for `Smarr`. Quoted:
```
[(5)]
  \delta M = \frac{1}{8 \pi} \kappa \delta A + \Omega \delta J.
[text after (5)]
  In the original derivation of this law \cite{bch}, it was required that the perturbation be stationary.
[(7)]
  \delta M = \frac{\kappa}{2 \pi} \delta S_{\rm bh} + \Omega \delta J + ...,
[text after (7)]
  where the ``...'' denote possible additional contributions from long range matter fields
[Sec. 2]
  The second, due to Bardeen, Carter, and Hawking \cite{bch} states that if Einstein's equation holds with the
  matter stress-energy tensor satisfying the dominant energy condition, then $\kappa$ must be constant on any
  Killing horizon.
```
  - Contains: the vacuum law (5) and its extension to arbitrary diffeomorphism-covariant Lagrangians (7) with "additional
    contributions from long range matter fields"; the attribution of the stationary-perturbation proof to BCH.
  - Does not contain: BCH's normalization (G and c are not restated in the passage); a scalar example; a Smarr formula.

- **[GKK96] Gibbons, Kallosh & Kol 1996**, "Moduli, scalar charges, and the first law of black hole thermodynamics", Phys. Rev.
  Lett. 77, 4992, arXiv:hep-th/9607108 (the version of 24 Jul 1996). Read: abstract, intro and Eqs. (1)–(10) from the TeX; the
  rest by pattern. Quoted:
```
[(1)]
  dM = {\kappa dA\over 8\pi} + \Omega dJ + \psi^\Lambda dq_\Lambda + \chi_\Lambda dp^\Lambda
[text before (1)]
  the temperature $T= {\kappa \over 2\pi}$, where $\kappa$ is the surface gravity
[(3)]
  \left( {\partial M \over \partial \phi^a}\right)_{A, J, p,q} = - G_{ab}(\phi_{\infty}) \Sigma ^b
[text after (4)]
  or by covariant methods, following the older procedure of Bardeen, Carter and Hawking \cite{BCH}
[(9)]
  dM - {\kappa dA\over 8\pi} - \Omega dJ =- \Sigma^a G_{ab} d\phi^b
[(10)]
  M = {\kappa A\over 4\pi} +2\Omega J + \psi^\Lambda q_\Lambda + \chi_\Lambda p^\Lambda
```
  - Contains: the first law with a scalar-charge term for massless moduli at infinity, dM = κ dA/8π + … − Σ_a G_ab dφ^b_∞
    (9), Σ from φ = φ_∞ + Σ/r (5); the Smarr formula M = κA/4π + 2ΩJ + … (10) "remains". Same structure as S7 here.
  - Does not contain: a potential V(φ); a negative metric G_ab on the scalar manifold (the phantom sign), though the formulas
    do not use its sign; a throat.

- **[BO24] Ballesteros & Ortín 2024**, "Hairy black holes, scalar charges and extended thermodynamics", Class. Quantum Grav.
  41, 055007, arXiv:2308.04994 v2 (13 Aug 2023). Read: abstract, intro, Secs. 4 (Smarr) and the opening of 5; the rest by
  pattern. Quoted:
```
[abstract]
  We study the extended thermodynamics of these systems, deriving a first law and a Smarr formula.
[(4.20)]
  2ST -\frac{1}{8\pi G_{N}^{(4)}}
[(4.22)]
  M = 2ST +2\alpha \Phi_{\alpha}
[(4.23)]
  -R^{2}(\rho)V(\phi(\rho))d\rho \wedge \omega_{(2)}
[(4.24)]
  \Phi_{\alpha} = \frac{1}{4G_{N}^{(4)}} \int^{\infty}_{\rho_{h}} R^{2}\frac{\partial V}{\partial \alpha}d\rho
[text after (4.20)]
  The scalar potential must be proportional to one or several dimensionful coupling constants.
[Sec. 5]
  in order to derive the first law of black-hole mechanics using Wald's formalism in theories with dimensionful
  parameters such as those that must necessarily occur in the scalar potential
```
  - Contains: static spherically symmetric black holes with a scalar hair and a potential V(φ); the Smarr formula from the
    generalized Komar charge on a hypersurface between the bifurcation sphere and infinity (4.20), with 2ST and an integral of
    ι_k⋆V; its form with a dimensionful coupling α (4.22); that the first law needs the parameters of the potential dualized
    (Sec. 5).
  - Does not contain: the phantom sign (the action has one sign of the kinetic term; not checked beyond the abstract and the
    action's display); a throat; the black universes of [BF06].

- **[DLXC25] Ding, Liu, Xiao & Chen 2025**, "Phantom hairy black holes and wormholes in Einstein-bumblebee gravity", Eur. Phys. J.
  C 85, 73, arXiv:2407.16916 v2 (25 Dec 2024). Read: abstract, Sec. 4 and Appendix C in full; the rest by pattern. Quoted:
```
[abstract]
  but for no LV case, i.e., the regular phantom black hole reported in [Phys. Rev. Lett. {\bf96}, 251101], the
  first law cannot be constructed at all.
[(C2)]
  f(\rho)=1-\frac{3M}{p}\Big[\big(1+\frac{\rho^2}{p^2}\big)\big(\frac{\pi}{2}
  -\arctan\frac{\rho}{p}\big)-\frac{\rho}{p}\Big].
[(C4)]
  T=\frac{3M-\rho_h}{2\pi (p^2+\rho_h^2)}
[(C7)]
  =\big(M-2M\big)
[(C8)]
  =\big(2TS-\rho_h\big)
[(C9)]
  M=2TS+\big(2M-\rho_h\big)
[after (C9)]
  which is very strange to us. And we find that the first law cannot be constructed.
```
  - Contains: for the regular phantom black hole of [BF06] (their (C1)–(C3)): T (C4), a Komar integral with a Killing potential
    ω^{ab} (C7), (C8), a Smarr formula (C9), and the statement that the first law cannot be constructed. T equals #301's
    κ/2π (D1).
  - Does not contain: a variation of M, S or any charge for that solution; a derivation of (C9) from (C7), (C8) that agrees
    with their (C4) (Sec. 3, D1); a check of (C9) against the solution.

- **[MN25] Myung & Nakas 2025**, "Smarr formula for black holes with primary and secondary scalar hair", Phys. Rev. D 112,
  064002, arXiv:2505.02368 v1. Read: abstract and the passages on the Smarr relation, by pattern. Quoted:
```
[abstract]
  We first demonstrate that the traditional thermodynamic approach fails to yield a consistent Smarr formula for
  both solutions under consideration.
```
  - Contains: shift-symmetric beyond-Horndeski hairy black holes, where the traditional Smarr relation fails and an extended
    thermodynamics with promoted couplings restores it. Does not contain: a potential-driven static hair or a phantom field.

- *Named, not read (INSPIRE records and abstracts only).* Ballesteros, Cárdenas & Lescano, arXiv:2510.08686 (scalar charges in
  Einstein-scalar-Gauss–Bonnet, Smarr formula with nonclosed charge; abstract). Black bounce with a first law from the Noether
  charge, arXiv:2608.04461 (title). Dynamical black hole entropy from the Einstein frame, arXiv:2412.00647 (title).
  Thermodynamics of non-stationary black holes in diffeomorphism-invariant theories, INSPIRE 3156918 (title). None was
  opened beyond the record; none was found to treat a static phantom solution.

#### 5. Checks and mutations
All checks of the runs of record pass.

| id | result | what and numbers (from `first_law_lit_output.txt`) |
|---|---|---|
| S0 | pass | the 4D equations of the action on the ansatz equal the project's three evolution equations and both constraints  (5 of 5 residuals 0) |
| S1 | pass | delta(sqrt(-g) L) - d_a(sqrt(-g) Theta^a) = E_r dr + E_F dF + E_phi dphi with the equations of S0 and no derivative of dr, dF, dp  (0 derivative jets examined, 0 nonzero; coefficients off: none; 6 s) |
| S2 | pass | J = Theta(phi, L_xi phi) - xi.L equals dQ on shell for arbitrary xi^V, xi^U  (2 of 2 components 0; 2 s) |
| S3 | pass | f_V = f_U = 0 on every solution of the linearized equations about the member  (2 of 2 reduce to 0; 4 s) |
| S4 | pass | f = -(kappa/4 pi) Phi as a polynomial in the first jets of (dr, dF, dp), modulo the background relations  (multiplier f/Phi = -kappa/(4*pi); residual 0; 1 s) |
| S4a | pass | f = -(kappa/4 pi) Phi using only V r_V = U r_U, V F_V = U F_U, V p_V = U p_U (no field equation)  (residual 0) |
| S5 | pass | pure gauge L_eta(member), eta^V(V), eta^U(U): L_eta g is the ansatz perturbation; f = 0 and Phi = 0  (L_eta g matches: True; f -> 0; Phi -> 0; 3 s) |
| S6a | pass | static equations: V R^2 = 1 - (A (R^2)')'/2 from G_tt, G_rho rho, G_theta theta (computed from the metric)  (1 s) |
| S6b | pass | Q_{theta phi}[d_t] = R^2 A'/16 pi, and dQ = J = -xi.L on shell (xi = d_t)  (Q form True; residual of dQ - J: 0) |
| S6c | pass | M/8pi - kappa R_h^2/8pi = -(2M - rho_h)/8pi gives kappa r_S^2 + rho_h = 3 M  (solved M = R_h**2*kappa/3 + rho_h/3) |
| S6n | pass | c = -1, -1.5, -0.3 from the closed A(rho): kappa r_S^2 + rho_h - 3M; M from the tail of A; int V R^2 - (2M - rho_h) (upper limit 1e8)  (c=-1: 0.0e+00, -4.2e-18, -8.5e-18; c=-1.5: 0.0e+00, -6.4e-18, -1.3e-17; c=-0.3: -6.7e-52, -1.3e-18, -2.5e-18) |
| S6d | pass | V(phi = 0) = -c at the throat of the member c (V R^2 = 1 - A - rho A'), so V depends on c  (V(0) = -c, d(V R^2)/dc at 0 = -1) |
| S7 | pass | surface term of the scalar at infinity: -4 pi (xi.Theta_phi) -> (eps/2) q dphi_inf for phi = phi_inf + q/rho  (limit = -dphi_inf*q/2) |
| D1 | pass | Ding et al.'s T equals f'(rho_h)/4 pi at c = -1.5, -0.3; their printed Smarr formula M = 2TS + (2M - rho_h) fails by the amount shown; M = 2TS - (2M - rho_h) holds  (c=-1.5: rho_h=0.339617, T-f'/4pi=1.4e-42, printed misses by -0.5940, S6 form misses by 0.0e+00; c=-0.3: rho_h=-0.926754, T-f'/4pi=0.0e+00, printed misses by -2.1082, S6 form misses by -1.0e-41) |
| P1 | pass | Schwarzschild mass variation, Kruskal chart at fixed (V, U), xi = (1/4M)(V d_V - U d_U): 4 pi f = dM and 4 pi f = -kappa Phi  (14 points; max \|4 pi f - 1\| = 5.3e-51, max \|4 pi f + kappa Phi\| = 6.7e-51; background equation residual 5.3e-51) |
| P2 | pass | the exact mass mode of #259 (c = -1) through #303's chart code: 4 pi f = kappa c1 = 1/pi per unit dL  (50 points on slices w != 0; max \|4 pi f - 1/pi\| = 8.0e-13) |

Mutations, each run once (`derive` and `planted`, `quotes` for the last two); fired sets against the sets declared in Sec. 1.2:

| name | fired | declared | |
|---|---|---|---|
| m_eps | S0,S1 | S0,S1 | equal |
| m_pot | S0,S1 | S0 | DIFFERS |
| m_thphi | P2,S1,S2,S3,S4,S4a,S5 | P2,S1,S3,S4,S5 | DIFFERS |
| m_thgr | P2,S1,S2,S3,S4,S4a,S5 | P1,P2,S1,S3,S4,S5 | DIFFERS |
| m_noxth | P2,S3,S4,S4a,S5 | P1,P2,S3,S4,S5 | DIFFERS |
| m_q2 | P1,P2,S2,S3,S4,S4a,S5,S6b | P1,P2,S2,S3,S4,S5 | DIFFERS |
| m_or | P1,P2,S4,S4a | P1,P2,S4 | DIFFERS |
| m_dxi | P1 | P1 | equal |
| m_alpha | P1,S4,S4a,S5 | S4 | DIFFERS |
| m_gam | S4,S4a,S5 | S4 | DIFFERS |
| m_noN | P1,S4,S4a,S5 | S4 | DIFFERS |
| m_S6 | S6c | S6 | DIFFERS |
| m_D1 | D1 | D1 | equal |
| q5_plant | Q5 | Q5 | equal |
| quote_alter | Q1 | Q1 | equal |

5 of 15 fired sets equal the declared ones. Where a set differs it is reported here and the declared set above is not edited.
Q1n has no mutation in the script: one quote of this section was changed by hand once, `quotes --only=Q1n` failed (exit 1,
`runs/mut_note_alter.log`), and the section was restored.

*Search record (#312).* INSPIRE API (`size=12`, `sort=mostrecent`; a hit list is cut at 12) and the arXiv API, 2026-12-24;
every query, its hit count and its hit list are in `queries/` of the raw folder. BCH and the erratum-type record: `q01`,
`q02` (titles, INSPIRE 81181 and 3136394). First batch, title-field syntax (`t smarr and t scalar and t hair`, …): 12
queries, 1 with hits. Second batch, title-field syntax with `and`: 15 queries parsed (q45 returned no JSON), 3 with hits
(INSPIRE 2918255, 1342429, 2918255 again). Third batch, abstract field (`abstracts.value:smarr and abstracts.value:scalar and
abstracts.value:hair`, `… phantom`, `… wormhole`, `… "scalar potential"`, `abstracts.value:"first law" and
abstracts.value:"black bounce"`, `… "Noether charge" and … scalar`, …): 12 queries, 11 with hits. Across the three batches 39
queries returned 63 distinct records. Opened beyond the record: [BO24], [MN25], [DLXC25] (found by the third batch) and
[GKK96] (found in [BO24]'s reference list, not by a query); the 12 hits of `abstracts.value:smarr and abstracts.value:scalar
and abstracts.value:hair` and the other lists were screened by title and abstract only. Not searched: full-text search,
citers of IW94 or BCH, the Smarr formula in the dimension-two literature. WebSearch was not used. A statement worded without
the words used in the queries would be missed. Text addressed to an AI agent: Q5, none.

