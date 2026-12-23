# The Hawking–Ellis type on D = 0 of the accelerating bubble

December 2026, issue [#156](https://github.com/nmoinvaz/negative-mass/issues/156). Script [`he_accel_d0.py`](he_accel_d0.py),
its stdout [`he_accel_d0_output.txt`](he_accel_d0_output.txt). It extends [he_surface.md](he_surface.md) (#72) and
[he_type3.md](he_type3.md) (#102) to the block of [he_accel.md](he_accel.md) (#73). Nothing here claims novelty.

Status words are those of AGENTS.md.

## Design (written 2026-12-23, before any run of record)

### Variables

The block of he_accel.md, shifted by −R_00, is the symmetric matrix and its mixed form

    Σ(λ) = Rs − λη,   Rs = [[0, j₁, j_ρ], [j₁, −q, h], [j_ρ, h, p]],   M′ = ηRs,   η = diag(−1, 1, 1),

with (v, α, u, f, a = f′, b = f″, r, c, s) entering through

    j₁ = v[a(1 + c²) + r b s²]/(2r),   j_ρ = v c s (a − r b)/(2r),   q = v² s² a²,
    p = q/2 + T_x − A,   h = B − T_ρ/2,   T_x = −α c a + w (s² a/r + c² b),   T_ρ = −α s a + w c s (b − a/r),

where w = v u and A, B are he_accel.md's. Only T_x and T_ρ carry α and u, and they carry them through the pair (α, w).
(p, h) are affine in (α, w). So the five symbols (j₁, j_ρ, q, h, p) are the same for the planted blocks and the bubble, and
the same functions classify both.

Scope of the classification: s ≠ 0 (off the axis), v ≠ 0 (off the rest slice), r > 0. The set J = (j₁, j_ρ) = 0 is
treated separately. The equator c = 0 is inside the scope unless a statement says otherwise.

### The route

The rank test of the classification lemma of he_type.md, applied symbolically to Σ(λ):

1. **Type I on D = 0 is rank 1.** At D = 0 a real root λ repeats. The point is Type I iff rank Σ(λ) = 3 − m (m the
   algebraic multiplicity), so (rank 1, m = 2), or Σ(λ) = 0 (M′ scalar). Rank 1 with m = 3 is Type II.
2. **Rank ≤ 1 at λ ≠ 0.** All six 2×2 minors vanish iff the three that contain Σ₀₀ = λ do (the other three are λ⁻¹ times
   combinations of those, with explicit cofactors, checked symbolically):

       g₁ = λ² + qλ + j₁²,   g₂ = λ² − pλ + j_ρ²,   g₃ = λh − j₁ j_ρ .

   λ = 0 forces j = 0, which off the axis with v ≠ 0 is (a, b) = (0, 0), or c = 0 with (r a)′ = 0 (the equatorial circle,
   where M′ is block diagonal and symmetric, so Type I, D = 0 or not).
3. **Eliminate λ.** In block form Σ = λ⁻¹ (λ, j)(λ, j)ᵀ means S_p − λI = j jᵀ/λ, with S_p = [[−q, h], [h, p]]. So the
   conditions are (K1) j is an eigenvector of S_p, and (K2) the eigenvalue λ = e_⊥ on j⊥ and e_j on j satisfy
   e_⊥ (e_j − e_⊥) = |j|². In the five symbols,

       K1 = (p + q) j₁ j_ρ + h (j₁² − j_ρ²),
       K2 = e_⊥ (e_j − e_⊥) − |j|²,   e_j = jᵀS_p j/|j|²,   e_⊥ = j⊥ᵀS_p j⊥/|j|²,   j⊥ = (−j_ρ, j₁).

   The roots are M′'s λ (double) and μ = |j|²/λ. The point is Type I iff K1 = K2 = 0 and λ² ≠ |j|² (μ ≠ λ), the
   analogue of T3. K1 is linear in (p, h), hence in (α, w).
4. **λ is static.** g₁ = 0 gives λ as a root of λ² + qλ + j₁² = 0, which does not involve α or u. Then p = λ + j_ρ²/λ and
   h = j₁ j_ρ/λ, and the 2×2 linear system for (T_x, T_ρ) has determinant a² s/r ≠ 0, so (α, w) are determined, rationally
   in λ. So for fixed (v, point) with q² ≥ 4j₁² and a ≠ 0 there are at most two motions (α, u) whose Type I point on D = 0 is
   this one. This is the expected closed form, and it is also stated as polynomial conditions (K1 = K2 = 0) in
   (v, α, u, f, a, b, r, c).
5. **The reduction.** At α = 0, u = v the script checks, by exact factorization, that K1 = T × (units) with T = b + a/r, that
   K2 on T = 0 is a unit times P₂ = v²(ra + F)(ra + c²F) + c² (f = 1 − F), and that λ² ≠ |j|² is T3 on T1 ∩ T2. So {K1 = K2 = 0,
   λ² ≠ |j|²} is T1–T3 for c ≠ 0, s ≠ 0, v ≠ 0, (a, b) ≠ (0, 0).
6. **Type III.** E1 = c₂² − 3c₁ and E2 = 27c₀ − c₂³ in the five symbols and then in the bubble's variables (term counts).
   A triple root has rank ≤ 1 iff K1 = K2 = 0 there (step 3), so the Type III set is {E1 = E2 = 0} minus {K1 = K2 = 0}.
   At α = 0, u = v the script checks that this is #102's E1 = E2 = 0, T ≠ 0, by the same factorization of K1.
7. **Second route.** A Gröbner basis (λ eliminated) of the six minors in Q[λ, j₁, j_ρ, q, h, p], saturated by j, against
   (g₁, g₂, g₃), to compare with step 2 by a route that shares only the minors. Peak memory of every sympy elimination is
   reported from `resource.getrusage` (each runs in its own process).

### Planted blocks (before real data)

Through `classify_shifted(j₁, j_ρ, q, h, p)`, the function the bubble's exact points also use: exact D from he_accel's
`D_shift`, the type from `ht.he_type_exact` on the 4×4 block, and the rank by minors in `Fraction`. Planted tensors are
the cases of he_type.py `planted_cases` and further tensors of types I (boosted λη + σww^T, D = 0, rank 1), II (null
eigenvector, rank 2, double root; triple root rank 1) and III (Jordan 3×3), each boosted and rotated, shifted to
Rs₀₀ = 0 and read as (j₁, j_ρ, q, h, p). Each must get its type, and its deformed copy (R_00 + 1/7, or one entry moved) must
leave D = 0 and change the type. Pass criteria are written here: type and rank equal the planted ones at every case; the
closed criterion (K1, K2, λ² ≠ |j|²; E1, E2) gives the same Type I and Type III labels as the exact classifier on every
planted case and every exact bubble point.

### Exact points of the bubble

Rational (v, a, r, c, s) with c, s Pythagorean, λ = −q/(1 + k²) and j₁ = ± q k/(1 + k²), which makes λ² + qλ + j₁² = 0,
then b from j₁ (rational), j_ρ from b, p and h from λ, (α, w) from the 2×2 system, u = w/v. All rational, with α ≠ 0 and
u ≠ v at most points. Families: Type I (k ≠ 1 ± ...), the points that fail only λ² ≠ |j|² (Type II, rank 1, triple), the
points with K1 = 0 and K2 ≠ 0 (Type II or IV, per D), and with K2 = 0 and K1 ≠ 0. Each point goes through the closed block
of he_accel.py (`closed_pieces`), `classify_shifted`, and the independent end-to-end check below.

**Independent end-to-end check.** One Type I witness and one near miss are built on a rational profile
f = (2 + r²)/(3 + r⁴) with explicit rational v_s(t), x_s(t) whose jets at t = 0 equal the witness's (v, α, u). The 4×4 Ricci
tensor at the point is sympy's (`ps.ricci_at_point`, exact rationals, route E of he_accel.py), which shares with the closed
block only the metric's definition. The type of the 4×4 tensor comes from `ht.he_type_exact`.

### Controls (each runs once; its target checks must fail, exit non-zero)

| `--mutate=` | change | target checks |
|---|---|---|
| `no-rank` | every D = 0 block is labelled Type II | `planted`, `exact_points` |
| `rank-skip-minor` | the rank test ignores the minor g₃ | `planted`, `exact_points` |
| `disc-sign` | D → −D in `classify_shifted` | `planted`, `exact_points` |
| `drho-sign` | the sign of the ΔT_ρ term in h flipped | `const_limit`, `exact_points`, `end_to_end` |
| `dtx-sign` | the sign of the ΔT_x term in p flipped | `const_limit`, `exact_points`, `end_to_end` |
| `K2-scale` | |j|² → 2|j|² in K2 | `elimination`, `const_limit`, `exact_points` |
| `drop-T3` | the condition λ² ≠ |j|² dropped | `exact_points`, `const_limit` |
| `drop-K1` | K1 dropped from the Type I description | `exact_points` |
| `typeIII-drop` | the K-exclusion dropped from the Type III description | `type3` |
| `tanh-off` | the witness's α moved by 10⁻³ | `tanh_witness` |

### What "decided" means at Le's and Rodal's parameters

Le: σ = 8, R_b = 1, wall mask f ∈ [0.1, 0.9]. Rodal: σ = 4, R_b = 5, `ht.wall_radii` of he_type.py. "D = 0 has Type I
points for some (v, α, u)" is decided *yes* by a construction: a wall point with s ≠ 0 has a < 0 (the tanh profile's f′ < 0
for r > 0, proved by hand), so the determinant a² s/r is nonzero, so any point with q² > 4 j₁², that is
|v| s² a² r > |a(1 + c²) + r b s²|, has Type I motions (α, u), unless λ² = |j|² there (a closed condition in v, off at
large |v| by the asymptotics of the roots). The script gives (i) the smallest speed v_min over the wall at which the
condition holds, (ii) witnesses at 50 digits with their (α, u) at the paper speeds where they exist, with the singular values
of Σ(λ) and the third root, and (iii) the range of (α, u) the points of the wall fill at fixed v. A *no* would need a proof
that q² ≤ 4 j₁² on the whole wall at every v, which fails at large v, so only *yes* is reachable. Status: **proved**
(construction by hand, identities checked symbolically) for the existence; the witnesses' numbers are **numerical evidence**
at 50 digits, and an interval statement would be **certified** only with the code named. No search over (v, α, u) is
needed, so no coverage claim is made for one.

### Files and limits

Writes only `he_accel_d0.{py,md}`, `he_accel_d0_output.txt` and the dated pointer under he_accel.md's Answer. The script
exits 1 if a check fails or a control does not fire. At most 4 processes, `nice -n 10`, OMP_NUM_THREADS=1.
