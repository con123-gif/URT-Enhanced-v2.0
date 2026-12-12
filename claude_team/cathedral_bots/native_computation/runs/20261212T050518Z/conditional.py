"""S1 analytic dipole integration and deterministic sparse quadrature.
Run OPENBLAS_NUM_THREADS=1 python -u conditional.py nov7.py [max_level].
Inherited conditional J1 unit-step positive transfer. No target constants.
"""
from charge_blocks import *
from scipy.special import roots_hermite,roots_laguerre,comb
from functools import lru_cache
import time
D=geo.E.T@A/np.sqrt(b(ka)); C=D@D.T; Cq=C[3:,3:]; Lq=np.linalg.cholesky(Cq)
F=C[:3,3:]@np.linalg.inv(Cq); Cd=C[:3,:3]-F@C[3:,:3]; Ld=np.linalg.cholesky(Cd)
T=np.einsum('af,fi,fj->aij',P,geo.C@geo.I,geo.C@geo.I)
assert max(np.linalg.norm(T[:4,:3,:3]),np.linalg.norm(T[:4,3:,3:]),np.linalg.norm(T[4:,:3,:]),np.linalg.norm(T[4:,:,:3]))<1e-12
K=D.T@np.linalg.inv(C);res=np.eye(len(ka))-K@D
# Conditional on q, integrate dipole analytically; h3=2 T3 d q; h5=T5 qq.
def integrate(q,g=1):
    q=q@Lq.T;m=q@F.T
    L=2*np.einsum('aij,nj->nai',T[:4,:3,3:],q)*np.sqrt(co[:4])[None,:,None]*g
    J=L@Ld; M=np.eye(3)+J.conj().transpose(0,2,1)@J
    S=np.linalg.inv(M); t=np.einsum('nai,ni->na',L,m)
    h5=np.einsum('aij,ni,nj->na',T[4:,3:,3:],q,q)
    rhs=np.einsum('nia,na->ni',J.conj().transpose(0,2,1),t)
    sh=np.einsum('nij,nj->ni',S,rhs)
    ex=(np.sum(abs(t)**2,1)-np.sum((rhs.conj()*sh).real,1))+g*g*(abs(h5)**2@co[4:])
    assert ex.min()>-1e-11
    w=pref*np.exp(-ex)/np.linalg.det(M).real
    md=m-sh@Ld.T; hp=np.column_stack((md,q))
    cov=hp[:,:,None]*hp[:,None,:].conj();cov[:,:3,:3]+=Ld@S@Ld.T
    return np.column_stack((w,w[:,None]*cov.real.reshape(-1,64)))
def result(z):
    a=z[0]; H=z[1:].reshape(8,8);M=K@H@K.T+a*res;B=np.sqrt(dv[:,None]*dv[None,:])*M
    return a,B,H
def from_real(x):
    return np.column_stack((np.sqrt(x[:,0]),x[:,1:5]+1j*x[:,5:9]))
@lru_cache(None)
def rule(i,l):
    x,w=(roots_laguerre(2*l+1) if i==0 else roots_hermite(2*l+1))
    return x,w/(1 if i==0 else np.sqrt(np.pi))
def comps(n,d):
    if d==1:yield (n,);return
    for k in range(n+1):
        for t in comps(n-k,d-1):yield (k,)+t
def sparse(level,g=1):
    total=np.zeros(65);cnt=0
    for n in range(max(0,level-8),level+1):
        coef=(-1)**(level-n)*int(comb(8,level-n,exact=True))
        for ix in comps(n,9):
            xs,ws=zip(*(rule(i,l) for i,l in enumerate(ix)))
            x=np.stack(np.meshgrid(*xs,indexing='ij'),-1).reshape(-1,9)
            w=ws[0]
            for v in ws[1:]:w=np.multiply.outer(w,v)
            w=w.ravel();cnt+=len(w)
            total+=coef*(w@integrate(from_real(x),g))
    return total,cnt
def qmc_cond(power,rep,g=1):
    u=qmc.Sobol(9,scramble=True,seed=123456+rep).random_base2(power)
    x=np.column_stack((-np.log1p(-u[:,0]),ndtri(u[:,1:])/np.sqrt(2)))
    return integrate(from_real(x),g).mean(0)
def summary(z):
    a,B,H=result(z);print('a',a,'Q1 largest Ritz',np.linalg.eigvalsh(B)[-1],'H trace',np.trace(np.linalg.solve(C,H)),flush=True)
    return a,B,H
if __name__=='__main__':
    start=time.monotonic();z,_=sparse(1,0);a,B,H=result(z)
    print('free errors',a-pref,np.linalg.norm(B-pref*np.diag(dv)),np.linalg.norm(H-pref*C));assert np.linalg.norm(B-pref*np.diag(dv))<1e-12
    ref=np.array([qmc_cond(16,i) for i in range(8)]);zref=ref.mean(0);a0,B0,H0=summary(zref);print('conditional QMC a SE',ref[:,0].std(ddof=1)/np.sqrt(len(ref)),'matrix RMS',np.sqrt(np.mean([np.linalg.norm(result(z)[1]-B0,2)**2 for z in ref])))
    other=[blocks(1,16,i,'portal') for i in range(8)];a1=np.mean([a for a,B in other]);B1=np.mean([B for a,B in other],0);print('8-complex QMC',a1,'matrix error',np.linalg.norm(B1-B0,2),'a difference',a1-a0);assert abs(a1-a0)<5e-4 and np.linalg.norm(B1-B0,2)<5e-4
    for l in range(2,int(sys.argv[2])+1 if len(sys.argv)>2 else 7):
        z,n=sparse(l);print('sparse level',l,'nodes',n,'elapsed seconds',time.monotonic()-start);a,B,H=summary(z);print('errors vs conditional QMC',a-a0,np.linalg.norm(B-B0,2),flush=True)
    print('no deterministic remainder certificate; convergence diagnostic only')
