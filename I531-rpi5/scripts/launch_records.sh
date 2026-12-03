#!/bin/bash
# usage: launch_records.sh   runs the lines of jobs_records.txt, 3 at a time, each at nice 10 (run_job.sh); exit codes are in the logs.
R=$HOME/Source/negative-mass-raw/I531-rpi5
mkdir -p $R/logs/real
xargs -P 3 -I{} bash -c "{}" < $R/scripts/jobs_records.txt
