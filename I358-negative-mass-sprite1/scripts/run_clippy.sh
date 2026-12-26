#!/bin/bash
export OMP_NUM_THREADS=1
L=$HOME/out358/raw/I358-negative-mass-sprite1
cd $HOME/lib358/multidouble
c() { name=$1; shift; ( env CARGO_TARGET_DIR=$HOME/lib358/t_clippy "$@" ) > $L/clippy_$name.log 2>&1; echo "exit $?" >> $L/clippy_$name.log; }
c default nice -n 10 cargo clippy --all-targets --features mutate -j 2 -- -D warnings
c avx2 env RUSTFLAGS="-C target-feature=+avx2,+fma" nice -n 10 cargo clippy --all-targets --features mutate -j 2 -- -D warnings
c portable nice -n 10 cargo clippy --all-targets --features portable,mutate -j 2 -- -D warnings
cargo fmt --check > $L/fmt_check.log 2>&1; echo "exit $?" >> $L/fmt_check.log
echo finished > $L/clippy_done
