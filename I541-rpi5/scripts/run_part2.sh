#!/bin/bash
# part 2 of #541: controls, then the replicate cells of s_3a. A mutation run and a cell beyond the offset bar exit 1.
# usage: run_part2.sh   (logs in I541-rpi5/logs, never overwritten; one process, nice 10, one BLAS thread)
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
OLD=$RAW/I532-rpi5/logs/real
RJ=$D/scripts/run_job.sh
A=$D/data/bg541_R120.npz
B=$D/data/bg541_R150.npz
REF=-1.062289865e-07,0.133217383804
export TMO=7200
J() { tag=$1; shift; "$RJ" "$D/logs" "p2_$tag" "$@"; echo "p2_$tag exit $?"; }
Q=indep_moment532_quad.py
# controls: the structured binary128 apply against the dense matrix on the new background, three mutations
J q1_L70_N631 $Q --case mini --ell 3 --bgext none --bgfile $A --N 631 --L 70 --check --s 0.1332j
for m in qd qpw qhalf; do
  J q1_mut_${m}_L70_N631 $Q --case mini --ell 3 --bgext none --bgfile $A --N 631 --L 70 --check --s 0.1332j --mutate $m
done
# the S script on #532's logs (old backgrounds)
O70="$OLD/P1_3a_L70_N631.log $OLD/P2_R150_3a_L70_N631.log $OLD/P2_N_3a_L70_N691.log"
O80="$OLD/P1_3a_L80_N721.log $OLD/P2_R150_3a_L80_N721.log $OLD/P2_N_3a_L80_N661.log $OLD/P2_N_3a_L80_N801.log"
J s_old70 indep_bg541_s.py $O70 --S 70:1e-6
J s_old80 indep_bg541_s.py $O80 --S 80:1e-6
J s_old70_shift indep_bg541_s.py $O70 --S 70:1e-6 --mutate=shift
# the cells: tag = background (A R120, B R150), zero, L, N
C() { bg=$1; L=$2; N=$3; tag=$4; f=$A; [ "$bg" = B ] && f=$B
  J ${tag}_${bg}_3a_L${L}_N${N} $Q --case mini --ell 3 --bgext none --nref 4 --bgfile $f --N $N --L $L --newton 0.1335j --ref $REF --bar 1e-6; }
# primary cells (enter S(L))
C A 70 631 c; C B 70 631 c; C A 70 691 c
C A 80 721 c; C B 80 721 c; C A 80 661 c; C A 80 801 c
# extension cells (reported separately, not in S(L))
C A 70 571 x; C B 70 571 x; C B 70 691 x; C B 80 661 x; C B 80 801 x
