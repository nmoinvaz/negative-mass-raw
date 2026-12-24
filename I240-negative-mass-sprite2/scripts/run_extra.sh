#!/bin/bash
# Extra (not in the design's list): P2 and P3 at h = 0.0025, X = 26 (as amendment A2)
source $HOME/out240/env.sh
cd $BU
name=$1; pulse=$2
s=$(date +%s)
nice -n 10 timeout 3000 $PY evolve_families.py job --family=pulse --pulse=$pulse --h=0.0025 --X=26 --out=$R/runs/$name > $R/runs/$name.log 2> $R/runs/$name.err
echo "rc=$? wall_s=$(( $(date +%s)-s ))" >> $R/runs/$name.log
