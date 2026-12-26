#!/bin/bash
# usage: runrec.sh NAME CMD...   records NAME.cmd/.log/.err/.rc/.t in this folder
d="$(cd "$(dirname "$0")" && pwd)"; n="$1"; shift
b="$d/$n"; i=1; while [ -e "$b.cmd" ]; do i=$((i+1)); b="$d/${n}_$i"; done
echo "$@" > "$b.cmd"
s=$(date +%s)
"$@" > "$b.log" 2> "$b.err"; rc=$?
echo $rc > "$b.rc"; echo $(( $(date +%s) - s )) > "$b.t"
exit $rc
