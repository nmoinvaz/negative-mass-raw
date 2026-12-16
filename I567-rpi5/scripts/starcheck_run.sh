#!/bin/bash
# S1 of Amendment 3: the neighbour build against the own build; exit codes in runs/starcheck_exits.txt
source "$(dirname "$0")/env567.sh"
cd "$NR" || exit 2
export CP_SNAP=$R567/stars567/snap_s1
: > "$R567/runs/starcheck_exits.txt"
for al in 1.01258 1.01265; do
  for m in clean build_wrong; do
    arg=; [ $m = build_wrong ] && arg=--mutate=build_wrong
    nice -n 10 $PY -u ksheet567.py starcheck --alpha=$al $arg > "$R567/runs/starcheck_${al}_$m.log" 2>&1
    echo "$al $m exit $?" >> "$R567/runs/starcheck_exits.txt"
  done
done
