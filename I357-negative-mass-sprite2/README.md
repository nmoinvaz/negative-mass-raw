# I357-negative-mass-sprite2: logs of the cargo and crate commands of #357 (start plane and matching determinant in multishoot)

Machine: sprite2 (Fly sprite, x86_64, rustc 1.99.1), the task agent of the coordinator's session.
Issue: https://github.com/nmoinvaz/negative-mass/issues/357

Each log is named for its command and ends with a line `exit=<code>`. `build_main.log` is the build of multishoot main at
af6bc68 that the task started from. The library clone is ~/lib357/multishoot on branch `feat/start-plane`; the crate
adapter is in the negative-mass worktree ~/w357 and is saved as `crates_adapter.diff` in the output folder.

## Index

| log | what | exit |
|---|---|---|
| `baseline_plane_tests.log` | the existing `plane` and `plane_complex` tests on af6bc68, before any edit (the digests to keep) | 0 |
| `sign_rule_run1.log`, `_run2.log`, `_run3.log` | the rule comparison: nine candidates, twelve, then with the `AXIS` lines | 0 |
| `sign_rule_lib.log`, `sign_rule_lib_run1_failed_bar.log` | the library against the winner; the first failed run (a bar set without the conditioning) | 0, 101 |
| `start_plane_mutate_run1.log` to `_run8.log` | `tests/start_plane.rs` with `--features mutate`; runs 1 to 7 failed, each for the reason in amendment A3 of the note | 101 x 7, 0 |
| `start_plane_qd_t_timing.log` | one qd case timed before the set | 0 |
| `fmt_check.log`, `clippy_*.log`, `cargo_doc.log` | fmt, clippy (mutate; portable,mutate; none), doc, on the final sources | 0 |
| `test_default_full.log`, `test_portable_full.log`, `test_avx2_full.log` | the full suite on the three builds | 0 |
| `final_*.log` | `start_plane`, `sign_rule`, `plane`, `plane_complex` on the three builds after the last edits | 0 |
| `test_default_mutate_full_stopped_by_me.log` | a full run I stopped (by PID) because I edited sources while it compiled; not used | |
| `crate_radial_*.log` | taylor_radial through the library: build, P1 and P2, A, A under `arbstart` (exit 1: fires) and `start` (exit 0: silent), the comparison of the old and the library's sign | |
| `crate_polar_*.log` | taylor_polar through the library: builds, P0 and P2, P1, CXZ, A2, A2 under `swapcols` (exit 1: fires), X1 (exit 1: its stored cache is not here) | |
| `crate_radial_cmp_summary.txt` | the summary of the version-move comparison | |
| `crates_adapter.diff` | the local adapter of the two crates | |
| `scripts/` | the numpy replays of the axis case, the design-phase searches, the comment reflow, the drivers and `compare_backends.py` | |
