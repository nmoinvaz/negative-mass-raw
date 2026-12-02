#!/bin/bash
# Synthetic winding2 logs for the planted check of `boxcheck` on the continuity boxes (B1): dev/fake_cb_<X>/{logs,done}.  The numbers are written here, not read from a run.
# Job names come from lists/real3.txt.
#   A: every CB box counts +1, planted difference +1, rc 0            expect 15 of 15 pass
#   B: as A, but 1.0925 counts 0, 1.0850 has planted difference 0, 1.0775 exits rc 1, 1.0700 has no log     expect 4 failures, 11 of 15
#   C: every CB box counts 0 (an empty continuity box), difference +1, rc 0     expect 15 failures
HERE=$(cd "$(dirname "$0")/.." && pwd)
names=$(cut -d'|' -f1 $HERE/lists/real3.txt)
for X in A B C; do
  d=$HERE/dev/fake_cb_$X
  mkdir -p $d/logs $d/done
  for n in $names; do
    w=1; df=1; rc=0
    [ $X = C ] && w=0
    if [ $X = B ]; then
      case $n in
        *a1.0925_CB) w=0;; *a1.0850_CB) df=0;; *a1.0775_CB) rc=1;;
      esac
    fi
    if [ $X = B ] && [ ${n#*_a} = 1.0700_CB ]; then continue; fi
    printf 'RESULT x: zeros in box: winding = %+.4f  (max phase step 0.30 rad, min|D| 1.00e-03)\nPLANTED x: s0 = (-0.0000+0.06j), expected 1 planted zeros inside; count with the factor %+.4f, without %+.4f, difference %+.4f  (max phase step 0.30 rad)  PASS\n' \
      $w $(echo "$w + $df" | bc -l) $w $df > $d/logs/$n.log
    echo $rc > $d/done/$n.rc
  done
  ls $d/logs | wc -l
done
