import json,subprocess,sys,pickle,numpy as np,time
B='/home/sprite/w293/phase2/nonradial/taylor_polar/target/complex/release/taylor_polar'
stars=json.load(open('/home/sprite/raw293/r/I274-mac/stars.json'))
tag,eps,w,l,rz=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),float(sys.argv[5])
extra=sys.argv[6:]
cache=pickle.load(open(f'/home/sprite/raw293/r/I126-rpi5/cache/zerilli_zeros_cache_{tag}.pkl','rb'))
st=stars[f'{eps:+d}_{w}']
keys=sorted(cache,key=lambda c:(c.real,c.imag))
t=time.time()
p=subprocess.run([B,'zs','lane=f64',f'l={l}',f'rm={st["rm"]!r}',f'rz={rz!r}',f'pc={st["pc"]}',f'zc={st["zc"]}',f'omega={w}',f'eps={float(eps)!r}','lam=10240.0',f'mu={10240.0**2/4.8!r}']+extra+['re='+','.join(repr(k.real) for k in keys),'im='+','.join(repr(k.imag) for k in keys)],capture_output=True,text=True)
print(p.stderr[:300]); L=p.stdout.splitlines(); print(L[0][:300]); print('total wall %.1f'%(time.time()-t))
md=[];ph=[];stp=[];wl=[]
for ln,k in zip(L[1:],keys):
    o=json.loads(ln); y=complex(*o['y1']); c=cache[k]
    md.append(abs(abs(y)/abs(c)-1)); ph.append(abs(np.angle(y/c))); stp.append(o['steps']); wl.append(o['wall'])
i=int(np.argmax(ph)); j=int(np.argmax(md))
print(f'{len(keys)} pts: mod max {max(md):.2e} (at {keys[j]}), phase max {max(ph):.2e} rad (at {keys[i]}), median phase {np.median(ph):.2e}; steps {min(stp)}..{max(stp)}; wall sum {sum(wl):.2f} s, max {max(wl):.3f}')
