#!/bin/zsh
# planted-check effects of the remaining mutations (dev_planted.sh MUT each); a marker line per lane at the end
HERE=~/Source/negative-mass-raw/I395-mac
L=$1; shift
for m in "$@"; do $HERE/dev_planted.sh $m; echo "$m planted done lane $L" >> $HERE/logs/dev_planted2_exit.txt; done
echo "PLANE $L DONE" >> $HERE/logs/dev_planted2_exit.txt
