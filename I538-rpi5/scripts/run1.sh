#!/bin/bash
# run1.sh NAME COMMAND...: one detached job of I538-rpi5 (nice 10, one thread), log in logs/NAME.log, exit status in done/NAME.rc; a log is never overwritten.
HERE=$(cd "$(dirname "$0")/.." && pwd)
source "$HERE/scripts/env538.sh"
name=$1; shift
cd "$NR" || exit 2
if [ -s "$HERE/logs/$name.log" ]; then echo "log $name exists" >&2; exit 3; fi
echo "$(date -Is) start $name" >> "$HERE/queue.log"
nice -n 10 "$@" > "$HERE/logs/$name.log" 2>&1; rc=$?
echo $rc > "$HERE/done/$name.rc"
echo "$(date -Is) end $name rc=$rc" >> "$HERE/queue.log"
