#!/bin/bash
# equiv check unmutated, then each mutation; exit codes to the log
cd ~/Source/negative-mass-i45/notes/ghost_admixture
D=/tmp/claude-1000/s/171777348423/scratchpad/dev
export OMP_NUM_THREADS=1
for m in none ghostsign_ham ghostdrop_slice ghostsign_slice ghost_speed; do
  echo "== equiv --mutate=$m"
  nice -n 10 ~/Source/negative-mass-venv314/bin/python check_admix.py equiv --mutate=$m 2>&1 | cut -c1-200
  echo "exit ${PIPESTATUS[0]}"
done
