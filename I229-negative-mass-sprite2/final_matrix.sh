#!/bin/zsh
# runs the checks of the branch tip and records each command's exit code in summary.txt
cd ~/w229 || exit 1
R=~/out229/raw/I229-negative-mass-sprite2
S=$R/final_summary.txt
: > $S
export CARGO_BUILD_JOBS=4
run() { # name, then the command
  local name=$1; shift
  echo "## $name: $*" >> $S
  "$@" > $R/final_$name.log 2>&1
  echo "exit $?" >> $R/final_$name.log
  echo "$name exit $(tail -n 1 $R/final_$name.log | cut -d' ' -f2)" >> $S
}
run fmt cargo fmt --check
run clippy_mutate nice -n 10 cargo clippy -j 4 --all-targets --features mutate -- -D warnings
run clippy_portable_mutate nice -n 10 cargo clippy -j 4 --all-targets --features portable,mutate -- -D warnings
run clippy_none nice -n 10 cargo clippy -j 4 --all-targets -- -D warnings
run test_mutate nice -n 10 cargo test --release -j 4 --features mutate --test implicit -- --nocapture --test-threads=4
run test_lib_mutate nice -n 10 cargo test --release -j 4 --features mutate --lib implicit
run test_portable_mutate nice -n 10 cargo test --release -j 4 --features portable,mutate --test implicit -- --nocapture --test-threads=4
run test_none nice -n 10 cargo test --release -j 4 --test implicit -- --nocapture --test-threads=4
run test_avx2_mutate env CARGO_TARGET_DIR=$HOME/target229-avx2 RUSTFLAGS="-C target-feature=+avx2,+fma" nice -n 10 cargo test --release -j 4 --features mutate --test implicit -- --nocapture --test-threads=4
echo done >> $S
