#!/bin/bash
# run_track.sh NAME ARGS...   (called by the queue worker, which exports R559 NR PY and the thread variables)
# Runs `chain559.py track ARGS --out=runs/NAME.json`, then `report` on it (runs/NAME.report.txt). Exit status: the track's if it fails, else the report's
# (0: every check passes, 1: a check fails).
name=$1; shift
cd "$NR" || exit 2
"$PY" -u chain559.py track "$@" --out="$R559/runs/$name.json" || exit $?
"$PY" -u chain559.py report --tracks="$R559/runs/$name.json" --out="$R559/runs/$name.report.txt"
