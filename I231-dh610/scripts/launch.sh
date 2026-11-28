#!/bin/bash
# usage: launch.sh NAME DIR TIMEOUT_S CMD...   start run1.sh as the transient user unit nm-i231-NAME once fewer than 4 nm-i231-* units are active (nice -n 10, one thread each).
RAW=${RAW:-$HOME/Source/negative-mass-raw/I231-dh610}
name=$1; shift
while [ "$(systemctl --user list-units 'nm-i231-*' --no-legend --state=active,activating | wc -l)" -ge 4 ]; do sleep 5; done
systemd-run --user --unit=nm-i231-$name --collect -p WorkingDirectory=$HOME/Source/negative-mass-i231/notes/wormhole_evolution nice -n 10 bash $RAW/scripts/run1.sh "$@" 2>&1 | tail -1
sleep 1
