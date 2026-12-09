"""Periodic two-path matter probe BEFORE Haar. Not actual joint matter transfer."""
from solver import *
def jets(N,L,sign):
    a,F,C,H=angular(N)
    g=np.arange(N)*2*np.pi/N;pts=np.column_stack((np.zeros(N**3),np.array(list(it.product(g,repeat=3)))))
    m=np.ones((N,len(pts),len(pts)))
    for i in range(4):m*=w(g[:,None,None]+pts[None,:,i,None]-pts[None,None,:,i])
    m*=1+sign*np.cos(g[:,None,None]+pts[None,:,3,None]-pts[None,None,:,3])
    HD=np.fft.fft(m,axis=0)/N/len(pts);del m
    mode=np.cos(2*np.pi*np.arange(L)/L); total=np.zeros(6,complex)
    for s in range(N):
        P=None
        for k in range(2*L):
            x=k//2; top=(x+k%2-1)%L
            M=a[:,None]*(HD[s] if k%2 else H[s]); f=mode[x]*F; g=mode[top]*F
            B=f[:,None]*M;G=g[:,None]*M;D=f[:,None]*B;X=g[:,None]*B;E=(mode[x]**2*C)[:,None]*M
            if P is None:P=[M,B,G,D,X,E]
            else:
                p0,p1,pg,p2,px,pc=P
                P=[p0@M,p1@M+p0@B,pg@M+p0@G,p2@M+2*p1@B+p0@D,px@M+p1@G+pg@B+p0@X,pc@M+p0@E]
        total+=np.array([np.trace(p) for p in P])
    assert max(abs(total.imag))<1e-9*total[0].real
    z,j,jb,j2,jab,c=total.real; assert z>0 and abs(j/z)<1e-10 and abs(jb/z)<1e-10
    print('dressed',N,L,sign,'Z',z,'cov',j2/z,'contact',c/z,'diag',(j2+c)/z,'cross',jab/z,flush=True)
if __name__=='__main__':
    for N in [5,6,7,8]:
        for L in [3,4]:
            for sign in [1,-1]:jets(N,L,sign)
