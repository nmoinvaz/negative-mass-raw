import sys
sys.path.insert(0,'/home/sprite/w303/notes/black_universe')
argv=sys.argv; sys.argv=sys.argv[:1]
import c1_off_s as c
sys.argv=argv
for (V,U) in ((0.5,-0.3),(1.0,-1.0),(2.0,-0.4),(0.3,0.2),(1.5,0.05),(-0.2,0.6),(3.0,-2.0),(0.7,-0.7),(-0.5,-1.2),(4.0,0.01)):
    r,rV,rU,pV,pU,FV,FU,E,V0=c.kjets(V,U)
    r1,p1,F1=rV/(-U),pV/(-U),FV/(-U)
    rhs=-E*V0*r/(2*U*V*r1)+E/(2*U*V*r1*r)+p1**2*r/(2*r1)+r1/r-1/(U*V)
    print(V,U,'Pi',-V*U,'F1',F1,'rhs',rhs, 'r1',r1,'r',r,'E',E,'V0',V0)
