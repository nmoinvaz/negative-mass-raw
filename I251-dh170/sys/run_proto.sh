#!/bin/bash
# usage: run_proto.sh <name> <seeds a-b> <test>  -- runs the prototype test binary, keeps the SIG lines in proto/<name>.csv
R=$HOME/Source/negative-mass-raw/I251-dh170
P=$HOME/Source/negative-mass-i251-libs/multisolver-proto
B=$P/$(cat $HOME/Source/negative-mass-i251-libs/raw-work/proto_bin_path)
name=$1; seeds=$2; t=$3
cd "$P" || exit 2
date -u +%FT%TZ > $R/proto/$name.started
PROTO_SEEDS=$seeds nice -n 19 "$B" $t --ignored --nocapture 2>&1 | grep -E "^SIG" > $R/proto/$name.csv
echo ${PIPESTATUS[0]} > $R/proto/$name.rc
date -u +%FT%TZ > $R/proto/$name.finished
