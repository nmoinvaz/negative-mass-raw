#!/bin/bash
# usage: build_arm.sh ARM [cargo build args]   builds the crate into its own target dir
CR=$HOME/Source/negative-mass-i309/notes/warp/conical_global
arm=$1; shift
cd "$CR" || exit 3
git -C "$CR" log -1 --format='# source %H %s'
git -C "$CR" status --porcelain -- . | sed 's/^/# modified: /'
CARGO_TARGET_DIR=$HOME/Source/negative-mass-i309-target/$arm nice -n 10 $HOME/.cargo/bin/cargo build --release --locked -j 2 "$@"
