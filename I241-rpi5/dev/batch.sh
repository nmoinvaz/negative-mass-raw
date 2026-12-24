#!/bin/bash
# the pre-run controls, their mutations, the planted scan, the runs of record and the record step; stops at the first unexpected result
WT=/home/nathan/Source/negative-mass-i241/notes/black_universe
RAW=/home/nathan/Source/negative-mass-raw/I241-rpi5
PY=/home/nathan/Source/negative-mass-venv314/bin/python
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd "$WT" || exit 1
run() { "$PY" -B evolve_endstate.py "$@" --raw="$RAW"; }
step() {   # step LOG ARGS...: must exit 0
    local log=$RAW/logs/$1; shift
    echo "$(date -u +%FT%TZ) $*"
    run "$@" > "$log" 2>&1 || { echo "stop: $* exit $?"; exit 1; }
}
fires() {  # fires NAME: the mutation must make its check fail, not crash
    local log=$RAW/logs/final_mut_$1.log rc
    echo "$(date -u +%FT%TZ) --mutate=$1"
    run controls --mutate="$1" > "$log" 2>&1; rc=$?
    [ $rc = 1 ] && grep -q '^\[FAIL\]' "$log" && ! grep -q Traceback "$log" || { echo "stop: $1 did not fail its check (exit $rc)"; exit 1; }
}
step final_controls.log controls --only=S1,S2,K0,K1,K2,K3,P1,P2,P3,P4,P5,V1
for m in Kpot yext shift nolnk cont_jump pot101 b1 beta0 match_x order1 noguard unknown_inf seqbound mbK onepiece noclamp nolimit; do fires $m; done
step final_planted.log planted
step runs.log runs
step record.log record
for m in gauge217 Vp_sign; do fires $m; done
step final_gauge.log gauge
echo "$(date -u +%FT%TZ) done"
