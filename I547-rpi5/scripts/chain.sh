#!/bin/bash
# usage: chain.sh   Waits for the planted confirmations (units nm-i547-bp0/1), requires CHECK P to pass, then runs stage K
# (two workers), then stage A (worker 0 at once, worker 1 when the 1 minute load is below 4). Stops at the first failure.
D=$HOME/Source/negative-mass-raw/I547-rpi5
NR=$HOME/Source/negative-mass-i547/phase2/nonradial
PY=$HOME/Source/negative-mass-venv314/bin/python
EX=$D/logs/exits.txt
while systemctl --user is-active --quiet nm-i547-bp0.service || systemctl --user is-active --quiet nm-i547-bp1.service; do sleep 15; done
( cd "$NR" && $PY indep_ell3_547_record.py --stage P ) > "$D/data/record_P.txt" 2>&1
rc=$?
echo "chain: record --stage P exit $rc" >> "$EX"
[ $rc -eq 0 ] || exit 1
$PY "$D/scripts/make_jobs.py" K || exit 1
CAP_S=28800 "$D/scripts/run_stage.sh" "$D/scripts/jobs_K.txt" 0 2 &
CAP_S=28800 "$D/scripts/run_stage.sh" "$D/scripts/jobs_K.txt" 1 2 &
wait
echo "chain: stage K done" >> "$EX"
$PY "$D/scripts/make_jobs.py" A || exit 1
CAP_S=23400 "$D/scripts/run_stage.sh" "$D/scripts/jobs_A.txt" 0 2 &
until [ "$(awk '{print int($1)}' /proc/loadavg)" -lt 4 ]; do sleep 30; done
CAP_S=23400 "$D/scripts/run_stage.sh" "$D/scripts/jobs_A.txt" 1 2 &
wait
echo "chain: stage A done" >> "$EX"
