#!/bin/zsh
# I394-mac: the real X = 60 records, one process at a time, in this order. Exit codes go to logs/records_exit.txt.
# usage: run_records.sh   (detached; waits for nothing; each step is its own /usr/bin/time -l process)
RAW=$HOME/Source/negative-mass-raw/I394-mac
I382=$HOME/Source/negative-mass-raw/I382-mac
SC=$HOME/Source/negative-mass-i394/notes/wormhole_evolution/settled_mass_prompt_x60.py
PY=$HOME/Source/negative-mass/.venv/bin/python
export NUMBA_NUM_THREADS=1
cd $HOME/Source/negative-mass-i394/notes/wormhole_evolution
step() {   # step <name> <args...>
  local n=$1; shift
  /usr/bin/time -l nice -n 10 gtimeout 7200 $PY $SC "$@" > $RAW/logs/$n.log 2> $RAW/logs/$n.time
  echo "$n exit $?" >> $RAW/logs/records_exit.txt
}
ctl() {    # ctl <B> <A> <tag> <in|out> [role]
  local B=$1 A=$2 T=$3 E=$4 R=$5
  local x=(); [[ -n "$R" ]] && x=(--role=$R)
  step ctl_$T control --raw=$RAW --B=$B --h=0.01 --A=$A --tag=$T --stored=$I382/runs/B${B}_h0.01/bisend_dn_et_$E $x
}
# pilot b0.2_rc done separately (ctl_b0.2_rc.log)
ctl 0.2   0.06763193316262996 b0.2_et in ET
ctl 0.175 0.05013786813279019 b0.175_rc out
ctl 0.175 0.05013786819286438 b0.175_et in ET
for B in 0.175 0.2; do
  step reads1_B$B  reads  --raw=$RAW --B=$B --h=0.01 --tier=1
  step bisect_B$B  bisect --raw=$RAW --B=$B --h=0.01 --tol=1e-10 --fine=1e-16
  step ladder_B$B  ladder --raw=$RAW --B=$B --h=0.01
  step fine30_B$B  fine30 --raw=$RAW --B=$B --h=0.01 --fine=1e-16
done
for B in 0.175 0.2; do
  step reads2_B$B  reads  --raw=$RAW --B=$B --h=0.01 --tier=2
done
echo "records done" >> $RAW/logs/records_exit.txt
