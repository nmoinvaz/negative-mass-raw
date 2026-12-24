import sys
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C
pr=C.Prob(2,0.0,'R1')
Ws=np.linspace(0.3,1.0,15)
for seeds in ({"R":3,"L":4},{"R":5,"L":6},{"R":7,"L":8}):
    C.Q0_SEED.update(seeds)
    print(seeds,[ '%+.3f'%pr(W).real for W in Ws])
C.Q0_SEED.update({"R":3,"L":4})
print('polar',[ '%+.3f'%P.D_l2(W,pr.fam,pr.p) if False else '' for W in Ws][:1])
fam=pr.fam
print('polar D',['%+.3f'%P.D_l2(W,fam,P.RES['R1']) for W in Ws])
