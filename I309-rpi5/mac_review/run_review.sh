#!/usr/bin/env bash
# Coordinator's review of #309, from notes/warp of a checkout of wip/i309-walk-walker merged with main.
# T holds the two builds; P is a Python with sympy 1.14.0 and mpmath 1.3.0.
set -u
R=${R:-$HOME/Source/negative-mass-raw/I309-rpi5/mac_review}; P=${P:-python3}; T=${T:-$HOME/Source/negative-mass-i309-target}
CR=$PWD/conical_global
(cd $CR && CARGO_TARGET_DIR=$T/off cargo build -q --release && CARGO_TARGET_DIR=$T/on cargo build -q --release --features locate_lib)
arm() { mkdir -p $CR/target/release; for b in conical_global loglog offgrid; do cp $T/$1/release/$b $CR/target/release/$b; done; }
arm off; $P conical_offgrid.py --grid=ctl --no-controls --nobuild --only=regress167 > $R/off_regress167.log 2>&1; echo "off exit $? (expect 0)"
arm on;  $P conical_offgrid.py --grid=ctl --no-controls --nobuild --only=regress167 > $R/on_regress167.log 2>&1; echo "on exit $? (expect 0)"
MUT_REAL=$CR/target/release/conical_global MUT_NAME=walk-xrange $P conical_offgrid.py --nobuild --no-controls --only=regress167 \
  --bin167=$R/../sys/mut_bin.sh > $R/mut_on_xrange.log 2>&1; echo "walk-xrange exit $? (expect 1)"
