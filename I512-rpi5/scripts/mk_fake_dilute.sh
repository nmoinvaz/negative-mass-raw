#!/bin/bash
# Synthetic winding2 logs for the planted check of `dilute` (B3, B4, B6): dev/fake_dilute_<X>/{logs,done}.  The numbers are written here, not read from a run.
#   A: every box counts 0, planted differences as expected, misplant rc 1 (the world of #5)       B: as A, the misplant of dils_n1_l2 exits 0
#   C: both n1_l2 boxes count 1 (a zero in Re [1e-4, 0.1])                                         D: as A (used with a track whose s1 lies in n1_l2)
HERE=$(cd "$(dirname "$0")/.." && pwd)
mk() {  # dir form box count planted_expected misplant_rc
  d=$1; name=$2_$3; n=$4; pe=$5; mrc=$6
  mkdir -p $d/logs $d/done
  printf 'RESULT x: zeros in box: winding = %+.4f  (max phase step 0.30 rad, min|D| 1.00e-03)\nPLANTED x: s0 = (0.0005+0.12j), expected %d planted zeros inside; count with the factor %+.4f, without %+.4f, difference %+.4f  (max phase step 0.30 rad)  PASS\n' \
    $n $pe $(echo "$n + $pe" | bc -l) $n $pe > $d/logs/$name.log
  echo 0 > $d/done/$name.rc
  printf 'RESULT x: zeros in box: winding = %+.4f  (max phase step 0.30 rad, min|D| 1.00e-03)\nPLANTED x: s0 = (0.0005+0.12j), expected %d planted zeros inside; count with the factor %+.4f, without %+.4f, difference %+.4f  (max phase step 0.30 rad)  FAIL  [mutate=misplant]\n' \
    $n $pe $n $n 0 > $d/logs/${name}_m_misplant.log
  echo $mrc > $d/done/${name}_m_misplant.rc
}
for X in A B C D; do
  d=$HERE/dev/fake_dilute_$X
  for form in dil5 dils; do
    n1=0; [ $X = C ] && n1=1
    mk $d $form n1_l2 $n1 2 1
    mk $d $form n3_l2 0 1 1
  done
done
echo 0 > $HERE/dev/fake_dilute_B/done/dils_n1_l2_m_misplant.rc
ls $HERE/dev/fake_dilute_A/logs | wc -l
