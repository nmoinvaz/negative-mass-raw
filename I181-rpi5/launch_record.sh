#!/bin/bash
# Run of record for #181: the checks with every control, then the read-only closure reference (#162).
# Usage: launch_record.sh N   (N = run number; logs are never overwritten)
N=${1:-01}
RAW=$HOME/Source/negative-mass-raw/I181-rpi5
WT=$HOME/Source/negative-mass-i181
PY=$HOME/Source/negative-mass-venv314/bin/python
LOG=$RAW/logs
[ -e "$LOG/run_$N.log" ] && { echo "run_$N.log exists" >&2; exit 2; }
mkdir -p "$LOG/run_${N}_ctl"
cd "$WT" || exit 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -Is > "$LOG/run_$N.start"
/usr/bin/time -v nice -n 10 "$PY" notes/warp/sum_products_cc.py --logdir="$LOG/run_${N}_ctl" > "$LOG/run_$N.log" 2> "$LOG/run_$N.time"
echo $? > "$LOG/run_$N.rc"
date -Is > "$LOG/run_$N.end"
/usr/bin/time -v nice -n 10 "$PY" notes/warp/bessel_closure.py --no-controls > "$LOG/bessel_closure_ref_$N.log" 2> "$LOG/bessel_closure_ref_$N.time"
echo $? > "$LOG/bessel_closure_ref_$N.rc"
date -Is > "$LOG/bessel_closure_ref_$N.end"
