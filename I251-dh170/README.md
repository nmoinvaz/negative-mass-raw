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

## 2. The prototype and the development runs (written after them, before any change to `locate`)

The design reads candidate signals off a located series. The task names the clone `multisolver` only; the signals were
read from a **scratch copy** of it, `~/Source/negative-mass-i251-libs/multisolver-proto` (its own `.git`, branch
`scratch/proto`), a deviation from "work only in the named checkouts". The clone itself is unchanged. The prototype is
stored here as `proto/proto_locate.patch` (an appendix to `src/locate.rs`: `probe`, `eq_noise`, `replicate`,
`rows_above`) and `proto/proto_tests.patch` (`tests/proto.rs` against `tests/locate.rs`: the ignored tests that print
`SIG,...` lines). The scratch copy is moved to the Trash at the end.

| file | what it holds |
|---|---|
| `proto/p01_core.csv`, `p02_*.csv` | early iterations; **superseded**: bugs 1 and 2 below |
| `proto/p03_core.csv` | D6 f64 and W3 f64 at 100 times the noise, seed 14: the two series named by the issue |
| `proto/p03_planted.csv`, `p03_noise.csv` | the 24 planted cases in three lanes; the 300 noise-only and 9 entire series |
| `proto/p04_weak_dev_1001-1100.csv` | the weak sweep on **development seeds 1001 to 1100** (9000 series), `run_proto.sh` in `sys/` |
| `proto/analyze_dev.py`, `p04_analysis.txt` | every table the design note quotes, from the files above |

Columns of a `SIG` line: group, id, lane, seed, m, verdict (U unresolved, R right, W confidently wrong), kind, model,
first order, degree, rel_bar, error of s over |s|, `dh4` and `dh6` (the noise estimate from the top 4 and 6 rows), then
for each of 4 and 6 rows the quantiles 50, 75, 90, max and the rms of the response of s over |s| to 32 replicates of
that noise, and quantiles 50 and 90 of the response of alpha; then `above` and `rows` (rows above 3 times the
estimate), `agree` and `far` (cells of the window within the bar, and cells not neighbors of the chosen one), `cK`.

**Bugs of the prototype, found before p03 (so p01 and p02 are not used):**

1. The noise estimate took rows below the chosen window, which holds the truncation misfit of a decaying series: D6's
   estimate was 1.3e-19 against 3.2e-19 for the last coefficient. Fixed by clipping the rows to `k >= first`. D6 is
   the series that showed it; the clip is a matter of correctness (a window's own rows), not tuned to a number.
2. The three-term residual formed (k+1)/k in f64 in every lane: a spurious floor of 1e-16 in the double-double and
   quad-double lanes. Formed in the lane's arithmetic since.

**Amendment A1 (the design is fixed in `notes/warp/locate_signal.md`, committed before `src/locate.rs` changes).**
The rule, its constants (6 rows, 32 replicates, the 90 % quantile, factor 2, cap 0.10) and their reasons are in that
note's section 4. They were chosen on the development seeds 1001 to 1100 (`p04_analysis.txt`, sections 1 and 2), not on
the sweep seeds 1 to 100. The key series D6 and W3 seed 14 (a sweep seed, named by the issue) were read, as the
coordinator ordered, to see what each signal gives, and are in `p03_core.csv`. Held-out seeds 101 to 300 are not run
yet. A constant changed after the first run of record is a new amendment here and a discrepancy in the closing
comment.

**Discrepancy A2: no `mutate` feature.** The task says a `mutate`-feature control fails each new check. The clone has no
such feature (`Cargo.toml` has `portable` only; `grep -rn mutate` over `src`, `tests` and `Cargo.toml` finds nothing).
Its controls are tests that feed a check a wrong input and assert that it fails (`controls_fire`, `fires(...)`), as
`CLAUDE.md` of the clone says. The new controls follow that, through `Opts` values (the issue's control is
`max_rel_bar` alone) and through wrong inputs fed to a check.

**Amendment A3 (the coordinator's, declared before any run of record).** The coordinator approved the design as posted,
including discrepancies A2 and the scratch copy. One addition: #252's multiplicative-noise sweep as a **held-out check,
not an acceptance criterion**. Its test file (`tests/locate_rounding.rs`, from `i252/multisolver_locate_rounding.diff`,
which does not touch `src/locate.rs`) is applied in a scratch copy of the finished implementation, not on
`feat/locate-signal`, and its gated sweep (`rounding_sweep`, `LOCATE_ROUNDING_SHARD=i/3`) is run with the signal on and
off. Reported: the counts per cell against #252's, the same per-cell rule (at most 1 wrong per 100 resolved), and whether
any null series becomes resolved. No constant changes from its result; a failure is reported as a discrepancy. With the
signal off the counts must equal #252's exactly. Its reported failure at #206's settings: W2d f64 at delta = 2.2e-12
gave 2 wrong of 100 resolved, and E1 (no singularity) f64 at the same delta gave 1 of 1.

**Implementation notes before the runs of record (no constant changed; the design of the note is as committed).**

1. The first build of `src/locate.rs` skipped the rows whose `c[k-1]` is zero in f64 when it estimated the noise, which
   the note and the prototype do not do. On quad-double entire function 3 (sin(sqrt v) / sqrt v, whose top coefficients
   underflow) it left no rows, the estimate failed, the bar was infinite and the series was `Unresolved` for that reason
   under the `loose-bar` control (2 of 3 entire series not `Unresolved` instead of 3 of 3). Found by
   `late_window_controls_fire`. The skip is removed: all-zero rows give an estimate of 0, as in the prototype, and the
   control fires on 3 of 3 again.
2. `bar-shrunk-weak` (the bars of the noise-free weak series times 1e-3) fires on 6 of 9 cells, not 8: silent on W3 f64
   (error 0, as in #206), and now also on W2 double-double and quad-double. On those series the estimate reads the model
   misfit over the window (2.1e-28 and 2.4e-54, against roundings of 1e-32 and 1e-64), which widens the bar of s to
   2.7e-29 and 1.6e-56, so 1e-3 of it still covers the error (2.5e-33 and 1.6e-64). Pass criterion 7 asked for this list
   to be printed and reported if it changed. The test now expects the new list. The planted `bar-shrunk` silent list
   (`controls_fire`) is unchanged.
3. Fingerprint of the table under the default options: 0xcc8a555fc5d8543f, equal on the default build, `--features
   portable` and `-C target-feature=+avx2,+fma` (this machine). The legacy options reproduce 0x8fcffd3b32ed2d42 on all
   three. aarch64 is left to CI.
4. rustfmt and clippy are not installed on dh170 (no sudo): the code is formatted by hand to `rustfmt.toml` and CI's
   lint job is the check.
5. Commits of the clone (branch `feat/locate-signal`, from main e55701a): e5ea954 `locate: add the noise of the series
   to the bar`; 0c07656 `locate: choose the grids of the sweep from the environment` (a grid selector so that the
   held-out run takes the default grid alone, and one doc sentence). The runs of record are at 0c07656
   (`run_10_commit.txt`), launched by `sys/run_record.sh` as the unit `nm-i251-record`.
6. The #252 held-out check (A3): `~/Source/negative-mass-i251-libs/multisolver-i252`, a local clone at 0c07656 on the
   scratch branch `scratch/i252`, with `i252_heldout/multisolver_locate_rounding.diff` (sha256 bf34157c...5995)
   applied unchanged and one switch added in its `options()` (`i252_heldout/signal_switch.patch`:
   `LOCATE_ROUNDING_SIGNAL=off` selects `Opts::legacy()`). It is built and run after the runs of record, one process.
7. Diagnostic of criterion 8 (`diag_qd/`, ruled by the coordinator after run 15): read-only, in the scratch clone
   `multisolver-i252` at 0c07656 plus a `#[doc(hidden)] pub fn dbg_noise_estimate` wrapper (`dbg_noise_estimate.patch`)
   and the test `dbg_locate.rs.txt` (`dbg_qd_noise`, `dbg_equation_error_refit`). Logs: `diag_qd.log` (default grid),
   `diag_qd_191.log` (#191's grid), `diag_wls_191.log` (equation-error refit, 30 seeds), `diag_qd_small_m.log` (amplitudes
   1, 10, 100: nothing resolved, so no data). It ran as a second process at nice 19 while run 16 was running, at the
   coordinator's request. Outcome (b): the design; see the issue's comment 8022106767.
