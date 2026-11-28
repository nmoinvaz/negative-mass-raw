#!/bin/sh
# the full multishoot suite on the branch: default, portable, mutate; 2 compile jobs, 2 test threads, nice 10
R=$HOME/Source/negative-mass-raw/I215-mac
cd $HOME/Source/negative-mass-i215-libs/multishoot || exit 1
export RUST_TEST_THREADS=2
for cfg in "default:" "portable:--features portable" "mutate:--features mutate"; do
  n=${cfg%%:*}; a=${cfg#*:}
  nice -n 10 cargo test --release -j 2 $a > "$R/after_multishoot_${n}_full.log" 2>&1
  echo "exit $?" >> "$R/after_multishoot_${n}_full.log"
done
