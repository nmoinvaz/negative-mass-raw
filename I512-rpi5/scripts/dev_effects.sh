#!/bin/bash
# Effect of each development run: logs/<name>.log -> number of PASS, FAIL and the ids of the failing checks (second token of a FAIL line).
# Usage: scripts/dev_effects.sh [name ...]      (default: every dev log, i.e. devG_*, needle_*, fake_dil_*, devB/devC build logs)
HERE=$(cd "$(dirname "$0")/.." && pwd)
cd "$HERE/logs" || exit 2
names=("$@")
[ ${#names[@]} -eq 0 ] && names=($(ls | grep -E '^(devG_|needle_|fake_dil_)' | sed 's/\.log$//'))
printf '%-40s %5s %5s  %s\n' run PASS FAIL "failing checks"
for n in "${names[@]}"; do
  awk -v n="$n" '/^ *PASS /{p++} /^ *FAIL /{f++; ids[$2]++} END{s=""; for(i in ids) s=s i (ids[i]>1?"x" ids[i]:"") " "; printf "%-40s %5d %5d  %s\n", n, p, f, s}' "$n.log"
done
