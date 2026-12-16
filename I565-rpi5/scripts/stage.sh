#!/bin/bash
# stage.sh STAGE: writes lists/c03_<STAGE>_jobs.txt from the records that exist now (thresh565_lists.py) and runs it with a nested worker.
# The wrapper job is not counted as compute (its jobs are) and its exit status is not a check.
stage=$1
cd "$R565" || exit 2
"$PY" "$NR/thresh565_lists.py" "$stage" "lists/c03_${stage}_jobs.txt" || exit 2
bash scripts/launch_I565.sh "c03_${stage}_jobs.txt"
exit 0
