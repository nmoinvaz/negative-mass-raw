#!/bin/bash
# Rerun of the arXiv queries whose first run failed with HTTP 429 (Q42, Q44, Q45), slower helper.
cd "$(dirname "$0")"
P=python3
$P q44.py arxiv Q42 'abs:"boson star" AND abs:critical AND abs:"higher dimension"'
$P q44.py arxiv Q44 'abs:critical AND abs:"type II" AND abs:"type I" AND abs:"spacetime dimension"'
$P q44.py arxiv Q45 'abs:threshold AND abs:"black hole" AND abs:wormhole AND abs:critical AND abs:scalar'
