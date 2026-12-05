#!/bin/bash
# gated.sh ARGS...: run compact_polar_touch551_cls.py ARGS only if the planted check `synth` exited 0 and its four mutations (mirror, jitter, nospread, offsetroot) exited 1 (planted truth before real data)
[ "$(cat "$R518/done/synth.rc" 2>/dev/null)" = 0 ] || { echo "gated.sh: synth did not exit 0; not run"; exit 4; }
for m in synth_mirror synth_jitter synth_nospread synth_offsetroot; do
  [ "$(cat "$R518/done/$m.rc" 2>/dev/null)" = 1 ] || { echo "gated.sh: mutation $m did not exit 1; not run"; exit 4; }
done
exec "$PY" -u compact_polar_touch551_cls.py "$@"
