#!/bin/bash
# Run of record for #182: the checks with every control.
# Usage: launch_record.sh N   (N = run number; logs are never overwritten)
N=${1:-01}
RAW=$HOME/Source/negative-mass-raw/I182-rpi5
WT=$HOME/Source/negative-mass-i182
PY=$HOME/Source/negative-mass-venv314/bin/python
LOG=$RAW/logs
[ -e "$LOG/run_$N.log" ] && { echo "run_$N.log exists" >&2; exit 2; }
mkdir -p "$LOG/run_${N}_ctl"
cd "$WT" || exit 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
git rev-parse HEAD > "$LOG/run_$N.head"
sha256sum notes/warp/sum_products_c.py > "$LOG/run_$N.sha256"
date -Is > "$LOG/run_$N.start"
/usr/bin/time -v nice -n 10 "$PY" notes/warp/sum_products_c.py --logdir="$LOG/run_${N}_ctl" > "$LOG/run_$N.log" 2> "$LOG/run_$N.time"
echo $? > "$LOG/run_$N.rc"
date -Is > "$LOG/run_$N.end"
