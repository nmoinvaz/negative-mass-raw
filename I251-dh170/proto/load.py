import os
R=os.path.dirname(os.path.abspath(__file__))+'/'
H=[l for l in open(R+'p03_core.csv') if l.startswith('SIGHEAD')][0].strip().split(',')[1:]
def load(f):
    return [dict(zip(H,l.strip().split(',')[1:])) for l in open(R+f) if l.startswith('SIG,')]
def fl(r,k): return float(r[k])
