#!/bin/bash
# development runs: the cheap checks under each mutation (M = 3), sequential
cd ~/w362; RAW=~/out362/raw/I362-negative-mass-sprite1
for m in nomubar scale_half ph_part jump_sum mu_sign coef34 cnt_half cnt_coarse; do
  nice -n 10 timeout 1500 $RAW/runrec.sh dev_mut_${m}_M3_cheap $HOME/venv/bin/python notes/wormhole_next/mu_inf_sectors.py check --M 3 --only Q0,Q1,Q2,Q3a,Q4 --mutate=$m --out $RAW/dev_check.jsonl
done
