#!/bin/bash
# RR1 (second attempt): the first (logs/RR1_real_px_comp.log) stopped because I527-rpi5/stars520/snap on the Mac holds only a1.01265;
# on the rpi5 the strip stars there are untracked copies of I520-rpi5's committed stars (same sha256). snap_rr1/ holds those copies.
source "$HOME/Source/negative-mass-raw/I539-mac-review/env.sh"
export R539=$HOME/Source/negative-mass-raw/I539-rpi5 CP_SNAP=$RV/snap_rr1
cd "$NR" || exit 2
L=$RV/logs/RR1b_real_px_comp.log; [ -e "$L" ] && { echo "$L exists"; exit 3; }
nice -n 10 "$PY" compact_polar_moment539.py real --px --quad comp > "$L" 2>&1; echo "exit $?" >> "$L"
