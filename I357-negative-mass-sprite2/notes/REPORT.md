# #357 report: the start plane and the matching determinant in multishoot's `plane`

Run on sprite2 (x86_64, rustc 1.99.1), 21:25 to about 23:15 UTC on 2026-12-25. Nothing is committed or pushed. The clone is
`~/lib357/multishoot` on `feat/start-plane` (from af6bc68, release 12.0.0); `git add -N .` was run there so that the diff shows the new files.

## Answer

The library has the helper: `plane::det`, `inverse`, `matrix_sign`, `stable_plane_framed`, `stable_plane` and `det_join`, in a new `src/plane/start.rs`,
generic over the plane's scalar (so `f64`, `DD`, `QD`, `OD` and `Complex`), with 12 controls behind `mutate`. Nothing existing changed: the 28 digest lines of the
existing plane tests are the same before and after, and the digest lines of the new tests (12) are the same on the default, `portable` and
`avx2+fma` builds. Both crates' planted checks pass through the library version. Three things in the issue are not met as written:

1. **`start` does not fire.** On taylor_radial's A check the control `start` is silent (39 of 39 tokens, 0.988 half units), as taylor_radial.md already records
   ("`start`, `tailk` and `start_term` are silent on everything declared for them"). The mutation is active (the roots differ at the 1e-27 level); the check cannot see it.
   `arbstart` fires A (36 of 39 tokens, worst 374.571 half units, as recorded) and `swapcols` fires A2 (D has the other sign).
2. **The sign iteration needed a guard the issue does not ask for.** For an eigenvalue on the imaginary axis both crates' rules and my first version converge
   and return the exact sign of a nearby matrix (S^2 = I, commuting with A): nothing in the result shows it, and its side is arbitrary. `matrix_sign` now signs
   A shifted by plus and minus eps^(3/4) of a fixed matrix and returns `NearAxis` when the two differ. Four simpler guards failed first (amendment A3).
3. **`stable_plane(J0, side)` has a second form with a frame.** The orientation of the plane (the sign of D) is that of its basis; `stable_plane_framed(j0, n, side, frame)` fixes it
   from the caller's frame, and the crates use it with their unit columns (0, 2). The two-argument form picks its columns from the projector and can change orientation with J0; its
   documentation says so.

Not run: aarch64 (NEON) and toolchain 1.100 (fmt, clippy); taylor_polar's X1 (its stored winding cache is in negative-mass-raw, not here); taylor_radial's X1a and X1b.

## Acceptance criteria

| criterion | result |
|---|---|
| One iteration, scaling and stop chosen on a planted case with eigenvalues near the imaginary axis | Done on `tests/sign_rule.rs`: A = P B P^-1, eigenvalues at distance 2^-2 to 2^-10 of the axis, scaled by 2^+-10, real and complex, f64/dd/qd; twelve candidates, 42 runs each, all pass the accuracy and commutation bars. Declared rule (fewest iterations among the passing): determinant scaling for 8 steps, stop at a relative change of 10 sqrt(eps) plus one step: 447 iterations in all, -14.0% against taylor_radial's rule (520) and -33.9% against taylor_polar's (676). 9 steps (10 once) on the real family at every distance, 10 to 16 on the complex one. The most accurate candidate is another (power-of-two scaling, 12 times smaller error, +69% iterations); the chosen one has errors up to 5.4e-3 of the bar. |
| taylor_radial P1, P2 through the library: root errors 7.44e-15, 5.14e-31, 4.08e-63 | P1: 5.93e-15, 4.97e-31, 4.13e-63 (f64, dd, qd; limits 1e-10, 1e-24, 1e-50), pass. P2: 2.48e-15, 1.07e-31, 6.13e-61 (recorded 1.93e-15, 1.07e-31, 6.13e-61), pass. A (13 omegas): 39 of 39 tokens, worst 0.988 half units, as recorded. |
| taylor_polar planted const and linear, czserve | P0 (const, transient) f64/dd D 7.90e-16 / 4.45e-32 (recorded 7.90e-16 / 1.18e-32); P1 (const) f64/dd/qd 8.47e-16, 4.22e-32, 2.67e-64 (recorded 8.36e-16, 5.16e-32, 2.67e-64); P2 (linear) dd 2.44e-30 (2.52e-30); CXZ (czserve, dd) 17.5 eps (18.0), both windings right; A2 4.23e-07 (4.23e-07). All pass their own limits. |
| multishoot's P1 and P1c | The existing tests do not call the new code and pass unchanged; digests equal (28 of 28). P1c's `det[Q_1 | Q_2]` phase is covered by the new `det_join` complex checks. |
| Controls `arbstart`, `start`, `swapcols` fire | `arbstart`: fires, in the library (T case: `D_value`, `D_sign`) and in taylor_radial A. `swapcols`: fires, in the library (`SwapCols`: T case) and in taylor_polar A2. `start`: silent on taylor_radial A (see Answer); its library analog `WrongJ0` fires the sign and plane checks and is silent on T. |
| A zero pivot is reported, not divided by | `det`, `inverse`: `ZeroPivot { step }` for a repeated row and a zero 1 x 1, `NotFinite` for a NaN; `det_join` of planes that share a vector: `ZeroPivot`. Control `NoPivotCheck` fires all three. |
| Each can fail | 12 controls and 2 wrong inputs, each run once with its fire set printed (`NOTE.md` 2.3). Declared fire sets that were wrong: `EarlyStop` and `WrongJ0` on T (T sees only the start plane's orientation), `NoPivotCheck` on the axis case, `NoScale` on the converged check. |

## Commands and exit codes

All logs are in `raw/I357-negative-mass-sprite2/` (named in the second column); every cargo command ran under `nice -n 10`, `-j 4` or fewer, `OMP_NUM_THREADS=1`.

| command | log | exit |
|---|---|---|
| `cargo test --release --features mutate --test plane --test plane_complex` (baseline on af6bc68) | `baseline_plane_tests.log` | 0 |
| `cargo test --release --features mutate --test sign_rule` (runs 1, 2, 3; then `library_is_the_choice`) | `sign_rule_run1..3.log`, `sign_rule_lib.log` | 0, 0, 0, 0 (`sign_rule_lib_run1_failed_bar.log`: 101, the bar I had set too tight) |
| `cargo test --release --features mutate --test start_plane`, runs 1 to 8 | `start_plane_mutate_run1..8.log` | 101 x 7, then 0 (run 8: 40 passed) |
| `cargo fmt -- --check` | `fmt_check.log` | 0 |
| `cargo clippy --all-targets --features mutate -- -D warnings`; with `portable,mutate`; with no features | `clippy_*.log` | 0, 0, 0 |
| `RUSTDOCFLAGS="-D warnings" cargo doc --no-deps --features mutate` | `cargo_doc.log` | 0 |
| `cargo test --release` (full, 485 tests): default / `--features portable` / `RUSTFLAGS="-C target-feature=+avx2,+fma"` | `test_default_full.log`, `test_portable_full.log`, `test_avx2_full.log` | 0, 0, 0 |
| the same three builds, `start_plane`, `sign_rule`, `plane`, `plane_complex`, on the final sources | `final_default_mutate.log`, `final_portable.log`, `final_avx2.log` | 0, 0, 0 |
| `python3 compare_backends.py LOG1 LOG2` (digest lines of two logs; in `raw/.../scripts/`) | `NOTE.md` 2.2 | 0 (120 of 120, 120 of 120, 40 of 40, 40 of 40) |
| taylor_radial `cargo build --release` with the adapter (twice) | `crate_radial_build.log`, `crate_radial_build2.log` | 0, 0 |
| `taylor_radial.py --only=P1,P2` | `crate_radial_P1P2.log` | 0 |
| `taylor_radial.py --only=A`; `--mutate=arbstart`; `--mutate=start` | `crate_radial_A_none.log`, `_arbstart.log`, `_start.log` | 0, **1 (fires)**, 0 (silent) |
| `taylor_radial row` with `LIBSTART_CMP=1` at omega 0.75 and 0.93 | `crate_radial_cmp_row_w*.log`, `crate_radial_cmp_summary.txt` | 0, 0 |
| taylor_polar `cargo build --release` (default; `--features complex`) | `crate_polar_build.log`, `crate_polar_cx_build.log` | 0, 0 |
| `taylor_polar.py --only=P0,P2`; `--only=P1`; `--complex --only=CXZ`; `--only=A2`; `--only=A2 --mutate=swapcols` | `crate_polar_*.log` | 0, 0, 0, 0, **1 (fires)** |
| `taylor_polar.py --complex --only=X1` | `crate_polar_X1_probe.log` | 1 (could not run: `FileNotFoundError` on the stored winding cache) |

## What failed or disagrees

1. **`start` silent** (above). The issue's statement that `start` fires disagrees with taylor_radial.md and with this run.
2. **The axis case.** My first sign iteration returned `Ok` for exact on-axis eigenvalues in f64 and dd. Cause found by replay; the guard that now catches it is the fourth design tried (three failed, and the fourth failed once through a slip in its size; each is in a log).
   The crates' rules do the same on the same case (`AXIS` lines of `sign_rule_run3.log`). Only the perturbation test sees it, at the cost of two more sign iterations per call.
3. **My own errors, each found by a run and fixed in the record**: the iteration bound of 11 declared from the real family only (complex takes up to 16); a library-versus-harness bar that ignored conditioning;
   `EarlyStop` too weak to fire; `NoReport` unreachable (no planted matrix reaches the cap of 60; `LowCap` exercises the error path); a perturbation of eps^(5/4) written for eps^(3/4); a reflow script that touched three existing
   comment lines of `src/control.rs` (restored: the diff of `control.rs` only adds).
4. **DESIGN.md** was overwritten at each amendment and restored at the end to the original text; `DESIGN_amendments.md` has the amendments and says so. The original was saved at 21:37:53; the file's mtime is the restoration's.
5. **Declared fire sets that were wrong**: listed above and in `NOTE.md` 2.3.
6. **Version move**: on taylor_radial's matrices (dd) the crate's own rule in the library's lane differs from the same rule in the crate's lane by a median of 8 to 48 eps and at most 2.6e4 to 3.8e4 eps; the library's rule differs from the crate's by a median of 9 to 64 eps and at most 2e4 to 7.5e4 eps.
   The large differences are in the few calls where the crate's rule takes 11 to 21 iterations (9 otherwise). The library's rule takes 9 in all 259 calls. P1 and P2 moved by under a factor 2, A not at all. taylor_polar was not measured.
7. **Accuracy of the chosen rule**: the least accurate of the twelve (5.4e-3 of the bar against 4.4e-4 for the power-of-two scaling) because it stops sooner. All pass.
8. The pilot rule (stop past 1.5 h) did not trigger: the whole crate set ran in about 40 minutes of wall time on a loaded machine; qd P1 of taylor_radial took 132 s (27.7 s recorded elsewhere).
9. `Cargo.lock` of both crates changed (multishoot 12.0.0, multidouble 10.5.1 and multisolver 0.10.0 added); not in `crates_adapter.diff`.

## Files

| file | what |
|---|---|
| `~/out357/multishoot_start_plane.diff` | the library change (2504 lines; `cd ~/lib357/multishoot && git add -N . && git diff`) |
| `~/out357/PR.md`, `COMMITS.md` | the draft pull request and two suggested commits |
| `~/out357/NOTE.md` | the design (section 1, with amendments A1 to A3), the results (section 2) |
| `~/out357/DESIGN.md`, `DESIGN_amendments.md` | the original design text and its amendments |
| `~/out357/crates_adapter.diff` | the local adapter in `~/w357` (both crates, 14 files; commit nothing there); `LIBSTART_OLD=1` selects the old path, `LIBSTART_CMP=1` prints the comparison |
| `~/out357/raw/I357-negative-mass-sprite2/` | the logs, with `scripts/` (the replay probes, the drivers, `compare_backends.py`); `README.md` there indexes them |
| `~/out357/tgt_radial`, `tgt_polar`, `tgt_polar_cx` | the adapted crates' builds; the unmodified taylor_radial build is in `~/w357/phase2/radial/taylor_radial/target` (ignored by git) |

## Recommended follow-ups

1. Rerun fmt and clippy on 1.100 and the tests on aarch64; the 12 `DIGEST` lines of `tests/start_plane.rs` and the existing plane digests are the comparison.
2. Review the guard of `matrix_sign` (two extra iterations per call, a fixed perturbation matrix); decide whether `NearAxis` should instead be a warning field on `Sign`.
3. Decide whether the sign iteration should stop tighter (one more step costs about 1/9 of the iterations and the chosen rule is the least accurate of the twelve).
4. After a release, move both crates to the library and delete `matsign`, `contracting_projector`, `det`, `det_n`, `inv`, `inv_n`; the adapters are the shape of that change.
5. Run taylor_radial's `start` control on X1a and X1b if their data are at hand, and correct the issue text: `start` is silent on A, and X1 for `swapcols` needs raw data not on this machine.
6. The two-argument `stable_plane` could be dropped if no caller wants its pivoted columns.
