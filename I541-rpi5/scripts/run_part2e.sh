#!/bin/bash
# part 2 of #541, the readings of record with the final indep_bg541_s.py, after part 3 fixed REF and spread_REF.
# G-a: the literal gate against #6's s_3a.  G-b: against REF (p3_spread_3a) with spread_REF + S(L).  G-c: #532's P1t, a reading.
# expected exits: r_prim_Ga 0, r_prim_Gb 1 (L = 70: box truncation offset, reported), r_prim_S70 info, r_ext_Ga 0, r_ext_Gb 1,
# r_box 1 (L = 60 is 5.9e-6 from s_3a).
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
OLD=$RAW/I532-rpi5/logs/real
RJ=$D/scripts/run_job.sh
L=$D/logs
J() { tag=$1; shift; "$RJ" "$L" "p2_$tag" "$@"; echo "p2_$tag exit $?"; }
R6=-1.062289865e-07,0.133217383804
REF=-1.062289866282198e-07,0.133217383804247
SP=4.594e-12
PRIM="$L/p2_c_A_3a_L70_N631.log $L/p2_c_B_3a_L70_N631.log $L/p2_c_A_3a_L70_N691.log $L/p2_c_A_3a_L80_N721.log $L/p2_c_B_3a_L80_N721.log $L/p2_c_A_3a_L80_N661.log $L/p2_c_A_3a_L80_N801.log"
EXT="$L/p2_x_A_3a_L70_N571.log $L/p2_x_B_3a_L70_N571.log $L/p2_x_B_3a_L70_N691.log $L/p2_x_B_3a_L80_N661.log $L/p2_x_B_3a_L80_N801.log"
BOX="$L/p2_xl_A_3a_L60_N541.log $L/p2_xl_A_3a_L90_N811.log"
O="$OLD/P1_3a_L70_N631.log $OLD/P2_R150_3a_L70_N631.log $OLD/P2_N_3a_L70_N691.log $OLD/P1_3a_L80_N721.log $OLD/P2_R150_3a_L80_N721.log $OLD/P2_N_3a_L80_N661.log $OLD/P2_N_3a_L80_N801.log"
J r_prim_Ga indep_bg541_s.py $PRIM --S 80:1e-6 --ref=$R6
J r_prim_S70 indep_bg541_s.py $PRIM --S 70:1e-6
J r_prim_Gb indep_bg541_s.py $PRIM --S 80:1e-6 --ref=$REF --spread $SP --offt 5.91e-6 --old $O
J r_ext_Ga indep_bg541_s.py $PRIM $EXT --ref=$R6
J r_ext_Gb indep_bg541_s.py $PRIM $EXT --ref=$REF --spread $SP --offt 5.91e-6
J r_box indep_bg541_s.py $BOX --ref=$R6 --offt 5.91e-6
