#!/bin/bash
# Citer lists Q14-Q24 (refersto:recid:), 250 per page, one request at a time.
cd "$(dirname "$0")"
P=python3
$P q44.py inspire Q14 'refersto:recid:505541' --size 250
$P q44.py inspire Q15 'refersto:recid:581516' --size 250
$P q44.py inspire Q16 'refersto:recid:676110' --size 250
$P q44.py inspire Q17 'refersto:recid:687871' --size 250
$P q44.py inspire Q18 'refersto:recid:1684230' --size 250
$P q44.py inspire Q19 'refersto:recid:921566' --size 250
$P q44.py inspire Q20 'refersto:recid:768973' --size 250
$P q44.py inspire Q20 'refersto:recid:768973' --size 250 --page 2
$P q44.py inspire Q21 'refersto:recid:2944628' --size 250
$P q44.py inspire Q22 'refersto:recid:448088' --size 250
$P q44.py inspire Q23 'refersto:recid:417159' --size 250
$P q44.py inspire Q24 'refersto:recid:3213722' --size 250
