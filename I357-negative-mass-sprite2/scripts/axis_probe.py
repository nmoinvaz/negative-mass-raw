import numpy as np
P=np.array([[1,1,0,1],[1,2,1,1],[0,1,2,1],[1,1,1,3]],float)
Pi=np.array([[7,-4,3,-2],[-4,3,-2,1],[3,-2,2,-1],[-2,1,-1,1]],float)
B=np.zeros((4,4)); B[0,1]=1;B[1,0]=-1;B[2,3]=2;B[3,2]=-2
A=P@B@Pi
eps=2.0**-53
x=A.copy()
for it in range(60):
    xi=np.linalg.inv(x)
    if it<8:
        g=abs(np.linalg.det(x))**(-1/4)
        xn=(g*x+xi/g)/2
    else: xn=(x+xi)/2
    rel=np.linalg.norm(xn-x)/np.linalg.norm(xn)
    x=xn
    print(it, "rel %.2e"%rel, "norm %.2e"%np.linalg.norm(x), "|S^2-I| %.2e"%np.linalg.norm(x@x-np.eye(4)), "tr %.3f"%np.trace(x))
    if it+1>=8 and rel<=10*np.sqrt(eps): print("stop"); break
