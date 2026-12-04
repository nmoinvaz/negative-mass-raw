#!/bin/bash
# lane 1 of #548: the pilot (row 131, Im s 0.99625) first, then the other 28 rows of stage A. Stops when the pilot's starts take
# more than 450 s (README: "Pilot").
D=$HOME/Source/negative-mass-raw/I548-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
EX=$D/logs/exits.txt
head -n 1 "$D/scripts/jobs_A.txt" > "$D/scripts/jobs_A0.txt"
tail -n +2 "$D/scripts/jobs_A.txt" > "$D/scripts/jobs_A1.txt"
CAP_S=21600 TMO=3600 "$D/scripts/run_stage.sh" "$D/scripts/jobs_A0.txt" 0 1
$PY "$D/scripts/gate.py" PILOT >> "$D/logs/gate.txt" 2>&1 || { echo "chain1: pilot gate failed, stage A not continued" >> "$EX"; exit 1; }
CAP_S=21600 TMO=7200 "$D/scripts/run_stage.sh" "$D/scripts/jobs_A1.txt" 0 1
echo "chain1: stage A done" >> "$EX"
