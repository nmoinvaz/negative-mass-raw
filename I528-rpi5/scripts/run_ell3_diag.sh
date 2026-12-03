#!/bin/bash
# usage: run_ell3_diag.sh <chain A|B>.  D5 (counter at l = 3), D6a/D6b/D6c (l = 3 Newton diagnostics), declared in README Addendum 4.
# Each line is one log (never overwritten). Chains A and B run as separate detached units (3-process limit).
HERE=$(cd "$(dirname "$0")/.." && pwd); RC=$HERE/scripts/run_count.sh; RE=$HERE/scripts/run_ell3.sh; LOG=$HERE/logs/ell3
M="--case mini --ell 3"
S2="0.1335j;0.1385j"
case "$1" in
A)
  $RC $HERE/logs/dev dev_ell3_qsign_B3 $M --N 441 --L 50 --box=-5e-5,5e-5,0.1322,0.1342 --expect 1 --mutate qsign --lucheck 12
  $RC $LOG D5_B3_mini_L50_N441  $M --N 441 --L 50 --box=-5e-5,5e-5,0.1322,0.1342 --expect 1 --lucheck 24
  $RC $LOG D5_B3_empty_L50_N441 $M --N 441 --L 50 --box=-5e-5,5e-5,0.1352,0.1372 --expect 0 --lucheck 24
  $RC $LOG D5_B3_mini_qsign_L50_N441 $M --N 441 --L 50 --box=-5e-5,5e-5,0.1322,0.1342 --expect 1 --mutate qsign --lucheck 12
  for N in 341 541 641 741 841; do   # D6b: N scan at L = 50
    $RE $LOG D6b_L50_N$N $M --N $N --L 50 --starts "$S2"
  done ;;
B)
  $RE $LOG D6a_L50_N441 $M --N 441 --L 50 --starts "0.1333j;0.1335j;0.1337j;1e-6+0.1334j"
  $RE $LOG D6a_L60_N541 $M --N 541 --L 60 --starts "0.1333j;0.1335j;0.1337j;1e-6+0.1334j"
  for L in 40 50 70 80; do   # D6c: L scan at N = 541
    $RE $LOG D6c_L${L}_N541 $M --N 541 --L $L --starts "$S2"
  done ;;
esac
# Post-hoc runs of README Addendum 5 (chains C and D); the case block above is unchanged.
S4="0.1335j;0.1385j;0.133223j;0.1386j"
case "$1" in
C)
  $RC $HERE/logs/dev dev_ell3_ell_B3 $M --N 441 --L 50 --box=-5e-5,5e-5,0.1322,0.1342 --expect 1 --mutate ell --lucheck 12
  $RC $LOG D5b_B3_mini_ell_L50_N441 $M --N 441 --L 50 --box=-5e-5,5e-5,0.1322,0.1342 --expect 1 --mutate ell --lucheck 12
  $RE $LOG D5c_qsign_L50_N441 $M --N 441 --L 50 --starts "0.1335j" --mutate qsign
  $RE $LOG D7_L70_N631 $M --N 631 --L 70 --starts "$S4"
  $RE $LOG D7_L80_N721 $M --N 721 --L 80 --starts "$S4" ;;
D)
  $RE $LOG D7_L90_N811 $M --N 811 --L 90 --starts "$S4" ;;
esac
