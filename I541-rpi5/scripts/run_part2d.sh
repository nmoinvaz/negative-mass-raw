#!/bin/bash
# part 2 of #541: the S1 controls again with the final indep_bg541_s.py (the first runs p2_s_old* used the earlier version of the
# script, which read the tag from the QNEWTON line and found no zero in logs written without --tag; their logs are kept).
# expected exits: s2_old70 0, s2_old80 1, s2_old70_shift 1.
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
OLD=$RAW/I532-rpi5/logs/real
RJ=$D/scripts/run_job.sh
L=$D/logs
J() { tag=$1; shift; "$RJ" "$L" "p2_$tag" "$@"; echo "p2_$tag exit $?"; }
O70="$OLD/P1_3a_L70_N631.log $OLD/P2_R150_3a_L70_N631.log $OLD/P2_N_3a_L70_N691.log"
O80="$OLD/P1_3a_L80_N721.log $OLD/P2_R150_3a_L80_N721.log $OLD/P2_N_3a_L80_N661.log $OLD/P2_N_3a_L80_N801.log"
J s2_old70 indep_bg541_s.py $O70 --S 70:1e-6
J s2_old80 indep_bg541_s.py $O80 --S 80:1e-6
J s2_old70_shift indep_bg541_s.py $O70 --S 70:1e-6 --mutate=shift
