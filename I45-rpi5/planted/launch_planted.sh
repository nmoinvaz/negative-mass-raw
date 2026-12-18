#!/bin/bash
# planted hyperbola and circle through the bisection at dx = 1e-4, Lg = 0.0125, bound 5e-8 (design §6, unchanged)
R=/home/nathan/Source/negative-mass-raw/I45-rpi5
A=/home/nathan/Source/negative-mass-i45/notes/ghost_admixture
export OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=/tmp/claude-1000/s/171777348423/scratchpad/nbcache_i45 PYTHONDONTWRITEBYTECODE=1
mkdir -p $NUMBA_CACHE_DIR $R/planted/dx1e-4
cd $A
nice -n 10 /home/nathan/Source/negative-mass-venv314/bin/python check_admix.py planted --dx=1e-4 --Lg=0.0125 \
  --outdir=$R/planted/dx1e-4 > $R/planted/planted.log 2>&1
echo $? > $R/planted/planted.rc
