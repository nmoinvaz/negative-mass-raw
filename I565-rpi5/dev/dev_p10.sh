#!/bin/bash
# dev run (not of record), second design: P10 with Re p = 0.05; $1 = end alpha; same call as lists/A.txt p10 and p10_stop
source ~/Source/negative-mass-raw/I565-rpi5/scripts/env565.sh
cd "$NR" || exit 2
end=$1
base="--zero=c03_1344 --plant=P10 --dir=down --start-alpha=1.1344 --ref0=0.0232 --r1-first=0.0043 --hmax=0.0015625 --h0=0.0015625 --variants=none --refine --ring-fit=0.8 --compass-a5 --a6"
"$PY" -u thresh565.py track $base --end=$end --out="$R565/dev/p10b_dev_$end.json" > "$R565/dev/p10b_dev_$end.log" 2>&1
echo "track $end rc=$?" >> "$R565/dev/p10b_dev_$end.rc"
"$PY" -u thresh565.py report --tracks="$R565/dev/p10b_dev_$end.json" --out="$R565/dev/p10b_dev_$end.report.txt" > "$R565/dev/p10b_dev_$end.report.log" 2>&1
echo "report $end rc=$?" >> "$R565/dev/p10b_dev_$end.rc"
