#!/bin/bash
# the planted P12 of record, then (only if its report says 12 of 12 checks pass) the real track below 1.0175
set -a; source "$(dirname "$0")/env520.sh"; set +a
cd "$NR" || exit 2
nice -n 10 $PY -u compact_polar_branch520.py track --plant=P12 --variants=none --out=$R520/runs/plant12.json > $R520/logs/P12_record.log 2>&1
echo "P12_record track rc=$?"
nice -n 10 $PY -u compact_polar_branch520.py report --tracks=$R520/runs/plant12.json > $R520/runs/plant12_report.txt 2>&1
echo "P12_record report rc=$?"
if grep -q "^12 of 12 checks pass" $R520/runs/plant12_report.txt; then
  echo "P12 passes 12 of 12: starting the real track $(date -Is)"
  nice -n 10 $PY -u compact_polar_branch520.py track --variants=v8 --out=$R520/runs/real_track.json > $R520/logs/real_track.log 2>&1
  echo "real_track rc=$?"
else
  echo "P12 did not pass 12 of 12: the real track is NOT started"; exit 1
fi
