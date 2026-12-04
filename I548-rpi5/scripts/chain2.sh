#!/bin/bash
# lane 2 of #548: planted controls of step 3 (gate P3), step 2 (stage C), #6's solver on the known zeros (gate KN), then
# on the candidates and the `ell` mutations. Starts when the 1 minute load is below 4. Stops at a failed gate.
D=$HOME/Source/negative-mass-raw/I548-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
RS=$D/scripts/run_stage.sh
EX=$D/logs/exits.txt
EX3=$D/ref6/logs/exits.txt
mkdir -p "$D/ref6/logs"
until [ "$(awk '{print int($1)}' /proc/loadavg)" -lt 4 ]; do sleep 30; done
CAP_S=21600 "$RS" "$D/scripts/jobs_P3.txt" 0 1 ref6/logs
$PY "$D/scripts/gate.py" P3 >> "$D/ref6/logs/gate.txt" 2>&1 || { echo "chain2: gate P3 failed, stopped" >> "$EX3"; exit 1; }
CAP_S=21600 TMO=7200 "$RS" "$D/scripts/jobs_C.txt" 0 1
echo "chain2: stage C done" >> "$EX"
head -n 2 "$D/scripts/jobs_S3.txt" > "$D/scripts/jobs_S3a.txt"
tail -n +3 "$D/scripts/jobs_S3.txt" > "$D/scripts/jobs_S3b.txt"
CAP_S=21600 TMO=7200 "$RS" "$D/scripts/jobs_S3a.txt" 0 1 ref6/logs
$PY "$D/scripts/gate.py" KN >> "$D/ref6/logs/gate.txt" 2>&1 || { echo "chain2: gate KN failed, the candidates were not run" >> "$EX3"; exit 1; }
CAP_S=21600 TMO=7200 "$RS" "$D/scripts/jobs_S3b.txt" 0 1 ref6/logs
echo "chain2: step 3 done" >> "$EX3"
