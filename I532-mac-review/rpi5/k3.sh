#!/bin/bash
export NR=$HOME/Source/negative-mass-rv532/phase2/nonradial
cd $HOME/nm-rv532
bash run_job.sh logs P1_3a_L70_N631 indep_moment532_quad.py --case mini --ell 3 --bgext none --nref 4 --bgfile /home/nathan/Source/negative-mass-raw/I532-rpi5/data/minibs_R130.npz --N 631 --L 70 --newton 0.1335j --ref -1.062289865e-07,0.133217383804 --bar 1e-6 --tag P1_3a_L70_N631
bash run_job.sh logs P1_3a_L80_N721 indep_moment532_quad.py --case mini --ell 3 --bgext none --nref 4 --bgfile /home/nathan/Source/negative-mass-raw/I532-rpi5/data/minibs_R130.npz --N 721 --L 80 --newton 0.1335j --ref -1.062289865e-07,0.133217383804 --bar 1e-6 --tag P1_3a_L80_N721
