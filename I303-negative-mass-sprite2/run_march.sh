#!/bin/bash
# run_march.sh CLASS...: marches of record into the cache, logs runs/march_<first class>.log
RAW="$HOME/out303/raw/I303-negative-mass-sprite2"
cd "$HOME/w303/notes/black_universe" || exit 1
nice -n 10 ~/venv/bin/python -u c1_off_s.py march "$@" --cache="$RAW/cache" > "$RAW/runs/march_$1.log" 2>&1
echo $? > "$RAW/runs/march_$1.rc"
