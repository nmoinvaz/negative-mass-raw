#!/bin/bash
# runs jobs_S1X1.txt, 3 at a time, nice 10 (run_job.sh), logs in logs/real; started by systemd-run so a session restart does not end it
cd "$(dirname "$0")/.." || exit 2
xargs -P 3 -L 1 scripts/run_job.sh logs/real < scripts/jobs_S1X1.txt
