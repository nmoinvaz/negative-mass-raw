#!/bin/bash
# Added after the plan: citers of Kol (hep-th/0502033, recid 676109), the link between gamma(D) and the black-string merger.
cd "$(dirname "$0")"
python3 -I q44.py inspire Q73 'refersto:recid:676109' --size 100
