# Local keyword screen of the INSPIRE citer lists (title + abstract). Run: python3 -I screen_citers.py inspire/
import json, re, sys, os
d0 = sys.argv[1]
def load(fs):
    d = {}
    for f in fs:
        for h in json.load(open(os.path.join(d0, f)))['hits']['hits']:
            d[h['id']] = h['metadata']
    return d
sets = {'TS13 (recid 1253353)': load(['citers_ts13.json']),
        'GGS09a (recid 787230)': load(['citers_ggsa_p1.json', 'citers_ggsa_p2.json']),
        'GGS09b (recid 787653)': load(['citers_ggsb_p1.json']),
        'EST13 (recid 1221232)': load(['citers_est_p1.json'])}
text = lambda m: m['titles'][0]['title'] + ' ' + (m.get('abstracts') or [{'value': ''}])[0]['value']
wh = re.compile(r'wormhole|throat|ghost scalar|phantom (scalar|field)', re.I)
big = re.compile(r'large[- ]?D\b|large[- ]dimension|large number of (spacetime )?dimensions|1/D\b|D\s*(→|\\to|to)\s*(\\infty|∞|infinity)|infinite(ly many)? dimensions|infinite[- ]dimension|higher[- ]dimension|arbitrary dimension|any dimension|n-dimension|dimensional dependence|dependence on (the )?dimension', re.I)
for k, d in sets.items():
    a = [i for i, m in d.items() if wh.search(text(m))]
    b = [i for i in a if big.search(text(d[i]))]
    print(f'{k}: {len(d)} citers; wormhole/throat/ghost/phantom: {len(a)}; and a dimension keyword: {len(b)}')
    for i in b:
        print('   ', i, d[i].get('arxiv_eprints', [{}])[0].get('value', '-'), d[i]['titles'][0]['title'][:100])
    # large-D keyword alone, in any citer
    c = [i for i, m in d.items() if re.search(r'large[- ]?D\b|1/D\b|large number of (spacetime )?dimensions', text(m), re.I)]
    print(f'   large-D keyword alone: {len(c)}')
    if k.startswith('TS13') or k.startswith('GGS'):
        for i in c: print('     ', i, d[i]['titles'][0]['title'][:100])
