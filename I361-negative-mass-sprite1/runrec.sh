#!/bin/bash
# runrec.sh NAME CMD... : stdout NAME.log, stderr NAME.err, exit code NAME.rc (running until it ends) in the raw folder
R=$HOME/out361/raw/I361-negative-mass-sprite1
n=$1; shift
echo running > $R/$n.rc
echo "$@" > $R/$n.cmd
"$@" > $R/$n.log 2> $R/$n.err
echo $? > $R/$n.rc
