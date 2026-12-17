#!/bin/bash
# the 8 controls, two at a time; each log ends with its exit code
cd /Users/nathan/Source/negative-mass/.claude/worktrees/agent-ab7c82f72b55331aa
run() { nice -n 10 ~/Source/negative-mass/.venv/bin/python notes/warp/sigma_sign422.py --mutate=$1 --bin=/private/tmp/claude-501/-Users-nathan-Source-negative-mass/df1496ff-7f14-4c3e-a4d9-83f656a7dd64/scratchpad/target/release/conical_global > /Users/nathan/Source/negative-mass-raw/I422-mac/record/ctl_$1.log 2>&1; echo "rc $?" >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/ctl_$1.log; }
( for m in id-l2 z2-q margin-grid margin-sigma; do run $m; done ) &
( for m in ineq-sq lead-a2 phi2-loc crate-phi2; do run $m; done ) &
wait
echo done > /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_controls.done
