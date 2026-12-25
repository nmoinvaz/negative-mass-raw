#!/bin/bash
# Mac (aarch64) checks of the #356 change in ./multishoot: tests/implicit (pinned Auto digests), fmt, clippy (mutate,
# portable,mutate) and doc, as lint.yml runs them. Output in ./mac_gates.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); OUT=$HERE/mac_gates; mkdir -p "$OUT"; cd "$HERE/multishoot" || exit 2
r() { local n=$1; shift; nice -n 10 "$@" > "$OUT/$n.log" 2>&1; echo "$n $?" >> "$OUT/rc.txt"; }
: > "$OUT/rc.txt"
r test_implicit cargo test --release -j 2 --features mutate --test implicit -- --test-threads 2 --nocapture
r test_implicit_portable cargo test --release -j 2 --features portable,mutate --test implicit -- --test-threads 2
r fmt cargo fmt --check
r clippy_mutate cargo clippy -j 2 --all-targets --features mutate -- -D warnings
r clippy_portable cargo clippy -j 2 --all-targets --features portable,mutate -- -D warnings
RUSTDOCFLAGS="-D warnings" r doc cargo doc -j 2 --no-deps --features portable,mutate
cat "$OUT/rc.txt"
