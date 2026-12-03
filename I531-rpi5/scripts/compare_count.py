"""
#531: a counter log and csv against a stored pair (#528's C1): the COUNT and LUCHECK lines equal after the tag and the
run time are removed, and the csv byte for byte.
usage: python compare_count.py OURS.log THEIRS.log OURS.csv THEIRS.csv
Exit 1 unless both agree.
"""
import re, sys
def norm(path):
    out = []
    for ln in open(path):
        if ln.startswith(('COUNT', 'LUCHECK')):
            ln = re.sub(r'\[\d+s\]', '[TIME]', ln.strip())
            ln = re.sub(r'^(COUNT|LUCHECK) \S+?(:| )', r'\1 TAG\2', ln)
            ln = re.sub(r'(LUCHECK) \S+:', r'\1 TAG:', ln)
            out.append(ln)
    return out
a, b = norm(sys.argv[1]), norm(sys.argv[2])
same_log = (a == b and len(a) > 0)
same_csv = open(sys.argv[3], 'rb').read() == open(sys.argv[4], 'rb').read()
print(f"COMPARE count lines identical (tag and time removed): {same_log} ({len(a)} lines); csv identical byte for byte: {same_csv}")
if not same_log:
    for x, y in zip(a, b):
        if x != y: print('  ours:  ', x); print('  theirs:', y)
print('ok' if same_log and same_csv else 'FAIL'); sys.exit(0 if same_log and same_csv else 1)
