#!/bin/bash
# every check of section 13.3, with its exit code, to checks.txt; the mutated checks must exit 1
cd ~/out235/raw/I235-negative-mass-sprite2
export PYTHONDONTWRITEBYTECODE=1
run() { echo "\$ $*"; "$@"; echo "exit $?"; echo; }
{
echo "## A1: points to alpha_c 3.7 of the pilot (default norm, layout=1 tailbc=1) against 1370 and against #194's own count"
run python3 check235.py count --run=run_01_pilot --limit=3.7
echo "## A1 at 2.0: the floors and ln P against the pilot"
for r in dev_01_floor1e-30 dev_01_floor1e-12 dev_01_floor1e-6 dev_03_floor1e-3 dev_03_floor1e-2 dev_03_floor1e-1; do echo "-- $r"; run python3 check235.py count --run=$r --limit=2.0 --pilot=run_01_pilot; done
echo "## A2: the pilot's rows against #194's printed digits, and S"
run python3 check235.py rows --run=run_01_pilot
run python3 check235.py conv --run=run_01_pilot
echo "## A3: the control arcnorm_full (floor given, restored) against the pilot's chunk lines"
run python3 check235.py same --run=ctl_arcnorm_full --pilot=run_01_pilot
run python3 check235.py rows --run=ctl_arcnorm_full --pilot=run_01_pilot
echo "## D: default path, tr.main.native against tr.new.native and the final binary"
run python3 check235.py cmp d1_main.jsonl d1_new.jsonl
run python3 check235.py cmp d1_main.jsonl d1_final.jsonl
run python3 check235.py cmp s1_main.jsonl s1_new.jsonl
run python3 check235.py cmp s1_main.jsonl s1_final.jsonl
run python3 check235.py cmp d1_main.jsonl d1_theta.jsonl
run python3 check235.py cmp s1_main.jsonl s1_theta.jsonl
run python3 check235.py cmp d1_main.jsonl d1_final2.jsonl
run python3 check235.py cmp s1_main.jsonl s1_final2.jsonl
echo "## D: the default-path diagnostic run of the final binary against the pilot's chunk lines"
run python3 check235.py same --run=dev_05_default_diag --pilot=run_01_pilot
echo "## the ds_max sweep at 2.0 (A6) and the supplementary run to 3.7 (A7)"
for r in dev_07_dsmax10 dev_07_dsmax20 dev_07_dsmax50; do echo "-- $r"; run python3 check235.py count --run=$r --limit=2.0 --pilot=run_01_pilot; run python3 check235.py rows --run=$r --pilot=run_01_pilot; done
echo "-- supplementary run, ds_max = 10 to 3.7"
run python3 check235.py count --run=run_02_dsmax10 --limit=3.7 --pilot=run_01_pilot
run python3 check235.py rows --run=run_02_dsmax10 --pilot=run_01_pilot
run python3 check235.py conv --run=run_02_dsmax10
echo "-- the control arcdsmax_old against the pilot's chunk lines (A3) and its count at 2.0"
run python3 check235.py same --run=ctl_arcdsmax_old --pilot=run_01_pilot
run python3 check235.py count --run=ctl_arcdsmax_old --limit=2.0 --pilot=run_01_pilot
echo "## mutations (each must exit 1)"
echo "-- arcdefault_perturb: D against tr.main.native"
run python3 check235.py cmp d1_main.jsonl d1_perturb.jsonl
echo "-- arcrows_skew through step at 3.5: A2"
run python3 check235.py rows --run=s1_skew
echo "-- the checker's own rows_skew on the pilot's rows: A2 and A2b"
run python3 check235.py rows --run=ctl_arcnorm_full --pilot=run_01_pilot --mutate=rows_skew
echo "-- arcnorm_full on A1 (second clause): the control's count at 2.0 against the pilot's"
run python3 check235.py count --run=ctl_arcnorm_full --limit=2.0 --pilot=run_01_pilot
} > checks.txt 2>&1
