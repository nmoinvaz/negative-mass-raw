#!/bin/bash
# usage: chain_boxes.sh NAME   waits for done/NAME.rc, writes lists/NAME_boxes.txt with `boxes` (CB, and SB at a bracket) and starts a queue worker on it
source "$(dirname "$0")/env505.sh"
NAME=$1
until [ -f "$R505/done/$NAME.rc" ]; do sleep 30; done
cd "$NR" && PYTHONPATH=$NR $PY compact_polar_onset505.py boxes --tracks="$R505/runs/$NAME.json" --out="$R505/lists/${NAME}_boxes.txt" > "$R505/logs/boxes_list_$NAME.log" 2>&1
systemd-run --user --unit="nm-i505-${NAME}-boxes" --property=Nice=10 --collect bash "$R505/scripts/launch_I505.sh" "${NAME}_boxes.txt"
