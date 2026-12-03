#!/bin/bash
# runs jobs_dev19.txt, 3 at a time, nice 10 (run_job.sh), logs in logs/dev
cd "$(dirname "$0")/.." || exit 2
xargs -P 2 -L 1 scripts/run_job.sh logs/dev < scripts/jobs_dev19.txt
