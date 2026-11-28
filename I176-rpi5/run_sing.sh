#!/bin/bash
# usage: run_sing.sh NAME FILE.sing [TIMEOUT_SECONDS]
# Runs Singular on FILE at nice 10 under a timeout; log, err, time and rc go to logs/. Never overwrites a log.
set -u
NAME="$1"; FILE="$2"; TMO="${3:-3600}"
D="$(cd "$(dirname "$0")" && pwd)"
if [ -e "$D/logs/$NAME.log" ] || [ -e "$D/logs/$NAME.rc" ]; then echo "refusing to overwrite logs/$NAME.*" >&2; exit 2; fi
cd "$D"
{ date -u +"start %FT%TZ"; } > "logs/$NAME.time"
nice -n 10 /usr/bin/time -v -a -o "logs/$NAME.time" timeout "$TMO" /usr/bin/Singular -q "$FILE" > "logs/$NAME.log" 2> "logs/$NAME.err"
echo $? > "logs/$NAME.rc"
date -u +"end %FT%TZ" >> "logs/$NAME.time"
