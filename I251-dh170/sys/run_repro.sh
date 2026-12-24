#!/bin/bash
# the reproduction of #206 at multisolver main (e55701a): runs in order, one process, nice 19
R=$HOME/Source/negative-mass-raw/I251-dh170
L=$R/sys/run_logged.sh
M=$HOME/Source/negative-mass-i251-libs/multisolver
cd "$M" && git rev-parse HEAD > "$R/run_00_commit.txt"
nice -n 19 $L "$R" run_01_locate_default "$M" cargo test --release --test locate -- --nocapture
nice -n 19 $L "$R" run_02_d6_grid_report "$M" cargo test --release --test locate d6_grid_report -- --ignored --nocapture
nice -n 19 $L "$R" run_03_late_windows_report "$M" cargo test --release --test locate late_windows_report -- --ignored --nocapture --test-threads 1
nice -n 19 $L "$R" run_04_weak_sweep "$M" cargo test --release --test locate weak_sweep -- --ignored --nocapture --test-threads 1
date -u +%FT%TZ > "$R/run_99_repro.finished"
