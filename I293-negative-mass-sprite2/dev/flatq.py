import json,subprocess,sys,numpy as np
from scipy.special import spherical_kn
B='/home/sprite/w293/phase2/nonradial/taylor_polar/target/complex/release/taylor_polar'
l=int(sys.argv[1]); rm=24.10980364018201; rz=float(sys.argv[2])
pts=[(2,0.69),(1.05,2.5),(0.1,0.69),(0.1,0.0),(2.0,0.0),(0.0001,0.05599)]
p=subprocess.run([B,'zs','lane=f64',f'l={l}',f'rm={rm!r}',f'rz={rz!r}','flat=1','qric=1','re='+','.join(str(a) for a,b in pts),'im='+','.join(str(b) for a,b in pts)],capture_output=True,text=True)
print(p.stderr[:500])
L=p.stdout.splitlines(); print(L[0])
for ln,(a,b) in zip(L[1:],pts):
    o=json.loads(ln); s=complex(a,b); x=s*rm
    q=complex(*o['q']); qe=1/rm+s*spherical_kn(l,x,derivative=True)/spherical_kn(l,x)
    qr=complex(*o['q_ric'])
    print(s, 'steps',o['steps'],'wall %.4f'%o['wall'],'q rel err %.2e'%(abs(q-qe)/abs(qe)),'ric %.2e'%(abs(qr-qe)/abs(qe)), 'y1',o['y1'])
