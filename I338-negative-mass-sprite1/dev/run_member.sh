#!/bin/bash
# usage: run_member.sh OUTDIR PREFIX CACHE MUT|- STAGES MEMBERS [CMEMBERS]
export NUMBA_CACHE_DIR=$HOME/out338/numba_cache OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
out=$1; pre=$2; cache=$3; mut=$4; st=$5; mem=$6; cm=$7
mkdir -p $out $cache
tag=${mem//,/_}; [ -n "$cm" ] && tag=ctl_${cm//,/_}
args="check --stage=$st --cache=$cache --keep-going"
[ "$mut" != "-" ] && args="$args --mutate=$mut"
[ -n "$mem" ] && args="$args --members=$mem"
[ -n "$cm" ] && args="$args --cmembers=$cm"
cd $HOME/w338/notes/black_universe
nice -n 10 ~/venv/bin/python static_c1_classes.py $args > $out/${pre}${mut}_$tag.log 2> $out/${pre}${mut}_$tag.err
echo $? > $out/${pre}${mut}_$tag.rc
