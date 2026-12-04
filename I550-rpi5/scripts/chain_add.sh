#!/bin/bash
# the added FL control of the README's last section: new80 v:base at rtol 1e-8 and 1e-9.
S=$(cd "$(dirname "$0")" && pwd)
stage() { bash "$S/run_stage.sh" "$1" 0 2 & bash "$S/run_stage.sh" "$1" 1 2 & wait; }
stage "$S/jobs_FLadd_e.txt"
stage "$S/jobs_FLadd_n.txt"
