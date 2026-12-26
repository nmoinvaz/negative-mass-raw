# I356-negative-mass-sprite2: logs of the cargo commands (with exit codes) for Branch::Auto in multishoot's implicit module

Machine: sprite2 (Fly sprite, x86_64, rustc 1.99.1). Issue: https://github.com/nmoinvaz/negative-mass/issues/356

Clone: ~/lib356/multishoot, branch feat/branch-auto from main af6bc68 (release 12.0.0), nothing committed.
Each log `NAME.log` ends with a line `EXIT <code>`. Commands run under `nice -n 10`, `OMP_NUM_THREADS=1`, `-j 4`.

## Logs (each ends with `EXIT <code>`; wall seconds where timed)

| log | command (from ~/lib356/multishoot, `nice -n 10`, `-j 4`, `OMP_NUM_THREADS=1`) | exit |
|---|---|---|
| build_main.log | `cargo build --release --tests --features mutate` on af6bc68, before this work | 0 |
| base_implicit_default.log | `cargo test --release --features mutate --test implicit` on af6bc68, before any edit: 36 passed, 86 s | 0 |
| run1_auto_default.log | the first rule (Project at \|A0\| <= threshold sqrt(eps) a0_ref), `-- auto_`: rule A not met, kept | 101 |
| dev_trace_kb.log | development trace of K-B under Conserve, Project and the first Auto (a temporary test, removed) | - |
| run2_auto_default.log | the revised rule (`Auto { reach }`), `-- auto_`, digest pins still 0 | 101 |
| run3_auto_default.log | the same after amendment A2, pins still 0 | 101 |
| run4_digests_{default,portable,avx2}.log | `-- auto_digests` on the three x86_64 builds: the three print equal digests (the placeholder pins fail on purpose) | 101 x3 |
| final_default_full.log | `cargo test --release --features mutate`, whole suite: 579 passed, 0 failed, 1178 s | 0 |
| final_portable_full.log | `cargo test --release --features portable,mutate`, whole suite: 579 passed, 1289 s (CARGO_TARGET_DIR ~/lib356/targets/portable) | 0 |
| final_avx2_full.log | `RUSTFLAGS="-C target-feature=+avx2,+fma" cargo test --release --features mutate`, whole suite: 579 passed, 591 s (target dir ~/lib356/targets/avx2) | 0 |
| final2_{default,portable,avx2}_implicit.log | `--test implicit` of the tests file with `auto_open_steps_*` added: 73 passed on each | 0 x3 |
| final2_nomutate_implicit.log | `cargo test --release --test implicit` (no `mutate`): 61 passed | 0 |
| final3_default_implicit.log | `--test implicit` after the last comment edits: 73 passed | 0 |
| gate_fmt, gate2_fmt, gate3_fmt | `cargo fmt -- --check` (rustfmt.toml: width 120) | 0 |
| gate_clippy_mutate, gate2_, gate3_ | `cargo clippy --all-targets --features mutate -- -D warnings` | 0 |
| gate_clippy_portable_mutate, gate2_, gate3_ | `cargo clippy --all-targets --features portable,mutate -- -D warnings` | 0 |
| gate_check_nofeatures.log | `cargo check --release` | 0 |
| gate_doc.log | `cargo doc --no-deps --features mutate`: no warnings | 0 |
| toolchain.txt | rustc, cargo, rustfmt, clippy versions (1.99.1) | - |

## Added by the coordinator

- `notes/`: the design (saved before any run), amendments A1–A3, `NOTE.md`, `REPORT.md`, the PR draft, the commit plan and
  the library diff.
- `mac_review/`: the Mac (aarch64, rustc 1.100.1) run of `gates.sh` on the diff. `tests/implicit` passes with `mutate` and
  with `portable,mutate` (73 each), and the `Auto` digests equal the pinned x86_64 values. fmt, both clippy runs and doc
  pass.
- The change went in as nmoinvaz/multishoot#142 (head b77c583). Before the commit, a mention of this project's issue
  number was removed from one comment in `tests/implicit.rs`.
