#!/bin/bash
# usage: build_walkdump.sh ARM [cargo build args]   builds sys/walkdump against the crate as it is in the worktree
cd "$HOME/Source/negative-mass-raw/I309-rpi5/sys/walkdump" || exit 3
arm=$1; shift
CARGO_TARGET_DIR=$HOME/Source/negative-mass-i309-target/walkdump_$arm nice -n 10 $HOME/.cargo/bin/cargo build --release -j 2 "$@"
