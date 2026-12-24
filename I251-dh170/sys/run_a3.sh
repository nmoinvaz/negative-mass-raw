#!/bin/bash
# A3: #252's gated sweep (tests/locate_rounding.rs unchanged, one switch in options()) in the scratch clone
# multisolver-i252 at 0c07656, with the signal on and then off, 3 shards each, one process, nice 19. Starts when the
# runs of record have finished.
R=$HOME/Source/negative-mass-raw/I251-dh170
L=$R/sys/run_logged.sh
M=$HOME/Source/negative-mass-i251-libs/multisolver-i252
wait-arriba file "$R/run_99_record.finished" --timeout 300m || exit 3
for sig in on off; do
  for i in 0 1 2; do
    LOCATE_ROUNDING_SIGNAL=$sig LOCATE_ROUNDING_SHARD=$i/3 nice -n 19 $L "$R/i252_heldout" run_2${i}_a3_${sig} "$M" \
      cargo test --release --test locate_rounding rounding_sweep -- --ignored --nocapture --test-threads 1
  done
done
date -u +%FT%TZ > "$R/i252_heldout/a3.finished"
