#!/bin/bash
# usage: chain_boxes_after.sh LIST UNIT   waits until the systemd user unit UNIT has ended, then starts a queue worker on lists/LIST (keeps two processes at most)
source "$(dirname "$0")/env505.sh"
LIST=$1; UNIT=$2
while systemctl --user is-active --quiet "$UNIT"; do sleep 30; done
systemd-run --user --unit="nm-i505-${LIST%.txt}" --property=Nice=10 --collect bash "$R505/scripts/launch_I505.sh" "$LIST"
