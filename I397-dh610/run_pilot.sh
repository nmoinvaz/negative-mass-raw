#!/bin/bash
# the pilot of #411/#397: one X = 30 point at h = 0.0025, B = 0.156, A = p*_h (1 - 1e-6), under /usr/bin/time -v, stop condition 3 h (timeout, rc 124).
# usage: run_pilot.sh   (started as the transient unit nm-i397-pilot)
set -u
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
R=~/Source/negative-mass-raw/I397-dh610
ts=$(date +%Y%m%dT%H%M%S)
mkdir -p $R/logs
echo "$(date +%FT%T) start pilot" >> $R/logs/pilot_status.txt
/usr/bin/time -v -o $R/logs/pilot_$ts.time timeout 10800 ~/Source/negative-mass-venv314/bin/python ~/Source/negative-mass-i397/notes/wormhole_evolution/settled_mass_prompt_edge0025.py pilot --raw=$R --B=0.156 --h=0.0025 > $R/logs/pilot_$ts.log 2> $R/logs/pilot_$ts.err
rc=$?
echo "$(date +%FT%T) end pilot rc $rc" >> $R/logs/pilot_status.txt
