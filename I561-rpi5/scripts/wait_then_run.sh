#!/bin/bash
# usage: wait_then_run.sh MODE JOBFILE; MODE any: start when one of the two task 3 workers has ended; MODE both: when both have
a=nm-i561-t3a; b=nm-i561-t3b
act() { systemctl --user is-active --quiet "$1"; }
if [ "$1" = any ]; then while act $a && act $b; do sleep 30; done; else while act $a || act $b; do sleep 30; done; fi
exec /bin/bash $HOME/Source/negative-mass-raw/I561-rpi5/scripts/run_jobs.sh "$2"
