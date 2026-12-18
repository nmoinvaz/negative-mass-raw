#!/bin/bash
# arXiv API queries Q38-Q45 of the plan, verbatim, one at a time (q44.py waits 6 s).
cd "$(dirname "$0")"
P=python3
$P q44.py arxiv Q38 'abs:"critical collapse" AND abs:"type I" AND abs:dimension'
$P q44.py arxiv Q39 'abs:critical AND abs:"type I" AND (abs:"higher dimension" OR abs:"higher-dimensional")'
$P q44.py arxiv Q40 'abs:Choptuik AND abs:dimension AND abs:wormhole'
$P q44.py arxiv Q41 'abs:critical AND abs:collapse AND abs:"mass gap" AND abs:dimension'
$P q44.py arxiv Q42 'abs:"boson star" AND abs:critical AND abs:"higher dimension"'
$P q44.py arxiv Q43 'abs:"Einstein-Yang-Mills" AND abs:critical AND abs:dimension'
$P q44.py arxiv Q44 'abs:critical AND abs:"type II" AND abs:"type I" AND abs:"spacetime dimension"'
$P q44.py arxiv Q45 'abs:threshold AND abs:"black hole" AND abs:wormhole AND abs:critical AND abs:scalar'
