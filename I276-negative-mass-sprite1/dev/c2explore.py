import sys
sys.argv=['x']
sys.path.insert(0,'/home/sprite/w276/notes/black_universe')
import extremal_horizon as eh
for spec,v0 in [ (dict(L=(1e-3,0.0,0.015)),0.0), (dict(L=(1e-3,-0.03,0.01)),0.0), (dict(L=(1e-3,0.0,0.015)),3.0), (dict(L=(1e-3,0.0,0.015),a0=1e-3),0.0),(dict(L=(1e-3,0.0,0.015),a1R=1e-3),0.0),(dict(L=(1e-3,0.0,0.015),a1L=1e-3),0.0)]:
    print(spec,v0, eh.transport(0.5,spec,v0=v0))
