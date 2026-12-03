#!/bin/bash
# writes jobs_records.txt: the runs of record of #531, one command per line, longest first.
R=$HOME/Source/negative-mass-raw/I531-rpi5
J="$R/scripts/run_job.sh $R/logs/real"
REF3A=-1.062289865e-07,0.133217383804      # #6 s_3a
REF3B=-8.968263267e-08,0.138146034155      # #6 s_3b
D1=-1.097318673297e-07,0.1332645117651     # #528 D1: raw zero of s_3a at (50, 441)
for L in 90 80 70; do
  N=$((9 * L + 1))
  echo "$J P1_3a_L${L}_N${N} indep_polar501_ell3.py --case mini --ell 3 --N $N --L $L --starts 0.1335j --equil --ref $REF3A --bar 1e-6 --expect hit --tag P1_3a_L${L}_N${N}"
  echo "$J P1_3b_L${L}_N${N} indep_polar501_ell3.py --case mini --ell 3 --N $N --L $L --starts 0.1385j --equil --ref $REF3B --bar 1e-6 --expect hit --tag P1_3b_L${L}_N${N}"
  echo "$J P2_3a_L${L}_N${N} indep_polar501_ell3.py --case mini --ell 3 --N $N --L $L --starts 0.1335j --ref $REF3A --bar 1e-6 --expect noconv --tag P2_3a_L${L}_N${N}"
  echo "$J P2_3b_L${L}_N${N} indep_polar501_ell3.py --case mini --ell 3 --N $N --L $L --starts 0.1385j --ref $REF3B --bar 1e-6 --expect noconv --tag P2_3b_L${L}_N${N}"
done
echo "$J B2_C1_130_L60_N541 indep_polar501_count.py --case t10 --ell 2 --N 541 --L 60 --box 5e-5,1.5e-4,0.018,0.020 --expect 1 --lucheck 24 --tag C1_130_L60_N541 --csv $R/logs/real/C1_130_L60_N541.csv"
echo "$J B2_C1_130_L50_N451 indep_polar501_count.py --case t10 --ell 2 --N 451 --L 50 --box 5e-5,1.5e-4,0.018,0.020 --expect 1 --lucheck 24 --tag C1_130_L50_N451 --csv $R/logs/real/C1_130_L50_N451.csv"
echo "$J B2_mut_omega indep_polar501_count.py --case t10 --ell 2 --N 451 --L 50 --box 5e-5,1.5e-4,0.018,0.020 --expect 1 --lucheck 24 --mutate omega --tag B2_mut_omega --csv $R/logs/real/B2_mut_omega.csv"
for T in 3a 3b; do
  S=0.1335j; [ $T = 3b ] && S=0.1385j
  echo "$J E1_${T}_raw_L50_N441 indep_polar501_ell3.py --case mini --ell 3 --N 441 --L 50 --starts $S --tag E1_${T}_raw"
  echo "$J E1_${T}_equil_L50_N441 indep_polar501_ell3.py --case mini --ell 3 --N 441 --L 50 --starts $S --equil --tag E1_${T}_equil"
done
for m in ell qsign omega kappa moncrief lead eqcol eqrow; do
  T=; [ $m = eqrow ] && T="TMO=600 "; echo "${T}$J E1_mut_$m indep_polar501_ell3.py --case mini --ell 3 --N 441 --L 50 --starts 0.1335j --equil --ref $D1 --bar 1e-8 --expect hit --mutate $m --tag E1_mut_$m"
done
echo "$J B1_mini_L40_N161 indep_polar501_ell3_bitcheck.py --base $HOME/Source/negative-mass-raw/I531-rpi5/data/indep_polar501_main2452c44.py --case mini --N 161 --L 40 --tag B1_mini"
echo "$J B1_t10_L50_N451 indep_polar501_ell3_bitcheck.py --base $HOME/Source/negative-mass-raw/I531-rpi5/data/indep_polar501_main2452c44.py --case t10 --N 451 --L 50 --tag B1_t10"
echo "$J B1_mut_equil indep_polar501_ell3_bitcheck.py --base $HOME/Source/negative-mass-raw/I531-rpi5/data/indep_polar501_main2452c44.py --case mini --N 161 --L 40 --mutate equil --tag B1_mut_equil"
