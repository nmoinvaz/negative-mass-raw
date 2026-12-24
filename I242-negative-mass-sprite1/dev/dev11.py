import sys,json,math
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C
P.MUT.add('L_sign'); C.MUT.add('L_sign')
o=json.load(open('/home/sprite/out242/raw/I242-negative-mass-sprite1/control/L_sign_polar_real.json'))
pr=C.Prob(2,-0.3,'R1'); fam=pr.fam
print('polar roots: W, polar D at W, mine at W (abs), mine just left/right')
for W in o['roots']:
    d=P.D_l2(W,fam,P.RES['R1'])
    print('%.5f polar D %.2e | mine %.3e | left %.3e right %.3e'%(W,d,abs(pr(W)),pr(W*0.999).real,pr(W*1.001).real))
