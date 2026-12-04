#!/bin/bash
# RR1, RR2: #539's P-X record and planted checks rerun on the Mac (reads I539-rpi5/rec539; star snapshots of I527-rpi5, read only).
source "$HOME/Source/negative-mass-raw/I539-mac-review/env.sh"
export R539=$HOME/Source/negative-mass-raw/I539-rpi5 CP_SNAP=$HOME/Source/negative-mass-raw/I527-rpi5/stars520/snap
cd "$NR" || exit 2
run() { L=$RV/logs/$1.log; shift; [ -e "$L" ] && { echo "$L exists"; return; }; nice -n 10 "$PY" compact_polar_moment539.py "$@" > "$L" 2>&1; echo "exit $?" >> "$L"; }
run RR2_planted planted
run RR2_planted_mut_drop_factor planted --mutate=drop_factor
run RR1_real_px_comp real --px --quad comp
