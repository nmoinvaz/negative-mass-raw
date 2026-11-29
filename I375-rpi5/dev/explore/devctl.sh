#!/bin/bash
# usage: devctl.sh tag name1 name2 ... ; runs each control exactly as run_controls would, logs in the raw dev folder
SP=/tmp/claude-1000/-home-nathan-Source-negative-mass-i375/a3173413-0d65-48f1-a69c-3ae631b1d937/scratchpad
RAWD=$HOME/Source/negative-mass-raw/I375-rpi5/dev
cd $HOME/Source/negative-mass-i375
tag=$1; shift
for m in "$@"; do
  spec=$($HOME/Source/negative-mass-venv314/bin/python - "$m" <<'PY'
import sys,ast,re
src=open('notes/warp/conical_series_radius.py').read()
i=src.index('MUTATIONS = {'); j=src.index('\n}\n',i)
d=ast.literal_eval(src[i+len('MUTATIONS = '):j+2])
o,mem,_,_=d[sys.argv[1]]
print(o,mem)
PY
)
  only=${spec%% *}; mem=${spec#* }
  args="--mutate=$m --only=$only --K=60 --cache=$SP/cache"
  [ -n "$mem" ] && [ "$mem" != "$only" ] && args="$args --members=$mem"
  t=$(date +%s)
  nice -n 10 $HOME/Source/negative-mass-venv314/bin/python notes/warp/conical_series_radius.py $args > $RAWD/dev_${tag}_$m.log 2>&1
  echo "rc=$? $(( $(date +%s)-t )) s" >> $RAWD/dev_${tag}_$m.log
done
