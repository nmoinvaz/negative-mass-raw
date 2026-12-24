#!/bin/bash
# usage: dev_run.sh <name> <binary> <eigen args...>: one development run, stopped at 90 min; files dev_<name>.{jsonl,err,pid}
R=$HOME/Source/negative-mass-raw/I234-dh610
N=$1; BIN=$2; shift 2
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$ args $*" > $R/dev_$N.pid
timeout 5400 nice -n 19 $BIN "$@" > $R/dev_$N.jsonl 2> $R/dev_$N.err
echo "exit $N $? $(date -Is)" >> $R/dev_$N.pid
