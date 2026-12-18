#!/bin/bash
# Added queries Q71-Q72: citers of Sarbach-Lehner (hep-th/0407265, recid 655519) and an identification of Kol's merger-transition paper.
cd "$(dirname "$0")"
python3 q44.py inspire Q71 "refersto:recid:655519" --size 100
python3 q44.py inspire Q72 't "Choptuik scaling and the merger transition"'
