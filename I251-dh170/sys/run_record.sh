#!/bin/bash
# the runs of record of #251 at the multisolver commit in run_10_commit.txt: in order, one process, nice 19
R=$HOME/Source/negative-mass-raw/I251-dh170
L=$R/sys/run_logged.sh
M=$HOME/Source/negative-mass-i251-libs/multisolver
cd "$M" && git rev-parse HEAD > "$R/run_10_commit.txt"
T="cargo test --release"
nice -n 19 $L "$R" run_10_locate_all "$M" $T --test locate -- --nocapture --test-threads 1
nice -n 19 $L "$R" run_11_d6_grid_report "$M" $T --test locate d6_grid_report -- --ignored --nocapture
nice -n 19 $L "$R" run_12_late_windows_report "$M" $T --test locate late_windows_report -- --ignored --nocapture --test-threads 1
nice -n 19 $L "$R" run_13_cost_report "$M" $T --test locate locate_cost_report -- --ignored --nocapture --test-threads 1
nice -n 19 $L "$R" run_14_lib_doc "$M" bash -c "$T --lib locate:: && $T --doc locate"
nice -n 19 $L "$R" run_15_weak_sweep_1_100 "$M" $T --test locate weak_sweep -- --ignored --nocapture --test-threads 1
LOCATE_SWEEP_SEEDS=101-300 LOCATE_SWEEP_GRIDS=default nice -n 19 $L "$R" run_16_weak_sweep_heldout_101_300 "$M" $T --test locate weak_sweep -- --ignored --nocapture --test-threads 1
nice -n 19 $L "$R" run_17_locate_portable "$M" $T --features portable --target-dir target-portable --test locate -- --nocapture --test-threads 1
RUSTFLAGS="-C target-feature=+avx2,+fma" nice -n 19 $L "$R" run_18_locate_avx2 "$M" $T --target-dir target-avx2 --test locate -- --nocapture --test-threads 1
nice -n 19 $L "$R" run_19_cost_report_again "$M" $T --test locate locate_cost_report -- --ignored --nocapture --test-threads 1
date -u +%FT%TZ > "$R/run_99_record.finished"
