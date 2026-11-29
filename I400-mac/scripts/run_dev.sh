#!/bin/zsh
# usage: run_dev.sh NAME [CODEDIR]
# The development set at h = 0.02 in I400-mac/dev/NAME: departure reads of every member, the blind prediction (committed and pushed to the raw repository), then the chains of t_dep = 36, 38, 40, 42
# and REPC2 under that prediction. The later members' chains are not run in development (the blind test of the runs of record needs them unread); their fates are checked by `chain --fates_only`.
NAME=$1; CD=${2:-~/Source/negative-mass-i400/notes/wormhole_evolution}
RAW=~/Source/negative-mass-raw; ME=$RAW/I400-mac; D=$ME/dev/$NAME
export NUMBA_NUM_THREADS=1
PY=~/Source/negative-mass/.venv/bin/python
mkdir -p $D/blind
$ME/scripts/run_depart.sh $D 0.02 $RAW/I388-mac/dev/set_a $RAW/I284-mac/dev - $CD
$PY $CD/settled_mass_restart_chain2.py predict --raw=$D --out=$D/blind/prediction.json --hs=0.02 > $D/logs/predict.log 2>&1
(cd $RAW && python3 make_index.py >/dev/null; git add I400-mac INDEX.md && git commit -q -m "I400-mac: dev/$NAME blind prediction (#400, #402)" && git pull --no-rebase -q && git push -q)
CM=$(git -C $RAW rev-parse HEAD)
$ME/scripts/run_chain.sh $D 0.02 $RAW/I388-mac/dev/set_a $RAW/I284-mac/dev $RAW/I387-mac/dev $D/blind/prediction.json $CM - $CD 36 38 40 42
(cd $RAW && python3 make_index.py >/dev/null; git add I400-mac INDEX.md && git commit -q -m "I400-mac: dev/$NAME chains (#400, #402)" && git pull --no-rebase -q && git push -q)
echo "$(date +%H:%M:%S) dev $NAME done, prediction commit $CM" >> $D/logs/h0.02/cmds.log
