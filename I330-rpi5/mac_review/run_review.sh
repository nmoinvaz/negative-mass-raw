#!/usr/bin/env bash
# Coordinator's review of #330. Step 1 runs on rpi5 (aarch64 Linux, binary128 longdouble); step 2 on any machine.
# Run from the negative-mass-raw root, with the negative-mass checkout beside it.
set -u
# 1. on rpi5: the declared check and one mutation, from a fresh worktree and the raw files as committed
#   R=$HOME/review330; mkdir -p $R/raw
#   git -C ../negative-mass worktree add $R/nm fb02142
#   git archive dfd6d57a5 I330-rpi5 I227-rpi5 | tar -x -C $R/raw
#   cd $R/nm/notes/wormhole_evolution
#   P=$HOME/Source/negative-mass-venv314/bin/python
#   $P floor_split.py analyze --raw227=$R/raw/I227-rpi5 --raw=$R/raw/I330-rpi5 > analyze_rpi5.txt                       # exit 1, 33 of 35
#   $P floor_split.py analyze --mutate=drop_data --raw227=$R/raw/I227-rpi5 --raw=$R/raw/I330-rpi5 > drop_data_rpi5.txt  # exit 1
# 2. independent reading of the acceptance table: exact decimals, no numpy
python3 -I I330-rpi5/mac_review/ind330.py I227-rpi5 I330-rpi5 | diff - I330-rpi5/mac_review/ind330_output.txt && echo "ind330: equal to the stored reading"
