#!/bin/bash
# runs every check and mutation once; prints each command with its exit code
cd ~/w586/notes/wormhole_next || exit 2
PY=~/venv/bin/python
run() { echo; echo "\$ review_parity364.py $*"; nice -n 10 $PY -I review_parity364.py "$@" --quiet 2>&1; echo "exit $?"; }
echo "# review_parity364: every run of record (expected exit 0 unless marked mutation or control)"
run --check flat
run --check ident
run --check derive
run --check constraint
for l in 1 2 3; do run --check series --ell $l --order 2 --mode reg; done
for l in 1 2; do run --check series --ell $l --order 2 --mode con; done
for l in 1 2; do run --check series --ell $l --order 3 --mode reg; done
for l in 1 2 3; do run --check ansatz --ell $l --order 2; done
for l in 1 2; do run --check ansatz --ell $l --order 3; done
echo; echo "# control: free K_k kept (expected exit 1: structure breaks at order 1)"
for l in 1 2 3; do run --check series --ell $l --order 1 --mode free; done
echo; echo "# mutations (expected exit 1)"
run --check flat --mutate flatsign
run --check ident --mutate coefL
run --check derive --mutate signL
run --check constraint --mutate signTphi
for m in coefL signL dropS dropN noB1; do run --check series --ell 2 --order 2 --mutate $m; done
for m in coefL signL; do run --check ansatz --ell 2 --order 2 --mutate $m; done
