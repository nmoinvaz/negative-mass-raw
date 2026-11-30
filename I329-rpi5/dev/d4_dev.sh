#!/bin/bash
# Development runs at D = 4, h = 0.02 (cheap): planted stall projection, planted noise run, with their mutations. Lane B's python is paused meanwhile.
RAW=$HOME/Source/negative-mass-raw/I329-rpi5; NR=$HOME/Source/negative-mass-i329/notes/wormhole_evolution; PY=$HOME/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1; cd $NR; D=$RAW/dev/d4; mkdir -p $D
P=$(pgrep -f "^$PY -u extended_bisect_fine.py fbisect --D=5"); trap 'kill -CONT $P' EXIT; kill -STOP $P
PC=4.7527725341106454e-05
nice -n 10 $PY extended_bisect_fine.py fps --D=4 --h=0.02 --pc=$PC --tmax=17 --shift=5e-14 --out=$D/ps1 > $D/ps1.log 2>&1; echo rc $? >> $D/ps1.log
nice -n 10 $PY extended_bisect_fine.py fps --D=4 --h=0.02 --pc=$PC --tmax=17 --shift=5e-14 --mutate=ps_shift2 --out=$D/ps1_mut > $D/ps1_mut.log 2>&1; echo rc $? >> $D/ps1_mut.log
nice -n 10 $PY extended_bisect_fine.py fstall --D=4 --h=0.02 --pc=$PC --tmax=17 --k0=0 --k1=8 --noise=1 --out=$D/stall > $D/stall.log 2>&1; echo rc $? >> $D/stall.log
for m in noise_x10 noise_off; do nice -n 10 $PY extended_bisect_fine.py fstall --D=4 --h=0.02 --pc=$PC --tmax=17 --k0=0 --k1=2 --noise=1 --mutate=$m --out=$D/stall_$m > $D/stall_$m.log 2>&1; echo rc $? >> $D/stall_$m.log; done
touch $D/done
