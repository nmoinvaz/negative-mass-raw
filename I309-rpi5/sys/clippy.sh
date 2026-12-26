#!/usr/bin/env bash
# clippy.sh WORKTREE SCRATCH   clippy -D warnings on f402220's crate and the worktree's, feature off and on; then with
# needless_range_loop allowed, and without -D so every lint site is listed.
# Writes clippy_{base,branch}_{off,on}{,_allow}.log in the folder above this script.
set -u
wt=$1; scratch=$2
out=$(cd "$(dirname "$0")/.." && pwd)
crate=notes/warp/conical_global
mkdir -p "$scratch/base"
git -C "$wt" archive f402220 "$crate" | tar -x -C "$scratch/base"
for side in base branch; do
  dir=$wt/$crate; [ "$side" = base ] && dir=$scratch/base/$crate
  for feat in off on; do
    args=(--all-targets --locked --keep-going -j 2); [ "$feat" = on ] && args+=(--features locate_lib)
    for kind in strict allow list; do
      lint=(-D warnings); suffix=
      [ "$kind" = allow ] && lint+=(-A clippy::needless_range_loop) && suffix=_allow
      [ "$kind" = list ] && lint=() && suffix=_list
      log=$out/clippy_${side}_${feat}${suffix}.log
      (cd "$dir" && CARGO_TARGET_DIR=$HOME/Source/negative-mass-i309-target/clippy_$side \
        nice -n 10 cargo clippy "${args[@]}" -- "${lint[@]}") > "$log" 2>&1
      rc=$?
      echo "exit $rc" >> "$log"
      echo "$side $feat $kind: exit $rc"
    done
  done
done
