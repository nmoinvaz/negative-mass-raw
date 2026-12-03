#!/bin/bash
# D1, D1b, D2 of record (planted mini boson star, l = 3). logs in logs/ell3/. D1 and D1b must exit 0, D2 (--away) exit 0 too:
# its reference test is inverted, so exit 0 means the mutated solve did NOT land within 1e-6 of the reference.
HERE=$(cd "$(dirname "$0")/.." && pwd); LOG=$HERE/logs/ell3; RE=$HERE/scripts/run_ell3.sh
A="--ref=-1.062289865e-07,0.133217383804"; B="--ref=-8.968263267e-08,0.138146034155"
$RE $LOG D1_3a_L50_N441  --case mini --ell 3 --N 441 --L 50 --starts "0.1335j" $A;          echo "D1 3a (50,441) exit $?"
$RE $LOG D1b_3b_L50_N441 --case mini --ell 3 --N 441 --L 50 --starts "0.1385j" $B;          echo "D1b 3b (50,441) exit $?"
$RE $LOG D2_ell_L50_N441 --case mini --ell 3 --N 441 --L 50 --starts "0.1335j" $A --away --mutate ell; echo "D2 ell (50,441) exit $? (0 = left the reference)"
$RE $LOG D1_3a_L60_N541  --case mini --ell 3 --N 541 --L 60 --starts "0.1335j" $A;          echo "D1 3a (60,541) exit $?"
$RE $LOG D1b_3b_L60_N541 --case mini --ell 3 --N 541 --L 60 --starts "0.1385j" $B;          echo "D1b 3b (60,541) exit $?"
