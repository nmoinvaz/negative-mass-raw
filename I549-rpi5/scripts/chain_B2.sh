#!/bin/bash
# the c04 chain of jobs_B.txt from stage F on, rerun after the points writer fix; stops if a stage did not produce what the next needs
S=$(cd "$(dirname "$0")" && pwd); D=$S/../data
last() { grep "^$1 exit" "$S/../logs/exits.txt" | tail -1 | awk '{print $3}'; }
bash "$S/run_stage.sh" "$S/jobs_B2a.txt" 0 1
[ "$(last p/P_G)" = 0 ] && [ "$(last p/P_an)" = 0 ] && python3 -c "import json,sys; sys.exit(0 if json.load(open('$D/c04p/result.json'))['zG'] else 1)" || { echo "B2: stage chain did not produce zG" >> "$S/../logs/exits.txt"; exit 1; }
bash "$S/run_stage.sh" "$S/jobs_B2b.txt" 0 1
