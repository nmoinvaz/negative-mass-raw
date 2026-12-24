import sys,glob,os,re
d=sys.argv[1]
def fails(f):
    x=open(f).read()
    fl=[l.split(':')[0].split()[1] for l in x.splitlines() if l.startswith('FAIL')]
    rc=re.findall(r'rc=(\d+)',x)
    ps=[l.split(':')[0].split()[1] for l in x.splitlines() if l.startswith('PASS')]
    return fl, (rc[-1] if rc else '?'), len(ps)
for f in sorted(glob.glob(d+'/*.log')):
    if os.path.basename(f).startswith('xargs'): continue
    fl,rc,np_=fails(f)
    print('%-18s rc=%s  pass %d  FAIL: %s'%(os.path.basename(f)[:-4],rc,np_,', '.join(fl)))
