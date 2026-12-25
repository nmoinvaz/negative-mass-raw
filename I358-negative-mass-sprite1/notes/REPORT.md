# #358 report: a scalar truncated power series in multidouble over `Real`

Machine sprite1 (x86_64, 8 cores, AVX2, no AVX-512, no aarch64). Nothing committed or pushed. Design before the runs:
`DESIGN.md` (saved 18:11:32, before `src/ser.rs` existed) and `DESIGN_amendment_1.md`; later amendments are in
`NOTE.md` sections 1.10 to 1.15, each dated by what it followed.

## Answer

`ser::Ser<T, K>` is in the clone (`~/lib358/multidouble`, branch `feat/scalar-series`, uncommitted): `add`, `sub`, `neg`,
`scale`, `mul`, `recip`, `div`, `powi`, `sqrt`, `eval`, `shifted` and `taylor_shift`, the Cauchy sums of `mul`, `recip`
and `sqrt` through `Real::acc_*`. The premise holds: `jet::Series` is double-double only with plain sums, `QSeries` and
`OSeries` have the accumulators but no sqrt, powi, n or shift, and `series.rs` works on lane vectors.

* **First acceptance item: met, with two qualifications.** Both crates run through the library type (a local adapter,
  `crates_adapter.diff`). Every check I ran has the same PASS verdict as the unmodified build here, and 2,207 of 2,284
  number tokens in the logs are identical strings. 62 differ at roundoff (listed with sizes in
  `compare_base_adapter.txt`), and 15 integer iteration counts differ by 1 or 2. No token is outside the rule. The
  qualifications: (1) the crates pin multidouble 6.1.0 and 5.1.0, so these runs also move the series arithmetic to
  10.5.1's `DD`, `QD`, `OD`; of the changes, only 26 tokens come from the accumulator itself (adapter against adapter
  with the plain sum, `compare_serplain_adapter.txt`), the rest from the version difference; (2) the `S3` check of
  taylor_radial did not finish in 25 min on this machine in the baseline, so it is not compared, and `S5`, `X1` and the
  later checks were not run.
* **Second acceptance item: met in octo-double only.** The control that drops the accumulator
  (`real::mutate::PLAIN_CAUCHY`, which `Ser::mul` honors) loses a cancelling sum in octo-double: the plain sum's relative
  error is at least 0.5 in 200 of 200 instances while the accumulator's is at most 1e-3, on 4 of 8 cells (F1, F2 at
  s = -60 and -30, F3 at s = -30). **It does not in double-double or quad-double on any of 16 cells**: both forms lose the
  sum together (below their common floor) or both keep it. This agrees with #215 finding 2 and does not reproduce
  #190's effect at the level of one Cauchy sum. #190's effect was a whole walk's bits (`plant_scale`), and I could not
  rebuild that tree from `Ser::mul` alone (its cancellation is in an `add`, which has no accumulator).

## Acceptance criteria

| criterion | result |
|---|---|
| The crates' series tests pass through the library type | polar: T1 T2 R1 P1 P0 P2 S1 S2 S3 T3 A2 A6 A4 A5 V1 V2 V3 L1 and `--rows QP,RA2`; radial: P1 P2 P3 G1 G2 S1 S2 A PE. All exit 0 with the baseline's verdicts. Not run: polar V4, TS (need the scipy timing file), the `complex` and `lib_plane` features; radial S3 (exit 124 at 25 min in the baseline too), S5, X1 and the checks after them. |
| Bits change only at roundoff, each change listed with its size | 62 float tokens and 15 counts differ, 0 outside the rule; `compare_base_adapter.txt` lists each. The radial `PE` log has a convergence history one entry longer (the roots agree to 3e-31 absolute, verdict equal); the comparator reports it as 3 structure lines. The largest relative differences are in error estimates at the 1e-35 noise floor (up to 1.9); the results beside them move in the 30th digit or beyond. |
| Compared to the printed digits | Radial `A`: 39 of 39 tokens equal their stored print, same 0.988 half-unit maximum distance in base and adapter. Polar `RA2`: 66 of 66 tokens equal as strings, `A2`..`A6` rows identical in base and adapter. `verdicts_vs_stored.txt` lists each check's stored, baseline and adapter verdict (the stored FAIL entries are the control blocks of the stored file). |
| A control that drops the accumulator loses a cancelling sum | OD yes (above); DD and QD no (16 of 16 cells). f64: `PLAIN_CAUCHY` changes no bit in 300 sums (asserted), since its accumulator is the plain sum. |
| Every check can fail | Library: 12 mutation controls over 6 mutation ids fail their checks (`controls::each_mutation_fails_its_check`), the bound check refuses a result moved by twice the bound, the OD control above. Crates: `taylor_polar.py --only=T1 --mutate=jsign` exits 1, `taylor_radial.py --only=P2 --p-lanes=f64 --mutate=plant_sign` exits 1, and the comparator reports the T1 run with `jsign` against the plain one as a difference (exit 1). |
| Existing multidouble tests unchanged | Same test names before and after (the diff of the lists is only the 19 new tests and three doctest renumberings from the added lines); 570 passed before, 589 after, 0 failed, on each build. |
| Bitwise across backends | `tests/scalar_series.rs` pins a digest of every result bit (f64, dd, qd, od); it passes on the default (SSE2), `portable` and `+avx2,+fma` builds. aarch64 and AVX-512 not run. |
| fmt and clippy | `cargo fmt --check` and `cargo clippy --all-targets --features mutate -- -D warnings` (default, `+avx2,+fma`) and `--features portable,mutate`: all exit 0. |

## Commands and exit codes

All logs are in `raw/I358-negative-mass-sprite1/`, the last line of each is `exit N`.

| command | exit |
|---|---|
| `cargo test --release -j 4 --features mutate --test scalar_series -- --nocapture` (run1 and run2 failed as recorded below, run3) | 101, 101, 0 |
| `cargo test --release -j 3 --features mutate` at main 21936ef (before) | 0 |
| the same with the change: default, `--features portable,mutate`, `RUSTFLAGS="-C target-feature=+avx2,+fma"` | 0, 0, 0 |
| `cargo clippy --all-targets --features mutate -- -D warnings`: default, avx2, `portable,mutate` | 0, 0, 0 |
| `cargo fmt --check` | 0 |
| `cargo build --release` of the two crates, baseline and adapter | 0 each |
| `taylor_polar.py --only=<check>` (18 checks) and `--rows --only=QP,RA2`, baseline and adapter | 0 each |
| `taylor_radial.py --only=<check>`: P1 P2 P3 G1 G2 S1 S2 A PE, baseline and adapter | 0 each |
| baseline `taylor_radial.py --only=S3` | 124 (25 min cap) |
| `taylor_polar.py --only=T1 --mutate=jsign` (control) | 1 (expected) |
| `taylor_radial.py --only=P2 --p-lanes=f64 --mutate=plant_sign` (control) | 1 (expected) |
| `compare_runs.py . base adapter` | 1 (the `PE` structure lines and the unrun `S3`) |

## What failed or disagrees

1. **The design's accumulator bound was wrong.** I pre-registered 4 u^n (|Z| + W). The first run exceeded it in double-double
   (worst 7.52 u^n (|Z| + W) at K = 66; 14 of 2,640 coefficients above 4) and f64 (5.70, 4 of 2,640). The library's own test
   (`tests/real.rs`) asserts (k + 9) u^n (|Z| + W), which holds in every case. The tests assert that bound and print the count
   above 4. I did not loosen anything silently; NOTE.md 1.10 has the numbers. quad-double worst 3.90, octo-double 0.
2. **#190's regime is not reproduced at the library level** (above). F3 (wide dynamic range) is the nearest planted family, not
   #190's `N = p^4 (q + 3 p)`.
3. **The `FIRES` list and the digests were pinned from the first full run**, as the design said for both; they are
   regression pins, not independent truths.
4. **I contaminated my own baseline once.** Rebuilding the adapter in `target/release` at 18:58 while the baseline chain was
   running made the baseline's `V2` partly an adapter run. I stopped the chain by PID, moved that log to `contaminated/`, and
   reran `V2`, `V3`, the rows and the radial set from the saved baseline binary. Logs T1..V1 predate the rebuild.
5. **Three comparator masks and one category were added after seeing logs** (per-row times `0.28s`, `t_*` keys, the rows header's
   start time and load average; integer counts as their own class). They are listed in NOTE.md 1.13 to 1.15. They hide no
   result token.
6. **Reordering of the adapter's polar list**: `L1` (14 min) was put last. All checks ran.
7. The F2 family uses b_0 = +-2^e instead of a random b_0 (so the exact negated sum can be divided exactly): NOTE.md 1.9.
8. taylor_polar's `Cargo.lock` and taylor_radial's change when the dependency is added; they are not in `crates_adapter.diff`.
   The patch path is `/home/sprite/lib358/multidouble`.

## Recommended follow-ups

* Run `cargo test --release` (and `--features portable`, `neon_check`) on aarch64, and `-C target-cpu=native` on a machine
  with AVX-512; the series is scalar `Real` arithmetic only, so the digests should match.
* Decide the accumulator story for the PR text: the issue's control holds for octo-double only. If the claim "#190 needs the
  accumulator" is to be shown for double-double, rerun conical's `plant_scale` walk with `Ser::mul` summing plain and through
  the accumulator (the walk, not a single sum).
* #359: the adapter shows the two crates need only `Num::R` (to and from the library number) beside their own trait; a crate on
  multidouble 10 would use `Ser<T, KMAX>` directly. `complex` (`Ser<Cx<T>>`) is not served by `Real`. w2_crate and the star
  code's smaller copies are not adapted.
* The crates' bits move partly because of 6.1.0 and 5.1.0 against 10.5.1, not only the accumulator; if exact stored-digit
  reproduction is needed after #359, move the crates' other arithmetic to 10.5.1 in the same change and rerun the long checks
  (`S5`, `X1`, radial `S3`, which did not fit here).
* `taylor_shift` could use the accumulator for `c[m] + delta c[m+1]` (an `acc_add`), which `Real` lacks.
