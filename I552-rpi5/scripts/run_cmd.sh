#!/bin/bash
# run_cmd.sh ARGS...   (called by the queue worker) runs compact_polar_upper552.py ARGS from the code folder; exit status is the script's
cd "$NR" || exit 2
exec "$PY" -u compact_polar_upper552.py "$@"
