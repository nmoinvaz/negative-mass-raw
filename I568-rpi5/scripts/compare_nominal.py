"""compare_nominal.py BEFORE_DIR AFTER_DIR [--selftest]

Byte comparison of the nominal outputs of nominal.sh: every <name>.out and <name>.rc equal as bytes, except that the wall-clock field "  <n>s" at
the end of a line is masked in .out files (amendment 1 of the README); every .json equal after the wall-clock key
'sec' is dropped (the only timing key the nominal JSON files carry); every .npz equal array by array.  Exit 0 when all equal, 1 otherwise.
--selftest: copies BEFORE_DIR to a temporary folder, changes the last digit of one number in one JSON and one byte of one .out, and exits 0
only when the comparison reports both (the check can fail)."""
import json
import os
import re
import shutil
import sys
import tempfile

import numpy as np


TIMING = re.compile(rb'  \d+s$', re.M)     # the wall-clock field "  %.0fs" that ends the E and box lines; masked in .out files only


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k != 'sec'}
    if isinstance(o, list):
        return [strip(v) for v in o]
    return o


def compare(a, b):
    bad = []
    names = sorted(set(os.listdir(a)) | set(os.listdir(b)))
    for n in names:
        if n == 'nominal.log':
            continue
        pa, pb = os.path.join(a, n), os.path.join(b, n)
        if not (os.path.exists(pa) and os.path.exists(pb)):
            bad.append((n, 'missing in ' + ('after' if os.path.exists(pa) else 'before')))
        elif n.endswith('.json'):
            if strip(json.load(open(pa))) != strip(json.load(open(pb))):
                bad.append((n, 'json differs'))
        elif n.endswith('.npz'):
            za, zb = np.load(pa), np.load(pb)
            if sorted(za.files) != sorted(zb.files) or any(not np.array_equal(za[k], zb[k]) for k in za.files):
                bad.append((n, 'npz differs'))
        elif TIMING.sub(b'  <t>s', open(pa, 'rb').read()) != TIMING.sub(b'  <t>s', open(pb, 'rb').read()):
            bad.append((n, 'bytes differ'))
    return names, bad


def main(argv):
    a, b = argv[0], argv[1]
    if '--selftest' in argv:
        t = tempfile.mkdtemp(prefix='cmp568_')
        shutil.copytree(a, os.path.join(t, 'x'))
        x = os.path.join(t, 'x')
        j = os.path.join(x, 'upper552_synth.json')
        s = open(j).read()
        i = s.index('"err"') if '"err"' in s else s.index('"re"')
        k = s.index(':', i) + 2
        s = s[:k] + ('9' if s[k] != '9' else '8') + s[k + 1:]
        open(j, 'w').write(s)
        o = os.path.join(x, 'upper552_selftest.out')
        d = bytearray(open(o, 'rb').read())
        d[5] = (d[5] + 1) % 256
        open(o, 'wb').write(bytes(d))
        _, bad = compare(a, x)
        print('selftest: reported', bad)
        return 0 if len(bad) == 2 else 1
    names, bad = compare(a, b)
    print('compared %d files; %d differ' % (len(names) - 1, len(bad)))
    for n, why in bad:
        print('  DIFF', n, why)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
