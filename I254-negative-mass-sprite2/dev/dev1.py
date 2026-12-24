import sys,math; sys.path.insert(0,'/home/sprite/w254/notes/wormhole_evolution')
import numpy as np, static_member as sm, throat_locus as tl
for g,rt,nth in ((0.5,None,1.0),(0.048,1.0028,1.0),(0.5,None,1.3),(0.0,None,1.0)):
    case=(2,'g',g,rt,nth)
    cm=sm.make_member(case); sv=sm.make_member(case,'solver')
    print(g,cm.rth,sv.rth,nth)
    lt=np.linspace(-30,30,2001)
    a=cm.fields(lt); b=sv.fields(lt)
    print(np.abs(a-b).max(axis=1))
