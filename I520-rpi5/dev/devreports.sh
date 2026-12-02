#!/usr/bin/env bash
# runs `report` on every finished dev track and lists the checks that FAIL; the dev effect of each mutation
set -a; source "$(dirname "$0")/../scripts/env520.sh"; set +a
cd "$NR"
for j in "$R520"/dev/plant12_*.json; do
  b=$(basename "$j" .json)
  case "$b" in *_report) continue;; esac
  $PY compact_polar_branch520.py report --tracks="$j" > "$R520/dev/${b}_report.txt" 2>&1
  printf '%-26s %s\n' "$b" "$(grep -E '^[0-9]+ of [0-9]+ checks pass' "$R520/dev/${b}_report.txt")"
  grep -E '^FAIL' "$R520/dev/${b}_report.txt" | cut -c1-9 | sed 's/^/    /'
done
