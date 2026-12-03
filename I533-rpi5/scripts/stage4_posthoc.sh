#!/bin/bash
# Stage 4 (post hoc, not in the README's registered list): profile distance of the raw 16000-cell star from the
# extrapolated one at the zero's nodes, to read the shift per unit profile distance. Diagnostics, no bar.
. "$(dirname "$0")/lib.sh"
grep -q "stage3 done" $HERE/logs/exits.txt || { echo "stage 3 not done"; exit 2; }
S4=logs/stage4; M=$HERE/data/real
run $S4 diff_raw16000_130_L60_N541 0 $OWN diff --bg $M/own130_raw16000.npz --bg2 $M/own130.npz --N 541 --L 60
run $S4 diff_raw16000_110_L50_N451 0 $OWN diff --bg $M/own110_raw16000.npz --bg2 $M/own110.npz --N 451 --L 50
echo "stage4 done" >> $HERE/logs/exits.txt
