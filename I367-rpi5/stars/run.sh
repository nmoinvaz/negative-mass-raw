#!/usr/bin/env bash
# run from phase2/nonradial of the worktree
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
/usr/bin/time -f "wall %es cpu %Us rss %MkB" -o $HOME/Source/negative-mass-raw/I367-rpi5/stars/time.txt nice -n 10 ~/Source/negative-mass-venv314/bin/python compact_polar.py stars --out $HOME/Source/negative-mass-raw/I367-rpi5/stars --targets 1.100000,1.150000,1.170000,1.200000,1.250000,1.300000,1.400000,1.500000,1.600000,1.700000,1.800000,1.900000,2.000000,2.100000,2.200000,2.300000,2.400000,2.500000,2.600000,2.700000,2.800000,2.900000,3.000000,3.100000,3.200000,3.300000,3.400000,3.500000,3.600000,3.700000,3.800000,3.900000,4.000000,4.015000,4.01790625 > $HOME/Source/negative-mass-raw/I367-rpi5/stars/stars.log 2>&1
echo $? > $HOME/Source/negative-mass-raw/I367-rpi5/stars/rc
