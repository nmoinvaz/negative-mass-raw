#!/bin/bash
# S6 Chebyshev check at selected (ell, c); usage: run_spectral.sh RAWDIR "ell c" ...
export RAW=$1; shift
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
for job in "$@"; do set -- $job; l=$1; c=$2
  nice -n 10 ~/venv/bin/python polar_mads.py spectral $l $c --ref=$RAW/results/mads_l${l}_${c}_R2.json --out=$RAW/results/spec_l${l}_${c}.json > $RAW/logs/spec_l${l}_${c}.out 2> $RAW/logs/spec_l${l}_${c}.err; echo "spectral l=$l c=$c exit $?" >> $RAW/logs/spectral_exits.txt
done
# second version (counts per resolution, polar_mads.md 0.6): the controls, then the members
