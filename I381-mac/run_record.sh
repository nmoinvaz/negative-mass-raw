#!/bin/zsh
# One record run of #381: run_record.sh B h side (X = 30). Refuses to overwrite an existing run; exit code in exit.txt, stdout, stderr and /usr/bin/time -l in log.txt.
export NUMBA_NUM_THREADS=1
B=$1; H=$2; SD=$3
DRV=~/Source/negative-mass-i381/notes/wormhole_evolution/settled_mass_prompt_late.py
D=${0:A:h}/runs/G_B${B}_h${H}_${SD}
[[ -e $D/log.txt ]] && { echo "exists: $D"; exit 2; }
mkdir -p $D
date -u +%FT%TZ > $D/started.txt
nice -n 10 /usr/bin/time -l ~/Source/negative-mass/.venv/bin/python $DRV run --B=$B --h=$H --side=$SD --X=30 --out=$D > $D/log.txt 2>&1
echo $? > $D/exit.txt
date -u +%FT%TZ > $D/ended.txt
