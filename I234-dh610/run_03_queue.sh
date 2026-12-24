#!/bin/bash
# runs of record, one process at a time: the eigen checks, the qd window, then the mutations (each run's driver exit is its row in run_03_queue.pid)
R=$HOME/Source/negative-mass-raw/I234-dh610
export TR_BIN=$HOME/Source/negative-mass-i234-bin/taylor_radial.197d08e.native TR_NICE=19 RAYON_NUM_THREADS=1 OMP_NUM_THREADS=1 TR_QD_TIMEOUT=5400
PY=$HOME/Source/negative-mass-venv314/bin/python
cd $HOME/Source/negative-mass-i234/phase2/radial
step() { # name rawdir checks [mutation]
  local name=$1 raw=$2 only=$3 mut=$4 rc
  mkdir -p $raw
  echo "start $name $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $R/run_03_queue.pid
  if [ -n "$mut" ]; then
    $PY -I taylor_radial.py --raw=$raw --ckpt=$R/ckpt --only=$only --mutate=$mut > $R/run_03_$name.log 2> $R/run_03_$name.err
  else
    $PY -I taylor_radial.py --raw=$raw --ckpt=$R/ckpt --only=$only > $R/run_03_$name.log 2> $R/run_03_$name.err
  fi
  rc=$?
  echo "exit $name $rc $(date -Is)" >> $R/run_03_queue.pid
}
step eig $R PE,E1,EG
step q1 $R Q1
step m_eignorm $R/controls/eignorm PE,E1 eignorm
step m_eigj1drop $R/controls/eigj1drop PE,E1 eigj1drop
step m_eigj1scale $R/controls/eigj1scale E1 eigj1scale
step m_eigR $R/controls/eigR E1,EG eigR
step m_qdtol $R/controls/qdtol Q1P qdtol
step m_qdpi $R/controls/qdpi Q1P qdpi
step m_qdorder30 $R/controls/qdorder30 Q1P qdorder30
echo "exit queue 0 $(date -Is)" >> $R/run_03_queue.pid
