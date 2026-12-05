#!/bin/bash
# PL batch with the spread gate: unmutated, then every mutation
R=$HOME/Source/negative-mass-raw/I554-rpi5
for m in none conj rate2 noise branch window window3; do bash $R/scripts/run_pl.sh $m v2; done
touch $R/runs/pl_v2.done
