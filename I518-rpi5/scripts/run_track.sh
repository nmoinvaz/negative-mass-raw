#!/bin/bash
# run_track.sh NAME ARGS...   (called by the queue worker, which exports R518 NR PY and the thread variables)
# Runs `track ARGS --out=runs/NAME.json`, then `report` on it (runs/NAME.report.txt). Exit status: the track's if it fails, else the report's
# (0: every check passes, 1: a check fails). A --start-json=F argument makes it wait (at most 2 h) until F holds an accepted start star.
name=$1; shift
for a in "$@"; do
  case $a in --start-json=*)
    f=${a#--start-json=}; n=0
    until jq -e '[.stars[]|select(.ok and .start)]|length>=1' "$f" >/dev/null 2>&1; do
      n=$((n+1)); [ $n -gt 360 ] && { echo "run_track $name: $f holds no start star after 2 h"; exit 5; }; sleep 20
    done;;
  esac
done
cd "$NR" || exit 2
"$PY" -u compact_polar_follow518.py track "$@" --out="$R518/runs/$name.json" || exit $?
"$PY" -u compact_polar_follow518.py report --tracks="$R518/runs/$name.json" --out="$R518/runs/$name.report.txt"
