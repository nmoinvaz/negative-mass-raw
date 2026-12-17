#!/bin/bash
# Batch C: citation trails by recid (the refersto:arxiv: form of B08-B17 does not filter; see README).
cd "$(dirname "$0")"
PY=~/Source/negative-mass-venv314/bin/python
q() { nice -n 10 $PY q23.py inspire "$1" "$2" "${@:3}" || echo "FAILED $1"; }
q C01 'refersto:recid:1767655' --size 80
q C02 'refersto:recid:929989' --size 150
q C03 'refersto:recid:1114144' --size 150
q C04 'refersto:recid:1672046' --size 80
q C05 'refersto:recid:660779' --size 200
q C06 'refersto:recid:619043 and (abstracts.value:wormhole or abstracts.value:"scalar field" or abstracts.value:ghost or abstracts.value:phantom)' --size 100
q C07 'refersto:recid:1602611' --size 150
q C08 'refersto:recid:1852143' --size 20
q C09 'refersto:recid:660779 and (abstracts.value:"negative mode*" or abstracts.value:wormhole or abstracts.value:"scalar field" or abstracts.value:"number of unstable")' --size 100
