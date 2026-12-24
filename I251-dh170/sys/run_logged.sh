#!/bin/bash
# usage: run_logged.sh <dir-of-logs> <name> <cwd> <command...>
# writes <name>.started, <name>.log (stdout and stderr), <name>.rc and <name>.finished in <dir-of-logs>
set -u
dir=$1; name=$2; cwd=$3; shift 3
cd "$cwd" || exit 2
date -u +%FT%TZ > "$dir/$name.started"
printf '%s\n' "$*" > "$dir/$name.cmd"
"$@" > "$dir/$name.log" 2>&1
echo $? > "$dir/$name.rc"
date -u +%FT%TZ > "$dir/$name.finished"
