#!/bin/bash
# one mutation, own log, rc file last
cd ~/Source/negative-mass-i376
SP=/tmp/claude-1000/-home-nathan-Source-negative-mass-i376/b641b86a-93ff-47c5-b9ec-5bf5807c205b/scratchpad/dev
n=$1
nice -n 10 ~/Source/negative-mass-venv314/bin/python notes/warp/conical_closure_eta0_ind.py --mutate=$n > $SP/mut/$n.log 2>&1
echo $? > $SP/mut/$n.rc
