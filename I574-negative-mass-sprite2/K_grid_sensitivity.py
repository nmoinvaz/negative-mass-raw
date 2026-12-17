import sys
sys.argv=['x']
src=open('review_overlap109.py').read()
ns={'__name__':'rv'}
exec(compile(src,'v','exec'),ns)
from fractions import Fraction as F
for ratio in (F(1002,1000),F(1003,1000),F(1004,1000),F(1005,1000),F(101,100)):
    r=ns['K_uniform'](6,F(9776688,10**6),ratio=ratio)
    print(float(ratio), round(r['K'],4), round(r['hump'],4), round(r['steps'],4))
