#!/bin/bash
# usage: lane.sh QUEUEFILE OUTROOT PSTARDIR : runs the lines "KIND N K E" of the queue one after another through run1.sh
while read -r kind n k e; do
  [ -z "$kind" ] && continue
  "$HOME/Source/negative-mass-raw/I298-dh610/scripts/run1.sh" "$kind" "$n" "$k" "$e" "$2" "$3"
done < "$1"
