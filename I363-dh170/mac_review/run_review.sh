#!/usr/bin/env bash
# Coordinator's review of #363, from notes/wormhole_next of a checkout of wip/i363-light-cone (ce2c990).
# The script reads no CLD file; --cld only names the clone whose commit is printed.
set -u
R=${R:-$HOME/Source/negative-mass-raw/I363-dh170/mac_review}; P=${P:-python3}; CLD=${CLD:-$HOME/Source/choptuik-large-d}
nice -n 10 $P light_cone_test_field.py --cld $CLD > $R/output.txt; echo "check exit $? (expect 0)"
nice -n 10 $P light_cone_test_field.py --cld $CLD --mutate=mux > $R/mut_mux.txt 2>&1; echo "mux exit $? (expect 1)"
f() { grep -v -E 'elapsed|[0-9.]+ s\b|CLD \(read only\)|python|sympy|Python' "$1" | sed -E 's/[0-9]+\.[0-9]+ s//g'; }
diff <(f light_cone_test_field_output.txt) <(f $R/output.txt) && echo "output equal to the record"
diff <(grep -E 'PASS|FAIL' $R/../ls_mut_mux.txt) <(grep -E 'PASS|FAIL' $R/mut_mux.txt) && echo "mux equal to the record"
