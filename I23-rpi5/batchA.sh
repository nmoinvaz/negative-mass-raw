#!/bin/bash
# Batch A (full text) and B (title, abstract, citers) of INSPIRE queries for I23. Each call logs a row in queries.tsv.
cd "$(dirname "$0")"
PY=~/Source/negative-mass-venv314/bin/python
q() { nice -n 10 $PY q23.py inspire "$1" "$2" "${@:3}" || echo "FAILED $1"; }
q A01 'ft "exactly one unstable mode" and ft wormhole'
q A02 'ft "precisely one unstable" and ft wormhole'
q A03 'ft "only one unstable mode" and ft wormhole'
q A04 'ft "one negative eigenvalue" and ft wormhole'
q A05 'ft "unique negative eigenvalue" and ft wormhole'
q A06 'ft "S-deformation" and ft wormhole'
q A07 'ft "nodal theorem" and ft wormhole'
q A08 'ft "oscillation theorem" and ft wormhole'
q A09 'ft "Sturm" and ft "ghost scalar" and ft "higher dimensions"'
q A10 'ft "number of unstable modes" and ft "ghost scalar"'
q A11 'ft "one unstable mode" and ft wormhole and ft "n-dimensional"'
q A12 'ft "zero mode" and ft "nodes" and ft wormhole and ft "unstable mode"'
q B01 '(t wormhole or t "ghost scalar" or t "phantom scalar") and (abstracts.value:"number of unstable modes" or abstracts.value:"number of negative eigenvalues" or abstracts.value:"exactly one unstable" or abstracts.value:"unique unstable" or abstracts.value:"single unstable")'
q B02 '(abstracts.value:"S-deformation" or t "S-deformation") and (abstracts.value:wormhole or abstracts.value:"scalar field")'
q B03 'abstracts.value:"S-deformation" or t "S-deformation"' --size 60
q B04 '(abstracts.value:"negative modes" or abstracts.value:"negative mode") and abstracts.value:"higher dimension*"'
q B05 'abstracts.value:"master equation" and abstracts.value:"scalar field" and (abstracts.value:"D-dimensional" or abstracts.value:"higher-dimensional" or abstracts.value:"arbitrary dimension*") and abstracts.value:stab*'
q B06 'abstracts.value:"gauge-invariant" and abstracts.value:"spherically symmetric" and abstracts.value:scalar and (abstracts.value:"higher dimension*" or abstracts.value:"D-dimensional" or abstracts.value:"n-dimensional")'
q B07 't wormhole and (abstracts.value:"D-dimensional" or abstracts.value:"n-dimensional" or abstracts.value:"arbitrary dimension*" or abstracts.value:"higher-dimensional") and (abstracts.value:stability or abstracts.value:instability)'
q B08 'refersto:arxiv:hep-th/0409307 and (t wormhole or abstracts.value:wormhole or abstracts.value:"scalar field")'
q B09 'refersto:arxiv:hep-th/0409307 and (abstracts.value:"negative mode*" or abstracts.value:"S-deformation")'
q B10 'refersto:arxiv:1911.13103' --size 60
q B11 'refersto:arxiv:1109.6576' --size 100
q B12 'refersto:arxiv:1205.2224' --size 100
q B13 'refersto:arxiv:1805.02602' --size 60
q B14 'refersto:arxiv:1702.07912' --size 100
q B16 'refersto:arxiv:hep-th/0305147 and (abstracts.value:wormhole or abstracts.value:"scalar field" or abstracts.value:"ghost")'
q B17 'refersto:arxiv:hep-th/0409307' --size 100
