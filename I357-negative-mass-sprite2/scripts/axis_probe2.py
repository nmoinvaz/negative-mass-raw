import numpy as np
P=np.array([[1,1,0,1],[1,2,1,1],[0,1,2,1],[1,1,1,3]],float)
Pi=np.array([[7,-4,3,-2],[-4,3,-2,1],[3,-2,2,-1],[-2,1,-1,1]],float)
B=np.zeros((4,4)); B[0,1]=1;B[1,0]=-1;B[2,3]=2;B[3,2]=-2
A=P@B@Pi
eps=2.0**-53
def sign(A):
    x=A.copy()
    for it in range(60):
        xi=np.linalg.inv(x)
        if it<8:
            g=abs(np.linalg.det(x))**(-1/4); xn=(g*x+xi/g)/2
        else: xn=(x+xi)/2
        rel=np.linalg.norm(xn-x)/np.linalg.norm(xn); x=xn
        if it+1>=8 and rel<=10*np.sqrt(eps): return (x+np.linalg.inv(x))/2, it+2
    return x,60
n=4
R=np.array([[((7*i+3*j+1)%11-5)/(5*n) for j in range(n)] for i in range(n)])
eta=eps**0.75*np.linalg.norm(A)
for sg in (+1,-1,0):
    S,it=sign(A+sg*eta*R); print(sg,it, np.round(np.linalg.eigvals(A+sg*eta*R).real,14))
Sp,_=sign(A+eta*R); Sm,_=sign(A-eta*R)
print("change",np.linalg.norm(Sp-Sm)/np.linalg.norm(Sp), "tr", np.trace(Sp),np.trace(Sm))
