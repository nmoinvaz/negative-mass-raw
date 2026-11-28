# I215-mac: test logs before and after the scalar trait of multidouble, multishoot and multisolver

Machine: the coordinator's Mac (Apple M5, aarch64 NEON, macOS, shared and heavily loaded, load about 10).
Issue: https://github.com/nmoinvaz/negative-mass/issues/215. Note: `notes/library/scalar_trait.md` of the code repository,
whose digest tables `notes/library/scalar_trait_tables.py` writes from these logs.

Pull requests: multidouble#208 (branch `feat/real-trait`), multishoot#82 and multisolver#30 (same branch name). Bases:
multidouble 866aeb0 (6.1.0), multishoot 75d1e1e (5.0.0 + 7 commits), multisolver aac5741 (0.3.0), in the clones
`~/Source/negative-mass-i215-libs/{multidouble,multishoot,multisolver}`. multishoot and multisolver build against
multidouble's branch through `[patch.crates-io]`.

Threads: `nice -n 10 cargo ... -j 2` and `RUST_TEST_THREADS=2` for every run listed below except
`before_multishoot_default_implicit_plane.log`, the first baseline, which used the default test threads. A run not
finished in 2 h would be stopped and reported; none was.

## Criteria (before the first run)

- multishoot: the pinned digests of `tests/implicit.rs` and every printed digest of `tests/plane.rs` and
  `plane_complex.rs` equal before and after, on the default and `portable` backends; all tests pass.
- multisolver: `tests/locate.rs` passes and prints the same output before and after.
- multidouble: `cargo test --release` passes on the default and `portable` backends; every new check has a control that
  fails it.

All met. "Before" is the base commit in a worktree (`multishoot-base`, `multisolver-base`), on crates.io multidouble 6.1.0.

## Files

| file | what |
|---|---|
| `before_multishoot_{default,portable}_digests.log`, `after_...` | multishoot's `--test implicit --test plane --test plane_complex -- --nocapture` |
| `before_multisolver_{default,portable}_locate.log`, `after_...` | multisolver's `--test locate -- --nocapture` (the fingerprint line) |
| `diff_multishoot_*.txt`, `diff_multisolver_*.txt` | the sorted nocapture output before against after, from the first after-runs: multishoot six lines (the thread ids and line numbers of two expected panics), multisolver none |
| `after_multishoot_{default,portable,mutate}_full.log`, `after_multisolver_{default,portable}_full.log` | the full suites on the final multidouble commit 5c97880 |
| `after_multidouble_{default,portable}_full.log` | multidouble's full suites on 5c97880 |
| `at17c3084_multidouble_{default,portable}_full.log` | the same on the first commit, before the CodeRabbit fixes |
| `before_multishoot_default_implicit_plane.log` | the first baseline, without nocapture |
| `dev_multishoot_shared_method_{plane,implicit}.log` | the development runs of the two shared-method controls |
| `scripts/` | the shell scripts that ran the suites (`rerun_final.sh` is the last round) |
| `planted_cancellation_measure.{log,rs.txt}`, `planted_cancellation_products.{log,rs.txt}` | two measurements of the accumulator against the plain sum, not checks |

## Amendments

- A1. The shared-method controls of multishoot (`real::mutate::FROM_F64` through `tests/implicit.rs` and
  `tests/plane.rs`) were declared after their development runs: the plane checks fire on P1, P2 and P3 in dd and qd and
  not in f64 (its bars, 1e4 eps, are above the perturbation, so the f64 run asserts nothing), and the implicit digests of
  f64 and dd move.
- A2. The multishoot and multisolver runs at multidouble 17c3084 were redone at 5c97880 after the CodeRabbit findings on
  multidouble#208 (`f64::from_dd` keeps a -0, `DD` parse of an overflow). The logs here are the second runs; the first
  gave the same test counts and the same digests (the first nocapture logs were overwritten).
- A3. Short builds of multidouble ran while a multishoot suite was running: a 40 s compile of its tests and two
  `clippy` and one `doc` check of about 15 s, up to four compile jobs at once against a budget of two.
- A4. The accumulator is not the more accurate form on the two planted families in double- and quad-double; the issue's
  text expects it (see the note). Reported, not changed.
- A5. The final multishoot commit (009f4be) changed the digests' decomposition in `tests/implicit.rs` (`from_dd` for
  `from_f64`, after a CodeRabbit finding on multishoot#82); `after_multishoot_{default,portable}_digests.log` are from that
  commit, the `*_full.log` of multishoot from 88f30f2 (the commit before). A first rerun of the portable digests passed
  `--features portable` as one word (a zsh quirk of the driver line) and exited 1 without running; the log was
  overwritten by the second run.
