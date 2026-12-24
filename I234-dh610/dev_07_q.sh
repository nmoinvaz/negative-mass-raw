#!/bin/bash
# dev queue on the dev binary: alpha_0 = 2.0 base, then the star mutations at alpha_0 = 3.0 (one process at a time)
R=$HOME/Source/negative-mass-raw/I234-dh610
B=$HOME/Source/negative-mass-i234-bin/taylor_radial.3e0bb3c.dev
S2=1.284306405866834e-2; S3=1.868508754613376e-2
$R/dev_run.sh 07a_a2 $B eigen restart=$R/ckpt/ckpt_2.txt s0=$S2 efolds=3
for m in eignorm eigj1scale eigj1drop eigR; do
  $R/dev_run.sh 07_$m $B eigen restart=$R/ckpt/ckpt_3.txt s0=$S3 efolds=3 mutate=$m
done
echo "exit queue 0 $(date -Is)" >> $R/dev_07_q.pid
