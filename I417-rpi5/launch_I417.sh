#!/bin/bash
# I417 run of record: two detached resumable workers at nice 10, one thread each.
# usage: launch_I417.sh   (from anywhere); the second worker starts only if the 15-min load is below 4.
R=$HOME/Source/negative-mass-raw/I417-rpi5
W=$HOME/Source/negative-mass-i417/notes/warp
PY=$HOME/Source/negative-mass-venv314/bin/python
cd "$W" || exit 1
for i in 0 1; do
  if [ "$i" = 1 ]; then
    l15=$(awk '{print $3}' /proc/loadavg)
    if awk -v l="$l15" 'BEGIN{exit !(l>=4)}'; then echo "load15 $l15 >= 4: worker 1 not started" | tee -a "$R/logs/launch.log"; exit 0; fi
  fi
  ts=$(date +%Y%m%d-%H%M%S)
  setsid nohup bash -c "OMP_NUM_THREADS=1 nice -n 10 $PY conical_params_starts.py --run=$i/2 > $R/logs/run_${i}of2_$ts.log 2>&1; echo \$? > $R/logs/run_${i}of2_$ts.rc" > /dev/null 2>&1 &
  echo "$ts worker $i/2 started" | tee -a "$R/logs/launch.log"
done
