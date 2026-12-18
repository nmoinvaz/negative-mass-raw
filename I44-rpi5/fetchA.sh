#!/bin/bash
# Batch A: TeX sources of the first-priority papers, sequential (fetch_src.sh sleeps 6 s between requests).
cd "$(dirname "$0")"
./fetch_src.sh ~/Source/negative-mass-i44-papers 0711.4620 2507.07636 gr-qc/9908044 gr-qc/0201026 hep-th/0502034 gr-qc/0507088 1208.5250 1201.6384 2104.11940 2610.13206 2509.03584 2610.20705 2504.10590 2612.11898 1807.10283
