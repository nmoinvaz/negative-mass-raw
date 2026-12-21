#!/bin/bash
# poolrec.sh LISTFILE : several workers may run the same list; a job is claimed with mkdir run_NN_name.lock, and a job with an .rc file is done.
# A line of LISTFILE is  NN|name|title|command  (run with $PY, $RAW, $RAWROOT, $NR set, at nice 10).
HERE=$(cd "$(dirname "$0")" && pwd)
export RAW=$HERE RAWROOT=$(dirname "$HERE") NR=${NR:-$HOME/Source/negative-mass-i116/phase2/nonradial} PY=${PY:-$HOME/Source/negative-mass-venv314/bin/python}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
LIST=$(readlink -f "$1")
cd "$NR" || exit 2
while IFS='|' read -r nn name title cmd; do
  [ -z "$nn" ] && continue
  case $nn in \#*) continue;; esac
  b=$RAW/run_${nn}_${name}
  [ -f $b.rc ] && continue
  mkdir $b.lock 2>/dev/null || continue
  c=$(eval "echo \"$cmd\"")
  { echo "# $(date '+%Y-%m-%d %H:%M:%S') cwd=$PWD load=$(cut -d' ' -f1-3 /proc/loadavg)"; echo "# cmd: $c"; } > $b.log
  /usr/bin/time -v nice -n 10 bash -c "$c" >> $b.log 2> $b.err
  echo $? > $b.rc
done < "$LIST"
