#!/bin/bash
# controls added after the limit failure (polar_mads.md sec. 2), each once
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
run() { name=$1; shift; nice -n 10 ~/venv/bin/python polar_mads.py "$@" > $RAW/logs/ctl_$name.out 2> $RAW/logs/ctl_$name.err; echo "$name: polar_mads.py $* -> exit $?" >> $RAW/logs/controls_exits.txt; }
run limitreal_L_sign limitreal 2 --mutate=L_sign
run spectral_L_sign spectral 2 0.5 --ref=$RAW/results/mads_l2_0.5_R2.json --mutate=L_sign --out=$RAW/results/ctl_spec_l2_0.5_L_sign.json
run spectral_kappa spectral 1 0.5 --ref=$RAW/results/mads_l1_0.5_R2.json --mutate=kappa --out=$RAW/results/ctl_spec_l1_0.5_kappa.json
