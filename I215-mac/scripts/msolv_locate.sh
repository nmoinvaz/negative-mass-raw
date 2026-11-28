#!/bin/sh
# multisolver's locate suite with its printed fingerprint, before (aac5741, worktree multisolver-base) and after
# (feat/real-trait), default and portable backend; 2 compile jobs, 2 test threads
R=$HOME/Source/negative-mass-raw/I215-mac
L=$HOME/Source/negative-mass-i215-libs
export RUST_TEST_THREADS=2
run() { # label dir features
  cd "$2" || exit 1
  nice -n 10 cargo test --release -j 2 $3 --test locate -- --nocapture > "$R/$1.log" 2>&1
  echo "exit $?" >> "$R/$1.log"
}
run before_multisolver_default_locate "$L/multisolver-base" ""
run after_multisolver_default_locate "$L/multisolver" ""
run before_multisolver_portable_locate "$L/multisolver-base" "--features portable"
run after_multisolver_portable_locate "$L/multisolver" "--features portable"
