## 1. Design (written before any run of record; saved to ~/out312/DESIGN.md at the same time)

State when written (2026-12-24): the sources of Sec. 2 are downloaded and the TeX of Iyer–Wald and Wald is read (equations are
quoted from it in Sec. 2, checked by script). No symbolic computation of Sec. 1.2 has been run. Machine: a Fly sprite, at most
4 processes, `nice -n 10`, one thread each, `PYTHONDONTWRITEBYTECODE=1`, `~/venv/bin/python` (sympy, mpmath, numpy).

### 1.1 Literature part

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

### 1.2 Symbolic part: is #303's Φ the reduced δQ_ξ − ξ·Θ(δg, δφ)?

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
