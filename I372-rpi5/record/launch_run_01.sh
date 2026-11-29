#!/bin/bash
# Run of record of conical_actual_ind.py (#372): all checks, then the 15 mutation controls, then the graph trace.
# Launched detached: systemd-run --user --unit=nm-i372-record bash <this file>
RAW="$HOME/Source/negative-mass-raw"
RUN="$RAW/I372-rpi5/record/run_01"
cd "$HOME/Source/negative-mass-i372/notes/warp" || exit 2
git log -1 --format=%H -- conical_actual_ind.py > "$RUN/script_commit.txt"
git rev-parse HEAD > "$RUN/branch_head.txt"
OMP_NUM_THREADS=1 nice -n 10 "$HOME/Source/negative-mass-venv314/bin/python" conical_actual_ind.py \
  --logdir="$RUN" --sercache="$RUN/ser13.txt" --trace="$RUN/trace.csv" --raw="$RAW" > "$RUN/run.log" 2>&1
echo $? > "$RUN/run.rc"
