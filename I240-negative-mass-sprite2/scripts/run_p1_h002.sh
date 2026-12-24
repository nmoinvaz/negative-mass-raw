#!/bin/bash
# Amendment A1: P1 at h = 0.02 with bracket +-1e-4 (A*_h = 3.3e-5 is outside the declared +-3e-5). Starts when fewer than 4 job processes run.
source $HOME/out240/env.sh
cd $BU
while [ "$(pgrep -fc '^/home/sprite/venv/bin/python evolve_families.py')" -ge 4 ]; do sleep 5; done
s=$(date +%s)
nice -n 10 timeout 3000 $PY evolve_families.py job --family=pulse --pulse=P1 --h=0.02 --bracket=1e-4 --out=$R/runs/P1_h0.02 > $R/runs/P1_h0.02.log 2> $R/runs/P1_h0.02.err
echo "rc=$? wall_s=$(( $(date +%s)-s ))" >> $R/runs/P1_h0.02.log
