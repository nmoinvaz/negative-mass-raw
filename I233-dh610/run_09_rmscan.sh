#!/bin/bash
# G3's probe: D from the star and from the star on the second layout, each with its own matching radius and the other's
R=$HOME/Source/negative-mass-raw/I233-dh610
C=$HOME/Source/negative-mass-i233-ckpt
BIN=$HOME/Source/negative-mass-i233-bin/taylor_radial.4e3624e.native
export OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg) pid $$" > $R/run_09_rmscan.pid
for a in 4.015 4.0 3.5 3.9; do
  if [ $a = 4.0 ] || [ $a = 4.015 ]; then f=$C/rows/ckpt_$a.txt; else f=$R/ckpt/ckpt_$a.txt; fi
  nice -n 19 $BIN rmscan restart=$f > $R/run_09_rm$a.jsonl 2> $R/run_09_rm$a.err
  echo "exit rm$a $? $(date -Is)" >> $R/run_09_rmscan.pid
done
