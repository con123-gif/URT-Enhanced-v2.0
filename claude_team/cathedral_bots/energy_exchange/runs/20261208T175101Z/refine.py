"""Refined analytic azimuth integral and full stiff moving-shell kinetics."""
import collision as c
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from scipy.special import xlogy
from scipy.sparse import coo_matrix
# Analytic azimuth average of each pair of t-channel denominators.
def exact_az(E1,E2,E3,E4,s,ng=16):
    h=c.mass[s+2]; a=c.mass[0]
    p1,p2,p3,p4=np.sqrt(np.maximum(0,np.array([E1*E1-h*h,E2*E2-h*h,E3*E3-a*a,E4*E4-a*a])))
    lo=max(abs(p1-p2),abs(p3-p4));hi=min(p1+p2,p3+p4)
    if hi<=lo:return 0.
    x,b=leggauss(ng); P=(hi+lo)/2+(hi-lo)*x/2
    z1=(P*P+p1*p1-p2*p2)/(2*P);z3=(P*P+p3*p3-p4*p4)/(2*P)
    A=c.L[None,:]-h*h-a*a+2*(E1*E3-z1*z3)[:,None]
    B=2*np.sqrt(np.maximum(0,p1*p1-z1*z1)*np.maximum(0,p3*p3-z3*z3))[:,None]
    assert np.min(A-B)>0
    f=1/np.sqrt(A*A-B*B); L=c.L; D=L[None,:]-L[:,None]; np.fill_diagonal(D,1)
    P2=(f[:,:,None]-f[:,None,:])/D[None,:,:]
    ii=np.arange(len(L));P2[:,ii,ii]=A*f**3
    val=np.einsum('pij,ij->p',P2,c.GG[s]);assert val.min()>-1e-15
    return (hi-lo)/2*np.dot(b,val)
# independently check azimuth quadrature for three moving configurations, both species
for s in range(2):
    for E1,E2,E3 in [(4.5,4.5,4.5),(5.,6.,4.),(5.5,7.,7.)]:
        E4=E1+E2-E3; a=exact_az(E1,E2,E3,E4,s,64); b=c.pairkernel(E1,E2,E3,E4,s,64)
        assert abs(a-b)<1e-10*max(a,b,1e-10)
print('six independent 64-node azimuth checks passed')
c.pairkernel=exact_az
# Compare quadrature and run full stiff system over actual native slow scale, no rate rescaling.
e,cap,s,S,rx,K,k=c.network(.5,9,16);e2,cap2,s2,S2,rx2,K2,k2=c.network(.5,9,32)
assert np.array_equal(rx,rx2)
print('pair integral coefficient sum 16,32',K[k==1].sum(),K2[k2==1].sum(),'relative L1',np.linalg.norm(K-K2,1)/np.linalg.norm(K2[k2==1],1));K=K2
N=len(e); nr=len(K); a,b,d,f=rx.T;one=k==0;two=~one;ix=np.arange(nr); E=.05
T=brentq(lambda t:e@(cap/np.expm1(e/t))-E,.1,2,xtol=1e-14); y0=cap/np.expm1(e/T)
def physical(y,der=False):
    x=y/cap; A=x[a];B=x[b];D=x[d];F=x[f];v=np.empty(nr)
    v[one]=K[one]*(A[one]*B[one]-D[one]*(1+A[one]+B[one]));v[two]=K[two]*(A[two]*B[two]*(1+D[two]+F[two])-D[two]*F[two]*(1+A[two]+B[two]))
    if not der:return S@v
    da=np.where(one,B-D,B*(1+D+F)-D*F);db=np.where(one,A-D,A*(1+D+F)-D*F);dd=np.where(one,-(1+A+B),A*B-F*(1+A+B));df=A*B-D*(1+A+B)
    W=coo_matrix((np.r_[K*da/cap[a],K*db/cap[b],K*dd/cap[d],K[two]*df[two]/cap[f[two]]],(np.r_[ix,ix,ix,ix[two]],np.r_[a,b,d,f[two]])),shape=(nr,N)).tocsr()
    return (S@W).toarray()
def rhs(t,z):return physical(z*y0)/y0
def jac(t,z):return physical(z*y0,True)*y0[None,:]/y0[:,None]
rng=np.random.default_rng(123);z=1+rng.random(N);v=rng.normal(size=N);fd=(rhs(0,z+1e-5*v)-rhs(0,z-1e-5*v))/2e-5
assert np.linalg.norm(fd-jac(0,z)@v)/np.linalg.norm(fd)<1e-8
for j,weights in enumerate([[1,1,.01,.01],[.01,.01,1,.01],[.01,.01,.01,1]]):
    y=y0*np.array(weights)[s];y*=E/(e@y);ts=np.r_[0,np.geomspace(1e-2,1e14,129)]
    sol=solve_ivp(rhs,(0,ts[-1]),y/y0,jac=jac,method='BDF',rtol=1e-8,atol=1e-10,t_eval=ts)
    assert sol.success and sol.y.min()>-1e-7
    Y=sol.y*y0[:,None]; err=np.max(abs(e@Y-E));x=np.maximum(Y/cap[:,None],0);ent=np.sum(cap[:,None]*(xlogy(1+x,1+x)-xlogy(x,x)),axis=0)
    dist=np.max(abs(sol.y[:,-1]-1));assert err<1e-9 and np.min(np.diff(ent))>-1e-8 and dist<1e-3
    p5=Y[s==3].sum(axis=0)/(Y[s==2].sum(axis=0)+Y[s==3].sum(axis=0));print('FULL physical time integration',j,'max energy error',err,'min entropy increment',np.diff(ent).min(),'final relative occupation error',dist,'P5 fractions at sampled times',p5[[0,48,80,112,-1]],'nfev',sol.nfev,flush=True)
print('ALL REFINED ASSERTIONS PASSED')
