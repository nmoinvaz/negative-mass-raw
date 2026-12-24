#!/bin/bash
# qd windows E (eps = +1 and -1) and S3Q on the clean build of 33ff4b6 plus the driver of the commit named in commit.txt
R=$HOME/Source/negative-mass-raw/I234-dh610
W=$HOME/Source/negative-mass-i234/phase2/radial
export TR_BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.33ff4b6.native TR_NICE=19 RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_02_q.pid
cd $W
for st in Q1 S3Q; do
  ~/Source/negative-mass-venv314/bin/python -I taylor_radial.py --raw=$R --only=$st > $R/run_02_${st,,}.log 2> $R/run_02_${st,,}.err
  echo "exit $st $? $(date -Is)" >> $R/run_02_q.pid
done
