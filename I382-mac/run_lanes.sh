#!/bin/zsh
# Real records of #382: scan lanes, step-3 lanes, then the bisections, two processes at a time (h = 0.005 peaks near 6 GiB).
export I382_HERE=${0:A:h}
cd $I382_HERE; mkdir -p logs points runs bisect
printf '%s\n' "0.2 0.005" "0.175 0.005" "0.2 0.01" "0.175 0.01" | xargs -P 2 -L 1 zsh -c 'source "$I382_HERE/lane_fns.sh"; lane "$0" "$1" ref,step1,scan_dn,scan_up'
printf '%s\n' "0.15 0.01" "0.155 0.01" "0.15 0.005" "0.155 0.005" | xargs -P 2 -L 1 zsh -c 'source "$I382_HERE/lane_fns.sh"; lane "$0" "$1" ref'
for hh in 0.005 0.01; do printf '%s\n' "0.2 $hh dn" "0.2 $hh up" "0.175 $hh dn" "0.175 $hh up"; done | xargs -P 2 -L 1 zsh -c 'source "$I382_HERE/lane_fns.sh"; bis "$0" "$1" "$2"'
echo LANES_DONE >> logs/lanes_exit.txt
