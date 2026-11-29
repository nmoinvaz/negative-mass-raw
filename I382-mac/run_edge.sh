#!/bin/zsh
# #382 post hoc: the ET-edge bisections, two lanes at a time (one process each, nice 10). Needs I382_HERE exported.
export I382_HERE=${0:A:h}
source $I382_HERE/lane_fns.sh
date -u +"%FT%TZ start" >> $I382_HERE/logs/edge_exit.txt
( bise 0.175 0.01; bise 0.175 0.005 ) &
( bise 0.2 0.01; bise 0.2 0.005 ) &
wait
date -u +"%FT%TZ EDGE_DONE" >> $I382_HERE/logs/edge_exit.txt
