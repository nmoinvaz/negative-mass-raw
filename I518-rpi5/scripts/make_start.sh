#!/bin/bash
# make_start.sh TRACK.json ALPHA OUT.json: a start record for `track --start-json` from the accepted star at ALPHA of TRACK (star and its attempt, flagged start).
# Not a new solve: the star and its 8 variants are copied unchanged, as the up tracks copy the 1.30 start star.
jq --argjson a "$2" '{zero, dir, stars:[.stars[]|select(.ok and (.alpha-$a|fabs)<1e-9)|.+{start:true}], attempts:[.attempts[]|select(.ok and (.alpha-$a|fabs)<1e-9)|.+{start:true}], from:"'"$1"'"}' "$1" > "$3"
jq -e '(.stars|length)==1 and (.attempts|length)==1' "$3" >/dev/null || { echo "make_start: not exactly one accepted star at $2 in $1" >&2; exit 1; }
