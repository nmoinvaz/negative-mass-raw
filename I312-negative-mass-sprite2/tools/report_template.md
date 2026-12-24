# Report for #312: the first law and the Smarr-type relation of #301 against the literature

Run on a Fly sprite (`negative-mass-sprite2`), 2026-12-24, in the worktree `~/w312` at 2d23e6a. Nothing was committed, pushed or
posted. Files written: `notes/literature.md` (one new subsection, nothing existing changed), `notes/black_universe/first_law_lit.py`,
`notes/black_universe/first_law_lit_output.txt`, and outside the repository `~/out312/DESIGN.md` (saved at 14:08 UTC by the file time, before any code of
the symbolic part existed; the development runs began after it and the runs of record at 14:43), `~/out312/REPORT.md` and the raw folder
`~/out312/raw/I312-negative-mass-sprite2/` (README first). The coordinator moves the raw folder.

## Answer

1. **#303's Φ is the spherically reduced Iyer–Wald quantity, up to the constant −κ/(4π).** With Θ of Iyer–Wald (their (62)) plus the
   scalar part −(ε/8π)∇^dφ δφ, Q of their (64), δξ = 0 and ξ = κ(V∂_V − U∂_U), the sphere integral of δQ_ξ − ξ·Θ is 4π f with
   **4π f = −κ Φ**. *Checked symbolically*: the residual reduces to exactly 0 (S4), and it does so using only the Killing relations of
   the static background, with no field equation (S4a), for ε = −1 and also ε = +1. f_V = f_U = 0 on every linearized solution, from
   the field equations alone and without using Φ (S3). Planted: the Schwarzschild mass variation gives 4π f = δM to 5e-51 at 14
   points; #259's exact mass mode through #303's chart code gives 4π f = 1/π = κ c₁ to 8e-13 at 50 points of slices w ≠ 0.
   The status of "Φ as δQ_ξ − ξ·Θ" in #303 can change from *(unverified)* to *checked symbolically*, for this choice of Θ and Q.
   Not shown: independence of the choice (Iyer–Wald's (43), (59) ambiguities).
2. **The first law.** Iyer–Wald's Theorem 6.1, κ/2π δS = δ𝓔 − Ω δJ (their (94)), holds for any linearized solution about a stationary
   black hole with a bifurcate Killing horizon, with S = Area/4 for Einstein gravity plus matter with no curvature coupling (their
   (118)). κ is that of ξ with unit norm at infinity and 𝓔 = M_ADM, as in #301: **match**. With a scalar tail, 𝓔 = M_ADM + (ε/2) q δφ_∞
   (S7), so #301's δM_ADM = κ δA/8π needs q δφ_∞ = 0, which holds for the exact mode and the evolved classes (δφ_∞ = 0).
   **BCH itself was not read** (Project Euclid: bot challenge; Springer: HTTP 503; no other permitted copy). Its law is recorded
   second-hand from Wald's review (eq. (5)), which also says BCH proved it for stationary perturbations.
3. **The Smarr-type relation κ r_S² + ρ_h = K = 3M** is derived from the Noether identities of Wald and Iyer–Wald with J = −ξ·L (checked
   symbolically, S6; numbers at c = −1, −1.5, −0.3 to 1e-17): M = κ r_S² − ∫V R² dρ. Neither source prints a Smarr formula.
   Ballesteros–Ortín print the same integral (their (4.20)). **Ding et al. (arXiv:2407.16916) print T = (3M − ρ_h)/(2π(p² + ρ_h²)) for the
   [BF06] family, which is #301's relation, and then a Smarr formula M = 2TS + (2M − ρ_h) that contradicts their own T**
   (misses by −0.594 and −2.108 at c = −1.5, −0.3; the opposite sign of the last term holds to 1e-41). They conclude that
   the first law "cannot be constructed" there. This disagrees with nothing in #301 (its first law is along the mass mode at fixed
   V), but it is a published statement in the opposite direction, and it is inconsistent with its own (C4) as printed.
4. **A finding not asked for:** the potential V(φ) of the member c depends on c (V(φ = 0) = −c), so c is a coupling constant of the
   theory; the first law of Iyer–Wald applies along the mass mode L at fixed c, not along c. Along c it would be an extended
   first law (Ballesteros–Ortín's α).

## Acceptance

| criterion | result |
|---|---|
| each equation quoted from the source read | {{NQ}} quotes from 8 sources; each is a substring of the stored text (Q1, exit 0) and appears in the note (Q1n). Printed equation numbers read from the PDF text layers. BCH: no equation quoted (not read) |
| the match or mismatch in the normalization of κ and M stated for each | table in the note, Sec. 2: IW94, W93, GKK96, DLXC25 match; BO24 structure matches (signs of V mapped by hand); LR01 coefficients match, definitions not stated; **BCH not stated (not read)** |
| whether Φ is, up to a constant factor, the reduced δQ_ξ − ξ·Θ | yes, factor −κ/(4π); S4, S4a exact 0; P1 5e-51; P2 8e-13 |
| every check can fail | 14 mutations, each run once; the fired sets are in the table below (A of 14 equal the declared ones) |
| status words, no novelty claim | used; no sentence says a result of the project is new |

## Commands and exit codes
{{CODES}}

## What failed or disagrees
{{DISAGREE}}

## Recommended follow-ups
1. **A copy of BCH** (the coordinator may hold a licensed one). Then redo the BCH entry: its normalization of κ, M, A, its units, whether
   δA is the bifurcation-sphere area, and its matter terms. Until then the first-law reading is checked against Iyer–Wald and Wald,
   not against BCH.
2. **Edit the notes that carry "(unverified)"** (coordinator's files; not touched here): `c1_off_s.md` Sec. 3 and Sec. 7 last bullet, and
   Sec. 9 task 3: replace by "checked symbolically in #312: 4π f = −κ Φ for Θ of IW (62) with the scalar part and Q of (64), δξ = 0
   (`first_law_lit.py`)". `static_c1_members.md` Sec. 8, bullet "The literature": "Done in #312 against Iyer–Wald and Wald; BCH
   not read." `static_c1.md` line 239 likewise. Paper IV: where the first law is named, cite Iyer–Wald (their Theorem 6.1) and say
   that BCH was not read.
3. **Φ at the other members, and at r_S ≠ 1.** S4 is for a generic static background, so Φ(S) = −r_S δr(S) and ∫δQ = κ δA/8π hold at
   every member symbolically; #303's task 1 (the numbers at c = −1.5, −0.3 and Schwarzschild) can be cut to a short run of P2 at those members.
4. **Independence of the choice of Θ and Q.** Show f unchanged under IW's (43), (59) ambiguities, or list the ones that change it.
5. **The extended first law along c** (V depends on c): derive δM = κ δA/8π + (the conjugate of the coupling) δ(coupling) for the family
   c and compare with Ballesteros–Ortín's (4.22) and with Ding et al.'s first law for the bumblebee-phantom case.
6. **Where Ding et al.'s (C9) goes wrong.** Recompute their Komar integral with their ω^{ab} and g(ρ). A statement to the authors would be a public
   action on an external site and is not made here.
7. **Hamiltonian existence at δφ_∞ ≠ 0** (Iyer–Wald's B, their (80)–(81)): S7 gives the scalar term; whether B exists for 1/ρ tails
   was not examined (Gibbons–Kallosh–Kol's (9) is the same term).
