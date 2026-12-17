#!/bin/bash
# route A on the 376 sides (two processes), then route C on the class A sides; from the worktree root at 33364b0
cd /Users/nathan/Source/negative-mass/.claude/worktrees/agent-ab7c82f72b55331aa
( for k in 0 1; do nice -n 10 /Users/nathan/Source/negative-mass/.venv/bin/python notes/warp/sigma_sign422.py --run-a=plus --part=$k/2 --out=/Users/nathan/Source/negative-mass-raw/I422-mac/record/A_plus.jsonl >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_A_plus.log 2>&1; echo "part $k rc $?" >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_A_plus.log; done ) &
( for k in 0 1; do nice -n 10 /Users/nathan/Source/negative-mass/.venv/bin/python notes/warp/sigma_sign422.py --run-a=minus --part=$k/2 --out=/Users/nathan/Source/negative-mass-raw/I422-mac/record/A_minus.jsonl >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_A_minus.log 2>&1; echo "part $k rc $?" >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_A_minus.log; done ) &
wait
nice -n 10 /Users/nathan/Source/negative-mass/.venv/bin/python notes/warp/sigma_sign422.py --run-c --part=0/2 --out=/Users/nathan/Source/negative-mass-raw/I422-mac/record/C.jsonl --bin=/private/tmp/claude-501/-Users-nathan-Source-negative-mass/df1496ff-7f14-4c3e-a4d9-83f656a7dd64/scratchpad/target/release/conical_global >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_C.log 2>&1 &
nice -n 10 /Users/nathan/Source/negative-mass/.venv/bin/python notes/warp/sigma_sign422.py --run-c --part=1/2 --out=/Users/nathan/Source/negative-mass-raw/I422-mac/record/C.jsonl --bin=/private/tmp/claude-501/-Users-nathan-Source-negative-mass/df1496ff-7f14-4c3e-a4d9-83f656a7dd64/scratchpad/target/release/conical_global >> /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_C1.log 2>&1 &
wait
echo done > /Users/nathan/Source/negative-mass-raw/I422-mac/record/run_record.done
