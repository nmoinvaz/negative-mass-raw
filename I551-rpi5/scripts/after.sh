#!/bin/bash
# after.sh DONEFILE LIST: wait for done/DONEFILE.rc (the last job of a step-1 lane), then run the queue worker on lists/LIST (keeps at most 2 of my processes running)
HERE=$(cd "$(dirname "$0")/.." && pwd)
until [ -f "$HERE/done/$1.rc" ]; do sleep 10; done
exec "$HERE/scripts/launch_I551.sh" "$2" >> "$HERE/logs/worker_${2%.txt}.out" 2>&1
