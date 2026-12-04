#!/bin/bash
# part 3 of #541: #6's solver (polar_solver.PolarProblem and polish_zero.py's secant, unchanged) on #6's own stars and on
# the part-1 backgrounds. A mutation run and the probe exit 1. One process, nice 10, one BLAS thread.
# usage: run_part3.sh   (logs in I541-rpi5/logs, never overwritten)
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
RJ=$D/scripts/run_job.sh
A=$D/data/bg541_R120.npz
B=$D/data/bg541_R150.npz
S6=$D/data/s6_R50.npz
L=$D/logs
export TMO=21600
J() { tag=$1; shift; "$RJ" "$L" "p3_$tag" "$@"; echo "p3_$tag exit $?"; }
R=indep_bg541_ref6.py
REF3A=-1.062289865e-07,0.133217383804
REF3B=-8.968263267e-08,0.138146034155
# planted checks of the driver
J c_s6_3a $R --s6 50 --rm default --rtol 1e-8,1e-10 --ref=$REF3A --bar 1e-11
J c_s6_3b $R --s6 50 --zero 3b --rm default --rtol 1e-8,1e-10 --ref=$REF3B --bar 1e-11
J c_write6 $R --write6 50 $S6
J c_s6file_3a $R --s6file $S6 --rm default --rtol 1e-8,1e-10 --ref=$REF3A --bar 1e-11
for m in wal wu wm; do
  J c_mut_$m $R --s6file $S6 --rm default --rtol 1e-8 --ref=$REF3A --bar 1e-11 --mutate=$m
done
J c_mut_ref $R --s6file $S6 --rm default --rtol 1e-8 --ref=-1.062289865e-07,0.133217383904 --bar 1e-11
# the ladders: background x matching radius (default, then explicit) x rtol, no bar (the spread is the output)
for z in 3a 3b; do
  ref=$REF3A; [ $z = 3b ] && ref=$REF3B
  J l_s6R50_$z $R --s6 50 --zero $z --rm default,40,48 --rtol 1e-8,1e-10 --ref=$ref
  J l_s6R120_$z $R --s6 120 --zero $z --rm default,40,50,60 --rtol 1e-8,1e-10 --ref=$ref
  J l_A_$z $R --bg $A --zero $z --rm default,40,50,60 --rtol 1e-8,1e-10 --ref=$ref
  J l_B_$z $R --bg $B --zero $z --rm default,40,50,60 --rtol 1e-8,1e-10 --ref=$ref
done
J probe_rm80_A_3a $R --bg $A --rm 80 --rtol 1e-8 --ref=$REF3A
# REF and its spread, and whether the spread sees the planted faults
for z in 3a 3b; do
  LL=""; for b in s6R50 s6R120 A B; do LL="$LL $L/p3_l_${b}_$z.log"; done
  J spread_$z indep_bg541_ref6_spread.py $LL --zero $z --probe $L/p3_probe_rm80_A_3a.log
done
MM="$L/p3_c_mut_wal.log $L/p3_c_mut_wu.log $L/p3_c_mut_wm.log"
LL=""; for b in s6R50 s6R120 A B; do LL="$LL $L/p3_l_${b}_3a.log"; done
J spread_3a_planted indep_bg541_ref6_spread.py $LL --zero 3a --must-exceed $MM
J spread_3a_planted_wide indep_bg541_ref6_spread.py $LL --zero 3a --must-exceed $MM --mutate=wide
