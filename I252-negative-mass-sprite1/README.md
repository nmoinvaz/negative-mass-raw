# I252-negative-mass-sprite1: the singularity locator under rounding noise (noise relative to each coefficient)

Machine: sprite1, a Fly sprite (Linux 6.12, 8 cores, slow), run for the negative-mass coordinator.
Issue: https://github.com/nmoinvaz/negative-mass/issues/252 (from #206's task 2; related #207, #251).
Note: notes/warp/locate_rounding.md (section 0 is the design, written before any run of record; a copy is DESIGN.md).
Code: multisolver main e55701a, new file tests/locate_rounding.rs (patch multisolver_locate_rounding.diff in the task's output
folder); `src/locate.rs` unchanged. `OMP_NUM_THREADS=1`, `nice -n 10`, at most 4 processes.

| file | what |
|---|---|
| run_01_reproduce_206_tests.log/.rc | `cargo test --release --test locate -- --nocapture` at main (9 passed, 4 ignored) |
| run_02_reproduce_206_sweep.log/.rc | `weak_sweep` (ignored), against section 6 of singularity_locator_206.md |
| run_03_planted_checks.log/.rc | the cheap tests of `locate_rounding` (P1 to P5, the planted cells, `controls_fire`) |
| run_04_mutations.log | each mutation run once on the test it must fail (exit codes) |
| run_05_pilot_W1d_Qd_j8.log/.rc | the pilot cell (the most expensive: quad-double, 100 seeds) |
| run_06_sweep_shard{0,1,2}.log/.rc | the sweep of record, 3 shards of the 288 cells; `CELL` lines |
| assemble.py | reads the `CELL` lines, checks A1 and A2, writes locate_rounding_output.txt; exits non-zero on failure |
| run_07_regress_record_cells, run_17_regress_final_binary | the two failing cells (and W3p) rerun: the same counts as run_06, on the source before and after the diagnostics' variables and rustfmt |
| run_08, run_09, run_10 | D1: seeds 101 ... 1100, f64, double-double, quad-double (column a only) |
| run_11, run_12 | D2: delta = 3e-2, 1e-1, 3e-1, 1, f64 and double-double, quad-double |
| run_13_assemble_controls.log | assemble.py on a planted worse cell, a dropped cell, a bad sum: each reported |
| run_14_fmt_clippy.log | rustfmt check and clippy `-D warnings` on tests/locate_rounding.rs (the first clippy run failed on `!(x <= y)`, fixed) |
| run_15_planted_checks_final.log, run_16_mutations_final.log, run_mutations.sh | the cheap tests and the mutations on the final source |
| make_output.sh, diag_summary.py, compare_206.py | make locate_rounding_output.txt from the logs; D1 and D2 summaries; the #206 comparison |
| locate_rounding_output.txt | the output, as copied to notes/warp/ of negative-mass |

`run_04_mutations.log` ran on the source before rustfmt; `run_16` is the run to quote. DESIGN.md and DESIGN_A2.md are in
the task's output folder, with the patch.
