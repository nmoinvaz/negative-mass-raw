#!/bin/sh
# runs of record and controls: at most four processes at a time, nice 10, one thread, no bytecode
R=$HOME/out290/raw/I290-negative-mass-sprite1/runs
mkdir -p $R/mut
cd $HOME/w290/notes/wormhole_evolution || exit 1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
job() { n=$1; d=$2; shift 2; nice -n 10 $HOME/venv/bin/python second_sheet.py run "$@" > $d/$n.log 2>&1; echo "rc=$?" > $d/$n.rc; }
case "$1" in
record)
  job ref $R --only=ref &
  job sheet_planted $R --only=sheet,planted &
  job ellis_4_even $R --only=ellis --sector=4,even &
  job ellis_4_odd $R --only=ellis --sector=4,odd &
  wait
  job ellis_5_even $R --only=ellis --sector=5,even &
  job ellis_5_odd $R --only=ellis --sector=5,odd &
  wait ;;
esac
