#!/bin/bash
# the second added FL control of the README's last section: S6 v:base at rtol 1e-10.
S=$(cd "$(dirname "$0")" && pwd)
bash "$S/run_stage.sh" "$S/jobs_FLadd2_e.txt" 0 1
bash "$S/run_stage.sh" "$S/jobs_FLadd2_n.txt" 0 1
