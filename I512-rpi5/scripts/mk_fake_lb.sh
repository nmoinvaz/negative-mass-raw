#!/bin/bash
# Synthetic winding2 logs for the planted check of `lossbox` (LB1, LB2, READING): dev/fake_lb_<X>/{logs,done}.  The numbers are written here, not read from a run.
#   A: counts 1, 1, 1 at 1.0575, 1.0550, 1.0525; planted differences +1; misplants rc 1, difference 0        expect 4 of 4 pass, READING equal x 2
#   B: counts 1, 0, 2 (fallen at 1.0550, risen at 1.0525), the misplant of 1.0550 exits 0                     expect LB1 fires once (1.0550, the misplant exits 0), 3 of 4 pass, READING 1.0525 risen
#   D: A plus the localization boxes ln1_a1.0550 and ln2_a1.0550 with counts 1, 1 (amendment 8)               expect 6 of 6 pass, READING equal x 2
#   E: A plus ln1 count 1 whose misplant exits 0, and ln2 count 0                                             expect LB1 fires once (ln1_a1.0550), 5 of 6 pass
#   C: counts 0, 0, 0 (anchor empty)                                                                          expect LB2 fires (3 of 4 pass); A with --mutate=anchor_off: LB2 fires (3 of 4 pass)
HERE=$(cd "$(dirname "$0")/.." && pwd)
mk() {  # dir star count misplant_rc
  mkn $1 lb_a$2 $3 $4
}
mkn() {  # dir name count misplant_rc
  d=$1; n=$2; c=$3; mrc=$4
  printf 'RESULT x: zeros in box: winding = %+.4f  (max phase step 0.30 rad, min|D| 1.00e-03)\nPLANTED x: s0 = (-1e-06+0.1j), expected 1 planted zeros inside; count with the factor %+.4f, without %+.4f, difference %+.4f  (max phase step 0.30 rad)  PASS\n' \
    $c $(echo "$c + 1" | bc -l) $c 1 > $d/logs/$n.log
  echo 0 > $d/done/$n.rc
  printf 'RESULT x: zeros in box: winding = %+.4f  (max phase step 0.30 rad, min|D| 1.00e-03)\nPLANTED x: s0 = (0.02+0.1j), expected 1 planted zeros inside; count with the factor %+.4f, without %+.4f, difference %+.4f  (max phase step 0.30 rad)  FAIL  [mutate=misplant]\n' \
    $c $c $c 0 > $d/logs/${n}_m_misplant.log
  echo $mrc > $d/done/${n}_m_misplant.rc
}
for X in A B C D E; do
  d=$HERE/dev/fake_lb_$X; mkdir -p $d/logs $d/done
  case $X in
    A) mk $d 1.0575 1 1; mk $d 1.0550 1 1; mk $d 1.0525 1 1;;
    B) mk $d 1.0575 1 1; mk $d 1.0550 0 0; mk $d 1.0525 2 1;;
    C) mk $d 1.0575 0 1; mk $d 1.0550 0 1; mk $d 1.0525 0 1;;
    D) mk $d 1.0575 1 1; mk $d 1.0550 1 1; mk $d 1.0525 1 1; mkn $d ln1_a1.0550 1 1; mkn $d ln2_a1.0550 1 1;;
    E) mk $d 1.0575 1 1; mk $d 1.0550 1 1; mk $d 1.0525 1 1; mkn $d ln1_a1.0550 1 0; mkn $d ln2_a1.0550 0 1;;
  esac
  ls $d/logs | wc -l
done
