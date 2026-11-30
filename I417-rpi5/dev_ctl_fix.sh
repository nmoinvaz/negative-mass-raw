#!/bin/bash
cd /tmp
run() { nice -n 10 env OMP_NUM_THREADS=1 /home/nathan/Source/negative-mass-venv314/bin/python /home/nathan/Source/negative-mass-i417/notes/warp/conical_params_starts.py --sample --no-controls "$@" > /tmp/claude-1000/-home-nathan-Source-negative-mass-i375/48c7af6c-4e65-4808-9a03-3cb19d6dd75b/scratchpad/dev8_$TAG.log 2> /tmp/claude-1000/-home-nathan-Source-negative-mass-i375/48c7af6c-4e65-4808-9a03-3cb19d6dd75b/scratchpad/dev8_$TAG.err; echo $? > /tmp/claude-1000/-home-nathan-Source-negative-mass-i375/48c7af6c-4e65-4808-9a03-3cb19d6dd75b/scratchpad/dev8_$TAG.rc; }
( TAG=none run ) &
( TAG=noguard run --mutate=no-guard ) &
wait
( TAG=nocap run --mutate=no-cap ) &
wait
touch /tmp/claude-1000/-home-nathan-Source-negative-mass-i375/48c7af6c-4e65-4808-9a03-3cb19d6dd75b/scratchpad/dev8_ALL
