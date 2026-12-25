#!/bin/bash
# usage: even_lane.sh LIST [WAITPID]: run the grid points of LIST one after another, after WAITPID has ended
RAW=~/out362/raw/I362-negative-mass-sprite1
[ -n "$2" ] && wait-arriba pid "$2" > /dev/null 2>&1
while read -r line; do $RAW/run_even_job.sh $line; done < "$1"
