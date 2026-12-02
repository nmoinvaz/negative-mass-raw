#!/bin/bash
# Effect of each development run: logs/<name>.log -> number of PASS, FAIL and the ids of the failing checks (second token of a FAIL line).
# Usage: scripts/dev_effects.sh [name ...]      (default: every report log of a dev run, dev_rs* and the step-1 control cases are separate)
HERE=$(cd "$(dirname "$0")/.." && pwd)
cd "$HERE/logs" || exit 2
names=("$@")
[ ${#names[@]} -eq 0 ] && names=($(ls | grep -E '^dev_.*_report\.log$|^dev_rs.*\.log$' | sed 's/\.log$//'))
printf '%-44s %5s %5s  %s\n' run PASS FAIL "failing checks"
for n in "${names[@]}"; do
  [ -f "$n.log" ] || { printf '%-44s  (no log)\n' "$n"; continue; }
  awk -v n="$n" '/^ *PASS /{p++} /^ *FAIL /{f++; ids[$2]++} END{s=""; for(i in ids) s=s i (ids[i]>1?"x" ids[i]:"") " "; printf "%-44s %5d %5d  %s\n", n, p, f, s}' "$n.log"
done
