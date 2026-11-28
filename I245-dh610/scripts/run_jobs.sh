#!/bin/bash
# usage: run_jobs.sh JOBFILE OUTDIR LOGDIR NPAR   (each line of JOBFILE: arguments of `sh02_second_code.py run`; a run over 2 h is stopped)
SC=$HOME/Source/negative-mass-i245/notes/wormhole_evolution/sh02_second_code.py
PY=$HOME/Source/negative-mass-venv314/bin/python
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-/tmp/nm-i245-numba}
mkdir -p "$2" "$3"
cat "$1" | xargs -P "$4" -I{} bash -c 'a="{}"; tag=$(echo "$a" | tr -d "-" | tr " =" "__"); timeout 7200 nice -n 10 '"$PY"' '"$SC"' run $a --out='"$2"' >> '"$3"'/log_$tag.txt 2>&1; echo "$a rc=$?" >> '"$3"'/rc.txt'
