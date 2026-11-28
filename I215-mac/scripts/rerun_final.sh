#!/bin/sh
# after the multidouble fix (5c97880): the after-digest runs again, then the full suites of both libraries;
# 2 compile jobs, 2 test threads, nice 10, one run at a time
R=$HOME/Source/negative-mass-raw/I215-mac
L=$HOME/Source/negative-mass-i215-libs
export RUST_TEST_THREADS=2
run() { # label dir cargo-args
  cd "$2" || exit 1
  nice -n 10 cargo test --release -j 2 $3 > "$R/$1.log" 2>&1
  echo "exit $?" >> "$R/$1.log"
}
D="--test implicit --test plane --test plane_complex -- --nocapture"
run after_multishoot_default_digests "$L/multishoot" "$D"
run after_multishoot_portable_digests "$L/multishoot" "--features portable $D"
run after_multisolver_default_locate "$L/multisolver" "--test locate -- --nocapture"
run after_multisolver_portable_locate "$L/multisolver" "--features portable --test locate -- --nocapture"
run after_multishoot_default_full "$L/multishoot" ""
run after_multishoot_mutate_full "$L/multishoot" "--features mutate"
run after_multisolver_default_full "$L/multisolver" ""
run after_multisolver_portable_full "$L/multisolver" "--features portable"
