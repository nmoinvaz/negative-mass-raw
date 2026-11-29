#!/bin/zsh
# Pilot of #382: B = 0.2, h = 0.005, A = 0; stop condition 120 min of wall time. Not a record of the label.
export NUMBA_NUM_THREADS=1
HERE=${0:A:h}; cd $HERE; mkdir -p pilot logs
/usr/bin/time -l nice -n 10 gtimeout 7200 ~/Source/negative-mass/.venv/bin/python ~/Source/negative-mass-i382/notes/wormhole_evolution/settled_mass_prompt_fate.py point --B=0.2 --h=0.005 --A=0 --out=$HERE/pilot/B0.2_h0.005_A0 > logs/pilot.txt 2> logs/pilot_time.txt
echo "pilot exit $?" > logs/pilot_exit.txt
date >> logs/pilot_exit.txt
