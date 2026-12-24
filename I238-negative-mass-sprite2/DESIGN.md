# Radial modes of the RN–Simpson–Visser source and of the p ≤ 0 members of [BBS12] (#238)

December 2026, #238. Code `bounce_members.py` (imports `bounce.py` of #223, which is not changed), output `bounce_members_output.txt`, raw
`I238-negative-mass-sprite2` in negative-mass-raw. Method, status words and template: #223 (`README.md`, "Sourced black bounce and magnetic
black universes (#223)") and #212. Every count below is *numerical evidence*; the algebra is *checked symbolically*.

## 0. Design (written before any run of record)

This section was saved as `~/out238/DESIGN.md` before the first run of record. Everything in it is declared before the runs; the results are
in the sections after it. Nothing in it is changed after the runs; changes would be listed as amendments at its end.

### 0.1 The members, the sources and what is derived

Units b = a = 1 (the throat radius), `ds² = A dt² − dx²/A − R² dΩ²`, `R = √(x²+1)`, phantom scalar φ = arctan x, `Λ = L/2` the NED energy density
as in #223 §2. Only `R Λ_R` enters the radial equation (#223 §2), so each source needs A, V(φ), Λ(R) and `R Λ_R`.

| family | metric | source |
|---|---|---|
| **R** (RN–SV, [BW22]) | `A = 1 − 2m/R + Q²/R²`, m = M/a, Q/a; one extra parameter over S | `L = 12 m/(5R⁵) + 2Q²(3x²−1)/(3R⁶)` ([BW22] (L-fin) as printed), `V = 2(6mR − 5Q²)/(15R⁶)`, `F = 2q²/R⁴`; so `Λ = 6m/(5R⁵) + Q²/R⁴ − 4Q²/(3R⁶)` and `R Λ_R = −6m/R⁵ − 4Q²/R⁴ + 8Q²/R⁶` |
| **P0** ([BBS12], symmetric) | `A = R²B`, `B` of #223 §1 with `p = 3m − πq² = 0`, so `m = πq²/3` | Maxwell, `Λ = q²/R⁴`, `R Λ_R = −4q²/R⁴`, V from (9) |
| **N** ([BBS12], p < 0) | the same B with p < 0; `B(−∞) = −πp > 0`, an AdS far end | the same |

[BW22] write the NED magnetic charge q separately from the metric charge Q; `Λ(R)` does not depend on q, and the radial equation does not
either. The metric charge Q is not a Maxwell charge: the source of [BW22] has no Maxwell field.

Discrepancy found while reading [BBS12] (reported, not fixed): their symmetric-configurations paragraph prints "`B(x)` is even if and only if
p = 0, hence m = (2/3)πq²". Their (p-m), `p = 3m − πq²`, gives `m = πq²/3`, and their own critical values (q ≈ 0.825, m ≈ 0.713) agree with the
latter, not with the printed formula (which gives m ≈ 1.43 at q = 0.825). This note uses `m = πq²/3`; control `sym_printed` shows the printed formula
fails the evenness check.

Checks declared (all `bounce_members.py check`, each must exit non-zero under its `--mutate=`):

| id | check | mutation that must make it fail |
|---|---|---|
| S1R | the closed forms (A, V, Λ) of R against the four background equations of #223's derivation (sympy, symbolic in m, Q, residual 0); [BW22] (T00), (T11), (T22), (L-fin), (V-fin), the NEC combination ρ + P⊥, against an independent Einstein tensor in their conventions (signature +−−−, `G^ν_μ = −T^ν_μ`, residual 0, symbolic in m, Q) | `rn_A` (sign of Q² in A), `rn_L` (Q² coefficient of L), `rn_V` (Q² coefficient of V) |
| S2R | float64 A, A′, A/z of R and of the P0 even form against mpmath, 40 digits, at the counted members | `rn_Ap` (wrong term in A′) |
| S3R | horizons: R `R₊ = m + √(m²−Q²)`, `x_h = √(R₊²−1)`, `A′(x_h)` against mpmath; P0, N: `x_h` against a bracketing and mpmath findroot, `p`, `B(−∞) = −πp`, the critical q_c | `rn_xh` (horizon formula) |
| S4R | #223's `derive_master` (generic A, R, φ₀, Λ(R), sympy) run once; the R family coefficients `Y″ = …` against it (mpmath 30 digits, 4 members); `V̂` of u = Y/x against the δR = 0 gauge, as S5 and S8 of #223 | `rn_RL` (the `8Q²/R⁶` term of `RΛ_R` is wrong), `family_ned` |
| S1P | P0 evenness: `B(x) − B(−x) = 0` at `p = 0`, `m = πq²/3`, symbolic; `B(−∞) = −πp` symbolic; #223's S1 background and printed-equation checks hold symbolically in (m, q), so they cover p ≤ 0; they are rerun by `check` at the counted (m, q) in mpmath | `sym_printed` (m = (2/3)πq²), `bbs_B0` (wrong B₀) |
| S10 | Electric Maxwell field on the perturbed metric: `F_tx = E(t,x)`, Gauss law `∂_x(√−g F^{xt}) = 0` forces `E = Q_e e^{ν+λ}/r²`, then `T^μ_ν = (Q_e²/r⁴) diag(1, 1, −1, −1)` for all radial perturbations and `T_tx = 0` (sympy). So a radial perturbation of an electric Maxwell member has the same equation as the magnetic one with `q² = q_e²` | `elec_T` (sign of the angular component) |

### 0.2 The members counted

Horizon classes (computed, not part of the counts): R: `R₊ > 1` (BH, outermost horizon `x_h = √(R₊²−1) > 0`, simple for Q < m); `R₊ < 1` or complex
(`Q > m`): A > 0 everywhere, a wormhole. P0: wormhole for `q < q_c`, BH with `x_h` = ± for `q > q_c`, where
`q_c = (π²/4 − 1)^(−1/2) = 0.825516…`, `m_c = π q_c²/3 = 0.713641…`; at `q_c` the double horizon sits at the throat.
N: horizons exist only for m ≳ 0.7136 and a thin range of p below 0 (computed on a grid; at m = 1 down to p ≈ −0.65); outside it the member is a wormhole with
an AdS end.

**Not counted, reported:** (i) every member with a horizon at the throat, `ρ_h = x_h = 0` (#249: the horizon condition `u = Y/ρ → 0` removes a regular
branch there): R at `Q² = 2m − 1` (outermost) and, as an inner horizon only, `R₋ = 1`; P0 at `q = q_c`. They are listed with their parameters.
(ii) double (extremal) outermost horizons off the throat (R at Q = m; P0/N at the edge of the horizon range): the start vector of #223 is for simple
horizons. (iii) Horizonless N members (AdS end at x → −∞, so a boundary condition at the AdS end is needed): `bounce.py` has none (`polar.py`'s Dirichlet start
for M-AdS wormholes is #218's); they are listed as class only. (iv) m < 0.

The 28 counted members, W in units 1/b (b = throat radius):

| id | (m, Q) or (m, q, p) | class |
|---|---|---|
| R_m1_Q0.3, R_m1_Q0.6, R_m1_Q0.9 | m = 1 | BH |
| R_m2_Q1, R_m2_Q1.7, R_m2_Q1.85, R_m2_Q1.95 | m = 2 (Q = 1.85, 1.95: four horizons, outermost counted; Q = 1.7: two) | BH |
| R_m0.3_Q0.1, R_m0.3_Q0.25, R_m0.3_Q0.6 | m = 0.3 | wormhole |
| R_m0_Q0.5, R_m0_Q1.5 | m = 0 | wormhole |
| P0_q0.3, 0.5, 0.7, 0.77, 0.82 | `m = πq²/3` | wormhole |
| P0_q0.85, 0.9, 1, 1.2 | `m = πq²/3` | BH |
| N_m1_p−0.02, −0.1, −0.25, −0.5 | m = 1, `q = √((3m−p)/π)` | BH, AdS far end |
| N_m2_p−0.1, −1 | m = 2 | BH, AdS far end |
| N_m0.725_p−0.004 | m = 0.725 | BH, AdS far end (counted only if `x_h ≥ 0.05`) |

### 0.3 Method, resolutions, ranges, pass rules

As #223 §3, same code (`count_member`, `mismatch`, `sturm_count`, `spectral_member`, `complex_command`); only the background class is new (`bounce_members.py`
sets `bounce.Bg` and `bounce.member_spec` to a dispatcher in its own process; `bounce.py` is not edited). R1 and R2 as `bounce.RES`: rtol 1e-9, 1e-12; 80, 200
points; main stage W ∈ [1e-3, 8]; low stage W ∈ [1e-5, 1e-3] (40, 100 points); Sturm count at `x_h ≥ 0`; S6 spectral S-A (N = 401) and S-B (N = 801) with
the tolerances of `bounce.SPEC`; complex-W shooting C1 at every spectral complex eigenvalue with Re λ > 1e-3 (throat members). The P0 wormholes use A(x) = A(|x|)
(even at p = 0), which keeps the large negative x accurate; this is checked in S2R against the closed form at moderate |x|.

| criterion | rule (declared; a failure is reported, no threshold is changed) |
|---|---|
| R | R1 and R2: same number of roots, `max |ΔW|/W ≤ 1e-6` (main), `1e-4` (low) |
| S9 | at `x_h ≥ 0`: Sturm count = shooting count in [1e-3, 8]; "NOT MET" reported as in #223 §6, and then the count is Sturm = main + low, or Sturm with rate < 1e-5 unresolved |
| S6 | both grids: same number of positive real eigenvalues as the shooting count, no complex eigenvalue with Re λ > 1e-3, rates within `tol_nothroat`/`tol_throat` of `bounce.SPEC` |
| C1 | R1 v R2 `≤ 1e-6`, λ against the spectral value `≤ 1e-3` |

### 0.4 Planted cases (run first; a member is counted only after they pass)

| id | what | expected (from `bounce_output.txt` of #223) | tolerance |
|---|---|---|---|
| PL1 | `bounce.py`'s own code, unmodified: S_m1 R1 and R2 main, R2 low, Sturm | 1 root `W = 0.1774535459` (R2), low root `1.055808e-04`, Sturm 2 | R2 `2e-9` relative; R1 `1e-6`; low `1e-5` |
| PL2 | the new dispatcher, R at Q = 0: m = 0 (Ellis, `W = 1.1819697265`), m = 0.3 (no real root), m = 0.4 (`0.0107401464`), m = 1 (as PL1, R1) | #223 S_m0, S_m0.3, S_m0.4, S_m1 | R1 `1e-6` relative; R2 `2e-9` at m = 0 |
| PL3 | the new horizonless-P0 class at `q = 0, m = 0` (Ellis) | `W = 1.1819697265` | R1 `1e-6`, R2 `2e-9` |
| PL4 | the original B class through the dispatcher: B1_q0.5 R1 (`0.0066584736`, `0.2860120306`, Sturm 2) | #223 | R1 `1e-6` |
| PL5 | #223's P1, P3, P4 (`bounce.py planted`, `planted_low`, `planted_complex`) once each | as #223 | as #223 |
| PL6 (continuity, not a truth) | N path at `m = 1`: `p = −0.02` against `p = +0.02` (R1, same code) | same count; `|ΔW|/W ≤ 5e-2` for each root of the strong mode | declared as stated |

A control that fires on real data (a planted case that fails, a check that fails at a member) stops the work until the cause is known.

### 0.5 Controls (mutations), each run once and must fire

`bounce_members.py controls` runs each `--mutate=` and asserts that it exits 1 on its target.

- Checks: `rn_A`, `rn_L`, `rn_V`, `rn_Ap`, `rn_xh`, `rn_RL`, `family_ned`, `sym_printed`, `bbs_B0`, `elec_T` (table in 0.1).
- Counts (the mutated R1 run against the unmutated R2 record fails R, as #223's agreement controls): `ned_off` on R_m1_Q0.6, on P0_q0.7 and on
  N_m1_p−0.1; `rn_RL_Q` (drops the Q² part of `RΛ_R`) on R_m1_Q0.6.
- Sturm and spectral: `sturm_sign` on R_m1_Q0.6 (Sturm ≠ shooting); `spec_sign` on R_m1_Q0.6 (S6 fails).
- #223's controls that bear on this path, once each, with its stored results as base: `eps`, `throat_wall`, `rmax` (P1), `scan_range`, `sturm_sign`, `spec_sign`,
  `hz_start`, `ned_off`, `rmax_low`.

### 0.6 What the answer to [BBS12]'s question will rest on

Only on the counts of the members in 0.2, through S10 (a Maxwell electric field gives the same radial equation as a magnetic field of the same
q² = q_e²). It does not cover non-radial modes, p < 0 wormholes with an AdS end (no count), m < 0, the regions beyond the outermost horizon, or electric
fields in the source of [BW22] (that source has none; [BW22] say an electric NED analogue loses analyticity).

### 0.7 References checked

[BW22] K. A. Bronnikov, R. K. Walia, "Field sources for Simpson–Visser space-times", PRD 105, 044039, arXiv:2112.13198 (arXiv abstract page: title, authors,
DOI 10.1103/PhysRevD.105.044039; the equations quoted are from the arXiv source (v1 TeX) Secs. II–III: RN-SV metric, (T00)–(T22), `ρ + P⊥`, (L-fin), (V-fin)). [BBS12] S. V. Bolokhov,
K. A. Bronnikov, M. V. Skvortsova, CQG 29, 245006, arXiv:1208.4619 (arXiv abstract page: title, authors, DOI 10.1088/0264-9381/29/24/245006; equations (B′x), (B), (B_0), (p-m), (V_x)
and the symmetric and asymmetric configurations read from the arXiv source). The code of neither paper was run.
