#!/bin/bash
export NR=$HOME/Source/negative-mass-rv541/phase2/nonradial
cd $HOME/nm-rv541
bash run_job.sh logs p2_c_A_3a_L80_N721 indep_moment532_quad.py --case mini --ell 3 --bgext none --nref 4 --bgfile /home/nathan/Source/negative-mass-raw/I541-rpi5/data/bg541_R120.npz --N 721 --L 80 --newton 0.1335j --ref -1.062289865e-07,0.133217383804 --bar 1e-6
bash run_job.sh logs p2_c_B_3a_L80_N721 indep_moment532_quad.py --case mini --ell 3 --bgext none --nref 4 --bgfile /home/nathan/Source/negative-mass-raw/I541-rpi5/data/bg541_R150.npz --N 721 --L 80 --newton 0.1335j --ref -1.062289865e-07,0.133217383804 --bar 1e-6
bash run_job.sh logs K3b_A_u_plus1e-11_L80_N721 indep_moment532_quad.py --case mini --ell 3 --bgext none --nref 4 --bgfile /home/nathan/nm-rv541/data/A_u_plus1e-11.npz --N 721 --L 80 --newton 0.1335j --ref -1.062289865e-07,0.133217383804 --bar 1e-6
bash run_job.sh logs R1_A_u_alt1e-11_L80_N721 indep_moment532_quad.py --case mini --ell 3 --bgext none --nref 4 --bgfile /home/nathan/nm-rv541/data/A_u_alt1e-11.npz --N 721 --L 80 --newton 0.1335j --ref -1.062289865e-07,0.133217383804 --bar 1e-6
