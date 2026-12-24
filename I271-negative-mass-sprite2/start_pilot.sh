#!/bin/bash
R=/home/sprite/out271/raw/I271-negative-mass-sprite2
until [ -f $R/jsonl/cplanes_l6_g12000_tol.json ] && [ -f $R/jsonl/cplanes_l6_g12000_base.json ] && [ -f $R/jsonl/cplanes_l5_g6000_base.json ] && [ -f $R/jsonl/cplanes_l5_g6000_tol.json ] && [ -f $R/jsonl/cplanes_l6_g12000_phi.json ] && [ -f $R/jsonl/cplanes_l5_g6000_phi.json ]; do sleep 5; done
date -u +"pilot start %T UTC" > $R/pilot_time.txt
$R/run_jobs.sh $R/jobs_pilot.txt
date -u +"pilot end %T UTC" >> $R/pilot_time.txt
