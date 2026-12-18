#!/bin/bash
# Identification queries Q01-Q13 of notes/novelty/types_across_d44.md, one at a time (q44.py pauses 3 s after each).
cd "$(dirname "$0")"
P=python3
$P q44.py inspire Q01 't "Choptuik scaling in six dimensions"'
$P q44.py inspire Q02 't "Scalar field collapse in any dimension"'
$P q44.py inspire Q03 'arxiv:hep-th/0502034'
$P q44.py inspire Q04 'arxiv:gr-qc/0507088'
$P q44.py inspire Q05 'arxiv:1807.10283'
$P q44.py inspire Q06 'arxiv:1108.0078'
$P q44.py inspire Q07 'arxiv:0804.1464'
$P q44.py inspire Q08 'arxiv:0711.4620'
$P q44.py inspire Q09 'arxiv:2507.07636'
$P q44.py inspire Q10 'arxiv:gr-qc/9709014'
$P q44.py inspire Q11 'arxiv:gr-qc/9603051'
$P q44.py inspire Q12 'arxiv:math-ph/0105016'
$P q44.py inspire Q13 'arxiv:2610.13206'
