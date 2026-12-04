#!/bin/bash
# part 2 addendum of #541: the box-length cells on A, then the readings of record with the final indep_bg541_s.py.
# usage: run_part2c.sh [REF_RE,REF_IM SPREAD]   (the S readings with G-b only when REF and SPREAD are given)
RAW=$HOME/Source/negative-mass-raw
D=$RAW/I541-rpi5
OLD=$RAW/I532-rpi5/logs/real
RJ=$D/scripts/run_job.sh
A=$D/data/bg541_R120.npz
L=$D/logs
export TMO=7200
J() { tag=$1; shift; "$RJ" "$L" "p2_$tag" "$@"; echo "p2_$tag exit $?"; }
Q=indep_moment532_quad.py
REF3A=-1.062289865e-07,0.133217383804
J xl_A_3a_L60_N541 $Q --case mini --ell 3 --bgext none --nref 4 --bgfile $A --N 541 --L 60 --newton 0.1335j --ref $REF3A --bar 1e-6
J xl_A_3a_L90_N811 $Q --case mini --ell 3 --bgext none --nref 4 --bgfile $A --N 811 --L 90 --newton 0.1335j --ref $REF3A --bar 1e-6
