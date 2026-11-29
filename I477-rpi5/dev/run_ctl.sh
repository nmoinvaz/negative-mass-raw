#!/bin/bash
# usage: run_ctl.sh TAG name1 name2 ...   (name "base" = plain run without controls). Logs go to dev/ctl/<name>.log, never overwritten.
R=$HOME/Source/negative-mass-raw/I477-rpi5/dev
TAG=$1; shift
cd $HOME/Source/negative-mass-i477/notes/warp
for m in "$@"; do
  [ -e $R/ctl/$m.log ] && { echo "$m exists, skipped" >> $R/ctl/chain_$TAG.done; continue; }
  if [ "$m" = base ]; then A="--no-controls"; else A="--mutate=$m"; fi
  /usr/bin/time -v nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $HOME/Source/negative-mass-venv314/bin/python conical_closure_eta0_ind3.py $A > $R/ctl/$m.log 2> $R/ctl/$m.err
  echo "$m rc=$?" >> $R/ctl/chain_$TAG.done
done
echo finished >> $R/ctl/chain_$TAG.done
