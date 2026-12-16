#!/bin/bash
# run_verdict.sh FAM [MUTATE]: #551's verdict over every star record runs/star_<FAM>_<alpha>.json (ascending alpha; mutation records excluded)
fam=$1; m=${2:-}
cd "$NR" || exit 2
recs=$(ls "$R565"/runs/star_${fam}_[0-9]*.json | grep -v '__m_' | sort | paste -sd,)
[ -n "$recs" ] || { echo "no records for $fam"; exit 2; }
"$PY" -u thresh565.py verdict --records="$recs" ${m:+--mutate=$m} --out="$R565/runs/verdict_${fam}${m:+__m_$m}.json"
