#!/bin/zsh
# runs of record for #351; each log ends with its exit code
cd ~/w351/notes/wormhole_evolution
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
D=~/out351/raw/I351-negative-mass-sprite1
R289=~/raw351/r/I289-negative-mass-sprite1/cache
run(){ # name args...
  local name=$1; shift
  nice -n 10 ~/venv/bin/python pulse_response_d6.py "$@" > $D/logs/$name.log 2>&1
  echo "exit $?" >> $D/logs/$name.log
}
( run sym sym; run control5 control5 --cache=$D/cache_D5 --match5=$R289; run record record --cache=$D/cache ) &
( run planted planted --cache=$D/cache; run nonlin nonlin --cache=$D/cache ) &
wait
echo done > $D/logs/RECORDS_DONE
