#!/bin/bash
# Mac (aarch64) checks of the #358 change in ./multidouble: the new test file, fmt, clippy (mutate, portable,mutate,
# f128,mutate), the libm scan and doc, as lint.yml runs them. Output in ./mac_gates.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); OUT=$HERE/mac_gates; mkdir -p "$OUT"; cd "$HERE/multidouble" || exit 2
r() { local n=$1; shift; nice -n 10 "$@" > "$OUT/$n.log" 2>&1; echo "$n $?" >> "$OUT/rc.txt"; }
: > "$OUT/rc.txt"
r test_scalar_series cargo test --release -j 2 --features mutate --test scalar_series -- --test-threads 2
r test_scalar_series_portable cargo test --release -j 2 --features portable,mutate --test scalar_series -- --test-threads 2
r fmt cargo fmt --check
r clippy_mutate cargo clippy -j 2 --all-targets --features mutate -- -D warnings
r clippy_portable cargo clippy -j 2 --all-targets --features portable,mutate -- -D warnings
r clippy_f128 cargo clippy -j 2 --all-targets --features f128,mutate -- -D warnings
r libm_scan python3 scripts/libm_scan.py -- --features mutate
RUSTDOCFLAGS="-D warnings" r doc cargo doc -j 2 --no-deps --features portable,mutate
cat "$OUT/rc.txt"
