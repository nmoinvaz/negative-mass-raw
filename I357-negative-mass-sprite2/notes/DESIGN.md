# #357: the start plane and the matching determinant in multishoot's `plane`

Machine: sprite2 (x86_64, rustc 1.99.1). Library clone: ~/lib357/multishoot, branch `feat/start-plane`, from main at af6bc68
(release 12.0.0). Raw logs: negative-mass-raw `I357-negative-mass-sprite2/`. Nothing is committed or pushed by this run.

## 1. Design (written before any run of record; copied to DESIGN.md at the same moment)

### 1.1 Premise, checked on af6bc68

`src/plane.rs` has no `stable_plane`, `det_join` or matrix sign iteration (grep for `stable_plane|det_join|matrix_sign|matsign`
over src, tests and README finds nothing). Its module doc (line 27, not 26) says `det[Q_1 | Q_2]` carries the phase and leaves
forming it to the caller. The two copies exist at the stated lines: taylor_radial `linalg.rs:87` (`matsign`) and taylor_polar
`polar.rs:119` (`contracting_projector`).

What the two copies do (read, not recalled):

| | taylor_radial `matsign` | taylor_polar `contracting_projector` |
|---|---|---|
| scalar | `Num`, real | `Num`, complex-ready through `mag` |
| size | `const N` | 4 x 4 only |
| scaling | g = abs(det S)^(-1/N), first 8 iterations | mu = sqrt(norm_F(S^-1) / norm_F(S)), until the relative change is below 1e-2 |
| stop | after 8 iterations: max abs change <= 8 EPS max abs S | unscaled, relative change (Frobenius) < 1e-6 sqrt(EPS), then one more step |
| cap | 80, returns the iterate silently | 200, returns the iterate silently |
| zero pivot | `det` returns 0; `inv` divides | `det_n` returns 0; `inv_n` divides |
| output | the sign S | the projector (I - S) / 2 |

Neither reports a failure to converge. Both pick the column to pivot on by magnitude.

### 1.2 API (module `multishoot::plane`, new file `src/plane/start.rs`, re-exported from `plane`)

Matrices are column-major `n x n` slices over the plane's scalar `Real` (so `f64`, `DD`, `QD`, `OD` and `Complex<R>`), as
`Plane::columns` is. Nothing in `plane.rs` changes except a `mod` line, a `pub use` and the module doc.

* `det(a, n) -> Result<T, StartError>` and `inverse(a, n) -> Result<Vec<T>, StartError>`: elimination with partial pivoting
  on `Real::mag` (largest magnitude, first on ties). A pivot with `mag == 0` returns `StartError::ZeroPivot { step }` and no
  division is made; a pivot or candidate that is not finite returns `NotFinite { step }`.
* `matrix_sign(a, n) -> Result<Sign<T>, StartError>`: the one sign iteration (rule chosen in 1.4). Returns S and the
  iteration count. Reports `NoConvergence { iterations, change }` at its cap and `ZeroPivot` when an iterate is singular
  (an eigenvalue exactly on the imaginary axis gives one or the other; neither is returned as a result).
* `Side { Decaying, Growing }`: the invariant subspace of Re lambda < 0, or Re lambda > 0.
* `stable_plane_framed(j0, n, side, frame) -> Result<Vec<T>, StartError>`: the basis P F, P = (I -+ S) / 2 the projector of
  `side` and `frame` a fixed `n x k` matrix. k must equal the rank of P, read as round((n -+ Re tr S) / 2) and checked against
  the trace to 0.25 (`Dimension` otherwise). The caller's frame fixes the orientation of the plane, so the sign of a
  determinant built from it does not jump with J0.
* `stable_plane(j0, n, side) -> Result<Vec<T>, StartError>`: the issue's two-argument form. The frame is the k unit columns
  that a pivoted Gram-Schmidt of P picks (largest norm first, indices sorted). **Deviation from the issue's signature, to
  report:** its orientation is not continuous in J0 (the picked columns may change with J0), so a caller that needs the sign of
  D uses `stable_plane_framed`. taylor_radial's columns (0, 2) and taylor_polar's (0, 2) are unit-column frames.
* `det_join(&[&Plane<T>]) -> Result<T, StartError>`: det[Q_1 | Q_2 | ...] of the planes' orthonormal bases, in the given order.
  `Shape` unless the planes share n and their k sum to n. Carries the phase of a complex system (Q has R positive). A zero
  pivot is `ZeroPivot` (the planes share a vector in the lane), not a zero result.
* `StartError` implements `Display` and `std::error::Error`.

Bit-for-bit promise: nothing existing changes. No existing function, trait, digest or test is edited. The new code is reached only
by new functions. Verified by running the existing `plane` and `plane_complex` tests before and after and diffing every printed
digest line (the baseline is `baseline_plane_tests.log` in the raw folder, taken on af6bc68 before any edit).

### 1.3 The planted cases

All constants come from `scripts/start_plane_refs.py` (mpmath at 160 digits, and exact integer and rational arithmetic) and are
pasted into the test as decimal strings; the script is in the diff. Every case is integer or dyadic data, so the reference
shares no code with the library. P = [[1,1,0,1],[1,2,1,1],[0,1,2,1],[1,1,1,3]], P^-1 = [[7,-4,3,-2],[-4,3,-2,1],[3,-2,2,-1],[-2,1,-1,1]]
(det 1), the unimodular matrix of `tests/plane.rs`.

**S: the sign iteration near the imaginary axis.** A = V B V^-1 with V = P and B block diagonal.
* family SR (real): B = blockdiag([[-d, 1], [-1, -d]], [[d, 2], [-2, d]]): eigenvalues -d +- i (stable) and d +- 2i (unstable).
* family SC (complex): B = diag(-d + 3i, -2d - 5i, d + 7i, 2d - 11i), Gaussian integer entries of V B V^-1.
* d = 2^-m, m in {2, 4, 6, 8, 10}, then A scaled by 2^10 and 2^-10 at d = 2^-6 (scale invariance). 7 matrices per family.
* The sign is exact: S = V diag(-1, -1, 1, 1) V^-1 (integers), so P_dec = P[:, :2] PINV[:2, :] exactly, and the stable plane is
  span P[:, :2]. A is formed in the lane from dyadic data, exactly.
* Lanes: f64, DD, QD. Complex: `Complex<f64>`, `Complex<DD>`, `Complex<QD>`.

**Rule choice (the issue's "chosen on a planted case").** Nine candidate iterations, run on every matrix of S in every lane: scaling
in {none, det (radial's), Frobenius (polar's)} times stop in {radial's, polar's, C}, where C is: unscaled phase entered, stop when the
relative Frobenius change delta <= 10 sqrt(EPS), then one more unscaled step; cap 60. For the scaled variants the scaling ends at
the candidate's own switch (det: 8 iterations; Frobenius: delta < 1e-2). The two crate rules are the (det, radial) and
(Frobenius, polar) cells, with their own caps (80 and 200). Per run, three pass rules, declared here:
1. converged: the stop rule fired before the cap (a run that reaches the cap counts as a failure whatever its accuracy);
2. accuracy: ||P - P_exact||_F / ||P_exact||_F <= 1e3 EPS max(1, ||A||_F / d_min), d_min = min |Re lambda| = d;
3. commutation: ||A P - P A||_F / (||A||_F ||P||_F) <= 1e3 EPS max(1, ||A||_F / d_min).
**Choice rule:** among the candidates that pass all three on every matrix in every lane, take the one with the fewest iterations
summed over all runs; if two are within 5%, take the one that needs no determinant, then the one with fewer constants. If no
candidate passes everything, take the one with the most passing runs and report which fail; no bar is changed. The library hard-codes
the winner and has no rule option. A test asserts that the library's iteration counts equal the winner's counts in the harness.
The harness is `tests/sign_rule.rs`; its table is printed and saved in the raw folder.

**Axis case.** The same families at d = 0 (an eigenvalue pair exactly on the axis): `matrix_sign` must return `Err`, never `Ok`.

**D: det and inverse.** (a) P and its known inverse; (b) a 5 x 5 integer matrix with a zero leading entry and det computed exactly
in i128 by Bareiss in the test; (c) a Gaussian integer 3 x 3 matrix with its det (re, im) from the script; (d) the pivot trap
A = [[e, 1], [1, 1]], e = EPS^2 (exact inverse [[-1, 1], [1, -e]] / (1 - e)); (e) singular matrices (a repeated row; an all-zero
column; a zero 1 x 1) must return `ZeroPivot` for `det` and for `inverse`; (f) a NaN entry must return `NotFinite`.
Bars: det relative 1e2 n EPS, inverse max entry error 1e2 n EPS max|A^-1| (both with the exact data above).

**J: det_join.** Orthonormal planes by `Plane::new` from integer columns of P: planes of columns (0,1 | 2,3) and (0 | 1,2,3), real
and with the phases exp(i phi_c), exp(i phi_c) = (3+4i)/5, (5+12i)/13, (8+15i)/17, (7+24i)/25 on the four columns (rational
phases, exact in the lane). With R positive, det[Q_1 | Q_2] = det P prod(phase_c) / (vol_1 vol_2), vol_i = sqrt(det Gram_i) of the
real integer columns. Checks: the value to 1e2 n EPS (real) and the phase to 1e2 n EPS (complex); `det_join([q2, q1])` equals
(-1)^(k1 k2) det_join([q1, q2]) exactly in the real lane (the (1,3) split flips, the (2,2) split does not); a plane pair that
shares a vector returns `ZeroPivot`; a k sum other than n and unequal n return `Shape`. Real data on `Complex<R>` give the real
lane's bits for `det`, `inverse`, `matrix_sign`, `stable_plane_framed` and `det_join` (a digest of every part).

**T: the sign of D along s (the A1.1 case, through `Plane::advance`).** J(s) = V(s) diag(12, 6, -6, -12) V(s)^-1,
V(s) = P + s E, E = u v^T, u = (-2, 0, -1, -1), v = (-1, -2, -1, -1), s in {-1, -1/2, 0, 1/4, 3/8, 1/2, 3/4, 1}; V(s) is dyadic and
J(s) = V adj(V) rounded once in the lane (exact integers over 8^4 det V(s)). The regular plane starts from Y0 = [e_0 | e_1] at x = 0 and
runs to L = 13; the decaying plane runs from L + 13 back to L from a start chosen by the arm below. Chosen by the search
`scripts/start_plane_search.py` (before any run; 300000 random rank-one E, grid k/8, k = -8..8): det V(s) > 0 with |det| >= 0.3, det of
the regular start's unstable components > 0, det of the frame [e_0 | e_2]'s stable components > 0 on every s, while the arbitrary plane
Z0 = [[1, 0], [0.3, 0.5], [0, 1], [0.2, 0.1]] has the det of its stable components change sign between s = 3/8 and s = 1/2. Exact
reference: D(s) = sigma_Y sigma_Z det V(s) / (sqrt(det G_u) sqrt(det G_s)), G_u, G_s the 2 x 2 Grams of V's columns (0,1) and (2,3), sigma
the sign of the start components' determinant; it holds to e^(-12 L) = 1e-68 (inside QD). Arms:
* `stable`: the decaying plane starts from `stable_plane_framed(J(s), Decaying, [e_0 | e_2])`, evaluated at x = L + 13 (the
  frozen matrix is exact since J is constant): sigma_Z = + on the grid, so D(s) > 0 everywhere and equals the reference;
* `arbstart` (control, no feature needed): the start is Z0: D changes sign between 3/8 and 1/2, the sign check fails;
* `swapcols` (control, `StartControl::SwapCols`): the two start columns swapped: sigma_Z = -: every D(s) flips sign.
Bars: D within 1e5 EPS of the reference (J is rounded once; kappa(V) |J| / gap is about 1e4), and the sign pattern equal to the
reference's, `+` on all 8 points. Lanes: f64, DD, QD. The same real system on `Complex<f64>` and `Complex<DD>` gives the real lane's bits (the digest check above).

**R: step cost.** The existing P1's QD run time is the unit; the T case in QD is timed once before the set.

### 1.4 Controls and their declared fire sets

`StartControl` (new enum in `src/control.rs`, feature `mutate`; the public `*_controlled` functions take it):

| control | what it breaks | must fire (check fails) | must not fire |
|---|---|---|---|
| `NoPivot` | pivot on the first nonzero entry, not the largest | D(d) pivot trap, S (a tiny pivot), T | D(a), D(c) with benign pivots |
| `NoPivotCheck` | a zero pivot divided by | D(e), J (shared vector), axis case (result is not `Err`) | D(a) |
| `WrongSide` | `Decaying` returns the growing plane | S plane check, T `stable` arm | D, J |
| `EarlyStop` | stops at the first relative change < 1e-2 | S accuracy, T | D, J |
| `NoScale` | no scaling in the iteration | S converged check at small d (cap) | D, J |
| `NoReport` | the cap returns `Ok` | axis case, S converged check | D, J |
| `SwapCols` | basis columns 0 and 1 swapped in `stable_plane_framed` | T `stable` arm (sign) | S plane (a plane check is blind to column order), D |
| `DropPhase` | `det_join` returns the modulus | J phase check (complex) | J real value |
| `JoinReverse` | `det_join` joins the planes in reverse order | J order check of the (1,3) split | J order check of the (2,2) split |
| `WrongJ0` | the sign iteration fed J0 with entry (0, 1) scaled by 1 + 1e-3 | S plane check, T | D, J |

Wrong inputs without the feature (tests assert the failure): `arbstart` as above; the exact reference without the starting phase
(`ref_no_phase`); the shifted-by-one-ulp imaginary part of the real-data check (the digest must differ).

Each control is run once and must fail exactly the checks named; a control that fails something outside its set, or fails nothing,
is reported as a discrepancy, not adjusted.

### 1.5 Registry and bitwise checks

`cargo test --release` on three builds: default; `--features portable`; `RUSTFLAGS="-C target-feature=+avx2,+fma"`. Existing tests print
digests; every new test prints a digest line of its results (FNV-1a over all parts, as `tests/plane.rs`), and the three builds'
digest lines must be identical (`diff`). aarch64 and rustc 1.100 are not on this machine: not run. `cargo fmt` (width 120) and `cargo
clippy --all-targets --features mutate -- -D warnings`, once more with `portable,mutate`, on 1.99.1.

### 1.6 The crates through the library version (local only, ~/w357, nothing committed)

taylor_radial and taylor_polar pin multishoot 4.2.0 / 5.0.0 over multidouble 5.1.0 / 6.1.0, whose scalar types are not the library's
(multidouble 10.5.1). A renamed path dependency (`multishoot_lib`) and a thin adapter module `libstart.rs` per crate copy the parts of the
lane across (as #358's adapter does) and call the library; a `[patch]` of `multishoot` cannot apply, since the crates' own `multishoot`
is another major version. The adapter replaces `linalg::matsign` and the final `det` (taylor_radial: `decaying_start`, `d`),
`contracting_projector` and the final `det_n` (taylor_polar `planted`, `czserve`, `polar`). The integrators stay the crates' own.
Pass rules, declared here: taylor_radial P1 and P2 pass their own limits (1e-10, 1e-24, 1e-50 for P1) and each lane's worst root error is
within a factor 10 of the recorded 7.44e-15, 5.14e-31, 4.08e-63 (outside: reported); the A check with `arbstart` and `start` fails (they
fire); taylor_polar P0 (const), P2 (linear), P1C/CXZ (czserve) pass their own limits; A2 under `swapcols` fails. Pilot first: one P1
lane and one row of A; if the crate checks project past 1.5 h, only P1, P2 and the planted ones run and what is missing is said.
What the version move changes on its own is measured by printing, on the crates' own matrices (the decaying start's J at each
omega of A), the old copy's result in the old lane next to the library's in the new lane and next to the old rule run in the new lane
(the harness's candidate).
