#!/bin/bash
# Synthetic winding2 logs for the step-1 checker (`step1`), written into dev/fake_s1_<X>/{logs,done}. The numbers are the ones written below; no D is evaluated.
#   A  PC counts 1; the two A boxes count 0; misplant rc 1, difference 0, same count; reverse rc 1, difference -1, opposite count     -> 4 of 4 pass
#   B  A, but the misplant run of PC exits 0 (the planted check does not fire)                                                      -> S1 PC fires, S2 not evaluated
#   D  A, but both A boxes count +1 (a zero found)                                                                                  -> 4 of 4 pass, READING says a zero inside
#   E  A, but PC counts 0 (the control misses s1)                                                                                   -> S2 fires
#   F  A, but the reverse run of A_a1.0550 keeps the sign of the count (counts 1 there, so a sign flip is visible)                   -> S1 A_a1.0550 fires
HERE=$(cd "$(dirname "$0")/.." && pwd)
mk() {  # dir name rc count diff
  printf 'RESULT %s: zeros in Re s: winding = %+.4f  (max phase step 0.30 rad)\nPLANTED %s: expected 1 planted zeros inside; count with the factor %+.4f, without %+.4f, difference %+.4f  %s\n' \
    "$2" "$4" "$2" "$4" "$4" "$5" "$([ "$3" = 0 ] && echo PASS || echo FAIL)" > "$1/logs/$2.log"
  echo "$3" > "$1/done/$2.rc"
}
for X in A B D E F; do
  d=$HERE/dev/fake_s1_$X; mkdir -p "$d/logs" "$d/done"
  pc=1; a50=0; a80=0
  [ $X = D ] && { a50=1; a80=1; }
  [ $X = E ] && pc=0
  [ $X = F ] && { a50=1; }
  neg() { echo $((-$1)); }
  mk "$d" s1_PC_a1.0800 0 $pc 1;            mk "$d" s1_PC_a1.0800_m_misplant 1 $pc 0;         mk "$d" s1_PC_a1.0800_m_reverse 1 $(neg $pc) -1
  mk "$d" s1_A_a1.0550 0 $a50 1;            mk "$d" s1_A_a1.0550_m_misplant 1 $a50 0;         mk "$d" s1_A_a1.0550_m_reverse 1 $(neg $a50) -1
  mk "$d" s1_A_a1.0800 0 $a80 1;            mk "$d" s1_A_a1.0800_m_misplant 1 $a80 0;         mk "$d" s1_A_a1.0800_m_reverse 1 $(neg $a80) -1
  [ $X = B ] && mk "$d" s1_PC_a1.0800_m_misplant 0 $pc 0
  [ $X = F ] && mk "$d" s1_A_a1.0550_m_reverse 1 $a50 -1
done
