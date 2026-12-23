#!/bin/bash
source $HOME/out240/env.sh
cd $BU
mkdir -p $R/logs
nice -n 10 $PY evolve_families.py check > $R/logs/check.log 2> $R/logs/check.err; echo "rc=$?" >> $R/logs/check.log
for m in L_sign N_coef xi_sign S0_sign W_off time_unit pstar_off; do
  nice -n 10 $PY evolve_families.py check --mutate=$m > $R/logs/check_mut_$m.log 2> $R/logs/check_mut_$m.err; echo "rc=$?" >> $R/logs/check_mut_$m.log
done
echo done > $R/logs/checks.done
