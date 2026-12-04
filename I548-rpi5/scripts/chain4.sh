#!/bin/bash
# lane 2 after step 3: the rows of stage A from the far end of the list. run_stage.sh skips a row whose log exists, so lane 1
# (forward) and this worker (reverse) never run the same row.
D=$HOME/Source/negative-mass-raw/I548-rpi5
EX=$D/logs/exits.txt
until grep -q 'chain2:' "$D/ref6/logs/exits.txt" 2>/dev/null; do sleep 30; done
tac "$D/scripts/jobs_A1.txt" > "$D/scripts/jobs_A1r.txt"
CAP_S=21600 TMO=7200 "$D/scripts/run_stage.sh" "$D/scripts/jobs_A1r.txt" 0 1
echo "chain4: stage A reverse done" >> "$EX"
