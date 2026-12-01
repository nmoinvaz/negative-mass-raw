#!/bin/bash
# usage: chain_after_job.sh LIST JOB   waits until done/JOB.rc exists, then starts a queue worker on lists/LIST (keeps two processes at most)
source "$(dirname "$0")/env505.sh"
LIST=$1; JOB=$2
until [ -e "$R505/done/$JOB.rc" ]; do sleep 30; done
systemd-run --user --unit="nm-i505-${LIST%.txt}" --property=Nice=10 --collect bash "$R505/scripts/launch_I505.sh" "$LIST"
