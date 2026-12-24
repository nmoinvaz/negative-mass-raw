#!/bin/bash
# runs of record for #312: derive, planted, then each mutation once (derive + planted, quotes for quote_alter); exit codes in codes.txt
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd ~/w312/notes/black_universe || exit 2
D=~/out312/raw/I312-negative-mass-sprite2/runs
PY=~/venv/bin/python
: > $D/codes.txt
run() { name=$1; shift; "$@" > $D/$name.log 2>&1; echo "$name exit $? : $*" >> $D/codes.txt; }
run derive nice -n 10 $PY first_law_lit.py derive
run planted nice -n 10 $PY first_law_lit.py planted
for m in m_eps m_pot m_thphi m_thgr m_noxth m_q2 m_or m_dxi m_alpha m_gam m_noN m_S6 m_D1; do
  : > $D/mut_$m.log
  nice -n 10 $PY first_law_lit.py derive --mutate=$m >> $D/mut_$m.log 2>&1; c1=$?
  nice -n 10 $PY first_law_lit.py planted --mutate=$m >> $D/mut_$m.log 2>&1; c2=$?
  echo "mut_$m exit derive $c1 planted $c2" >> $D/codes.txt
done
: > $D/mut_q5_plant.log
nice -n 10 $PY first_law_lit.py quotes --only=Q5 --mutate=q5_plant >> $D/mut_q5_plant.log 2>&1
echo "mut_q5_plant exit $?" >> $D/codes.txt
: > $D/mut_quote_alter.log
nice -n 10 $PY first_law_lit.py quotes --only=Q1 --mutate=quote_alter >> $D/mut_quote_alter.log 2>&1
echo "mut_quote_alter exit $?" >> $D/codes.txt
echo done >> $D/codes.txt
