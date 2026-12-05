#!/bin/bash
R=$HOME/Source/negative-mass-raw/I554-rpi5
for m in none moncrief ell noreal outgoing bgshift; do bash $R/scripts/run_check.sh $m; done
touch $R/runs/check.done
