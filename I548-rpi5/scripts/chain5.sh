#!/bin/bash
# lane B of #548, in the place of the reverse-row worker once it has finished its row: step 3 route B (README, contingent on route A
# failing X). Planted cone controls first (gate NP), then the known upper zero (gate NK), then c03, c04 and the `ell` mutation, all
# on the needle/ star copy. Afterwards it takes rows of stage A from the far end, as chain4 did, until lane 1 meets it.
D=$HOME/Source/negative-mass-raw/I548-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
RS=$D/scripts/run_stage.sh
EX=$D/logs/exits.txt
EX3=$D/ref6/logs/exits.txt
until grep -q 'chain4: stage A reverse done' "$EX" 2>/dev/null; do sleep 20; done
head -n 4 "$D/scripts/jobs_B.txt" > "$D/scripts/jobs_B1.txt"
sed -n 5p "$D/scripts/jobs_B.txt" > "$D/scripts/jobs_B2.txt"
tail -n +6 "$D/scripts/jobs_B.txt" > "$D/scripts/jobs_B3.txt"
CAP_S=21600 TMO=600 "$RS" "$D/scripts/jobs_B1.txt" 0 1 ref6/logs
$PY "$D/scripts/gate.py" NP >> "$D/ref6/logs/gate.txt" 2>&1 || { echo "chain5: gate NP failed, route B stopped" >> "$EX3"; exit 1; }
CAP_S=21600 TMO=7200 "$RS" "$D/scripts/jobs_B2.txt" 0 1 ref6/logs
$PY "$D/scripts/gate.py" NK >> "$D/ref6/logs/gate.txt" 2>&1 || { echo "chain5: gate NK failed, the candidates were not run on route B" >> "$EX3"; exit 1; }
CAP_S=21600 TMO=7200 "$RS" "$D/scripts/jobs_B3.txt" 0 1 ref6/logs
echo "chain5: route B done" >> "$EX3"
tac "$D/scripts/jobs_A1.txt" > "$D/scripts/jobs_A1r2.txt"
CAP_S=21600 TMO=7200 "$RS" "$D/scripts/jobs_A1r2.txt" 0 1
echo "chain5: stage A reverse done" >> "$EX"
