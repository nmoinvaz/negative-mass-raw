#!/bin/bash
# usage: run_controls.sh NAME... ; one --mutate run per name, log in controls/NAME.log (from I137-dh170/)
cd "$HOME/Source/negative-mass-i137/notes/warp" || exit 1
for n in "$@"; do
  nice -n 19 env OMP_NUM_THREADS=1 "$HOME/Source/negative-mass-venv314/bin/python" -u he_type3_speeds.py --mutate="$n" \
    ${BRACKETS:+--brackets=$BRACKETS} > "$HOME/Source/negative-mass-raw/I137-dh170/controls/$n.log" 2>&1
  echo "$n exit $?" >> "$HOME/Source/negative-mass-raw/I137-dh170/controls/exits.txt"
done
