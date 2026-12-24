#!/bin/sh
# runs of record of eh_area.py (code as committed in the worktree ~/w311 at the time; see INFO.txt)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
PY=$HOME/venv/bin/python
W=$HOME/w311/notes/black_universe
R=$HOME/out311/raw/I311-negative-mass-sprite2/runs
C=$R/cache
cd $W
mkdir -p $C
rec() { echo "$1 exit=$2" >> $R/EXITS.txt; }
nice -n 10 $PY eh_area.py derive > $R/derive.log 2>&1; rec "eh_area.py derive" $?
( nice -n 10 $PY eh_area.py march mode gam mode+gam --cache=$C > $R/march_1.log 2>&1; echo "exit=$?" >> $R/march_1.log ) &
( nice -n 10 $PY eh_area.py march A0 A0+gam A1R A1R+gam --cache=$C > $R/march_2.log 2>&1; echo "exit=$?" >> $R/march_2.log ) &
( nice -n 10 $PY eh_area.py march A1L A1L+gam G G+gam --cache=$C > $R/march_3.log 2>&1; echo "exit=$?" >> $R/march_3.log ) &
wait
rec "eh_area.py march (3 processes)" "$(grep -h '^exit=' $R/march_*.log | tr '\n' ',')"
nice -n 10 $PY eh_area.py check --cache=$C > $R/check.log 2>&1; E=$?; rec "eh_area.py check --cache=cache" $E
echo "exit=$E" >> $R/check.log
nice -n 10 $PY eh_area.py table --cache=$C > $R/table.log 2>&1; rec "eh_area.py table --cache=cache" $?
printf "%s\n" s_flux s_sign s_gauge s_bgV | xargs -P 4 -I{} sh -c "nice -n 10 $PY eh_area.py derive --mutate={} > $R/mut_{}.log 2>&1; echo exit=\$? >> $R/mut_{}.log"
printf "%s\n" n_nodisp n_rpi n_usign n_eta n_gzero n_c1ref n_lim n_ctl n_fd n_shoot n_scale | xargs -P 4 -I{} sh -c "nice -n 10 $PY eh_area.py check --cache=$C --mutate={} > $R/mut_{}.log 2>&1; echo exit=\$? >> $R/mut_{}.log"
nice -n 10 $PY eh_area.py mutations $R > $R/mutations.log 2>&1; rec "eh_area.py mutations RUNS" $?
git -C $HOME/w311 hash-object notes/black_universe/eh_area.py > $R/INFO_code_hash.txt
echo done > $R/DONE
