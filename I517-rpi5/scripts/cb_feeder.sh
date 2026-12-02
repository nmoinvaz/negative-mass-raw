#!/bin/bash
# Runs the continuity boxes (CB) of a track that is still being written: regenerates lists/cb.txt from the track file, runs the queue worker on it, and repeats every 2 minutes
# until the track's rc file exists; then one last regeneration and pass.  Usage: scripts/cb_feeder.sh TRACK_JSON TRACK_JOB_NAME
HERE=$(cd "$(dirname "$0")/.." && pwd); TR=$1; JOB=$2
export R517=$HERE NR=$HOME/Source/negative-mass-i517/phase2/nonradial PY=$HOME/Source/negative-mass-venv314/bin/python CP_SNAP=$HERE/stars517/snap OMP_NUM_THREADS=1
unset RAW
while true; do
  fin=0; [ -f "$R517/done/$JOB.rc" ] && fin=1
  (cd "$NR" && $PY compact_polar_restart517.py boxes --tracks="$TR" --out="$R517/lists/cb.txt.new" > /dev/null 2>> "$R517/logs/cb_feeder.err") && mv "$R517/lists/cb.txt.new" "$R517/lists/cb.txt"
  [ -f "$R517/lists/cb.txt" ] && "$HERE/scripts/launch_I517.sh" cb.txt
  [ $fin = 1 ] && break
  sleep 120
done
echo "$(date -Is) cb_feeder end" >> "$R517/queue.log"
