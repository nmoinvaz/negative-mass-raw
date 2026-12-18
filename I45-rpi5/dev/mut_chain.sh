#!/bin/bash
# usage: mut_chain.sh <check> <logfile> <mutation>...
cd /home/nathan/Source/negative-mass-i45/notes/ghost_admixture
chk=$1; log=$2; shift 2
for m in "$@"; do
  echo "== $chk --mutate=$m" >> "$log"
  nice -n 10 env OMP_NUM_THREADS=1 /home/nathan/Source/negative-mass-venv314/bin/python check_admix.py $chk --mutate=$m >> "$log" 2>&1
  echo "exit $?" >> "$log"
done
echo "CHAIN DONE" >> "$log"
