#!/bin/bash
# part 3 of #541, post-hoc reading (never in the declared spread or any exit code except its own): the converged cells that are
# farther than 1e-6 from REF landed on another zero of D (the secant from 0.1385j hopped at rm = 48); the spread over the cells
# that stayed on the zero is printed beside the declared one. The same logs as p3_spread_*; expected exit 0 for both.
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
RJ=$D/scripts/run_job.sh
L=$D/logs
J() { tag=$1; shift; "$RJ" "$L" "p3_$tag" "$@"; echo "p3_$tag exit $?"; }
for z in 3a 3b; do
  LL=""; for b in s6R50 s6R120 A B; do LL="$LL $L/p3_l_${b}_$z.log"; done
  J spread_${z}_hop indep_bg541_ref6_spread.py $LL --zero $z --probe $L/p3_probe_rm80_A_3a.log --hop 1e-6
done
