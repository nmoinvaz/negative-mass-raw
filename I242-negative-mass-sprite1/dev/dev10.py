import sys,math
sys.path.insert(0,'/home/sprite/w242/notes/black_universe')
import numpy as np, polar as P, polar_complex as C
C.MUT.add('L_sign'); P.MUT.add('L_sign')
pr=C.Prob(2,-0.3,'R1')
Ws=np.exp(np.linspace(math.log(0.01),math.log(8),240))
D=np.array([pr(W) for W in Ws]); Dp=np.array([P.D_l2(W,pr.fam,P.RES['R1']) for W in Ws])
def sc(D): 
    s=np.sign(D.real); return [round(float(Ws[i]),4) for i in range(len(Ws)-1) if s[i]!=s[i+1]]
print('mine sign changes',sc(D)); print('polar sign changes',sc(Dp))
r=np.sign(D.real)*np.sign(Dp.real)
print('ratio sign flips at',[round(float(Ws[i]),4) for i in range(len(Ws)-1) if r[i]!=r[i+1]])
# start wedge with mutated L
fam=pr.fam
mn=1e9
for W in Ws:
    Pm=C.dec_projector(C.n_matrix(2,fam,C.far_radius(complex(W),pr.p),complex(W),-6.0,complex(W)),2,True)
    mn=min(mn,float(np.prod(np.linalg.svd(Pm@pr.E_R,compute_uv=False))))
print('min wedge start (L=-6, E from L=+6):',mn)
# dips of |D|
a=np.abs(D); print('local minima of |D| mine:',[(round(float(Ws[i]),4),'%.1e'%a[i]) for i in range(1,len(Ws)-1) if a[i]<a[i-1] and a[i]<a[i+1]][:20])
