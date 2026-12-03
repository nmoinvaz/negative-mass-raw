#!/bin/bash
# usage: run_t10_job.sh <tag> <solver args...>   log: RAW/logs/t10/<tag>.log (never overwritten)
RAW=$HOME/Source/negative-mass-raw/I501-rpi5
tag=$1; shift
log=$RAW/logs/t10/$tag.log
[ -e "$log" ] && { echo "exists: $log" >&2; exit 2; }
cd $HOME/Source/negative-mass-i501/phase2/nonradial
git rev-parse --short HEAD > /dev/null && echo "# code $(git rev-parse --short HEAD) args: $*" > "$log"
exec $HOME/Source/negative-mass-venv314/bin/python indep_polar501.py --case t10 "$@" >> "$log" 2>&1
