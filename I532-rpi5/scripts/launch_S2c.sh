#!/bin/bash
# runs jobs_S2c.txt (P1c continuation), 2 at a time, nice 10 (run_job.sh), logs in logs/real; started by systemd-run
cd "$(dirname "$0")/.." || exit 2
xargs -P 2 -L 1 scripts/run_job.sh logs/real < scripts/jobs_S2c.txt
