#!/bin/bash
# runs jobs_S2d.txt (the chained P1c extra), nice 10 (run_job.sh), logs in logs/real; started by systemd-run
cd "$(dirname "$0")/.." || exit 2
xargs -P 1 -L 1 scripts/run_job.sh logs/real < scripts/jobs_S2d.txt
