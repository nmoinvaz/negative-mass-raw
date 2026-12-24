# Polar ℓ = 1 and ℓ = 2 modes of the M-AdS wormholes

December 2026, #243. Code `polar_mads.py` (output `polar_mads_output.txt`); imports `polar.py`, `polar_derive.py` and `stability.py` of #218 and #212
unchanged. Source: `polar.md` (#218; its §1 the linearization, §2 boundary conditions, §3 the planted cases P2, P3, P5, §4 the counts).
Status words as in AGENTS.md. Raw output: negative-mass-raw folder `I243-negative-mass-sprite2`.

## 0. Design (written before any run of record)

This section was saved as `DESIGN.md` before the runs of record. What was run before it was development only: the stored #218 results were reproduced
(`polar.py planted`, exit 0; `polar.py mads 0.001 --res=R2`, W = 1.1827579902764753, the stored value), and a sympy exploration of the exponents at
the AdS end of #218's two polar systems was done, which found the exponents {0, −1, −1, −2} (ℓ = 2) and {0, −1, −1} (ℓ = 1). The record run must
reproduce them; nothing below is changed by what the record runs give.

### 0.1 What is derived

The M-AdS wormholes (c > 0) have, as ρ → −∞, `A = 2cρ² + (1 + 2c) − (4c/3π)/|ρ| + O(|ρ|⁻³)` (the exact series is check E1), R² = ρ² + 1, φ₀′ = √2/R², and the
effective scalar mass `m²ℓ² = 2` (ℓ² = 1/2c), so the scalar falls like 1/r and 1/r². "Gravitational Dirichlet" means: the sources are fixed, that is the
boundary metric `g⁽⁰⁾ = −2c dt² + dΩ²` and the scalar source (the coefficient of 1/r), **up to the symmetries of the boundary** (a diffeomorphism
T₀ Y e^{Wt}, S₀ ∂Y e^{Wt}, and a Weyl rescaling σ, which a bulk diffeomorphism ξ^ρ = σ r induces). The RW and the ℓ = 1 gauges of #218 are not Fefferman–Graham
gauges, so the condition is derived as follows (E-checks, sympy, polar_mads.py `derive`):

1. E1: the AdS series of A; E2: the leading matrix N of each polar system at u = 1/|ρ| → 0 and its exponents; E3: the formal solutions at two rational
   parameter sets (c, W², L), logs allowed: the log coefficients must vanish and the dimension must be 4 (ℓ = 2) and 3 (ℓ = 1).
2. E4: the boundary data (a, b, d, e, α) = (tt, tA, trace of AB, traceless AB, scalar source) of a perturbation, and their shifts under the boundary
   symmetries (x₁ from ξ^ρ = x₁ r, T₀, S₀), from the Lie derivative of g and φ₀ (sympy); each shift must equal the closed form used.
3. E5: each basis solution of the ℓ = 2 system is carried to Fefferman–Graham form (h_ρρ = h_ρt = h_ρA = 0) by solving the three gauge equations as
   series; the r¹ terms of the result must vanish (else the data are not boundary data) and the invariant data must be (K₀, F₁), the u⁰ coefficient
   of K and the u¹ coefficient of F.
4. E6: ℓ = 1, the same, with the gauge solution g of #218 (ξ^θ = √A/R) which must satisfy the derived condition identically.

The expected form, to be confirmed or refuted by E4–E6: ℓ = 2 keeps the solutions with K₀ = 0 and F₁ = 0 (2 of 4) and removes the two that carry a source;
ℓ = 1 has no graviton source, keeps the solutions with F₁ = κ H0∞ (2 of 3, one of them g), κ = √2 c/(2c + W²). If E4–E6 give another condition, the other
condition is used and this paragraph is reported as wrong.

### 0.2 Numerics (polar_mads.py)

- Determinant: ℓ = 2: `det[QL | QR]`, QR as in `polar.py` (two solutions decaying at ρ → +∞, integrated inward), QL the two kept solutions
  started by the series (numerical Taylor coefficients of the system in u = 1/|ρ| by FFT at 40 digits, recursion with the resonances at orders 0, 1, 2
  solved on the kept subspace, no-log inconsistency checked ≤ 1e-9) at ρ₀ = −ads·max(100, 100/√c, 50 W/c) and integrated to ρ = 0 (geometric chunks in the
  AdS region, chunks of 8/W inside). ℓ = 1: `det[QL | QR | g]`, QL one kept solution not parallel to g. No throat treatment is needed: the RW fields
  have no singular point at ρ = 0 (#218 §1) and A > 0.
- Counts: real W on a log grid, 60 points (R1: rtol 1e-9, ads 1) and 150 points (R2: rtol 1e-12, ads 2), sign changes (Brent) and interior minima
  of |D| below 1e-3 of both neighbors counted twice, as `polar.find_roots`. **Range [0.01, 24] per b**, ℓ = 1 and 2, at the 12 values c = 1e-4, 1e-3, 0.01,
  0.03, 0.1, 0.2, 0.5, 1, 2, 3, 5, 10 (48 runs). Declared limits: counts of R1 and R2 equal; roots equal to 1e-6 relative; determinants at W = 0.01, 0.1, 1, 3, 8, 24 equal
  to 1e-6 relative.
- S6 (spectral check, Chebyshev, shares none of the series start, the shooting or the root search): the pencil Φ′ = (M₀ + W² M₁)Φ of the same
  matrices on ρ ∈ [−X_L, X_R], N = 240 (S-A) and 360 (S-B) nodes, the kept conditions at the left end as local conditions on the fields (K = 0 and F′ = 0
  at ρ = −X_L; the finite cut gives an error of order 1/X_L, so rates are compared to 5e-2 (S-A) and 2e-2 (S-B) only where the shooting has a root),
  two generic conditions at X_R. Eigenvalues λ = W² off the closed negative real axis are growing modes. The count of growing modes (real or complex) must equal the count of the
  shooting for c ≥ 0.1 (the cut does not resolve smaller c; there only the existence of any complex eigenvalue is reported). A complex eigenvalue that
  appears at both resolutions (to 2e-2 relative) is refined by complex shooting (Re W > 0, real ρ) to |ΔW|/|W| ≤ 1e-6 over the two resolutions R1, R2; if it does not converge it is reported as spurious.
- Limit c → 0⁺ (the issue's planted case): the complex-W root of D near the Ellis polar quasinormal mode, ℓ = 2 (P2, start 1.7377 − 0.3051i in ω, W = −iω) and ℓ = 1
  (P3, start 0.6814 − 0.6177i), at c = 1e-4, 3e-4, 1e-3, contour ρ = s e^{iθ} through the throat on both sides (θ = 0.5, 0.9 as in #218), the series start along the same ray. Compared
  to #218's Ellis values computed by `polar.py` in the same run. Declared: (i) the roots converge (|D| ≤ 1e-8 after the root search); (ii) |ω(c) − ω_Ellis|/c is
  between c = 1e-4 and 1e-3 within 30% of constant (a shift linear in c, as the radial W² shift 1.86c of P5); (iii) the quadratic extrapolation to c = 0 of the three roots is within 1e-7 of the
  Ellis value; (iv) the Ellis value is within the P2 tolerance (5e-3, 5e-4) of [ABCKY23] for ℓ = 2. The distance at c = 1e-4 and 1e-3 is reported.
- `polar_mads.py check`: N1 the numerical Taylor coefficients against the exact A series (the FFT series of A against E1); N2 the kept series of ℓ = 1 contains g (the
  closed form of #218) to 1e-9; N3 the ODE residual of the kept series at three points; each exits non-zero on failure.

### 0.3 Controls (each run once; each must fire)

| id | mutation | what it breaks | must fire |
|---|---|---|---|
| E4 | `data_sign` | the sign of the Weyl shift of the trace data | E4, E5 fail |
| E6 | `kappa` | κ → √2 c/(2c − W²) | E6 fails; N2 fails |
| E1 | `ads_series` | a wrong coefficient of the AdS series of A | E1 fails |
| count | `L_sign` | L → −L, an attractive angular term | the count at (ℓ = 2, c = 0.5) differs from the unmutated count |
| count | `ads_flip` | the kept space replaced by {K₀ = 0, H0₁ = 0} (the scalar condition swapped) | the count differs at (ℓ = 2, c = 0.5), or it is reported as a control that does not change the count |
| count | `rmax` | far boundary at ρ = 4 | count differs at (ℓ = 1, c = 0.5) |
| limit | `qnm_L` | L → L + 1 in the contour code | the limit check (ii)–(iii) fails |
| S6 | `spec_sign` | the sign of λ in the pencil | S6 fails |

A control that stays silent is replaced or retargeted before the record, and the note says so (as #218 did). A control that fires on real data stops the work.

### 0.4 What would make the result wrong

A count of 0 everywhere would be uninformative if `L_sign` or `ads_flip` also gave 0, so one of them must change the count at some member.
If the kept space of E5/E6 is not 2-dimensional or has log terms, the AdS condition is not a Dirichlet condition and no count is reported.
The counts are for real W; complex W is covered only by S6 (finite cut, c ≥ 0.1) and its refinements, not by an argument-principle count (#242).

### 0.5 Amendments (development timing and checks, before any run of record; saved as `DESIGN_amendment.md` at 00:5x)

1. **R2 tolerance.** R1: rtol 1e-8; R2: rtol 1e-10 (not 1e-12). Development: at rtol 1e-12 one determinant at (c = 1e-3, W = 24) took 111 s against 2 s at 1e-10, and the orthonormal frame
   is the same to 2.6e-14 (projector difference). R1 and R2 still differ in grid (60, 150 points), far boundary, AdS start radius (×1, ×2) and tolerance (×100).
2. **Matrices at the AdS end.** `polar.py`'s coefficient tables cancel terms of order ρ⁴ numerically there; polar_mads.py carries tables with A = 2cρ² + a, A′ = 4cρ + b substituted
   (`polar_mads.py emit`), checked against `polar.py`'s at moderate ρ and against 45-digit evaluation at ρ = −3000 (check N4).
3. **Chunks** of the left integration limit the growth e^{W dx} (dx = dρ/A) to e^{15} per chunk and the step to 0.6|ρ| (at W/c large a solution grows by more than e^{700} in the AdS region).
4. **Orientation jumps.** The sign of det[QL | QR] depends on the orientation of the random start frame at ρ → +∞ (seed 3, as in `polar.py`) and flips, with |D| continuous, where the overlap of the start
   frame with the dominant subspace passes through zero (development: c = 1e-4, W = 0.89; the same W at c = 0.5; other seeds flip elsewhere or not). A sign change in the grid is therefore a root only if |D| at its Brent
   refinement is below 1e-6 of the neighboring grid values; otherwise it is an orientation jump, reported and not counted. Interior minima of |D| (double roots) are counted twice only where no sign change lies in the
   bracket (`polar.find_roots` counted a simple root next to a grid point twice). A counted root must be stable under two other start seeds (check in the record: seeds 5 and 11, same root to 1e-9).
5. R1-R2 comparison of determinants is by |D| (the sign is the orientation above).

