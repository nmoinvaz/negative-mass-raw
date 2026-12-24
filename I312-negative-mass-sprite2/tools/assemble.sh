#!/bin/bash
# first_law_lit_output.txt from the logs of the runs of record
R=~/out312/raw/I312-negative-mass-sprite2/runs
O=~/w312/notes/black_universe/first_law_lit_output.txt
{
echo "# first_law_lit.py, runs of record (#312); md5 of the script: $(cut -d' ' -f1 $R/md5.txt); cwd notes/black_universe; ~/venv/bin/python, nice -n 10, OMP_NUM_THREADS=1"
for pair in "derive:first_law_lit.py derive" "derive_eps1:first_law_lit.py derive --only=S0,S1,S2,S3,S4,S5 --eps=1" "planted:first_law_lit.py planted" "quotes:first_law_lit.py quotes"; do
  name=${pair%%:*}; cmd=${pair#*:}
  echo; echo "\$ $cmd"; cat $R/$name.log; echo "(exit code in codes: $(grep -h "^$name exit" $R/codes.txt $R/codes_extra.txt 2>/dev/null | head -1))"
done
echo; echo "\$ first_law_lit.py mutations runs/   (fired sets of runs/mut_<name>.log against the declared ones)"
~/venv/bin/python ~/w312/notes/black_universe/first_law_lit.py mutations $R; echo "(exit $?)"
echo; echo "# exit codes of every launch"; cat $R/codes.txt $R/codes_extra.txt
} > $O
wc -l $O
