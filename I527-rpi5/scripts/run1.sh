#!/bin/bash
# run1.sh NAME COMMAND...: one detached job of I527-rpi5 (nice 10, one thread), log in logs/NAME.log, exit status in done/NAME.rc; a log is never overwritten.
HERE=$(cd "$(dirname "$0")/.." && pwd)
source "$HERE/scripts/env527.sh"
name=$1; shift
cd "$NR" || exit 2
if [ -s "$HERE/logs/$name.log" ]; then echo "log $name exists" >&2; exit 3; fi
nice -n 10 "$@" > "$HERE/logs/$name.log" 2>&1; rc=$?
echo $rc > "$HERE/done/$name.rc"
