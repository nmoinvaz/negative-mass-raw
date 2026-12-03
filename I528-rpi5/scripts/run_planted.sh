#!/bin/bash
# Suite B of record (planted mini boson star, l = 2). usage: run_planted.sh <chain 1|2>   logs in logs/planted/
# chain 1: B1 at (50, 441), B2 up and dn, B3 qsign, B4 ell.  chain 2: B1 at (60, 541).
# Expected exit 0 except B3 and B4, which must exit 1.
HERE=$(cd "$(dirname "$0")/.." && pwd); LOG=$HERE/logs/${LOGSUB:-planted}   # LOGSUB=planted_r2 for the rerun with the equilibrated phase
RC=$HERE/scripts/run_count.sh
BM="--box=-1.035e-4,-3.5e-6,0.1185,0.1205"
BU="--box=-1.035e-4,-3.5e-6,0.1285,0.1305"
BD="--box=-1.035e-4,-3.5e-6,0.1085,0.1105"
case ${1:?} in
1)
  $RC $LOG B1_L50_N441      --case mini --N 441 --L 50 $BM --expect 1 --lucheck 12; echo "B1_L50_N441 exit $?"
  $RC $LOG B2_up_L50_N441   --case mini --N 441 --L 50 $BU --expect 0;              echo "B2_up exit $?"
  $RC $LOG B2_dn_L50_N441   --case mini --N 441 --L 50 $BD --expect 0;              echo "B2_dn exit $?"
  $RC $LOG B3_qsign_L50_N441 --case mini --N 441 --L 50 $BM --expect 1 --mutate qsign; echo "B3 qsign exit $? (must be 1)"
  $RC $LOG B4_ell_L50_N441  --case mini --N 441 --L 50 $BM --expect 1 --mutate ell;   echo "B4 ell exit $? (must be 1)" ;;
2)
  $RC $LOG B1_L60_N541      --case mini --N 541 --L 60 $BM --expect 1 --lucheck 12; echo "B1_L60_N541 exit $?" ;;
esac
