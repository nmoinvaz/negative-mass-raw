#!/bin/bash
# run_muts7.sh PART OUTDIR BASELINE LANE NLANES NAME... : the analysis with --mutate=NAME for names LANE, LANE+NLANES, ... ; each log gets the exit code on its last line. Never overwrites a log.
PART=$1; OD=$2; BL=$3; LANE=$4; NL=$5; shift 5
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_NUM_THREADS=1
mkdir -p $OD; cd $HOME/w333/notes/wormhole_evolution
k=0
for NAME in "$@"; do
  if [ $((k % NL)) -eq $LANE ]; then
    lg=$OD/$NAME.log; n=1; while [ -e $lg ]; do n=$((n+1)); lg=$OD/$NAME.$n.log; done
    t0=$(date +%s)
    nice -n 10 $HOME/venv/bin/python settled_mass_route7.py analyze --part=$PART --mutate=$NAME --baseline=$BL > $lg 2> ${lg%.log}.err
    echo "rc=$?" >> $lg
    echo "$(date '+%T') $NAME $(tail -1 $lg) $(( $(date +%s) - t0 )) s"
  fi
  k=$((k+1))
done
