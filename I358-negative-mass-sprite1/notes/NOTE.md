# #358: a scalar truncated power series in multidouble over `Real`

Status words as in AGENTS.md. Machine: sprite1 (x86_64). Raw logs: `raw/I358-negative-mass-sprite1/`.

## 1. Design (written before any run of record; saved as DESIGN.md at that moment)

### 1.1 Premise, read from the code (multidouble 10.5.1, clone at `feat/scalar-series`, main 21936ef)

* `real::Real` (#215) covers f64, DD, QD, OD: `ZERO`, `ONE`, `UNIT`, `from_f64`, `mul_f`, `recip`, `sqrt`, `recip_int`,
  `from_ratio`, and the sum of products through `Real::Acc` (`acc_zero`, `acc_add_prod`, `acc_finish`; `DdAcc`, `QdAcc`,
  `OdAcc`; plain f64 sum started at -0). `Real::cauchy(a, b, k)` sums orders 0..=k of whole slices and honors the
  `real::mutate::PLAIN_CAUCHY` control.
* `jet::Series<N>` is DD only, `[DD; N]`, plain `c[k] + a b` sums, no leading-nonzero count, no sqrt, no powi, no f64.
  `QSeries<N>` and `OSeries<N>` use `QdAcc` and `OdAcc` for products and quotients (a private `conv`), also fixed length,
  no sqrt, no powi, no shift. They are the parameter arithmetic (`Param`) of `Jet`.
* `series.rs` multiplies series whose coefficients are lane vectors (`DV`, `QV`, `OV`; `mullow`, `Relaxed`) by block
  scaling and integer convolution. It has no scalar type and no type over `Real`.
* No `Ser`, no `powi` on series, no `taylor_shift` anywhere in the crate.

Reused: `Real` and its accumulator methods (the Cauchy sums), `Real::UNIT` and `Real::from_ratio` (tests), the `mutate`
feature and the `real::mutate` thread-local pattern, `exact::Dy` (the independent reference of the tests). Not reused:
`jet::*Series` (left unchanged, their bits pinned by the existing tests), `series.rs`'s lane convolution (a scalar
series of at most 66 terms is a direct O(K^2) Cauchy sum; the block-scaled product is for long lane series).

### 1.2 The type

New module `src/ser.rs`, `pub mod ser;`:

```rust
pub struct Ser<T: Real, const K: usize> { pub c: [T; K], pub n: usize }
```

* `c` has capacity K; `n <= K` counts the leading coefficients that may be nonzero (0 is the zero series); `c[k]` for
  `k >= n` is zero by construction and never read. Const generic K: the type stays `Copy` (jgen's `[[Ser; 6]; 6]`), no
  allocation. `Ser<T, 32>` serves taylor_polar and `Ser<T, 66>` taylor_radial; w2_crate's and the star code's smaller
  copies are `Ser<T, K>` with their own K. A runtime length (a `Vec`) is rejected: it is not `Copy`.
* Constructors and access: `zero`, `cst(x)`, `var(x0)` (x0 + t, needs K >= 2, a `const` assert), `from_slice` (truncated
  at K), `get(k)` (zero past n), `eval(t)` (Horner, in the type's own operations).
* `K >= 1` by a `const` assert.

### 1.3 The operations, with formulas (the crates' `ser.rs` bit for bit apart from the accumulator)

With a_k = 0 for k >= a.n, `W(i0..=i1; k) = sum_i a_i b_(k-i)`. "Acc" is `Real::acc_*`, one accumulator per output
coefficient, rounded once at `acc_finish`.

| op | n of the result | coefficient k | accumulator |
|---|---|---|---|
| `add`, `sub` | max(a.n, b.n) | a_k +- b_k | none (one rounding per coefficient) |
| `neg` | a.n | -a_k | none (exact) |
| `scale(x)` | a.n | a_k x | none |
| `add_scalar(x)` | max(a.n, 1) | a_0 + x, others kept | none |
| `mul` | 0 if either is 0, else min(a.n + b.n - 1, K) | W(max(0, k-b.n+1)..=min(k, a.n-1); k) | yes: every coefficient |
| `recip` | K (1 if a.n = 1); panics for a.n = 0 | o_0 = 1/a_0 =: b0; o_k = -(b0 sum_(i=1..=min(k, a.n-1)) a_i o_(k-i)) | yes: the inner sum |
| `div` | n of `mul(a, recip(b))` | a * (1/b) | through `mul` and `recip` |
| `powi(e)` | by repeated `mul`; e = 0 is `cst(1)`; e < 0 is `recip(powi(a, -e))` | binary powering | through `mul` |
| `sqrt` | K (1 if a.n = 1); panics for a.n = 0 | o_0 = sqrt(a_0); o_k = (a_k - sum_(i=1..k-1) o_i o_(k-i)) / (2 o_0) as `* recip(o_0 + o_0)` | yes: the inner sum |
| `taylor_shift(c, delta, kk)` | in place on a slice | repeated synthetic division, pass i = 0..min(kk, len): c_m += delta c_(m+1) for m = len-2 down to i | **none**: each step is one product and one sum, not a Cauchy sum; it stays in the type's own operations (as the crates do) |

`powi(a, i32::MIN)` is handled with `unsigned_abs` (the crates' `-e` overflows). A product's accumulator form changes
bits against the crates' plain `s = s + a b` only at roundoff, apart from the sign of a zero in f64 (the f64 accumulator
starts at -0, the crates' sum at +0; a sum of terms that are all -0 reads -0 here, +0 there). The operators `+ - * /` and
unary `-` are implemented on `Ser` (by value and by reference); the named methods are `add`, `sub`, `neg` by the traits.

Controls built in (`mutate` feature, module `ser::mutate`, thread-local like `real::mutate`):

| id | name | breaks | the check that must fail |
|---|---|---|---|
| (real) 2 | `PLAIN_CAUCHY` | `mul`, `recip`, `sqrt` sum plain products in the type's operations, not the accumulator | the cancelling-sum control (1.5), in the types where it separates |
| 1 | `MUL_N_SHORT` | `mul`'s `n` one short | the length check |
| 2 | `MUL_DROP_LAST` | the Cauchy range ends one term early | planted `mul` |
| 3 | `RECIP_SIGN` | `recip` without the minus | planted `recip` and `div` |
| 4 | `SQRT_FACTOR` | `sqrt` divides by o_0 instead of 2 o_0 | planted `sqrt` |
| 5 | `SHIFT_SHORT` | `taylor_shift` one pass short | planted shift |
| 6 | `POWI_NEG_ABS` | `powi` of a negative exponent forms the positive power | planted `powi` |

### 1.4 Planted truths (closed forms; each check also runs with its control)

Reference values are correctly rounded rationals (`T::from_ratio`, all p < 2^63, q < 2^60) or exact integers, never the
library's own operations. Types: f64, DD, QD (and OD as a smoke on `mul`, `recip`, `sqrt`). K = 32 and K = 66 both run.
u = `T::UNIT`; k is the order.

| case | input | closed form | pass rule (written before the first run) |
|---|---|---|---|
| mul exact | (1+t)^a (1+t)^b, a + b <= 50 | C(a+b, k), n = a + b + 1 | bit equal to the integer, all k, all types (the sums are integers below 2^53, so exact in every type); and `n` equal |
| mul n | a.n = 1, 2, 7, K with b.n = 1, 3, K, 0 | n = min(a.n + b.n - 1, K), 0 if either is 0 | equal |
| powi >= 0 | (1+t)^m, m = 0, 1, 2, 3, 5, 13, 31 | C(m, k) | bit equal; m = 0 gives `cst(1)` with n = 1 |
| recip | 1 / (1 - r t), r = fl(1/3) | r^k (compared with 3^-k from `from_ratio(1, 3^k)`, k <= 32, 3^32 < 2^60) | relative error <= 8 (k + 2) u |
| recip | 1 / (3 + t) | (-1)^k 3^-(k+1) | relative error <= 8 (k + 2) u |
| recip, powi < 0 | 1/(1+t)^3 | (-1)^k C(k+2, 2) | bit equal (integers below 2^53) |
| div | (1+t)^5 / (1+t)^2 | C(3, k) | bit equal |
| div, identity | x * (1/x), x = 3 + t | 1 + 0 t + ... | k >= 1: abs(c_k) <= 8 (k + 2) u W_k, W_k = sum abs(x_i o_(k-i)) formed in f64 |
| sqrt | sqrt(1 + t) | (-1)^(k-1) Cat(k-1) / 2^(2k-1) | relative error <= 8 (k + 2) u |
| sqrt, residual | x = 2 + t/3 + t^2/5 (`from_ratio`), K = 32 | o o = x: abs(sum_i o_i o_(k-i) - x_k) formed exactly in `exact::Dy` | <= 8 (k + 2) u W_k, W_k = sum abs(o_i o_(k-i)) in f64 |
| scale, add, sub, neg, add_scalar | the series above | per-coefficient identities | bit equal to the type's own scalar operation |
| eval | (1+t)^m at t = 1 | 2^m | bit equal |
| taylor_shift | (1+t)^m, delta = 1, m = 20 | C(m, k) 2^(m-k) | bit equal; passes kk = 3 give the first 3 coefficients right |
| taylor_shift | same, delta = fl(1/3) | C(m, k) (4/3)^(m-k) = `from_ratio(C 4^(m-k), 3^(m-k))` | relative error <= 8 (m + 2) u |
| independent backward error | random series, all parts of every coefficient populated, K = 32 | the exact product, quotient and square root through `exact::Dy` (shares no code with the type) | `mul`: abs(c_k - Z_k) <= 4 u_p^n (abs(Z_k) + W_k), u_p = 2^-53, n = PARTS of the type (the accumulator's stated bound, with slack 4); `recip` and `sqrt`: the exact residual of o * x - 1 and o^2 - x within 8 (k + 2) u W_k |

Length: `from_slice` with more than K values keeps K; `var` at K = 1 does not compile (not tested; a doc example).

### 1.5 The control for the accumulator (the issue's, #190's)

`PLAIN_CAUCHY` makes `Ser::mul` sum plain products. What it must lose: a cancelling sum, measured on the *result's
relative error* abs(c - Z)/abs(Z) against the exact Z (`exact::Dy`), at order k = 15, K = 32.

* Families, fixed here:
  * **F1** (from #215's description, rederived): b_0 = 1, other coefficients random with all parts populated (leading part
    in 2^(-3..3)), a_0..a_14 random, a_15 = the exact negated sum of the others rounded to the type. Z is then the
    rounding residual of a_15, about u_p^n abs(a_15).
  * **F2**: the same with random b_0 and a_15 chosen so that Z is zero in the exact sum to within an offset
    eps W, eps = 2^(-53 n) 2^s for s in {-60, -30, -10, 0, 10} (so Z is far below, below, at, and above the plain sum's
    floor).
  * **F3** (#190's regime): N = P^4 (Q + 3 P) as `Ser` operations (`powi`, `mul`, `add`, `scale`), P = p (1 + t/3)^2
    scaled so that p^4 = 7e-38 (p = 1.6e-9), Q = -3 P + E with E random of relative size 2^-60, in DD and QD. The scale of
    N then falls by 7e-38 against its inputs and the sums inside `mul` cancel. Z from `exact::Dy` on the stored inputs
    through the same operation tree evaluated exactly (a dyadic product tree, no rounding).
* 200 random instances per family, type and offset (seeded generator of tests/common).
* Rule: a *fire* is `PLAIN_CAUCHY` giving relative error >= 0.5 in at least 90% of the instances while the accumulator form
  gives <= 1e-3 in at least 90%. The accumulator form must also meet the 4 u_p^n (abs(Z) + W) bound in every instance
  (a failure there stops the work: a discrepancy to report, no bound is loosened).
* Prediction from #215 (scalar_trait.md, finding 2), written before the run: OD fires on F1 and F2 (s <= -10); DD and
  QD do not (the accumulator and the plain sum sit at the same floor). F3 is the one #190 names; whether it fires in
  DD or QD is open and is **reported as measured**. The test asserts a fire exactly in the (type, family) cells that
  the pilot of record shows firing, and asserts no-fire nowhere; the cells that do not fire are listed in the report
  as "no separation at the library level", which then disagrees with #190's claim for those cells at this level
  (#190's effect was a whole walk's bits, not one Cauchy sum). f64's accumulator is the plain sum, so for f64
  `PLAIN_CAUCHY` must change no bit (asserted, `mul`, 300 instances).

### 1.6 "The same bits" for existing tests

The change adds a module, a `pub mod` line, a test file, README and lib.rs documentation. No existing source line
changes, so every existing test passes unchanged. Checked by running the whole existing suite before and after
(`cargo test --release`) on the default build, `--features portable`, and `RUSTFLAGS="-C target-feature=+avx2,+fma"`
(this machine has AVX2; AVX-512 is run if `/proc/cpuinfo` shows it), with the failure counts and test names compared.
Within the new module, every backend is bitwise equal because `Ser` runs only scalar `Real` operations: checked by
the same test file on the three builds, whose planted digests (an FNV hash of all result bits of a fixed run) must be
equal across builds. aarch64 is not available here; the coordinator runs `cargo test --release` there (and
`neon_check`, which this change does not touch).

Lints: `cargo fmt` (width 120 from the repo's config), `cargo clippy --all-targets --features mutate -- -D warnings`
on the default build, with `-C target-feature=+avx2,+fma`, and with `--features portable,mutate`.

### 1.7 The crates through the library type (local, not committed)

The crates pin multidouble 6.1.0 (taylor_polar) and 5.1.0 (taylor_radial), so `[patch.crates-io] multidouble = { path }`
reaches only a 10.x copy (taylor_polar's `multishoot_tables` already pulls 10.5.1). The adapter: a renamed dependency
`multidouble10 = { package = "multidouble", version = "10.5.1" }` patched to the clone; `Num` gains `type R:
multidouble10::real::Real` with `to_r` and `from_r` (a copy of the parts, DD {hi, lo}, QD.x, OD.x identical in the
three versions); `ser.rs` keeps the crates' API (`Ser<T: Num>` with `c: [T; KMAX]`, `n`, and free functions `add sub neg
scl adds mul recip div powi sqrt taylor_shift`), each converting to `ser::Ser<T::R, KMAX>`, calling it and converting
back. The complex lane (`--features complex`, `Ser<Cx<T>>`) is not served by `Real` and is not built.

Checks, run with the same driver on a baseline binary (built from the unmodified crate on this machine, saved in
`bin/`) and on the adapter binary:

* taylor_polar (`taylor_polar.py`): `T1 T2 R1 P1 P0 P2 S1 S2 S3 T3 A2 A6 A4 A5 L1 V1 V2 V3` (the checks whose stored
  output is in `taylor_polar_output.txt`; `V4`, `TS` need the scipy timing file and are not run) and `--rows
  --only=QP,RA2`. These exercise `ser.rs` through `jgen.rs` (T1, T2, T3, A*), `table.rs`, `polar.rs`, `planted.rs`.
* taylor_radial (`taylor_radial.py`): `P1 P2 P3 G1 G2 S1 S2 S3 A` and `PE` (the stored rows: `A` compares 39 tokens to
  their stored print). `S5` (about 11 min on the Mac), `X1` (100 s on the Mac) and later checks run only if the pilot
  projects the whole set below 1.5 h.
* Pilot: `T1` (polar) and `P1`, `G1` (radial) with the baseline binary, timed. Stop condition: if the sum of the
  sprite's projected times for the set exceeds 1.5 h, drop checks from the end of the list above and report what is
  missing. No single run longer than 20 min.

Comparison (script `compare_runs.py`, rules fixed here): the driver's output lines of the two runs are compared line by
line. Timing fields (`wall`, `time`, ` s,`) and the load line are masked. Every other token that is a number is
compared: equal as a string is *identical*; otherwise the relative difference r is recorded in a table (check, field,
base, adapter, r). A change is *roundoff* if r <= 1e3 u_lane (u of the record's lane: 2^-52, 2^-104, 2^-208 for f64, dd, qd; a
check with no lane tag uses its own tolerance's lane); a larger r is *not roundoff* and is reported with the check's
own pass margin, not hidden. The verdict line (PASS or FAIL) of every check must equal the baseline's. Both are
compared to the stored output's printed digits: where the stored output (a Mac run) differs from the baseline here, that
difference is listed as the platform's, and the adapter is held to the baseline here.

Controls of the comparison, each run once and required to exit non-zero or list differences:

* `compare_runs.py` on (baseline, baseline with `--mutate=drop_lo_in` or `lin_drop` for a check that exercises it): it must
  report differences and exit 1;
* the adapter with its own mutation `ser_plain` (the library's `PLAIN_CAUCHY` set from the crate's `mutate` option,
  needs the library's `mutate` feature): it must show bit changes against the plain adapter on `T1` (a check for the
  comparator's power to see a roundoff-level change; the check itself is not expected to fail at its 1e-24 limit);
* `taylor_polar.py --mutate=<name>` for one name that targets series output (listed from the file after reading it) and
  the radial driver's one, each must exit non-zero as the drivers' controls do.

### 1.8 What the deliverables are

`multidouble_scalar_series.diff`, `PR.md`, `COMMITS.md`, `crates_adapter.diff`, `REPORT.md`, this note, the raw folder.
No commit anywhere. Nothing here says a result is new.

## 1.9 Amendments before the first run of record (18:16; the DESIGN.md copy above 1.9 is unchanged)

* F2 takes b_0 = +-2^e (e in -2..2) instead of a random b_0, so that a_15 = -(sum of the other terms) / b_0 is exact in
  `exact::Dy` before the one rounding to the type. F1 is F2 with no offset.
* F3 is F2 with the coefficient exponents spread over 2^+-60 (wide dynamic range). The walk-level regime of #190
  (`N = p^4 (q + 3 p)`, an `add` that cancels, then a product) forms its cancellation in an add, which has no accumulator,
  and its products are not themselves cancelling sums; it cannot be rebuilt from `Ser::mul` alone without the walk. So
  F3 is the nearest planted family with the scale spread, not #190's tree. The report says so.
* The offsets s in {-60, -30, -10, 0, 10} apply to F2; F3 uses s in {-30, -10}.
* The backward-error bound for f64 `mul` is (k + 2) u_p W_k (a plain sum of k + 1 products), the multi-doubles' is
  4 u_p^n (|Z_k| + W_k).
* The digest of the bits on every build is pinned from the first run on the default build, then required equal on the
  portable and the AVX2 builds (a regression pin, not a planted truth).
* The set of `FIRES` cells is filled in from the first full run of the control test (the pilot of record), as 1.5 says.

## 1.10 Amendment 2, after the first full run (run1, run2 logs)

* The pre-registered slack of 4 on the accumulators' bound (4 u^n (|Z| + W)) was **wrong against the library's own
  stated bound**: `tests/real.rs` asserts (k + 9) u^n (|Z| + W). Measured worst error / (u^n (|Z| + W)) over random `mul`
  (run2): f64 2.99 (K=32), 5.70 (K=66; unit u W); DD 4.65 (K=32), 7.52 (K=66); QD 1.35, 3.90; OD 0.00. DD and f64 exceed
  4 in 2, 14 and 4 of 1280-2640 coefficients; none exceeds (k + 9). The tests assert the library's (k + 9) bound and
  print the count above 4. Reported as a discrepancy with the design, not as a pass of the design's bound.
* The control (run2): OD fires on F1, F2 s=-60, F2 s=-30 and F3 s=-30; no other cell fires. In DD and QD the plain sum
  loses the sum (relative error >= 0.5 in 198-200 of 200 instances at s <= -10) **and so does the accumulator**
  (relative error <= 1e-3 in 0 of 200 up to s = 0), because Z is below the floor u^n W of both. At s = +10 both keep it. So
  no (type, family) cell of DD or QD separates the two forms, as #215 found; `FIRES` is set to the four OD cells.

## 1.11 Amendment 3, the comparator (written while the baseline run was still going, before any adapter log existed)

`compare_runs.py` (this folder) implements 1.7 with these fixed rules: u of a token pair comes from the printed digits of
the shorter token (<= 17 digits 2^-52, <= 34 digits 2^-104, more 2^-208); a pair is also *roundoff* when both tokens are at
most 1e3 u in modulus and differ by at most 1e3 u (two error estimates at the noise floor, whose relative difference is
not meaningful). Timing fields are masked. Radial checks run one process each with RAYON_NUM_THREADS=1 (the drivers' default
is 2) so that the total stays within 4 processes with the library's suite.

## 1.12 What went wrong in the run (reported, not fixed quietly)

At 18:58 the adapter was rebuilt in the crates' `target/release` while the baseline chain was running there, so the
baseline's `V2` ran partly on the adapter binary. The chain was stopped by PID, the contaminated log moved to
`raw/.../contaminated/`, and `V2`, `V3`, the rows and the radial set were rerun from the saved baseline binary
(`bin/taylor_*_base`, built 18:09 from the unmodified crates). The logs of `T1` .. `V1` come from before the rebuild and
are unaffected (their last write is 18:56:29, the build finished at 18:58:06).

radial `S3` (the quad-double Taylor shooting, tol 1e-62) did not finish inside the 25 min cap on this machine in the
baseline run (exit 124 expected), so it is not compared; the adapter's radial set omits `S3` for that reason, and `S5`, `X1`
and the later checks were not run (the pilot's stop condition, 1.5 h).

## 1.13 Amendment 4, a timing mask added after the first adapter logs

The first comparison (polar `T1` .. `A6` finished) flagged 30 "not-roundoff" tokens, all of the form `0.28s` -> `0.16s` on
the second line of the `A*` checks: per-row wall times written without a space. The mask for a number glued to `s` was
added to `compare_runs.py` after seeing them. No other rule changed. The tokens are times, not results.

## 1.14 Amendment 5, counts and timings, after the radial `A` logs

Radial `A` shows root-finder iteration counts (`evals` 41 -> 39, `d_evals` 162 -> 160) and wall times in `t_star` and
`t_table`. The times are masked (`"t_*"` keys). Integer tokens are now a category of their own, *count changes*, listed
with their size and not counted as non-roundoff: a count is decided by a residual at the 1e-35 noise floor
(`d` -2.1e-35 -> -5.5e-36), which a roundoff change moves. The float results beside them (`s2`, `N`, `M`) are compared as
before. Added after seeing the data; this is a classification rule, not a threshold.

## 1.15 Amendment 6, two more masks, after the rows log

The `--rows` header line carries the start time and the load average, which differ between any two runs. Both are
masked (`start <date time>`, `load average N`), added after the comparison flagged them (4 tokens). No result token is
involved.

## 2. Results

The results, the commands with their exit codes, and what failed or disagrees are in REPORT.md; the numbers come from the
logs and tables in `raw/I358-negative-mass-sprite1/` (`test_scalar_series_default_mutate_run{1,2,3}.log`, `lib_suite_*.log`,
`clippy_*.log`, `crate_{base,adapter,serplain,ctl*}_*.log`, `compare_base_adapter.txt`, `compare_serplain_adapter.txt`,
`verdicts_vs_stored.txt`). Scripts: `compare_runs.py`, `run_crates.sh`, `run_crates2.sh`, `run_controls.sh`,
`run_lib_suite.sh`, `run_clippy.sh` (copied to `raw/.../scripts/`).

Status words: the closed-form checks of 1.4 and the control table of 1.5 are *numerical evidence*; the accumulators' bound is the
library's own stated bound, measured, not proved here.
