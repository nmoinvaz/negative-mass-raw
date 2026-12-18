#!/bin/bash
# Added identification queries Q61-Q70 for ids found by web search or screen, before they are used as references.
cd "$(dirname "$0")"
P=python3
for pair in "Q61 2611.00829" "Q62 2612.11918" "Q63 hep-th/0407265" "Q64 gr-qc/0205041" "Q65 0806.1370" "Q66 1309.2058" "Q67 1706.02070" "Q68 1912.06103" "Q69 2606.17135" "Q70 2610.07166"; do
  set -- $pair
  $P q44.py inspire $1 "arxiv:$2"
done
