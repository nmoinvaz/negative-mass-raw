#!/bin/bash
# Added queries Q54-Q60 (status "added"): a positive control for the phrase syntax, and relaxed forms of the six zero-hit
# queries Q25, Q26, Q29, Q34, Q35, Q36 (quoted wildcards dropped).
cd "$(dirname "$0")"
P=python3
$P q44.py inspire Q54 'abstracts.value:"type I" and abstracts.value:"type II" and abstracts.value:critical and abstracts.value:collapse' --size 100
$P q44.py inspire Q55 'abstracts.value:"type I" and abstracts.value:"type II" and abstracts.value:critical and abstracts.value:collapse and abstracts.value:dimension*' --size 100
$P q44.py inspire Q56 'abstracts.value:"type I" and abstracts.value:critical and abstracts.value:collapse and (abstracts.value:"higher dimensions" or abstracts.value:"higher dimension" or abstracts.value:"higher-dimensional" or abstracts.value:"arbitrary dimension" or abstracts.value:"D dimensions" or abstracts.value:"any dimension")' --size 100
$P q44.py inspire Q57 '(t "boson star" or t "boson stars" or t "soliton star" or t "soliton stars" or t oscillaton or t oscillatons or t "Proca star" or t "Proca stars") and abstracts.value:critical and (abstracts.value:"higher dimensions" or t dimensions or t dimensional)' --size 100
$P q44.py inspire Q58 '(abstracts.value:phantom or abstracts.value:ghost) and (abstracts.value:"critical collapse" or abstracts.value:Choptuik) and abstracts.value:dimension*' --size 100
$P q44.py inspire Q59 'abstracts.value:lifetime and abstracts.value:critical and abstracts.value:collapse and abstracts.value:dimension*' --size 100
$P q44.py inspire Q60 '(abstracts.value:"massive scalar" or abstracts.value:Proca or abstracts.value:"complex scalar") and abstracts.value:critical and abstracts.value:collapse and abstracts.value:dimension*' --size 100
