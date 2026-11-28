#!/bin/sh
# full multidouble suite, default then portable backend; 2 compile jobs, 2 test threads, nice 10
R=$HOME/Source/negative-mass-raw/I215-mac
cd $HOME/Source/negative-mass-i215-libs/multidouble || exit 1
export RUST_TEST_THREADS=2
nice -n 10 cargo test --release -j 2 > "$R/after_multidouble_default_full.log" 2>&1
echo "exit $?" >> "$R/after_multidouble_default_full.log"
nice -n 10 cargo test --release --features portable -j 2 > "$R/after_multidouble_portable_full.log" 2>&1
echo "exit $?" >> "$R/after_multidouble_portable_full.log"
