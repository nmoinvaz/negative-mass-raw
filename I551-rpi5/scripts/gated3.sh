#!/bin/bash
# gated3.sh ARGS...: run compact_polar_touch551_cls.py ARGS only if plant3 exited 0 and its mutations p3_registered and p3_shift exited 1 (amendment 6)
[ "$(cat "$R518/done/plant3.rc" 2>/dev/null)" = 0 ] || { echo "gated3.sh: plant3 did not exit 0; not run"; exit 4; }
for m in plant3_registered plant3_shift; do
  [ "$(cat "$R518/done/$m.rc" 2>/dev/null)" = 1 ] || { echo "gated3.sh: mutation $m did not exit 1; not run"; exit 4; }
done
exec "$PY" -u compact_polar_touch551_cls.py "$@"
