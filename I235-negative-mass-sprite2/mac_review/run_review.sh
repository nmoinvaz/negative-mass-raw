#!/bin/bash
# Coordinator's review rerun of #235 on the Mac: every check of run_checks.sh on a copy of this folder, and check D's `arc`
# to 1.10 at the defaults on the branch's crate (native build here) with and without the arcdefault_perturb mutation.
# Usage: run_review.sh WORKTREE SCRATCH   (SCRATCH: an empty directory for the copy)
set -u
W=$1; SC=$2; HERE=$(cd "$(dirname "$0")" && pwd); RD=$(dirname "$HERE")
PY=$HOME/Source/negative-mass/.venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
rsync -a --exclude mac_review "$RD/" "$SC/"
sed -e "s|cd ~/out235/raw/I235-negative-mass-sprite2|cd $SC|" -e "s|python3 check235.py|$PY check235.py|g" -e "s|> checks.txt|> $HERE/checks.txt|" "$RD/run_checks.sh" > "$SC/run_checks_mac.sh"
bash "$SC/run_checks_mac.sh"; echo "run_checks exit $?" > "$HERE/exits.txt"
T=$W/phase2/radial/taylor_radial
(cd "$T" && RUSTFLAGS="-C target-cpu=native" nice -n 10 cargo build --release --locked -j 4 --target-dir target/mac235) > "$HERE/build.log" 2>&1; echo "build exit $?" >> "$HERE/exits.txt"
B=$T/target/mac235/release/taylor_radial; shasum -a 256 "$B" > "$HERE/bin_sha256.txt"
A="arc eps=-1 omega=0.66 omega_to=0.45 dw=0.003 alphas=1.10 alpha_stop=1.10 chunk=10 ds=0.05 ds_max=5 verbose=1 dump=1"
nice -n 10 "$B" $A > "$HERE/d1_mac.jsonl" 2> "$HERE/d1_mac.err"; echo "d1 exit $?" >> "$HERE/exits.txt"
nice -n 10 "$B" $A mutate=arcdefault_perturb > "$HERE/d1_mac_perturb.jsonl" 2> "$HERE/d1_mac_perturb.err"; echo "d1 perturb exit $?" >> "$HERE/exits.txt"
cd "$SC" || exit 2
{ $PY check235.py cmp d1_final.jsonl "$HERE/d1_mac.jsonl"; echo "cmp sprite d1_final, Mac d1: exit $?"
  $PY check235.py cmp d1_main.jsonl "$HERE/d1_mac.jsonl"; echo "cmp sprite d1_main, Mac d1: exit $?"
  $PY check235.py cmp d1_main.jsonl "$HERE/d1_mac_perturb.jsonl"; echo "cmp sprite d1_main, Mac perturb: exit $? (must be 1)"; } > "$HERE/d1_cmp.txt" 2>&1
# check235.py reads #194's log at ~/raw235/r/I194-mac, the sprite's clone. On the Mac the checks were run again with HOME set to a
# scratch folder holding raw235/r -> ~/Source/negative-mass-raw (HOME=$SCRATCH bash run_checks_mac.sh); checks.txt is that run,
# equal to the record's checks.txt line for line after the command's path (checks_vs_record.diff, empty).
