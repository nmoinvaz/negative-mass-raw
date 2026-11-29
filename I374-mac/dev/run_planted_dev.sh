#!/bin/zsh
# development run of the planted checks and their controls: usage run_planted_dev.sh WORKTREE RAWDIR N
WT=$1; RAW=$2; N=$3
PY=$HOME/Source/negative-mass/.venv/bin/python
cd $WT
nice -n 10 $PY notes/warp/conical_degeneration.py --no-controls --only=geom,planted_f1,planted_sig,planted_fold,planted_f0,planted_kappa,planted_S,planted_analyzer > $RAW/dev/planted_baseline_$N.log 2> $RAW/dev/planted_baseline_$N.err; echo $? > $RAW/dev/planted_baseline_$N.rc
for m in geom-sig geom-n ev-f1 ev-sig ev-fold loc-q ev-kappa s-f3 an-run; do
  nice -n 10 $PY notes/warp/conical_degeneration.py --mutate=$m > $RAW/dev/planted_ctl_$m.$N.log 2> $RAW/dev/planted_ctl_$m.$N.err; echo $? > $RAW/dev/planted_ctl_$m.$N.rc
done
touch $RAW/dev/planted_dev_$N.done
