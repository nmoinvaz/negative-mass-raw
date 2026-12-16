"""Development keys for the S-side wrappers: the two anchors with their stored roots (c04 of #6, c03 at 1.15 of #518).  Not a result."""
import json
import os
import sys

NR = os.path.expanduser('~/Source/negative-mass-i559/phase2/nonradial')
sys.path.insert(0, NR)
import chain559 as C  # noqa: E402

c04 = [C.SRC_C04.real, C.SRC_C04.imag]
c03 = [C.stored_c03()[1.15].real, C.stored_c03()[1.15].imag]
out = {'c04_1.3000': dict(alpha=1.3, fam='c04', s=c04, track='stored'), 'c03_1.1500': dict(alpha=1.15, fam='c03', s=c03, track='stored')}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print(out)
