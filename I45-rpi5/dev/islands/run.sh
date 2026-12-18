#!/bin/bash
D=/tmp/claude-1000/s/171777348423/scratchpad/dev
export OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=$D/nbcache PYTHONDONTWRITEBYTECODE=1
PY=/home/nathan/Source/negative-mass-venv314/bin/python
cd $D
nice -n 10 $PY scan_islands.py 1e-3 0.05 0.18536889422684907 $D/islands/dx1e-3.jsonl
nice -n 10 $PY scan_islands.py 4e-4 0.05 0.1850259447470307 $D/islands/dx4e-4.jsonl
nice -n 10 $PY scan_islands.py 2e-4 0.025 0.18502594139426945 $D/islands/dx2e-4.jsonl
echo done > $D/islands/rc
