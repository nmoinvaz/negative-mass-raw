#!/bin/bash
# runs of record for #276; at most 4 jobs at a time, nice -n 10, one thread
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
R=$HOME/out276/raw/I276-negative-mass-sprite1
cd $HOME/w276/notes/black_universe
job() {  # job NAME ARGS...
  name=$1; shift
  nice -n 10 $HOME/venv/bin/python extremal_horizon.py "$@" > $R/$name.log 2>&1
  echo "$name $?" >> $R/exit_codes.txt
}
export -f job; export R
rm -f $R/exit_codes.txt
sha256sum extremal_horizon.py > $R/code_sha256.txt
printf '%s\n' \
 "derive derive" \
 "mut_d_lam derive --mutate=d_lam" "mut_d_V derive --mutate=d_V" "mut_d_chartw derive --mutate=d_chartw" "mut_d_cross derive --mutate=d_cross" \
 "mut_d_gsign derive --mutate=d_gsign" "mut_d_K derive --mutate=d_K" "mut_d_ned derive --mutate=d_ned" "mut_d_master derive --mutate=d_master" \
 "mut_d_shift derive --only=D1,D2,D3 --mutate=d_shift" \
 "check check" "table table" "long long" \
 "mut_k_E check --mutate=k_E" "mut_k_ned check --mutate=k_ned" "mut_k_cross check --mutate=k_cross" "mut_k_dF check --mutate=k_dF" \
 "mut_k_con check --mutate=k_con" "mut_fit_deg0 check --mutate=fit_deg0" "mut_k_kappa check --mutate=k_kappa" "mut_tr_sign check --mutate=tr_sign" \
 | xargs -P 4 -L 1 bash -c 'job $0 "$@"'
job time time
echo done >> $R/exit_codes.txt
