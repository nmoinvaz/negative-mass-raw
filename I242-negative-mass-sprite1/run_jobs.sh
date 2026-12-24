#!/bin/bash
# runs jobs.txt, 4 at a time, nice 10, one thread each; each job writes logs/<name>.log and results/<name>.json
R=$(dirname "$(readlink -f "$0")")
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i242_numba
cd ~/w242/notes/black_universe
run() { line="${1//RESDIR/$R/results}"; name=$(echo "$line" | sed 's/.*ap_\(l[12]_[^ ]*\)\.json/\1/'); nice -n 10 ~/venv/bin/python -I polar_complex.py $line > $R/logs/$name.log 2>&1; echo "$name exit $?" >> $R/logs/_exits.txt; }
export -f run; export R
cat $R/jobs.txt | xargs -P 4 -I{} bash -c 'run "{}"'
