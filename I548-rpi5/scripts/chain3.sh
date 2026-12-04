#!/bin/bash
# stage N of #548: after lane 1, #547's two confirmation runs for each new distinct end point of stage A.
D=$HOME/Source/negative-mass-raw/I548-rpi5
PY=$HOME/Source/negative-mass-venv314/bin/python
NR=$HOME/Source/negative-mass-i548/phase2/nonradial
EX=$D/logs/exits.txt
until grep -q 'chain1: stage A done\|chain1: pilot gate failed' "$EX" 2>/dev/null; do sleep 30; done
until grep -q 'chain5: stage A reverse done' "$EX" 2>/dev/null; do sleep 30; done
grep -q 'chain1: stage A done' "$EX" || { echo "chain3: stage A not done, stage N not run" >> "$EX"; exit 1; }
mkdir -p "$D/data"
(cd "$NR" && $PY indep_ell3_548_record.py --raw "$HOME/Source/negative-mass-raw" --stage A > "$D/data/record_stageA_before_N.txt" 2>&1)
echo "chain3: record stage A exit $? (1 expected until N is run)" >> "$EX"
(cd "$NR" && $PY indep_ell3_548_jobs.py N --out "$D/scripts") || { echo "chain3: no jobs_N.txt" >> "$EX"; exit 1; }
CAP_S=21600 TMO=7200 "$D/scripts/run_stage.sh" "$D/scripts/jobs_N.txt" 0 1
echo "chain3: stage N done" >> "$EX"
