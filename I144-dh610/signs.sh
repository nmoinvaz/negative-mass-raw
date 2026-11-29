#!/bin/bash
# The sign of np.abs(array) - abs(scalar) at each cut (column 7 of retab's table) on rpi5, the Mac and dh610, side by side,
# and the sectors where --mutate=abscut fires (A3 fails) on each machine, which are the "-" rows.
RAW=$HOME/Source/negative-mass-raw
signs() { awk -F'|' '/^\| σR = 8, m/{s=8;next} /^\| σR = 16, m/{s=16;next} /^\| [0-9]/{if(s){gsub(/ /,"",$2);gsub(/ /,"",$8);print s, $2, $8}}' "$1"; }
D=$(mktemp -d)
signs $RAW/I140-rpi5/retab_rpi5.txt > $D/rpi5
signs $RAW/I140-mac/rerun/retab_mac.log > $D/mac
signs $RAW/I144-dh610/retab_dh610.log > $D/dh610
echo "sigmaR m     rpi5 mac dh610"
paste $D/rpi5 $D/mac $D/dh610 | awk '{printf "%-6s %-5s %-4s %-3s %s\n",$1,$2,$3,$6,$9}'
for k in rpi5 mac dh610; do
  echo "abscut sectors on $k (the - rows): $(awk '$3=="−"{printf "(%s, %s) ", $1, $2}' $D/$k)"
done
