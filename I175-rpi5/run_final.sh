#!/bin/bash
# run_final.sh N: the default check and the controls, one log RAW/logs/final_run<N>.log, exit codes at the end.
RAW=$(cd "$(dirname "$0")" && pwd); N=$1
PY=$HOME/Source/negative-mass-venv314/bin/python; S=$HOME/Source/negative-mass-i175/notes/warp/three_scalars_cert.py
cases=PLANT,PLANT2,R2,R3,K22
log=$RAW/logs/final_run$N.log
[ -e "$log" ] && { echo "refusing: $log exists" >&2; exit 2; }
{
echo "## status of every Singular run"; $PY $S status --raw=$RAW
echo; echo "## check --case=$cases"; nice -n 10 $PY $S check --case=$cases --raw=$RAW; echo "exit $?"
echo; echo "## controls --case=$cases"; nice -n 10 $PY $S controls --case=$cases --raw=$RAW; echo "exit $?"
} > "$log" 2>&1
