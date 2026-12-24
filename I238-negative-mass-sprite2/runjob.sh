#!/bin/bash
# usage: runjob.sh ID RES STAGE ; writes results/<id>_<res>[_low].json and logs/count_<id>_<res>_<stage>.log
cd /home/sprite/w238/notes/black_universe
R=/home/sprite/out238/raw/I238-negative-mass-sprite2
id=$1; res=$2; stage=$3; suf=""; [ "$stage" = low ] && suf="_low"
mkdir $R/locks/${id}_${res}_${stage} 2>/dev/null || exit 0
t0=$(date +%s)
OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 /home/sprite/venv/bin/python bounce_members.py count $id --res=$res --stage=$stage --out=$R/results/${id}_${res}${suf}.json > $R/logs/count_${id}_${res}_${stage}.log 2>&1
echo "$id $res $stage exit $? $(( $(date +%s) - t0 )) s" >> $R/logs/count_done.log
