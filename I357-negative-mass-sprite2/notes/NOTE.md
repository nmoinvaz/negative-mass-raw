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

**Amendment A1 (after the first run of the nine candidates, before any library code of the iteration was written).** The first run
(`sign_rule_run1.log`) passed all 42 runs for all nine candidates and picked (det, C) with 447 iterations (polar's stop 460, radial's
520; Frobenius scaling 645 to 718; none 804 to 858). The det scaling's `|det|^(-1/n)` takes `powf`, whose bits depend on the platform's
libm (the library promises the same bits on every platform), and `|det|` overflows for a large matrix. A third scaling `Det2` is added
for the same choice rule: g = 2^(-round(sum e_i / n)), e_i the unbiased exponent of the i-th pivot of the elimination (bits only, no
libm, no overflow), applied by an exact scaling. The rule is unchanged and runs on twelve candidates. Preference declared now: `Det2`
replaces `Det` if its iteration total is within 5% of Det's with the same stop and it passes all runs; otherwise the library takes Det
with the scale computed from a double-double logarithm and exponential (libm-free).

**Amendment A2 (after the harness runs, before the first run of `tests/start_plane.rs`).** (1) The control `NoScale` was declared to fire
"S converged at small d". The harness run shows the unscaled candidates converge in all 42 runs (804 to 858 iterations in all), so that
declaration was wrong. The check that can see the loss of scaling is an iteration bound, added to S before any run of it: at most 11
iterations on every matrix of the grid (9 observed for the chosen rule in the harness, 19 on average without scaling). (2) The J order check was
declared "exactly"; a different column order rounds differently, so it is the bar 1e2 n eps. (3) The first bar of 1e2 eps for the
library-versus-harness comparison of S in `library_is_the_choice` was written without the conditioning and failed at dd, d = 2^-10
(5.9e-29, log `sign_rule_lib_run1_failed_bar.log`); it is the case's accuracy bar 1e3 eps max(1, ||A||_F / d) like every other S check.
No bar of a pass rule was changed after seeing a library result.

**Amendment A3 (after the first run of `tests/start_plane.rs`, log `start_plane_mutate_run1.log`, between the amendment A2 and 22:00; what failed and what was found).**
Run 1: 32 of 38 tests passed; five more runs followed, each log kept (`start_plane_mutate_run2.log` to `_run8.log`). Findings, in the order they came:
1. `sign_iterations` (bound 11, declared from the SR rows of the harness only) failed on the complex lanes at 12 and 13. The complex family takes 10
   to 16 in `sign_rule_run2.log` (read now; it existed before the test). The bound is 11 on SR and 17 on SC (the harness maximum plus one).
2. `axis_reported` failed in f64 and dd: `matrix_sign` returned `Ok` for eigenvalues exactly on the imaginary axis. A numpy replay
   (`scratch/axis_probe.py`) shows the cause: the first steps of such a matrix cancel to rounding noise (||X|| 7 to 3e-13), the determinant scaling
   rescales the noise to unit determinant, and the iteration converges to the sign of a nearby matrix (S^2 = I to 1e-15, trace 0, commuting with A).
   Four guards were tried; the first three were found wrong by a failing run and dropped: (a) the cancellation of one step, ||g X|| + ||X^-1 / g|| against ||X_new||
   (caught f64, missed dd, where the second eigenvalue block's norm hides the cancelled one); (b) the condition number of the iterates (the scaling
   makes the noise look well conditioned); (c) the commutation of S with A (the garbage S is a function of A, so it commutes); (d) the perturbation
   test below, kept; its first form had a slip, eta = eps * eps^(1/4) for eps^(3/4), found by its probe (`scratch/axis_probe2.py`: change 0.0 instead of 2.0).
   Kept: `matrix_sign` also signs A + eta R and A - eta R (eta = eps^(3/4) ||A||_F, R a fixed generic matrix) and returns `StartError::NearAxis` when the
   two signs differ by more than 0.1 relatively. The returned S is that of A, so every legitimate result keeps its bits. Control: `NoGuard`.
   The crates' two rules also converge to a sign of noise on this case (`sign_rule.rs`, `axis_candidates`).
3. `EarlyStop` did not fire `sign_accuracy`: the first relative change below 1e-2 is already 1.6e-5 (the quadratic jump) and the one extra step makes the
   result exact, so the control was too weak. It now stops at the first change <= 0.1 and returns that iterate.
4. `NoReport` and the cap: no planted matrix reaches the cap (at most 16 of 60 iterations; the determinant scaling makes the count independent of the
   distance to the axis: 9 steps at d = 2^-10 and also at 2^-80 in qd; my guess that d = 2^-58 would need more than 60 was wrong). `NoReport` now sets the
   cap to 4 and returns the iterate as a result; `LowCap` sets it to 4 and reports; the check `cap_reported` (every matrix of the grid gives
   `NoConvergence { iterations: 4 }` under `LowCap`) exercises the error path, which no natural case reaches.
5. Declared fire sets that turned out wrong, left as observed (section 2.3): `NoPivotCheck` on the axis case (now `NoGuard`), `EarlyStop` and `WrongJ0` on T
   (T is blind to the start plane's error, which the inward flow contracts away, and sees only its orientation), `NoPivot` on S (not exercised).
No bar of a pass rule was changed after seeing a library result, except the iteration bound of item 1, whose basis was incomplete.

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

## 2. Results

Every number below is in a log of the raw folder (`I357-negative-mass-sprite2/`), named in the line, or in a file of the clone.

### 2.1 The sign iteration chosen on the planted case (`tests/sign_rule.rs`, `sign_rule_run2.log`)

Twelve candidates on 42 runs each (7 matrices of the near-axis family, f64, dd and qd real and complex). All 42 runs of all twelve converge and
meet the accuracy and commutation bars. The iterations are summed over the 42 runs.

| scaling | stop | iterations | worst error / bar |
|---|---|---|---|
| none | radial's | 858 | 1.6e-3 |
| none | polar's | 819 | 1.6e-3 |
| none | C | 804 | 1.6e-3 |
| det, exact | **radial's (taylor_radial)** | 520 | 5.4e-3 |
| det, exact | polar's | 460 | 5.4e-3 |
| det, exact | **C (the library's)** | **447** | 5.4e-3 |
| det, power of two | radial's | 819 | 4.4e-4 |
| det, power of two | polar's | 783 | 4.4e-4 |
| det, power of two | C | 756 | 4.4e-4 |
| Frobenius | radial's | 718 | 1.0e-3 |
| Frobenius | **polar's (taylor_polar)** | 676 | 1.0e-3 |
| Frobenius | C | 645 | 1.0e-3 |

The declared rule picks (det, C): -14.0% iterations against taylor_radial's rule and -33.9% against taylor_polar's. On the real family it takes
9 steps (10 in one qd case) at every d from 2^-2 to 2^-10 and every scale; on the complex family 10 to 16. The power-of-two scaling (amendment A1) is
not within 5% of the exact one, so the library keeps the exact scale, formed from double-double logarithms (no libm call). **The fewest-iteration rule
is the least accurate of the passing ones:** its worst error is 5.4e-3 of the bar, 12 times the power-of-two scaling's 4.4e-4; the extra steps of
the slower rules keep refining. A caller that wants the last digits has the one-step cost to pay, or a tighter stop (follow-up 3).
`library_is_the_choice` (`sign_rule_lib.log`): the library's iteration count equals the harness candidate's on 42 of 42 runs and the signs agree
within the case's accuracy bar (the scale differs in its last bits).

### 2.2 The library (clone, branch `feat/start-plane`)

| check | result | log |
|---|---|---|
| `tests/start_plane.rs`, `--features mutate`, 40 tests (6 lanes x 4 groups, 3 real-data bits, the wrong inputs, 12 control tests) | 40 passed | `start_plane_mutate_run8.log` |
| `tests/sign_rule.rs`, 3 tests | 3 passed | `sign_rule_run3.log` |
| full suite, default build, 49 test binaries | 485 tests passed, 0 failed | `test_default_full.log` |
| the existing plane and plane_complex digests (28 lines) of af6bc68 | all 28 equal after the change, in the full run and in the final run | `baseline_plane_tests.log`, `test_default_full.log`, `final_default_mutate.log` |
| full suite, `--features portable`, 49 test binaries | 485 tests passed, 0 failed | `test_portable_full.log` |
| full suite, `RUSTFLAGS="-C target-feature=+avx2,+fma"` | 485 tests passed, 0 failed | `test_avx2_full.log` |
| digest lines (108 existing, 12 new) default against portable | 120 of 120 equal | `compare_backends.py` |
| digest lines default against avx2, and portable against avx2 | 120 of 120 equal, 120 of 120 equal | `compare_backends.py` |
| after the last edits (comments, one `allow`): `start_plane`, `sign_rule`, `plane`, `plane_complex` again on the three builds | 101, 74 and 74 tests passed (the `mutate` build has the controls); the 40 digest lines (28 existing, 12 new) equal across the three | `final_default_mutate.log`, `final_portable.log`, `final_avx2.log` |
| `cargo fmt -- --check` (width 120) | exit 0 | `fmt_check.log` |
| `cargo clippy --all-targets --features mutate -- -D warnings` | exit 0 | `clippy_mutate.log` |
| the same with `--features portable,mutate`, and without features | exit 0, exit 0 | `clippy_portable_mutate.log`, `clippy_default.log` |
| `RUSTDOCFLAGS="-D warnings" cargo doc --no-deps --features mutate` | exit 0 | `cargo_doc.log` |

The planted T case through `Plane::advance`: D(s) equals the planted value to 1.5 eps in qd (bar 1e5 eps) at all 8 s; positive everywhere with the
start plane from `stable_plane_framed`; with the arbitrary plane it is negative from s = 1/2 (control `arbstart` fires `D_value` and `D_sign`, and
its own planted sign, which the formula predicts for that start, is matched: the formula is right on both start planes).

### 2.3 Controls: declared (section 1.4 with its amendments) against observed (`start_plane_mutate_run8.log`)

| control | observed: the checks that fail | against the declaration |
|---|---|---|
| `NoPivot` | `pivot_trap`; on T `D_value`, `D_own_planted` | as declared; S not exercised; `det_P`, `inverse_P` silent as declared |
| `NoPivotCheck` | `zero_pivot`, `zero_pivot_1x1`, `join_shared_vector` | as declared, except the axis case, which is `NoGuard`'s (amendment A3) |
| `WrongSide` | `plane_decaying`, `plane_growing`, `plane_pivoted`; on T `D_value`, `D_sign`, `D_own_planted` | as declared |
| `EarlyStop` | `sign_accuracy` and the three `plane_*` | S as declared; **T silent, declared to fire**: the inward flow contracts the start plane's error, so T sees only its orientation |
| `NoScale` | `sign_iterations` | as amended (A2); `sign_accuracy` silent |
| `NoReport` (cap 4, `Ok` at the cap) | `cap_reported`; `sign_accuracy`, `plane_*` | changed by A3 |
| `LowCap` (cap 4, reported) | none: `cap_reported` passes | the exerciser of the cap's error path |
| `NoGuard` | `axis_reported`, `near_axis_reported` in f64 and dd | new in A3 |
| `SwapCols` | on T `D_value`, `D_sign`, `D_own_planted`; the S checks silent | as declared |
| `DropPhase` | `join_phase_2_2`, `join_phase_1_3` (complex), and `join_order_1_3` | as declared, plus the order check: the modulus loses the sign (-1)^(k1 k2) |
| `JoinReverse` | `join_real_1_3` | as declared for the (1,3) split; the failing check is the value check, since `join_order` compares both orders and is symmetric under the reversal |
| `WrongJ0` | `sign_accuracy`, `sign_commute`, `plane_*`, and the two axis checks (the perturbed input is off the axis) | S as declared; **T silent, declared to fire**, as for `EarlyStop` |
| wrong input `tiny_imag` | `real_data_im_zero` | as declared |
| wrong input `arbstart` | T `D_value`, `D_sign`; `D_own_planted` silent | as declared |

### 2.4 The crates through the library version (local, `~/w357`, nothing committed; `crates_adapter.diff`)

Both crates take the library through a renamed path dependency (`multishoot_lib`) and a thin adapter `libstart.rs` that copies the parts of each
number across; a `[patch]` of `multishoot` cannot apply, since the crates' own multishoot (4.2.0, 5.0.0) is another major version. The adapters replace
`matsign`, `contracting_projector` and the final determinants; the integrators are the crates' own. `LIBSTART_OLD=1` selects the old path in the same binary.

| check | recorded (the repo's stored output) | through the library | verdict |
|---|---|---|---|
| taylor_radial P1, worst root error f64 / dd / qd | 7.44e-15, 5.14e-31, 4.08e-63 | 5.93e-15, 4.97e-31, 4.13e-63 | pass (limits 1e-10, 1e-24, 1e-50; each within a factor 10) |
| taylor_radial P2, worst relative f64 / dd / qd | 1.93e-15, 1.07e-31, 6.13e-61 | 2.48e-15, 1.07e-31, 6.13e-61 | pass |
| taylor_radial A (13 omegas, 39 tokens) | 39 of 39, worst 0.988 half units | 39 of 39, worst 0.988 | pass |
| A under `arbstart` | fires (374.6 half units) | 36 of 39, worst 374.571 | **fires** |
| A under `start` | silent on A (declared silent in taylor_radial.md) | 39 of 39, worst 0.988 | **silent: does not fire** |
| taylor_polar P0 (const, transient) f64 / dd, worst D | 7.90e-16, 1.18e-32 | 7.90e-16, 4.45e-32 | pass (limits 1e-6, 1e-24) |
| taylor_polar P1 (const, long) f64 / dd / qd, worst D | 8.36e-16, 5.16e-32, 2.67e-64 | 8.47e-16, 4.22e-32, 2.67e-64 | pass |
| taylor_polar P2 (linear) dd, worst D | 2.52e-30 | 2.44e-30 | pass (1e-28) |
| taylor_polar CXZ (czserve, dd), worst D error in eps | 18.0 | 17.5 | pass (bar 1e4); both windings right |
| taylor_polar A2 | pass, worst 4.23e-07 | pass, worst 4.23e-07 | pass |
| A2 under `swapcols` | fires | fails, D has the other sign (relative difference 2.00) | **fires** |
| taylor_polar X1 (`swapcols` is also declared on it) | | not run | needs the stored winding cache of negative-mass-raw I126-rpi5 (`FileNotFoundError`, `crate_polar_X1_probe.log`) |

The issue says `start` fires. In taylor_radial.md `start` is listed as silent on everything declared for it, and the run reproduces that: the mutated and the
unmutated roots differ at the 1e-27 relative level (`crate_radial_A_start.log` against `crate_radial_A_none.log`), far below A's 7-digit tokens. The
mutation was active (the roots differ); the check cannot see it. The library analog (`WrongJ0`) fires the S checks and is silent on T for the same reason.

**What the version move changes on its own** (`crate_radial_cmp_summary.txt`, taylor_radial, dd, the frozen matrix of every D evaluation of the `row`
scan at omega 0.75 and 0.93, 259 calls): the crate's rule in the crate's lane, the same rule in the library's lane, and the library's rule.

| | omega 0.75 (121 calls) | omega 0.93 (138 calls) |
|---|---|---|
| iterations, crate rule, crate lane | 9 in 119 calls, 10 once, 15 once | 9 in 136, 11 twice |
| iterations, crate rule, library lane | 9 in 119, 11 once, 21 once | 9 in 136, 10 once, 14 once |
| iterations, library rule | 9 in all 121 | 9 in all 138 |
| crate lane against library lane, same rule: median / max entry difference | 8 eps / 3.8e4 eps | 48 eps / 2.6e4 eps |
| same rule against the library's rule: median / max | 0 / 5.8e4 eps | 1 eps / 1.0e5 eps |

The medians are a few eps, the maxima 1e4 to 1e5 eps: the move to multidouble 10 (the double-double divide changes bits) changes the sign matrix by as much as
changing the rule does, and the large differences come in the calls where the crates' rule needs 11 to 21 iterations (a matrix near the axis; probably the radial rule's stop at 8 eps is at the noise level there and its count is noise-determined). The cap of that rule (80) was not reached. taylor_polar was
not measured this way.

### 2.5 What failed or disagrees

1. The first runs of the new tests failed in the ways of amendments A2 and A3 (iteration bound, axis case, `EarlyStop`, `NoReport`); the causes and the
   fixes are there. Run 1 and each later log are kept.
2. `start` does not fire A (above), against the issue's text; the repo's record agrees with the run.
3. The first bar of 1e2 eps for the library-versus-harness comparison failed at dd, d = 2^-10 (5.9e-29): the bar ignored the conditioning
   (`sign_rule_lib_run1_failed_bar.log`).
4. Declared fire sets that were wrong: `EarlyStop` and `WrongJ0` on T; `NoPivotCheck` on the axis case; `NoScale` on the converged check.
5. The harness shows that taylor_radial's and taylor_polar's rules converge on exactly-on-axis eigenvalues to a sign of noise (`AXIS` lines of
   `sign_rule_run3.log`, f64 polar, dd radial and polar, qd radial). Nothing in their output shows it. The library returns `NearAxis`.
6. DESIGN.md was overwritten at each amendment and restored at the end (`DESIGN_amendments.md`).
7. The issue's signature `stable_plane(J0, side) -> basis` has no frame; the library has it and `stable_plane_framed(j0, n, side, frame)`, and the crates use the latter.
8. `Cargo.lock` of both crates changed (the library and multidouble 10 were added; not in `crates_adapter.diff`).

### 2.6 Not run

aarch64 (NEON) and toolchain 1.100 (fmt and clippy there); taylor_polar X1; X1a and X1b of taylor_radial (the `start` control's other declared targets);
`P1C` of taylor_polar (its integrator is the crate's own and the library's code is not on its path); the rest of the crates' check lists.

### 2.7 Recommended follow-ups

1. The coordinator reruns fmt and clippy on 1.100 and the tests on aarch64; the digest lines of the new tests are the comparison.
2. Move taylor_radial and taylor_polar to the library (a cargo release of multishoot with these functions) and delete `matsign`, `contracting_projector`,
   `det`, `det_n`, `inv`, `inv_n`: the adapters here are the shape of that change. taylor_polar's `lib_plane` feature (multishoot::plane stepper) is the natural
   place for `stable_start` and `det_join`.
3. Decide whether the sign iteration should stop tighter: the chosen rule is the least accurate of the twelve (5.4e-3 of the bar) and the
   power-of-two scaling is the most accurate (4.4e-4) at +69% iterations; one more step after the stop costs 1/9.
4. Run the taylor_radial `start` control against X1a and X1b if the stored data is at hand, to see whether `start` fires anywhere.
5. Fix the issue text: `start` is silent on A; the fire set of `swapcols` is A2 here, and X1 needs raw data not on this machine.
