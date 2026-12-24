#!/bin/bash
# the rest of the runs of record of #251 (runs 17 to 19), after the hold on the queue of run_record.sh; same commit
R=$HOME/Source/negative-mass-raw/I251-dh170
L=$R/sys/run_logged.sh
M=$HOME/Source/negative-mass-i251-libs/multisolver
cd "$M" && [ "$(git rev-parse HEAD)" = "$(cat "$R/run_10_commit.txt")" ] || { echo "HEAD moved" >&2; exit 1; }
T="cargo test --release"
nice -n 19 $L "$R" run_17_locate_portable "$M" $T --features portable --target-dir target-portable --test locate -- --nocapture --test-threads 1
RUSTFLAGS="-C target-feature=+avx2,+fma" nice -n 19 $L "$R" run_18_locate_avx2 "$M" $T --target-dir target-avx2 --test locate -- --nocapture --test-threads 1
nice -n 19 $L "$R" run_19_cost_report_again "$M" $T --test locate locate_cost_report -- --ignored --nocapture --test-threads 1
date -u +%FT%TZ > "$R/run_99_record.finished"
