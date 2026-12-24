# I229-negative-mass-sprite2: logs of the multishoot branch fix/implicit-in-step-crossings (several crossings in one step, the zero estimate at the ends of the f64 range)

Machine: Fly sprite "sprite2", Linux x86_64 (SSE2 default build; AVX2 and `portable` runs below), 8 cores, rustc 1.99.1, at most 4 jobs, nice 10.
Issue: https://github.com/nmoinvaz/negative-mass/issues/229. Clone: `~/w229` (multishoot main 46fe659). Nothing pushed.

| file | what |
|---|---|
| `base_build.log`, `base_implicit_mutate.log`, `base_implicit_time.log` | main 46fe659, `cargo test --release --features mutate --test implicit -- --nocapture`: 36 pass, the digests |
| `c1_edges.log`, `c1_digest.log` | commit 1 (zero estimate displacement): edge tests, controls, digests |
| `c2_edges.log`, `c2_digest.log` | commit 2 (bracket sign scaling) |
| `c3_edges.log`, `c3b_edges.log`, `c3_implicit_mutate.log`, `c3_*` | commit 3 (in-step crossings): before the tangent case, after it, the full suite, lints |
| `c3_cost.log`, `zz_bench.rs` | cost of the screen on steps with none (two runs of the bench; not in the repository) |
| `main_new_tests.log`, `tests_for_main.rs` | the new tests run on main's source (exit 101, 5 cells not met in each lane); `tests_for_main.rs` is tests/implicit.rs without the rows for the new controls |
| `final_*.log`, `final_summary.txt` | the matrix at the branch tip before the last doc fixup (script `final_matrix.sh`) |
| `tip_*.log` | lints, doc and the `mutate` suite at the final tip |
| `final2_edge_controls.log` | the control rows after the last test row was added |
| `commits.txt` | `git log --oneline main..` |

- DESIGN.md, REPORT.md, TASK.md: the design as written before the code, the report, and the task as given.
- mac_aarch64_test_mutate.log, mac_aarch64_test_none.log: the coordinator's run on the Mac (aarch64, NEON) of `cargo test --release --test implicit` with `--features mutate` (36 passed) and without (28 passed), both exit 0, at the branch with rewrapped commit bodies (same tree as the sprite's tip).
