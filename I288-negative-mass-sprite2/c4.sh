#!/bin/bash
# C4 (DESIGN.md): no git source in the new tree; controls on the base tree
export CARGO_HOME=/.sprite/languages/rust/cargo
NEW=$HOME/w288/phase2/nonradial/taylor_polar
BASE=$HOME/scratch288/base_hash_tree/phase2/nonradial/taylor_polar
cd "$NEW"
for f in none lib_plane complex lib_plane,complex; do
  if [ "$f" = none ]; then a=(); else a=(--features "$f"); fi
  echo "\$ cargo tree --locked -e all ${a[*]}"
  cargo tree --locked -e all "${a[@]}" > /tmp/c4_tree.txt 2>&1; rc=$?
  echo "exit $rc; lines $(wc -l < /tmp/c4_tree.txt); lines naming git: $(grep -c 'git' /tmp/c4_tree.txt)"
  grep -E "^[│├└ ─]*(multishoot|multidouble|multisolver) v" /tmp/c4_tree.txt | sed 's/^[│├└─ ]*//' | sort -u
done
echo '$ grep -c git+ Cargo.lock (new tree)'; grep -c 'git+' "$NEW/Cargo.lock"
echo '$ grep -rn lib_table src (new tree)'; grep -rn lib_table "$NEW/src"; echo "grep exit $?"
echo '$ cargo build --release --locked --features lib_table (new tree)'
cargo build --release --locked --features lib_table --target-dir "$HOME/scratch288/target_x" 2>&1 | tail -3; echo "exit ${PIPESTATUS[0]}"
echo '--- controls on the base tree (a0aa8dd + the jtablehash patch to main.rs)'
cd "$BASE"
echo '$ cargo tree --locked -e all --features lib_table | grep git'
cargo tree --locked -e all --features lib_table 2>&1 | grep 'git'; echo "grep exit ${PIPESTATUS[1]}"
echo '$ grep -c git+ Cargo.lock (base tree)'; grep -c 'git+' "$BASE/Cargo.lock"
