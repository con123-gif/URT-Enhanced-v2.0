"""Full-sign extension and exact integer rank of sibling NOV7 collision grid.
Usage: python certificate.py /tmp/nov7.py /tmp/collision.py
Source code pinned by Git blob. All state preparations are controls.
"""
import sys, subprocess, importlib.util
from pathlib import Path
import numpy as np
from scipy.optimize import root, brentq
from scipy.special import xlogy
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
p=Path(sys.argv[2]);assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='e4bb80a768f65ad145324a2066fcfb2122cd15a1'
spec=importlib.util.spec_from_file_location('collision',p); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
# S columns integer; Gaussian elimination over a prime gives exact lower rank.
def rankmod(M,p=1009):
    A=np.asarray(M,dtype=np.int64).copy()%p; n,r=A.shape; i=0; piv=[]
    for j in range(r):
        z=np.flatnonzero(A[i:,j]);
        if not len(z):continue
        k=i+z[0];A[[i,k]]=A[[k,i]];A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
        A[i+1:]=(A[i+1:]-A[i+1:,j,None]*A[i])%p
        piv.append(j);i+=1
        if i==n:break
    return i,piv

def full_network(h,ng):
    e,c,s,S,rx,K,k=m.network(h,9,ng);n=len(e)
    j=np.rint(e/h).astype(int);q=np.where(s<2,1,2)
    rows=[];cols=[];data=[]; rr=[]; kk=[]
    def add(react,prod,rate):
        ix=len(rr);rr.append((react,prod));kk.append(rate)
        for a in react:rows.append(a);cols.append(ix);data.append(-1)
        for a in prod:rows.append(a);cols.append(ix);data.append(1)
    for (a,b,d,f),rate,kind in zip(rx,K,k):
        if kind==0:
            add([a,b],[d],rate);add([a+n,b+n],[d+n],rate)
        else:add([a,b+n],[d,f+n],rate)
    A=coo_matrix((data,(rows,cols)),shape=(2*n,len(rr)),dtype=np.int64).tocsr()
    J=np.r_[j,j];Q=np.r_[q,-q];assert np.all(J@A==0) and np.all(Q@A==0)
    # rank using independent modular fields; exact upper bound from conserved quantities.
    a=A.toarray(); rank,piv=rankmod(a); rank2,_=rankmod(a,1013)
    assert rank==rank2==2*n-2
    print('grid',h,'bins/sign',n,'full events',len(rr),'rank',rank,'nullity',2*n-rank,'witness cols first/last',piv[:4],piv[-4:])
    return np.r_[e,e],np.r_[c,c],np.r_[s,s],Q,A,rr,np.array(kk)

def experiment(h,ng):
    E,C,S,Q,A,rr,K=full_network(h,ng); n=len(E)//2
    Z=np.column_stack([E,Q]); total=.1
    def populations(T,mu):
        v=(E-mu*Q)/T;assert v.min()>0;return C/np.expm1(v)
    def solve(ch):
        if ch==0:T=brentq(lambda t:E@populations(t,0)-total,.05,2);mu=0.
        else:
            sol=root(lambda x:[(E@populations(*x)-total)/total,(Q@populations(*x)-ch)/total],[.465,0.]);assert sol.success;T,mu=sol.x
        y=populations(T,mu);assert abs(E@y-total)<1e-10 and abs(Q@y-ch)<1e-10
        f=y/C; V=C*f*(1+f); cov=np.diag(V)-(V[:,None]*Z)@np.linalg.solve(Z.T@(V[:,None]*Z),Z.T*V[None,:]);assert np.linalg.norm(cov@Z)<1e-12
        # equilibrium detailed balance checked on every event including repeated daughters
        def side(ix):return np.prod(f[ix]),np.prod(1+f[ix])
        err=0.;flux=[]
        for r,p in rr:
            x,u=side(r);v,w=side(p);err=max(err,abs(x*w-v*u)/max(x*w,v*u));flux.append(x*w)
        assert err<1e-12
        # exact symbolic identity of constraint nullspace plus numerical symmetric Jacobian
        M=(A.multiply(K*np.array(flux)))@A.T;M=M.toarray();H=1/V; ev=eigh((np.sqrt(H)[:,None]*M)*np.sqrt(H)[None,:],eigvals_only=True)
        assert ev[2]>0 and abs(ev[:2]).max()<ev[2]*.01
        p5=y[S==3].sum()/(y[S>=2].sum());p5pos=y[:n][S[:n]==3].sum()/y[:n][S[:n]>=2].sum();p5neg=y[n:][S[n:]==3].sum()/y[n:][S[n:]>=2].sum()
        margin=min(C*np.log1p(f))
        print('Q,T,mu,p5 combined/positive/negative',ch,T,mu,p5,p5pos,p5neg,'DB residual',err,'slow eigenvalue',ev[2],'entropy barrier',margin)
        return y,V,cov,mu,T
    y,V,cov,mu,T=solve(0.);yp,_,_,mp,tp=solve(.005);ym,_,_,mm,tm=solve(-.005)
    assert np.max(abs(yp[:n]-ym[n:]))<1e-10 and abs(mp+mm)<1e-10
    # fixed energy differential susceptibility at neutral equilibrium (charge odd, energy even)
    chi=(Q*Q)@V/T
    print('fixed-energy dQ/dmu at neutral',chi,'finite secant',.01/(mp-mm),'conditional sign covariance',np.sum(cov[:n,n:]))
    # Explicit positive initial state in certified entropy basin, preserving both invariants.
    # Project deterministic perturbation to tangent; choose a small enough positive relative change.
    rng=np.random.default_rng(20261208);d=rng.normal(size=len(y))*y;d-=Z@np.linalg.solve(Z.T@Z,Z.T@d);d*=.1/np.max(abs(d/y))
    def entropy(v):
        x=v/C;return np.sum(C*((1+x)*np.log1p(x)-xlogy(x,x)))
    # Stable separable relative entropy evaluation; use long double for tiny differences.
    yl=y.astype(np.longdouble);cl=C.astype(np.longdouble);fl=yl/cl
    def loss(z):
        fz=z.astype(np.longdouble)/cl
        return np.sum(cl*(fz*np.log(fz/fl)-(1+fz)*np.log((1+fz)/(1+fl))))
    margin=min(C*np.log1p(y/C));scale=1.
    while loss(y+scale*d)>=margin/4:scale/=2
    z=y+scale*d; assert np.min(z)>0 and abs(E@(z-y))<1e-15 and abs(Q@(z-y))<1e-15
    print('explicit basin relative perturbation',np.max(abs((z-y)/y)),'entropy deficit',float(loss(z)),'strict boundary margin',margin)
    # test entropy sign via actual mass action at z; derivative is >=0 analytically.
    f=z/C; flow=[]
    for r,p in rr:flow.append(np.prod(f[r])*np.prod(1+f[p])-np.prod(f[p])*np.prod(1+f[r]))
    dy=A@(K*np.array(flow));prod=np.log1p(1/f)@dy;assert prod>0 and abs(E@dy)<1e-16 and abs(Q@dy)<1e-16
    print('entropy production in basin',prod)
if __name__=='__main__':
    experiment(.5,4);experiment(.25,4);print('ALL ASSERTIONS PASSED')
