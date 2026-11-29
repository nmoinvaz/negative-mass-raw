#!/bin/sh
# Download the five sources into papers/ (git-ignored). check_quotes.py then verifies each sha256 in downloads.tsv.
cd "$(dirname "$0")/.." || exit 1
mkdir -p papers/hoffman1992 papers/bbbl2001 papers/bw0907 papers/datamine
curl -sSL -o papers/hoffman1992/paper.pdf https://msp.org/pjm/1992/152-2/pjm-v152-n2-p04-s.pdf
curl -sSL -o papers/bbbl2001/paper.pdf https://arxiv.org/pdf/math/9910045
curl -sSL -o papers/bw0907/paper.pdf https://arxiv.org/pdf/0907.2557
curl -sSL -o papers/datamine/mzvlow.h https://www.nikhef.nl/~form/datamine/mzv/complete/mzvlow.h
curl -sSL -o papers/datamine/hexc.h https://www.nikhef.nl/~form/datamine/mzv/complete/hexc.h
