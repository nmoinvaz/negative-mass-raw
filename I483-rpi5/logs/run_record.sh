#!/bin/bash
# Record run: baseline of the nine checks, then the 15 controls (subprocesses, one at a time).
cd /home/nathan/Source/negative-mass-i483/notes/warp || exit 1
R=/home/nathan/Source/negative-mass-raw/I483-rpi5
git -C /home/nathan/Source/negative-mass-i483 log -1 --format='script commit %H' > $R/logs/record_commit.txt
nice -n 10 /home/nathan/Source/negative-mass-venv314/bin/python conical_closure_ind_k13_rank.py --logdir=$R/logs > conical_closure_ind_k13_rank_output.txt 2> $R/logs/record_stderr.log
echo $? > $R/logs/record.rc
