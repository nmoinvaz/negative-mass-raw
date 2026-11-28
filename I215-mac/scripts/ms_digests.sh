#!/bin/sh
# multishoot's implicit, plane and plane_complex suites with their printed digests, before (main 75d1e1e, worktree
# multishoot-base) and after (feat/real-trait), on the default and the portable backend; 2 compile jobs, 2 test threads
R=$HOME/Source/negative-mass-raw/I215-mac
L=$HOME/Source/negative-mass-i215-libs
export RUST_TEST_THREADS=2
run() { # label dir features
  cd "$2" || exit 1
  nice -n 10 cargo test --release -j 2 $3 --test implicit --test plane --test plane_complex -- --nocapture > "$R/$1.log" 2>&1
  echo "exit $?" >> "$R/$1.log"
}
run before_multishoot_default_digests "$L/multishoot-base" ""
run after_multishoot_default_digests "$L/multishoot" ""
run before_multishoot_portable_digests "$L/multishoot-base" "--features portable"
run after_multishoot_portable_digests "$L/multishoot" "--features portable"
