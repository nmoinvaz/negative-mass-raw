#!/bin/bash
# Runs of record of #240, one lane (one process, nice 10, one thread). Usage: run_lane.sh LANE. A job directory or log that exists is never overwritten.
source $HOME/out240/env.sh
cd $BU
job() {            # job NAME ARGS...
  name=$1; shift
  if [ -e "$R/runs/$name" ] || [ -e "$R/runs/$name.log" ]; then echo "exists: $name" >&2; exit 2; fi
  s=$(date +%s)
  nice -n 10 timeout 3000 $PY evolve_families.py job "$@" --out=$R/runs/$name > $R/runs/$name.log 2> $R/runs/$name.err
  echo "rc=$? wall_s=$(( $(date +%s)-s ))" >> $R/runs/$name.log
}
case $1 in
1) job AN_h0.0025 --family=analytic --h=0.0025 ;;
2) job P1_h0.0025 --family=pulse --pulse=P1 --h=0.0025 ;;
3) for h in 0.02 0.01 0.005; do job AN_h$h --family=analytic --h=$h; done
   job P2_h0.005 --family=pulse --pulse=P2 --h=0.005
   job P3_h0.005 --family=pulse --pulse=P3 --h=0.005 ;;
4) for h in 0.02 0.01 0.005; do job P1_h$h --family=pulse --pulse=P1 --h=$h; done
   job P2_h0.01 --family=pulse --pulse=P2 --h=0.01
   job P3_h0.01 --family=pulse --pulse=P3 --h=0.01 ;;
esac
echo "lane $1 done" > $R/runs/lane_$1.done
