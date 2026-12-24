#!/bin/bash
# queue: after the K1 control, the E1 pilot, then E3 (one process at a time while the load is above 18)
R=$HOME/Source/negative-mass-raw/I233-dh610
wait-arriba unit nm-i233-k1ctl --timeout 2h
$R/run_04_e1_pilot.sh
$R/run_05_e3.sh
