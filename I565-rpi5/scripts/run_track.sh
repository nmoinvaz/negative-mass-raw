#!/bin/bash
# run_track.sh NAME ARGS...   (called by the queue worker, which exports R565 R559 NR PY and the thread variables)
# Runs `thresh565.py track ARGS --out=runs/NAME.json`, then `report` on it (runs/NAME.report.txt).  Exit status: the track's if it fails, else the report's
# (0: every check passes, 1: a check fails).
name=$1; shift
cd "$NR" || exit 2
"$PY" -u thresh565.py track "$@" --out="$R565/runs/$name.json" || exit $?
"$PY" -u thresh565.py report --tracks="$R565/runs/$name.json" --out="$R565/runs/$name.report.txt"
