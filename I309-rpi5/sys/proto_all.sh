#!/bin/bash
# usage: proto_all.sh   builds the three throwaway copies of walk() (variants/plain.rs: the Walker as it is; xrange.rs: with the
# x-range rule on the s coefficients; xrec.rs: with walk.rs's x recursion beside it), then times each and the baseline walkdump
# one after another (feature off), and diffs each walk line against walk.rs's
set -u
raw=$(cd "$(dirname "$0")/.." && pwd)
t=$HOME/Source/negative-mass-i309-target/proto_all_off
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 CARGO_TARGET_DIR=$t
mkdir -p "$t/variants"
for v in plain xrange xrec; do
  cp "$raw/sys/proto_all/variants/$v.rs" "$raw/sys/proto_all/src/main.rs" || exit 3
  (cd "$raw/sys/proto_all" && nice -n 10 cargo build --release --offline -j 2) > "$raw/proto_all_build_$v.log" 2>&1 || exit 4
  cp "$t/release/proto_all" "$t/variants/$v" || exit 5
done
walk_lines() { grep -E '^[a-z].*steps=|^cases=' "$1"; }
for v in walkrs plain xrange xrec; do
  bin=$t/variants/$v
  [ $v = walkrs ] && bin=$HOME/Source/negative-mass-i309-target/base_walkdump/walkdump_off
  nice -n 10 /usr/bin/time -o "$raw/proto_all_$v.time" -f "user %U sys %S wall %e s" "$bin" > "$raw/proto_all_$v.log"
  echo "$v exit $?"
  if [ $v != walkrs ]; then diff <(walk_lines "$raw/proto_all_walkrs.log") <(walk_lines "$raw/proto_all_$v.log") > "$raw/proto_all_$v.diff"; fi
done
for v in walkrs plain xrange xrec; do
  echo "$v: $(cat "$raw/proto_all_$v.time")$([ $v = walkrs ] || echo ", walks that differ: $(grep -c '^>' "$raw/proto_all_$v.diff")")"
done
