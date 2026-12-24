#!/bin/bash
# Amendment A2: P1 at h = 0.0025 with X = 26 (the X = 16 job found no departure at A = 5.127e-07 within t = 22.6)
source $HOME/out240/env.sh
cd $BU
s=$(date +%s)
nice -n 10 timeout 3000 $PY evolve_families.py job --family=pulse --pulse=P1 --h=0.0025 --X=26 --out=$R/runs/P1_h0.0025 > $R/runs/P1_h0.0025.log 2> $R/runs/P1_h0.0025.err
echo "rc=$? wall_s=$(( $(date +%s)-s ))" >> $R/runs/P1_h0.0025.log
