#!/usr/bin/env python3
"""align_logs.py BASE_LOG NEW_LOG   the comparator's normalized lines, aligned, so added or removed lines do not shift the rest."""
import difflib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_outputs import log_lines

a, b = log_lines(sys.argv[1]), log_lines(sys.argv[2])
changed = 0
for tag, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == "equal":
        continue
    changed += 1
    print(f"--- {tag}: base lines {i}..{j - 1}, new lines {k}..{l - 1}")
    for x in a[i:j]:
        print("  base " + x[:150])
    for x in b[k:l]:
        print("  new  " + x[:150])
print(f"blocks that differ: {changed}; lines equal: {len(a) - sum(j - i for t, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal')} of {len(a)}")
