#!/bin/bash
# runs jobs_S2a.txt then jobs_S2b.txt as one queue, 3 at a time, nice 10 (run_job.sh), logs in logs/real; started by systemd-run
cd "$(dirname "$0")/.." || exit 2
cat scripts/jobs_S2a.txt scripts/jobs_S2b.txt | xargs -P 3 -L 1 scripts/run_job.sh logs/real
