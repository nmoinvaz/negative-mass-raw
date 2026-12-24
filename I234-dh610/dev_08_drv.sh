#!/bin/bash
# dev run of the eigen checks of the driver on the dev binary (uncommitted tree), one process
R=$HOME/Source/negative-mass-raw/I234-dh610
export TR_BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.wt1.dev TR_NICE=19 RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $HOME/Source/negative-mass-i234/phase2/radial
for c in PE E1 EG; do
  $HOME/Source/negative-mass-venv314/bin/python -I taylor_radial.py --raw=$R/dev_08 --ckpt=$R/ckpt --only=$c > $R/dev_08/drv_$c.log 2> $R/dev_08/drv_$c.err
  echo "exit $c $? $(date -Is)" >> $R/dev_08_drv.pid
done
