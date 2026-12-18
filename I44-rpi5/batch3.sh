#!/bin/bash
# Keyword queries Q25-Q37 of the plan, verbatim, one at a time.
cd "$(dirname "$0")"
P=python3
$P q44.py inspire Q25 '(abstracts.value:"type I" or abstracts.value:"type-I") and (abstracts.value:"type II" or abstracts.value:"type-II") and (abstracts.value:"critical collapse" or abstracts.value:"critical phenomena" or abstracts.value:"critical behavior") and (abstracts.value:"dimension*")' --size 100
$P q44.py inspire Q26 '(abstracts.value:"type I" or abstracts.value:"type-I") and (abstracts.value:"critical collapse" or abstracts.value:"critical phenomena" or abstracts.value:"critical behavior") and (abstracts.value:"higher dimension*" or abstracts.value:"higher-dimension*" or abstracts.value:"arbitrary dimension*" or abstracts.value:"D dimensions")' --size 100
$P q44.py inspire Q27 't "critical collapse" and (t dimension* or t "dimensional")' --size 100
$P q44.py inspire Q28 'abstracts.value:"mass gap" and (abstracts.value:"critical collapse" or abstracts.value:"critical phenomena") and abstracts.value:"dimension*"' --size 100
$P q44.py inspire Q29 '(t "boson star*" or t "soliton star*" or t oscillaton* or t "Proca star*") and abstracts.value:"critical" and (abstracts.value:"higher dimension*" or t dimension*)' --size 100
$P q44.py inspire Q30 'abstracts.value:"Yang-Mills" and abstracts.value:"critical" and abstracts.value:collapse and (abstracts.value:"higher dimension*" or abstracts.value:"dimension*" or t dimension*)' --size 100
$P q44.py inspire Q31 'abstracts.value:"Gauss-Bonnet" and abstracts.value:"critical" and abstracts.value:collapse' --size 100
$P q44.py inspire Q32 'abstracts.value:"critical" and abstracts.value:collapse and (abstracts.value:"dimension dependence" or abstracts.value:"dependence on the dimension" or abstracts.value:"depends on the dimension" or abstracts.value:"critical dimension")' --size 100
$P q44.py inspire Q33 '(t wormhole* or abstracts.value:wormhole*) and (abstracts.value:"critical collapse" or abstracts.value:"critical phenomena" or abstracts.value:"critical behavior" or abstracts.value:"Choptuik" or abstracts.value:"type I")' --size 100
$P q44.py inspire Q34 '(abstracts.value:phantom or abstracts.value:ghost) and (abstracts.value:"critical collapse" or abstracts.value:Choptuik) and abstracts.value:"dimension*"' --size 100
$P q44.py inspire Q35 'abstracts.value:"lifetime" and abstracts.value:"critical" and abstracts.value:"unstable mode" and abstracts.value:"dimension*" and abstracts.value:"collapse"' --size 100
$P q44.py inspire Q36 '(abstracts.value:"massive scalar" or abstracts.value:Proca or abstracts.value:"complex scalar") and abstracts.value:"critical" and abstracts.value:collapse and (abstracts.value:"higher dimension*" or t dimension*)' --size 100
$P q44.py inspire Q37 'ft "type I" and ft "type II" and ft "critical collapse" and ft "spacetime dimension"' --size 100
