import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize
def setup(N,K):
    x,w=roots_legendre(N); t=np.pi*(x+1)/2; w=w*np.pi/2
    r=np.tan(t/2); jac=(1+r*r)/2
    k=np.arange(1,K+1); S=np.sin(t[:,None]*k); D=k*np.cos(t[:,None]*k)
    def fields(c):
        f=t+S@c; a=(1+D@c)/jac; b=np.sin(f)/r
        return f,a,b
    def energy(c,grad=True):
        f,a,b=fields(c); v=w*jac*r*r
        e2=(16*np.pi/3)*np.sum(v*(a*a+2*b*b)); e4=(32*np.pi/3)*np.sum(v*(b**4+2*a*a*b*b))
        R=np.sqrt(e4/e2); E=2*np.sqrt(e2*e4)
        if not grad:return E,e2,e4,R
        da=D/jac[:,None]; db=np.cos(f)[:,None]*S/r[:,None]
        g2=16*np.pi/3*((2*v*a)@da+(4*v*b)@db)
        g4=32*np.pi/3*((4*v*a*b*b)@da+(4*v*b*(b*b+a*a))@db)
        return E,R*g2+g4/R
    return r,w*jac,fields,energy
for K in [2,4,8,12,16]:
    r,w,fields,energy=setup(512,K)
    c0=np.zeros(K); ans=minimize(energy,c0,jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':400})
    E,e2,e4,R=energy(ans.x,False); _,_,_,test=setup(1024,K)
    print('K',K,'energy',E,'heldout quad',test(ans.x,False)[0],'gradient',np.linalg.norm(energy(ans.x)[1]),'scale',R,'status',ans.message)
    assert E<32*np.pi**2 and abs(E-test(ans.x,False)[0])<1e-7
q,wq=roots_legendre(16); ph=np.arange(32)*2*np.pi/32
q,ph=np.meshgrid(q,ph,indexing='ij'); unit=np.stack([np.sqrt(1-q*q)*np.cos(ph),np.sqrt(1-q*q)*np.sin(ph),q],-1).reshape(-1,3)
weights=np.repeat(wq,32)*2*np.pi/32
P=unit[:,:,None]*unit[:,None,:]; I=np.eye(3); C=np.cross(unit[:,None,:],I[None,:,:]).transpose(0,2,1)
f,a,b=fields(ans.x); G2=np.zeros(3); G4=np.zeros(3)
for i in range(len(r)):
    M=a[i]*P+b[i]*np.cos(f[i])*(I-P)+b[i]*np.sin(f[i])*C
    g=4*np.sum(M[:,:2,:]**2,axis=1); h=16*np.cross(M[:,0,:],M[:,1,:])**2
    G2+=.5*w[i]*r[i]**2*(weights@g)*R
    G4+=.5*w[i]*r[i]**2*(weights@h)/R
print('angular integrated gradient components',G2,'curvature pseudovector components',G4)
assert abs(G2.sum()-e2*R)<1e-8 and abs(G4.sum()-e4/R)<1e-8
stress=(G2.sum()-2*G2)-(G4.sum()-2*G4)
print('integrated diagonal stress derivative',stress,'trace',sum(stress))
assert abs(sum(stress))<1e-8
v=np.array([1.,1.,-2.]); v*= -np.sign(stress@v)
for t in [0,.001,.01,.05]:
    p=t*v; EE=np.sum(G2*np.exp(p.sum()-2*p)+G4*np.exp(-p.sum()+2*p));print('anisotropic perturbation',t,'energy',EE)
print('directional derivative',stress@v)
assert stress@v< -1e-5
