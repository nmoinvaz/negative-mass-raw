# Growing polar modes of the black universes in the complex W plane (#242)

December 2026, #242, depends on #218 (`polar.md`). Code `polar_complex.py` (imports `polar.py` and `stability.py` unchanged),
output `polar_complex_output.txt`, raw `I242-negative-mass-sprite1` in negative-mass-raw. Status words as in AGENTS.md. Every
count below is *numerical evidence* unless marked otherwise; nothing here is *certified*.

## 1. Design (written 2026-12-23, before any run of record)

Exploratory runs before this section, not of record, used to size the work and to find the three points of 1.2 (logs in raw
`dev/`): one determinant evaluation takes 0.01 to 0.5 s at R1 (up to 2.4 s at R2 at Re W = 0.01, Im W = 8); #218's stored
determinants at five W were reproduced bit for bit through `polar.py` (raw `repro_probes.log`); `polar.py planted` passed
(raw `repro_planted.log`).

### 1.1 The function and the contour

D(W) = det[QL | QR] at the matching point of `polar.py` (l = 2: two ingoing frame columns and two decaying columns; l = 1: one of
each and the pure-gauge column g), for complex W, e^(Wt). W enters through W² and through the horizon exponent μ = W/A′(ρ_h);
the decaying columns are analytic for Re W > 0. Contour: **the upper half of the rectangle Re W in [0.01, 8], |Im W| ≤ 8**,
counterclockwise from (8, 0) up, left along Im W = 8, down to (0.01, 0). D is real on the real axis and D(conj W) = conj D(W)
(checked, D-S), so the full rectangle's winding is N = Δarg D / π along this half, and N = (real zeros) + 2 (zeros in the upper
half). The real axis [0.01, 8] is #218's range. **Why 8 for the height:** it equals the real range, so the contour is a square in W
of half-diagonal 11.3 per b; the largest angular term of the problems is L/R² = 6 (l = 2) and the radial scale is b = 1. It is a
choice, not a bound: the polar systems are not self-adjoint, so no bound on |Im W| of a growing mode is available. Not covered
and so not excluded: 0 < Re W < 0.01 (the edge is 0.01 from the continuum Re W = 0, where the decaying solutions decay over 100
b), Re W > 8, |Im W| > 8. A spot check at |Im W| ≤ 16 is run for three members at R1 (1.5).

**Normalization (what keeps D analytic times a positive real, so that the winding counts zeros).**
- Frames are orthonormalized by QR with a positive real diagonal of R between chunks: the wedge of the columns changes by a
  positive real factor only.
- The decaying columns are integrated in the scaling exp(+W x*) (x* the tortoise coordinate, shift +W/A in the ODE; at c = 0 the left
  end uses −W/A), so that no fast phase accumulates; the ingoing columns are divided by the entire factor exp(n W T), n = 2 (l = 2) or
  1 (l = 1), T = ∫ dρ/A from ρ_h + z0 to the matching point. Entire and nowhere zero: no zero count changes.
- The far boundary is ρ_far = max(rmax0, rmaxW / Re W): R1 (150, 16), R2 (300, 24) (e^(−2·16) ≈ 1e-14 contamination), continuous in W.
- **Start frame at ρ_far** = P_dec(W) E, P_dec the Riesz projector (from the eigen-decomposition of the scaled matrix at ρ_far) onto the
  decaying space (the eigenvalues of smallest real part; l = 1 one, l = 2 two), E a fixed real matrix (a basis of the decaying space at
  W = 1, ρ = 150). Its wedge is analytic in W and the minimum of |wedge(P_dec E)| over the region is checked (D-START: ≥ 0.1 on a grid of 40 x 41
  points, all problems). A random start frame, as `polar.py` uses, has a wedge component along the decaying wedge that vanishes at
  isolated W; D then changes sign there although |D| is smooth (found at the Ellis wormhole, l = 2, W between 0.3 and 1.0, with the
  location depending on the seed). Control `rand_start`.
- **The divisor.** (i) l = 2 horizon, exponent −1 + μ: the Frobenius vector normalized by its Π component (the eigenvector is
  (A′ μ, 1, 0, 0), Π ≡ 1; sympy in `dev/dev3.py`, raw) has a **simple pole at μ = 1/2, i.e. W = κ = A′(ρ_h)/2**, where the outgoing exponent
  1 − μ equals −1 + μ + 1 (the recursion is inconsistent there: 0.73 at W = κ, 6e-10 at 1 − 1e-6 of κ). κ is real and lies in the contour for
  all 19 members with a horizon (0.117 to 0.67). D is multiplied by (μ − 1/2): entire, and (D × (μ − 1/2)) has no sign change across κ.
  No other pole for Re W > 0 (the exponents of the ingoing vectors are the highest, or differ from an outgoing exponent by an integer only at
  μ = 1/2 and μ = 0). The ingoing exponent of l = 1 (μ) is above both outgoing ones (−μ, −1/2) for Re μ > 0: no pole.
  (ii) The normalizing component: `polar.py` normalizes the −1 + μ vector by its K component, which is **identically zero** at leading
  order (the eigenvector above), so it divides by round-off (its sign was stable at the 40 W values of the stored runs; D-SIGN below checks
  the sign of D × (μ − 1/2) here against `polar.py`'s D at the real nodes). The Π component of l = 2 and the H̃2 component of l = 1
  (eigenvector (0, −2√2, (2μ+1)(ρ_h² + 1))) never vanish. Reported as a discrepancy, not corrected in `polar.py`.

### 1.2 Counting

Phase increments between nodes are arg(D_(k+1)/D_k). Level 1: initial nodes (right edge 16 intervals; top edge 30 log-spaced in Re W;
left edge 40 with Im W = 8 (i/40)^3), every interval with |increment| > 0.7 rad bisected (depth ≤ 12). Level 2: every interval of level 1
halved once, then the same rule. Evaluations are cached. **Pass rules, each can fail:** (a) the raw N is within 0.05 of an integer at both levels;
(b) the integers are equal; (c) no increment above 0.7 rad at level 2; (d) R1 and R2 integers equal (R2 run on the R1 level-1 nodes, then
refined by the same rule); (e) the count equals the real-root count where one is given (D-REAL: sign changes of D on 60 log-spaced real W
in [0.01, 8], the same grid as #218's R1). min |D| on the contour with its W is reported.

### 1.3 Coverage

R1 at all 20 members (c = −10 ... −0.01, from `stability.MEMBERS`) and l = 1, 2: 40 problems. **R2 at the declared subset c = −10, −3, −1.5, −1,
−0.5, −0.3, −0.1, −0.01** (seven plus c = −1) at both l. The Ellis wormhole (c = 0) is run at R1 and R2 as a further row (the polar
problem has no growing mode there, by positivity, `polar.md` Sec. 1). **c = −1 (ρ_h = 0) is reported in its own row and is not folded into the
tally**: #249 argues the horizon condition removes a regular branch there; the count at c = −1 is conditional on the horizon condition of
`polar.py`.

### 1.4 Planted cases and controls (criteria fixed here)

| id | what | known answer | pass |
|---|---|---|---|
| P-AP | F(W) = (W−0.3)(W−0.7)(W−1±0.4i)(W−3)(W−0.031)(W−9)(W−0.005)(W−4−9i)(W−4+9i) e^W / (W−0.5) on the contour | zeros inside: 0.3, 0.7, 1±0.4i, 3, 0.031 = 6, one pole: N = 5 | integer margin, levels agree, step, count 5 |
| P-QNM2 | Ellis l = 2 on a rotated contour (ρ = s e^(iθ), θ = 0.5), the rectangle ±0.2 around W = −iω, ω = 1.737692 − 0.305138i (#218 P2) | the two polar fields are degenerate: **N = 2** | levels agree, N = 2, and the same rectangle shifted by +0.6 in Re W gives 0 |
| P-QNM1 | Ellis l = 1, θ = 0.9, ±0.2 around ω = 0.681367187 − 0.617753448i (#218 P3) | **N = 1** | same |
| P-QNM34 | Ellis l = 3, 4 (ω = 2.952415 − 0.409984i, 4.076253 − 0.449105i), θ = 0.5 | **N = 2** each | same |
| P-RHP | Ellis l = 2 at L = −1, contour of 1.1 (right half-plane, the code of the members): bound states of the master equation 0.421976, 1.473675, each double (P4) | **N = 4**, no zero off the real axis | levels agree, N = 4 |
| D-S | D(conj W) = conj D(W) at 5 points, c = −0.3, l = 2 and l = 1, c = 0 | 1e-9 relative | |
| D-SIGN | sign of D × (μ − 1/2) against `polar.py`'s D on 20 real W per problem, c = −0.3, −1.5, −10, l = 1, 2, c = 0 | one fixed sign per problem | |
| D-START | min over the region of \|wedge(P_dec E)\| | ≥ 0.1 | |
| R0 | `polar.py` unchanged at five real W against #218's stored probes, c = −0.3, l = 1, 2, R2 | equal to 1e-12 | done (raw) |

Predictions of the controls, written before they are run (each run once; the exit status must be 1 and the named check must fail):

| mutation | run | predicted target |
|---|---|---|
| `ap_conj` (orientation reversed) | P-AP | count −5: P-AP count |
| `ap_open` (left edge dropped) | P-AP | integer margin |
| `ap_coarse` (3 nodes per edge, no refinement) | P-AP | count or step |
| `qnm_L` (L + 1) | P-QNM2 | N = 0 in the rectangle: P-QNM2 count |
| `no_divisor` (no factor μ − 1/2) | member c = −0.3, l = 2, R1 | N = −1 (the pole counted): count ≠ real-root count 0 |
| `rand_start` | Ellis l = 2, R1 | a sign change of D on the real axis (D-REAL ≠ 0) |
| `no_fastphase` | c = −10, l = 2, R1 | increment above 0.7 rad at the depth limit: step |
| `L_sign` (L → −L, #218's control) | c = −0.3, l = 2, R1 | N ≥ 23: **N = 23 + 2 (complex pairs); the count under this control is also computed on the real axis by `polar.py` (23, R1); each complex pair is located and refined by Newton on D (|D| < 1e-8 of the contour median), N and the list must agree**; unmutated: N = 0 |
| `scale_sign` (right scaling −W) | c = −0.3, l = 2, R1 | D-REAL, margin or step fails |

The control `L_sign` is the issue's control. Accept: N(L_sign) ≥ 23 and N = 23 + 2 p with p located-and-refined upper-half zeros; if not all
are located, N is reported as is and the difference stated. A mutation that misses its target is reported as such and not adjusted.

### 1.5 Output, limits

JSON per problem in the raw folder; lines `PASS` / `FAIL` with the declared bound; every command exits 1 when a criterion fails. The spot check of
1.1 (|Im W| ≤ 16, R1, c = −10, −0.3, −0.01, l = 2 and 1) is an extra and not part of the acceptance. Limits: 4 processes, nice 10,
`OMP_NUM_THREADS=1`, 3 hours of work.

### 1.6 Amendments made after the design and after the first planted run (before any member run of record)

- **A1, P-RHP.** The declared count N = 4 used the two double roots of #218's P4, whose search starts at W = 0.2. The first planted run gave
  raw winding 8.0000 at both levels (107 and 211 nodes): **P-RHP as declared FAILS** and stays failed in the record. The finite-difference
  code of `polar.py` (`fd_bound_states`, here with L = −1, two grids and Richardson, X = 400 and X = 2000; raw `logs/fd_bound_L-1.txt`, run after the
  count of 8) gives four bound states with W ≥ 0.01: 1.473675, 0.421976, 0.058011 and 0.010959 (0.010971 at X = 2000; a fifth, 0.001515, lies
  outside the contour), each a double root: 8. The declared design had the wrong planted truth, not the count; a second line P-RHP2 (known 8)
  is added. Both lines are in `polar_complex_output.txt`. The fourth state is 0.001 to 0.0010 inside the left edge, so this case also tests the
  edge region.
- **A2.** The R2 count of a member runs on the level-1 nodes of its R1 count, then the same rule (as #236): `count --res=both`.
- **A3.** Wall times: 0.01 to 2.4 s per determinant, 40 to 300 s per R1 count: the height 8 of 1.1 is kept.
