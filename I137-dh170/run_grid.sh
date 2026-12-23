#!/bin/bash
# usage: run_grid.sh Le|Rodal ; the grid, then the bisection of each count change (from I137-dh170/)
cd "$HOME/Source/negative-mass-i137/notes/warp" || exit 1
W=$1
R="$HOME/Source/negative-mass-raw/I137-dh170"
L=$(echo "$W" | tr 'A-Z' 'a-z')
export OMP_NUM_THREADS=1
nice -n 19 "$HOME/Source/negative-mass-venv314/bin/python" -u he_type3_speeds.py --run="$W" --out="$R/jsonl/$L.jsonl" --dps=50,90 >> "$R/logs/$L.log" 2>&1
echo "grid $W exit $?" >> "$R/logs/exits.txt"
nice -n 19 "$HOME/Source/negative-mass-venv314/bin/python" -u he_type3_speeds.py --bisect="$W" --out="$R/jsonl/$L.jsonl" --rel=2e-5 --dps=50,90 >> "$R/logs/$L.log" 2>&1
echo "bisect $W exit $?" >> "$R/logs/exits.txt"
