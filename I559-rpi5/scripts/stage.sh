#!/bin/bash
# stage.sh STAGE FAM: writes lists/<FAM>_<STAGE>_jobs.txt from the records that exist now (make_lists.py) and runs it with a nested worker.
# The wrapper job is not counted as compute (its jobs are) and its exit status is not a check.
stage=$1; fam=$2
cd "$R559" || exit 2
"$PY" scripts/make_lists.py "$stage" "$fam" "lists/${fam}_${stage}_jobs.txt" || exit 2
bash scripts/launch_I559_budget.sh "${fam}_${stage}_jobs.txt"
exit 0
