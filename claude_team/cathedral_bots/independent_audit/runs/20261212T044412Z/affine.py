import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize
def problem(N,K):
    x,w=roots_legendre(N); t=np.pi*(x+1)/2; r=np.tan(t/2); j=(1+r*r)/2
    v=w*np.pi/2*j*r*r; k=np.arange(2,K+1); a0=np.sin(k*np.pi/2)
    S=np.sin(t[:,None]*k)-np.sin(t[:,None])*a0
    D=k*np.cos(t[:,None]*k)-np.cos(t[:,None])*a0
    def parts(c):
        f=t+S@c; a=(1+D@c)/j; b=np.sin(f)/r; bc=b*np.cos(f); bs=b*np.sin(f); d=a-bc
        m=(a*a+2*b*b)/3
        g2x=8*np.pi*np.sum(v*(m-d*d/15-bs*bs/3));g2z=8*np.pi*np.sum(v*(m-d*d/5-2*d*bc/3-bc*bc))
        p=b*b-a*bc; q=a*bc
        g4x=32*np.pi*np.sum(v*(p*p/15+(a*bs)**2/3));g4z=32*np.pi*np.sum(v*(p*p/5+2*p*q/3+q*q))
        return np.array([g2x,g2x,g2z]),np.array([g4x,g4x,g4z])
    def e(c):
        G,H=parts(c[:-1]);p=c[-1]*np.array([1,1,-2]); a=np.sum(G*np.exp(-2*p)); b=np.sum(H*np.exp(2*p))
        return 2*np.sqrt(a*b)
    def grad(c):
        return np.array([e(c+1e-20j*u).imag/1e-20 for u in np.eye(K)])
    return e,grad,parts
for K in [2,4,8,12,16]:
    E,G,parts=problem(512,K); x=np.zeros(K); ans=minimize(E,x,jac=G,method='BFGS',options={'gtol':1e-8,'maxiter':400});e=E(ans.x)
    echeck,_,_=problem(1024,K);assert abs(e-echeck(ans.x))<1e-7
    print('joint K',K,'E',e,'quad1024',echeck(ans.x),'strain',ans.x[-1],'grad',np.linalg.norm(G(ans.x)),'status',ans.message)
    a,b=parts(ans.x[:-1]); p=ans.x[-1]*np.array([1,1,-2]); a=a*np.exp(-2*p);b=b*np.exp(2*p);R=np.sqrt(b.sum()/a.sum());a*=R;b/=R
    print('scale',R,'stress',a.sum()-2*a-b.sum()+2*b)
    assert e<32*np.pi**2
    if K>=12:assert e<275.02
