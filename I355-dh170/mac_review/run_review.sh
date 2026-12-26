#!/bin/bash
# Coordinator's review rerun of #355 on the Mac: verdict on a copy of the stored stars, the a1.30 star solve again, and the
# anchor_step mutation on a1.30. The crate is built from the worktree with default features.
# Usage: run_review.sh WORKTREE STARS_COPY   (STARS_COPY: a copy of I355-dh170/stars; the a1.30 solve writes into OUT below)
set -u
W=$1; SC=$2; HERE=$(cd "$(dirname "$0")" && pwd); OUT=$HERE/out
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 RAW6=$(dirname "$HERE")/../I6-mac
T=$W/phase2/nonradial/taylor_polar
(cd "$T" && nice -n 10 cargo build --release --locked -j 4 --target-dir target/mac355) > "$HERE/build.log" 2>&1; echo "build exit $?" > "$HERE/exits.txt"
BIN=$T/target/mac355/release/taylor_polar; shasum -a 256 "$BIN" > "$HERE/bin_sha256.txt"
nice -n 10 $PY "$T/tests/thinwall.py" verdict --out "$SC" --specs weak a1.10 a1.15 a1.20 a1.25 a1.30 > "$HERE/verdict.md" 2>&1; echo "verdict exit $?" >> "$HERE/exits.txt"
mkdir -p "$OUT"
nice -n 10 $PY "$T/tests/thinwall.py" star a1.30 --bin "$BIN" --out "$OUT" > "$HERE/star_a1.30.log" 2>&1; echo "star a1.30 exit $?" >> "$HERE/exits.txt"
nice -n 10 $PY "$T/tests/thinwall.py" miss a1.30 --bin "$BIN" --mutate anchor_step --out "$OUT" > "$HERE/miss_a1.30_anchor_step.log" 2>&1; echo "miss anchor_step exit $?" >> "$HERE/exits.txt"
