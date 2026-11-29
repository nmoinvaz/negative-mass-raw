import sys
sys.argv=['x']
sys.path.insert(0,'/Users/nathan/Source/negative-mass-i475/notes/wormhole_largeD')
import omega7_weight8_review as R
R.load_table()
cm_hand = R.conj_map()
for (n,p),name in R.SNAME.items():
    g = R.gen_conj(n,p)
    if name in cm_hand:
        print(name, 'equals hand-coded:', g == cm_hand[name])
    else:
        print(name, len(g), 'terms; weight check', {R.weight_of(m) for m in g})
print(R.fmt_ipoly(R.gen_conj(1,2)) if False else '')
