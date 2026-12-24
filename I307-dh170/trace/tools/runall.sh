#!/bin/bash
# one traced dd scan per point, the main arm of I207-mac run_07 (no --lk, no --rstop unless stated)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
run() { name=$1; shift; s=$(date +%s.%N); nice -n 19 ./target/release/offgrid scan "$@" > out/$name.json 2> out/$name.err; echo "$name exit=$? $(echo "$(date +%s.%N) - $s" | bc)s"; }
run p2_1e4 --prec dd --mode conserve --fi 2.0 --c 10000.0
run m2_1e4 --prec dd --mode conserve --fi -2.0 --c -10000.0
run p4_3e4 --prec dd --mode conserve --fi 4.0 --c 30000.0
run p8_1e5 --prec dd --mode conserve --fi 8.0 --c 100000.0
run p128_m1e6 --prec dd --mode conserve --fi 128.0 --c -1000000.0
run p5_3e4 --prec dd --mode conserve --fi 5.0 --c 30000.0
run p12_1e5 --prec dd --mode conserve --fi 12.0 --c 100000.0
run p24_3e5 --prec dd --mode conserve --fi 24.0 --c 300000.0
run p64_1e6 --prec dd --mode conserve --fi 64.0 --c 1000000.0
run p128_m3e6 --prec dd --mode conserve --fi 128.0 --c -3000000.0
run p2_3000 --prec dd --mode conserve --fi 2.0 --c 3000.0 --rstop 1e-8 --rabs 1
run m2_m3000 --prec dd --mode conserve --fi -2.0 --c -3000.0 --rstop 1e-8 --rabs 1
run p1.5_1e4_dd --prec dd --mode conserve --fi 1.5 --c 10000.0
run p1.5_1e4_qd --prec qd --mode conserve --fi 1.5 --c 10000.0
