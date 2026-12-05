#!/bin/bash
R=$HOME/Source/negative-mass-raw/I554-rpi5
for m in conj rate2 noise branch window; do $R/scripts/run_pl.sh $m; done
touch $R/runs/pl_muts.done
