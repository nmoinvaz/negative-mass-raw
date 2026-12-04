"""Gates of the chains: python gate.py P3|KN|PILOT|NP|NK  (exit 1 when the control does not behave as README.md writes it)."""
import os, re, sys
D = os.path.expanduser('~/Source/negative-mass-raw/I548-rpi5')
S6 = {'lo': complex(4.180442908036e-05, 3.96934436269914e-02), 'up': complex(1.360884921062253e-06, 0.2587111372965832)}
CELL = re.compile(r's = ([-+0-9.e]+) ([-+0-9.e]+)i')


def cells(path, kw='REF6'):
    out = []
    for l in open(path):
        if l.startswith(kw + ' '):
            m = CELL.search(l)
            out.append((complex(float(m[1]), float(m[2])), 'converged=yes' in l, l))
    return out


def verdict(path):
    for l in open(path):
        if l.startswith('RESULT'):
            return l.strip().rsplit(': ', 1)[-1]
    return None


NDL = re.compile(r'^NEEDLE548 (\S+) .*? converged=(yes|no) s = ([-+0-9.e]+) ([-+0-9.e]+)i')


def needle(tag):
    f = f'{D}/ref6/logs/n/{tag}.log'
    if not os.path.exists(f):
        return None
    for l in open(f):
        m = NDL.match(l)
        if m:
            return m[2] == 'yes', complex(float(m[3]), float(m[4]))
    return None


mode, bad = sys.argv[1], []
if mode == 'P3':
    for name, p, v in (('grow', complex(2.4e-9, 0.5126), 'growing'), ('damp', complex(-2.4e-9, 0.5126), 'damped'),
                       ('nores', complex(1e-16, 0.5126), 'sign not resolved')):
        f = f'{D}/ref6/logs/p/plant_{name}.log'
        c = cells(f)
        ok = bool(c) and c[-1][1] and abs(c[-1][0] - p) <= 1e-10 and verdict(f) == v
        print(f'gate P3 plant_{name}: {"ok" if ok else "FAIL"}')
        bad += [] if ok else [name]
    f = f'{D}/ref6/logs/p/plant_shift.log'
    c = cells(f)
    ok = bool(c) and abs(c[-1][0] - complex(2.4e-9, 0.5126)) > 1e-10
    print(f'gate P3 plant_shift (must miss the expectation): {"ok" if ok else "FAIL"}')
    bad += [] if ok else ['shift']
elif mode == 'KN':
    for z in ('lo', 'up'):
        c = cells(f'{D}/ref6/logs/k/kn_{z}.log')
        ok = len(c) == 6 and c[3][1] and abs(c[3][0] - S6[z]) <= 1e-8
        print(f'gate KN kn_{z}: cells {len(c)}, primary cell {"" if len(c) < 4 else abs(c[3][0] - S6[z])} {"ok" if ok else "FAIL"}')
        bad += [] if ok else [z]
elif mode == 'PILOT':
    f = f'{D}/logs/a/g_row131.log'
    ts = [int(t) for t in re.findall(r'^CELL.*\[(\d+)s\]\s*$', open(f).read(), re.M)]
    ok = len(ts) == 2 and max(ts) <= 450
    print(f'gate PILOT row 131: start times {ts} (stop above 450 s) {"ok" if ok else "FAIL"}')
    bad += [] if ok else ['pilot']
elif mode == 'NP':          # route B planted cone controls: recovered within 1e-9 (c03, c04); the wim 0.5 and plant_shift runs must not be
    P = {'c03': complex(3.053872822979e-08, 3.877696002731e-01), 'c04': complex(2.424469434673e-09, 5.126371315003e-01)}
    for cid, p in P.items():
        r = needle(f'plant_{cid}')
        ok = r is not None and r[0] and abs(r[1] - p) <= 1e-9
        print(f'gate NP plant_{cid}: {"ok" if ok else "FAIL"}')
        bad += [] if ok else [cid]
    r = needle('plant_c04_wim05')
    ok = r is not None and not r[0]
    print(f'gate NP plant_c04_wim05 (must not converge): {"ok" if ok else "FAIL"}')
    bad += [] if ok else ['wim05']
    r = needle('plant_c04_shift')
    ok = r is not None and abs(r[1] - P['c04']) > 1e-9
    print(f'gate NP plant_c04_shift (must miss the expectation): {"ok" if ok else "FAIL"}')
    bad += [] if ok else ['shift']
elif mode == 'NK':          # route B positive control: from #544's (60, 541) cell of the upper zero, within 1e-8 of #6's value
    r = needle('kn_up')
    ok = r is not None and r[0] and abs(r[1] - S6['up']) <= 1e-8
    print(f'gate NK kn_up: {"n/a" if r is None else format(abs(r[1] - S6["up"]), ".2e")} {"ok" if ok else "FAIL"}')
    bad += [] if ok else ['kn_up']
sys.exit(1 if bad else 0)
