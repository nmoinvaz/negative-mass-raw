#!/bin/bash
# controls of polar_mads.md section 0.3, each once; usage: run_controls.sh RAWDIR
export RAW=$1
cd ~/w243/notes/black_universe
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/tmp/nm_i243_numba
run() { name=$1; shift; nice -n 10 ~/venv/bin/python polar_mads.py "$@" > $RAW/logs/ctl_$name.out 2> $RAW/logs/ctl_$name.err; echo "$name: polar_mads.py $* -> exit $?" >> $RAW/logs/controls_exits.txt; }
run count_l1_c0.5_unmutated count 1 0.5 --res=R1 --out=$RAW/results/ctl_l1_0.5_base.json
run count_l2_c0.5_unmutated count 2 0.5 --res=R1 --out=$RAW/results/ctl_l2_0.5_base.json
run count_l2_L_sign count 2 0.5 --res=R1 --mutate=L_sign --out=$RAW/results/ctl_l2_0.5_L_sign.json
run count_l1_ads_flip count 1 0.5 --res=R1 --mutate=ads_flip --out=$RAW/results/ctl_l1_0.5_ads_flip.json
run count_l2_ads_flip count 2 0.5 --res=R1 --mutate=ads_flip --out=$RAW/results/ctl_l2_0.5_ads_flip.json
run count_l1_rmax count 1 0.5 --res=R1 --mutate=rmax --out=$RAW/results/ctl_l1_0.5_rmax.json
run check_ser_coef check --mutate=ser_coef
run check_emit_coef check --mutate=emit_coef
run derive_data_sign derive --mutate=data_sign
run derive_kappa derive --mutate=kappa
run derive_ads_series derive --mutate=ads_series
