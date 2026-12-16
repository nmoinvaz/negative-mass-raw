#!/bin/bash
# import_dev.sh NAME END   (README A2): the dev run dev/p10b_dev_END.* is the control of record NAME.  Same files and exit status as run_track.sh.
source "$(dirname "$0")/env565.sh"
name=$1; d="$R565/dev/p10b_dev_$2"
[ -f "$d.json" ] && [ -f "$d.rc" ] || { echo "no dev run for end $2"; exit 2; }
cp "$d.json" "$R565/runs/$name.json"; cp "$d.report.txt" "$R565/runs/$name.report.txt"
echo "imported from dev/p10b_dev_$2 (sha256 $(sha256sum "$d.json" | cut -c1-16))"; cat "$d.log" "$d.report.txt"
t=$(sed -n 's/^track .* rc=//p' "$d.rc"); r=$(sed -n 's/^report .* rc=//p' "$d.rc")
[ "$t" = 0 ] && exit "$r" || exit "$t"
