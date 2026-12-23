#!/bin/bash
# the runs of record of #237 and their mutations; usage: record.sh OUTDIR
cd ~/Source/negative-mass-i237/notes/black_universe || exit 2
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PY=~/Source/negative-mass-venv314/bin/python
R=$1
run() {
    log=$R/$1.log; shift
    echo "\$ python bounce_evolve.py $* --raw=DIR/runs" > "$log"
    nice -n 10 $PY bounce_evolve.py "$@" --raw="$R/runs" >> "$log" 2>&1
    echo "[exit $?]" >> "$log"
}
run analyze analyze
run mut_time_unit analyze --only=E1,R1 --mutate=time_unit
run mut_amp_big analyze --only=L1 --mutate=amp_big
run mut_eq_exact analyze --only=L2 --mutate=eq_exact
run mut_full_field analyze --only=L2 --mutate=full_field
