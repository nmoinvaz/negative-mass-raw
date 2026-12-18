#!/bin/bash
# Search the TeX of one paper and log the pattern and match count in source_greps.txt.
# Usage: g44.sh <dir-id> '<extended regex>' [context lines, default 0]   (dir-id as in ~/Source/negative-mass-i44-papers/<id>)
RAWD="$(cd "$(dirname "$0")" && pwd)"
d="$HOME/Source/negative-mass-i44-papers/$1/tex"
n=$(grep -rIiE --include='*.tex' --include='*.sty' -c -- "$2" "$d" 2>/dev/null | awk -F: '{s+=$NF} END{print s+0}')
printf '%s\t%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$1" "$2" "$n" >> "$RAWD/source_greps.txt"
echo "[$1] /$2/ : $n matching lines"
grep -rIiE --include='*.tex' -n -C "${3:-0}" -- "$2" "$d" 2>/dev/null | cut -c1-400 | sed "s#$d/##"
