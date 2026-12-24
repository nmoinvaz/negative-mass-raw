#!/bin/bash
cd /tmp/claude-1000/-home-nathan-Source-negative-mass/e3c88867-2165-4e6c-b46c-ebf75c2974b8/scratchpad/dev
printf '%s\n' "0.2 0.2" "0.3 0.1" "0.2 0" "0.2 -0.2" "0.5 -0.1" "0 0.4" | xargs -P 2 -L 1 bash -c 'nice -n 19 ~/Source/negative-mass-venv314/bin/python d6.py 2 0.02 100 $0 $1 0.7,0.9,1.1,1.3 > d9_$0_$1.log 2>&1'
