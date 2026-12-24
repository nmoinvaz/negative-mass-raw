#!/bin/bash
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
for job in "2 0.5 L_sign" "1 0.5 kappa"; do set -- $job
  nice -n 10 ~/venv/bin/python polar_mads.py spectral $1 $2 --ref=$RAW/results/mads_l${1}_${2}_R2.json --mutate=$3 --out=$RAW/results/ctl_spec_l${1}_${2}_$3.json > $RAW/logs/ctl_spec_l${1}_${2}_$3.out 2> $RAW/logs/ctl_spec_l${1}_${2}_$3.err; echo "control spectral l=$1 c=$2 --mutate=$3 exit $?" >> $RAW/logs/spectral_exits.txt
done
for job in "2 10.0" "2 0.5" "2 3.0" "2 1.0" "2 5.0" "2 0.1" "2 0.2" "2 2.0" "2 0.03" "1 0.5" "1 10.0" "1 2.0" "1 0.1" "1 1.0" "1 3.0" "1 5.0" "1 0.2" "1 0.03"; do set -- $job; l=$1; c=$2
  nice -n 10 ~/venv/bin/python polar_mads.py spectral $l $c --ref=$RAW/results/mads_l${l}_${c}_R2.json --out=$RAW/results/spec_l${l}_${c}.json > $RAW/logs/spec_l${l}_${c}.out 2> $RAW/logs/spec_l${l}_${c}.err; echo "spectral l=$l c=$c exit $?" >> $RAW/logs/spectral_exits.txt
done
