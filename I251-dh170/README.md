# I251-dh170: a resolution signal for multisolver's `locate` besides the bar's size (PR to multisolver)

Machine: dh170-fedora (Fedora, x86_64, 8 cores, 31 GB, shared with choptuik-large-d and voynich-research), runner
negative-mass-dh170-i251-me2, one process at nice 19 while the 1-minute load average is above 7. Issue:
https://github.com/nmoinvaz/negative-mass/issues/251 . Notes checkout `~/Source/negative-mass-i251`, branch
`wip/i251-locate-signal` (negative-mass main e74b413). Library clone `~/Source/negative-mass-i251-libs/multisolver`,
branch `feat/locate-signal` (multisolver main e55701a, version 0.9.3, multidouble 10.5.1). cargo 1.100.0 (system).

Every log is kept here, including failed and stopped runs; reruns are numbered and nothing is overwritten. A failed
check is a result, reported; no criterion of the issue is loosened to make it pass.

## 0. Plan, in order

1. `run_01` to `run_03`: the reproduction of #206 at multisolver main, the commands of section 10 of
   `notes/warp/singularity_locator_206.md`: the locate tests, `d6_grid_report`, `weak_sweep`. Their numbers are compared
   with that note's tables in `notes/warp/locate_signal.md` section 1.
2. The design (`notes/warp/locate_signal.md`, committed and pushed before `src/locate.rs` changes): the candidate
   signals, their values on D6 in f64 and on W3 in f64 at 100 times the noise, seed 14, read from the reproduced runs, then
   the thresholds with their reasons, the criteria, the counting rule, the planted cases and the controls. This README is
   amended (A1, ...) with what the design fixes, before the runs of record.
3. The runs of record (signal on and off): the sweep, the D6 grid, the 300 noise-only and 9 entire series.

Section 1 below is written before `run_01`; the rest of this README is written after the design and before the first run of
record.

## 1. The reproduction (written before `run_01`)

Declared before the runs: the reproduction is **exact** when the counts of the sweep (unresolved, right, confidently wrong
per cell) and the kinds, models, cells and bars of the D6 grid report equal the tables of the #206 note; a difference
is reported as a discrepancy, with the cause if it is known. Not expected to match bit for bit: the fingerprint constant
(the note quotes 0x0f1c7236bd56966f, multisolver main now asserts 0x8fcffd3b32ed2d42 after the multidouble 9.0.0 divides), and
the order-1e-16 digits of the errors, which moved with multidouble 9.0.0 and 10.x.

### 1.1 Result of the reproduction (written after `run_01` to `run_04`)

Commit under test: multisolver main e55701a (`run_00_commit.txt`), the clone unchanged. One process at nice 19, load
average 10 to 11. All four runs exit 0.

| run | command (from the clone) | exit | wall | against the #206 note |
|---|---|---|---|---|
| `run_01_locate_default` | `cargo test --release --test locate -- --nocapture` | 0 | 168.5 s | 9 passed, 0 failed, 4 ignored; fingerprint 0x8fcffd3b32ed2d42 (the constant main asserts; the note's 0x0f1c7236bd56966f predates multidouble 9.0.0); 300 of 300 noise-only `Unresolved`; W3 f64 m = 100 has 99 `Unresolved` and 1 confidently wrong |
| `run_02_d6_grid_report` | `... d6_grid_report -- --ignored --nocapture` | 0 | 0 s | equal: D6 f64 default grid `Unresolved`, ratio, first 24, degree 1, error of s 2.1e-4, of alpha 1.0e-2, bar of s 0.053; the four other grids as in the note |
| `run_03_late_windows_report` | `... late_windows_report -- --ignored --nocapture --test-threads 1` | 0 | 498 s | equal for D6, noise-only (smallest bars of s over \|s\| 0.383, 0.465, 0.619) and the weak series at 1, 10, 100; the bars of the entire functions differ in range (section 1.2) |
| `run_04_weak_sweep` | `... weak_sweep -- --ignored --nocapture --test-threads 1` | 0 | 887 s | equal in all 90 cells of the default grid (2340 right, 30 confidently wrong) and all 90 of the grid of #191 (2202, 30) |

Not yet run: `--features portable`, the lib tests and the doc tests (`run_05`, `run_06`); the prototype of the design
comes first.

### 1.2 Discrepancy

The bar of s over |s| of the nine entire series is 1.57 to 2.32 on the default grid (1.57 to 2.42 on the grid of #191;
`run_03_late_windows_report.log`, lines 10 to 18 and 52 to 60). The #206 note gives two ranges: "1.5 to 2.8 |s|" in its
table (line 23) and "1.57 to 2.22 |s|" in section 5 (line 75). The lower end agrees with section 5; the upper end is
2.32 here, above section 5's 2.22 and below the table's 2.8. All nine are far above `max_rel_bar` (0.05) and the
verdict is unchanged; the note is not edited here (the coordinator decides).
