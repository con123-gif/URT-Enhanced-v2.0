# Executable replay — 20261212T173609Z

Save the displayed source as separate files in one directory; retrieve original public NOV7 as nov7.py from research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Python 3.12.16 NumPy 2.3.5 SciPy 1.17.0, C++17 g++ (standard library RNG output may vary by version). Shape chain files are deterministic replay artifacts, not public copied private input. Complete commands below. Seeds and numerical solver settings are not fitted physical coefficients.

```bash
g++ -O3 -std=c++17 entropy_periodic_shape_sampler.cpp -o entropy_periodic_shape_sampler
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python entropy_periodic_shape_driver.py 10 1 8000 entropy_shape_173609_N10
python entropy_periodic_shape_driver.py 24 1 16000 entropy_shape_173609_N24
python entropy_periodic_shape_driver.py 10 1.5 8000 entropy_shape_173609_N10_tau15
python entropy_periodic_shape_driver.py 24 1.5 12000 entropy_shape_173609_N24_tau15
python entropy_periodic_shape_driver.py 12 1 8000 entropy_shape_173609_N12
./entropy_periodic_shape_sampler entropy_shape_173609_N10/shape_input.txt 6101 0 entropy_shape_173609_N10/chain_6101.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N10/shape_input.txt 6102 1 entropy_shape_173609_N10/chain_6102.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N10/shape_input.txt 6103 2 entropy_shape_173609_N10/chain_6103.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24/shape_input.txt 6241 0 entropy_shape_173609_N24/chain_6241.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24/shape_input.txt 6242 1 entropy_shape_173609_N24/chain_6242.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24/shape_input.txt 6243 2 entropy_shape_173609_N24/chain_6243.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24/shape_input.txt 6244 0 entropy_shape_173609_N24/chain_6244.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N10_tau15/shape_input.txt 7101 0 entropy_shape_173609_N10_tau15/chain_7101.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N10_tau15/shape_input.txt 7102 1 entropy_shape_173609_N10_tau15/chain_7102.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N10_tau15/shape_input.txt 7103 2 entropy_shape_173609_N10_tau15/chain_7103.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24_tau15/shape_input.txt 7241 0 entropy_shape_173609_N24_tau15/chain_7241.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24_tau15/shape_input.txt 7242 1 entropy_shape_173609_N24_tau15/chain_7242.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24_tau15/shape_input.txt 7243 2 entropy_shape_173609_N24_tau15/chain_7243.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N24_tau15/shape_input.txt 7244 0 entropy_shape_173609_N24_tau15/chain_7244.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N12/shape_input.txt 6121 0 entropy_shape_173609_N12/chain_6121.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N12/shape_input.txt 6122 1 entropy_shape_173609_N12/chain_6122.txt
./entropy_periodic_shape_sampler entropy_shape_173609_N12/shape_input.txt 6123 2 entropy_shape_173609_N12/chain_6123.txt
python -u entropy_periodic_joint_soft.py nov7.py entropy_shape_173609_N10
python -u entropy_periodic_joint_soft.py nov7.py entropy_shape_173609_N24
python -u entropy_periodic_metric_response.py nov7.py entropy_shape_173609_N10 entropy_shape_173609_N24 entropy_shape_173609_N10_tau15 entropy_shape_173609_N24_tau15
python -u entropy_spatial_torus_rank.py
python -u entropy_periodic_global_toron.py nov7.py entropy_shape_173609_N10 entropy_shape_173609_N24
python -u entropy_periodic_renyi.py nov7.py entropy_shape_173609_N12 entropy_shape_173609_N24
python -u entropy_periodic_free_W.py nov7.py

```

## entropy_periodic_shape_driver.py

```python
#!/usr/bin/env python3
"""Periodic 49-null soft shape matrices, from native 8-link/24 triangle
incidence and J1 DEC convention. M=10N−3, shape density W beta^-47.
Creates numerical input/output in specified scratch directory."""
import sys, pathlib, subprocess, os
import numpy as np
from scipy.linalg import eigh
from itertools import product

def matrices(N,tau):
    k=1-1/(4*tau*tau);t=1/(8*tau*tau)
    bits=np.array(list(product((0,1),repeat=3)),int)
    ed=[(i,j,int(np.argmax(bits[j]-bits[i]))) for i in range(8) for j in range(8)
        if (bits[j]-bits[i]).sum()==1 and np.all(bits[j]>=bits[i])]
    D=np.zeros((12,8));axes=[]
    for l,(i,j,a) in enumerate(ed):D[l,i]=-1;D[l,j]=1;axes.append(a)
    M=10*N-3
    C=np.zeros((N,3,M));V=np.zeros((N,8,M))
    for j in range(1,N):
        C[j,:,3*(j-1):3*j]=np.eye(3)
    p=3*(N-1)
    for j in range(N):V[j,1:,p+7*j:p+7*(j+1)]=np.eye(7)
    U=np.einsum('si,tim->tsm',bits,C)+V
    Uc=U-U.mean(1,keepdims=True)
    A=np.concatenate((np.sqrt(k)*C.reshape(-1,M),np.sqrt(t)*Uc.reshape(-1,M)),axis=0)
    X=np.concatenate((np.sqrt(k)*np.tile(np.eye(3),(N,1)),np.sqrt(t)*np.tile(bits-.5,(N,1))),axis=0)
    # Project out x via orthogonal least squares, eta handles common link holonomy.
    alpha=N*(k+2*t);assert np.max(abs(X.T@X-alpha*np.eye(3)))<1e-12
    L=X.T@A/alpha;B=A.T@A-alpha*L.T@L
    Rb=np.einsum('es,tsm->tem',D,V)
    Dc=np.roll(C,-1,axis=0)-C
    R=np.concatenate((Rb,Rb-Dc[:,axes,:]),axis=1).reshape(-1,M)
    F=Dc.reshape(-1,M)
    eig,E=eigh(B);assert eig[0]>0 and np.linalg.matrix_rank(R)==M
    print('shape N,tau,M,k,t,beta eigenvalues',N,tau,M,k,t,eig[[0,-1]].tolist(),
          'radius exponent',M-1-94,'max row count',np.max(np.count_nonzero(R,axis=0)),flush=True)
    # independent identity at arbitrary shape: beta equals minimum
    rg=np.random.default_rng(991);w=rg.normal(size=M)
    x=-L@w;res=A@w+X@x
    assert abs(w@B@w-res@res)<1e-9
    return dict(N=N,k=k,t=t,M=M,B=B,R=R,C=C,V=V,L=L,F=F,eig=eig,E=E)

def generate(N,tau,steps,root):
    root=pathlib.Path(root);root.mkdir(exist_ok=True,parents=True);m=matrices(N,tau)
    # directions: each native coordinate plus all eigenvectors of beta.
    # local single slice updates, random 12 of global orthogonal directions/sweep.
    dirs=np.column_stack((np.eye(m['M']),m['E'])).T
    data=root/'shape_input.txt'
    with data.open('w') as f:
        f.write(f"{m['M']} {len(m['R'])} {len(m['F'])} {steps}\n")
        for a in (m['B'],m['R'],m['F'],dirs):
            np.savetxt(f,a,fmt='%.17g')
    np.savez(root/'matrices.npz',**m)
    return data

if __name__=='__main__':
    generate(int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),sys.argv[4])

```

## entropy_periodic_shape_sampler.cpp

```cpp
// Gamma-augmented periodic soft shape sampler. Conditional line slice
// over the exact tent support; collapsed homothetic radial refresh.
// No numerical proposal scale determining model distribution.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
using V=vector<double>; using M=vector<V>;
double dot(const V&a,const V&b){double s=0; for(size_t i=0;i<a.size();i++)s+=a[i]*b[i];return s;}
V mv(const M&a,const V&b){V v(a.size());for(size_t i=0;i<a.size();i++)v[i]=dot(a[i],b);return v;}
struct D {V vec,bvec; vector<int> ix; V rv; double q;};
int main(int argc,char**argv){
    if(argc!=5)return 2;
    ifstream in(argv[1]);int n,p,f,steps;in>>n>>p>>f>>steps;
    M B(n,V(n)),R(p,V(n)),F(f,V(n)),dirs(2*n,V(n));
    for(M* a:{&B,&R,&F,&dirs})for(auto &r:*a)for(double &x:r)in>>x;
    if(!in)return 3;
    uint64_t seed=stoull(argv[2]);int init=stoi(argv[3]);
    mt19937_64 rg(seed);normal_distribution<double> norm;uniform_real_distribution<double> un(0,1);
    auto U=[&](){return max(un(rg),numeric_limits<double>::min());};
    vector<D> ds;
    for(auto &v:dirs){D d;d.vec=v;d.bvec=mv(B,v);d.q=dot(v,d.bvec);V a=mv(R,v);
        for(int j=0;j<p;j++)if(abs(a[j])>1e-13){d.ix.push_back(j);d.rv.push_back(a[j]);}
        ds.push_back(move(d));}
    V x(n);for(double &v:x)v=norm(rg);
    if(init==1){for(int i=0;i<n;i++)x[i]=dirs[n][i]+.05*x[i];}
    if(init==2){for(int i=0;i<n;i++)x[i]=dirs[2*n-1][i]+.05*x[i];}
    V r=mv(R,x),bx=mv(B,x);double maxr=0;
    for(double v:r)maxr=max(maxr,abs(v));
    for(double &v:x)v*=.4/maxr;r=mv(R,x);bx=mv(B,x);
    double beta=dot(x,bx);long long trials=0,moves=0,radtr=0;
    auto refresh_radial=[&](){
        double maxr=0;for(double v:r)maxr=max(maxr,abs(v));
        double old=0;for(double v:r)old+=log1p(-abs(v));
        double level=log(U()),lo=0,hi=1/maxr,rnew=1;
        int ae=n-1-94;
        for(int j=0;j<10000;j++){
            ++radtr;double z=lo+U()*(hi-lo);double l=ae*log(z)-old;
            for(double v:r){double a=z*abs(v);if(a>=1){l=-INFINITY;break;}l+=log1p(-a);}
            if(l>=level){rnew=z;break;}
            if(z<1)lo=z;else hi=z;if(j==9999)throw runtime_error("radial slice");
        }
        for(double &v:x)v*=rnew;for(double &v:bx)v*=rnew;for(double &v:r)v*=rnew;beta*=rnew*rnew;
    };
    auto update=[&](int j,double lambda){
        const D&d=ds[j];double lo=-INFINITY,hi=INFINITY,old=0;
        for(size_t k=0;k<d.ix.size();k++){double z=r[d.ix[k]],a=d.rv[k];double x1=(-1-z)/a,x2=(1-z)/a;
            lo=max(lo,min(x1,x2));hi=min(hi,max(x1,x2));old+=log1p(-abs(z));}
        if(!(lo<0&&hi>0&&isfinite(lo)&&isfinite(hi)))throw runtime_error("support failure");
        double p0=dot(d.vec,bx),level=log(U()),z=0;
        for(int s=0;s<10000;s++){
            ++trials;z=lo+U()*(hi-lo);double l=-lambda*(2*z*p0+z*z*d.q)-old;
            for(size_t k=0;k<d.ix.size();k++){double v=abs(r[d.ix[k]]+z*d.rv[k]);if(v>=1){l=-INFINITY;break;}l+=log1p(-v);}
            if(l>=level)break;
            if(z<0)lo=z;else hi=z;if(s==9999)throw runtime_error("coordinate slice");
        }
        beta+=2*z*p0+z*z*d.q;
        for(int i=0;i<n;i++){x[i]+=z*d.vec[i];bx[i]+=z*d.bvec[i];}
        for(size_t k=0;k<d.ix.size();k++)r[d.ix[k]]+=z*d.rv[k];++moves;
    };
    vector<int> order(n);iota(order.begin(),order.end(),0);
    // samples at every five sweeps, after 1/5 burn-in; all diagnostic.
    ofstream out(argv[4]);out<<setprecision(17);
    double maxerr=0;
    for(int s=0;s<steps;s++){
        refresh_radial();
        gamma_distribution<double> ga(47.,1/beta);double lambda=ga(rg);
        shuffle(order.begin(),order.end(),rg);for(int j:order)update(j,lambda);
        // Mix collective soft and hard normal directions. Each is a
        // reversible one-dimensional conditional slice; no tuning.
        for(int j=0;j<12;j++)update(n+(int)(U()*n),lambda);
        for(int j=0;j<4;j++)update(n+j,lambda);
        if(s%20==0||s+1==steps){V rr=mv(R,x),bb=mv(B,x);double b=dot(x,bb);
            maxerr=max(maxerr,abs(beta-b));for(int i=0;i<p;i++)maxerr=max(maxerr,abs(rr[i]-r[i]));
            r=move(rr);bx=move(bb);beta=b;}
        if(s>=steps/5&&s%5==0){V fl=mv(F,x);double flux=dot(fl,fl)/f;out<<s<<' '<<flux<<' '<<beta;
            for(double v:x)out<<' '<<v;out<<'\n';}
        if((s+1)%1000==0)cerr<<"seed "<<seed<<" sweep "<<s+1<<" beta "<<beta<<" slice trials/move "<<(double)trials/moves<<" maxerr "<<maxerr<<'\n';
    }
    cerr<<"COMPLETE seed "<<seed<<" n "<<n<<" sweeps "<<steps<<" coordinate moves "<<moves<<" trials/move "<<(double)trials/moves<<" radial trials "<<radtr<<" max recompute "<<maxerr<<'\n';
}

```

## entropy_periodic_joint_soft.py

```python
#!/usr/bin/env python3
"""All 49 native scalar nulls; singular-soft reference shape sampler,
exact finite-radius joint-zero-chart determinant reweighting, and
literal active Schur HMC at flat reference. Native 190+64, no deletion.
Finite-d complement and MCMC error not interval certified."""
from entropy_dec_neutral_spectrum import *
from entropy_periodic_shape_driver import matrices
from scipy.special import ndtr, roots_legendre
from scipy.linalg import qr
from pathlib import Path
from scipy.integrate import simpson
import time,glob

def chain_diagnostics(root):
    fs=sorted(Path(root).glob('chain_*.txt'));A=np.array([np.loadtxt(f) for f in fs])
    for j,label in [(1,'F2/d2'),(2,'beta')]:
        X=A[:,:,j];n=X.shape[1];Y=X.reshape(-1,n//2)
        W=Y.var(1,ddof=1).mean();B=n//2*Y.mean(1).var(ddof=1)
        rh=np.sqrt(((n//2-1)/(n//2)*W+B/(n//2))/W)
        nb=n//80;B0=X[:,:nb*80].reshape(len(X),nb,80).mean(2)
        se=B0.std(1,ddof=1)/np.sqrt(nb)
        ess= X.var(1,ddof=1)/se**2
        print('shape diagnostics',root,label,'chains',X.mean(1).tolist(),'block80 SE',se.tolist(),
              'split Rhat',rh,'ESS block',ess.tolist(),'pooled mean',X.mean(),'SE',np.sqrt(sum(se**2))/len(se),flush=True)
    return A

def soft_fields(m,w,rg):
    N=int(m['N']);k=float(m['k']);t=float(m['t'])
    c=np.einsum('tjv,v->tj',m['C'],w);v=np.einsum('tsv,v->ts',m['V'],w)
    be=w@m['B']@w
    z=rg.normal(size=4)*np.sqrt(be/(2*rg.gamma(47.)))
    x=-m['L']@w+z[:3]/np.sqrt(N*(k+2*t))
    a=x+c;u=a@bits.T+v;et=z[3]/np.sqrt(8*t/N)-u.mean(1).sum()
    return a,u,et,be+z@z

def mag(a,u,eta,d,q,k,t):
    """Stable determinant via exact magnetic-incidence Schur residual.
    Constant column uses expm1, not subtracting two large normal matrices."""
    N=len(a);nv=np.arange(N);B=np.zeros((11*N,N),complex)
    x=1j*q*d*a
    B[:3*N,nv.repeat(3)]=0 # filled diagonally below
    B[np.arange(3*N),nv.repeat(3)]=np.sqrt(k)*(-np.expm1(x.ravel()))
    ph=1j*q*d*u.copy();ph[-1]+=1j*q*d*eta
    ii=3*N+np.arange(8*N);j=nv.repeat(8);B[ii,j]=-np.sqrt(t)*np.exp(ph.ravel());B[ii,(j+1)%N]+=np.sqrt(t)
    # constant column independently assembled using expm1
    const=np.r_[np.sqrt(k)*(-np.expm1(x.ravel())),np.sqrt(t)*(-np.expm1(ph.ravel()))]/np.sqrt(N)
    E=contrast(N);G=B@E;U,R=np.linalg.qr(G,mode='reduced')
    res=const-U@(U.conj().T@const)
    ld=2*np.log(abs(np.diag(R))).sum()+np.log(np.vdot(res,res).real)
    Q=B.conj().T@B;ev,Uq=eigh(Q)
    return Q,ev,Uq,ld
_cache={}
def contrast(N):
    if N not in _cache:
        E=np.zeros((N,N-1))
        for j in range(1,N):
            E[:j,j-1]=1/np.sqrt(j*(j+1));E[j,j-1]=-j/np.sqrt(j*(j+1))
        _cache[N]=E
    return _cache[N]

kv,ev=eigh(KN[np.ix_(iv,iv)]);X=Fz@ev;active=np.linalg.norm(X,axis=0)>1e-9
la=kv[active];M0=X[:,active]
lg=np.maximum(np.linalg.eigvalsh(KN),0.);lh=np.maximum(np.linalg.eigvalsh(H),0.)
zp=lg[lg>1e-9];yp=lh[lh>1e-9];assert len(zp)==143 and len(yp)==62
# Subtract exactly one eigenvalue for each active coordinate.
zt=list(zp)
for l in la:
    j=int(np.argmin(abs(np.array(zt)-l)));assert abs(zt[j]-l)<1e-8;zt.pop(j)
zt=np.array(zt)
assert len(la)+len(zt)==143
print('active source/spectator/null dimensions',len(la),len(zt),len(yp),47,2,flush=True)

def logdet_positive(e,l):return np.log(e[:,None]+l[None,:]).sum()
def flat(N,t):return 16*t*np.sin(pi*np.arange(N)/N)**2*2 # 8t Lcycle eigenvalue
def eflat(N,t):return 32*t*np.sin(pi*np.arange(N)/N)**2
def invq(e,u,l):return (u*(1/(e+l)))@u.conj().T
def free_observables(e1,u1,e2,u2):
    C1=np.array([2*invq(e1,u1,x) for x in lev])
    C2=np.array([2*invq(e2,u2,x) for x in (18.,16.)])
    n=len(e1);ids=np.arange(n)
    ca=[]
    for lag in (0,1,2):
        ix=(ids+lag)%n
        ca.append(np.einsum('sij,it,jt,st->t',Gram,C1[:,ix,ids],C1[:,ix,ids],C2[:,ix,ids].conj()).real.mean())
    return np.r_[ca,4*C2[0].trace().real/n,4*C2[1].trace().real/n]

def reweight(m,A,width,ns,seed):
    N=int(m['N']);k=float(m['k']);t=float(m['t']);e0=eflat(N,t)
    rg=np.random.default_rng(seed);a=A.reshape(-1,A.shape[-1]);ix=rg.choice(len(a),size=ns,replace=False)
    samples=[];rows=[];err=[]
    for j in ix:
        w=a[j,3:];aa,uu,et,L=soft_fields(m,w,rg)
        q1,e1,u1,ld1=mag(aa,uu,et,width,1,k,t);q2,e2,u2,ld2=mag(aa,uu,et,width,2,k,t)
        lead=np.log(width*width*N*L)+(N-1)*np.log(8*t)
        lnull=-47*(ld1-lead)-2*(ld2-lead-np.log(4))
        lsp=-(logdet_positive(e1,zt)-logdet_positive(e0,zt)+logdet_positive(e2,yp)-logdet_positive(e0,yp))
        lact=-(logdet_positive(e1,la)-logdet_positive(e0,la))
        # proposal density proportional to soft exact joint-zero local
        # chart integrand. All these samples are well inside chart.
        maxangle=max(np.max(abs(width*aa)),abs(width*et))
        assert maxangle<pi/2
        fl=np.mean(np.sin(width*(np.roll(aa,-1,axis=0)-aa))**2)/width**2
        row=np.r_[lnull,lsp,lact,fl,free_observables(e1,u1,e2,u2),maxangle]
        rows.append(row);samples.append((q1,e1,u1,q2,e2,u2,lnull+lsp,fl))
        err.append((np.exp(ld1-lead)-1,np.exp(ld2-lead-np.log(4))-1))
    rows=np.array(rows);err=np.array(err);lw=rows[:,:3].sum(1);wt=np.exp(lw-lw.max());wt/=wt.sum()
    print('joint chart conditional finite radius N,width,n',N,width,ns,'seed',seed,
          'stable det rel error mean/range',err.mean(0).tolist(),np.min(err,axis=0).tolist(),np.max(err,axis=0).tolist(),
          'log reweight mean/range',lw.mean(),lw.min(),lw.max(),'ESS',1/(wt@wt),'max angle',rows[:,-1].max(),flush=True)
    ave=wt@rows
    print('  exact finite-width chart free F2/d2,Avar,C1/C0,C2/C0,Y3,Y5,share',ave[3],ave[4],ave[5]/ave[4],ave[6]/ave[4],ave[7],ave[8],ave[8]/(ave[7]+ave[8]),flush=True)
    print('  relative finite-width log normalizer chart (soft ref)',lw.max()+np.log(np.exp(lw-lw.max()).mean()),'NOT absolute full Z',flush=True)
    return samples

def flat_source(N,t,g2,seed,steps):
    rg=np.random.default_rng(seed);ef=eflat(N,t)
    freq=np.sqrt(ef[:,None]+la[None,:]);inv=np.array([1/(ef+18),1/(ef+16)]).T
    # independent complex gaussian real/imag unit variances in white
    # coordinates. Literal W, no target. g² is integration variable.
    def zmap(x):return np.fft.ifft(x/freq,axis=0,norm='ortho')
    def pot(x,gradient=True):
        z=zmap(x);f=z@M0.T;h=(f*f)@U
        H=np.fft.fft(h,axis=0,norm='ortho')
        Gh=np.fft.ifft(H*np.repeat(inv,4,axis=1),axis=0,norm='ortho')
        W0=.25*np.sum(abs(h)**2)-.5*np.vdot(h,Gh).real
        a=.5*np.vdot(x,x).real+g2*W0
        if not gradient:return W0,z,h,Gh
        gz=2*(f.conj()*((.5*h-Gh)@U.T))@M0
        grad=x+g2*np.fft.fft(gz,axis=0,norm='ortho')/freq
        return a,grad
    x=rg.normal(size=(N,len(la)))+1j*rg.normal(size=(N,len(la)))
    a,gr=pot(x);dx=rg.normal(size=x.shape)+1j*rg.normal(size=x.shape)
    fd=(pot(x+1e-6*dx)[0]-pot(x-1e-6*dx)[0])/2e-6
    assert abs(fd-np.vdot(dx,gr).real)/max(1,abs(fd))<1e-6
    acc=0;ws=[];rec=[]
    for j in range(steps):
        p=rg.normal(size=x.shape)+1j*rg.normal(size=x.shape);px=p.copy();y=x.copy()
        # numerical HMC parameters fixed before outcome; Metropolis exact correction.
        hh=.045;nl=rg.integers(12,25);px-=hh*gr/2
        for i in range(nl):
            y+=hh*px;b,gp=pot(y);px-=hh*gp*(.5 if i==nl-1 else 1.)
        dl=(a+.5*np.vdot(p,p).real)-(b+.5*np.vdot(px,px).real)
        if np.log(rg.random())<dl:x=y;a=b;gr=gp;acc+=1
        if j>=steps//4 and j%4==0:
            W0,z,h,Gh=pot(x,False);ws.append(W0);rec.append((z,h,Gh,W0))
    W=np.array(ws);nb=len(W)//20;bs=W[:20*nb].reshape(nb,20).mean(1)
    print('flat active HMC N,g2,seed',N,g2,seed,'accept',acc/steps,'W mean,blockSE',W.mean(),bs.std(ddof=1)/np.sqrt(nb),
          'samples',len(W),'W half',W[:len(W)//2].mean(),W[len(W)//2:].mean(),flush=True)
    return rec,W.mean(),bs.std(ddof=1)/np.sqrt(nb)

gx,gw=roots_legendre(16)
def sign_cross(mu,va,mu2,va2,cov):
    r=np.clip(cov/np.sqrt(va*va2),-.999999,.999999)
    a=-mu/np.sqrt(va);b=-mu2/np.sqrt(va2);rr=r[:,None]*(gx+1)/2
    f=np.exp(-(a[:,None]**2-2*rr*a[:,None]*b[:,None]+b[:,None]**2)/(2*(1-rr*rr)))/(2*pi*np.sqrt(1-rr*rr))
    cdf=ndtr(a)*ndtr(b)+r*(f@gw)/2
    return np.mean(ndtr(a)+ndtr(b)-2*cdf)

def conditional(g2,h,Gs,Gh):
    N=len(h);ids=np.arange(N);mu=np.sqrt(g2)*np.sum(Gh.conj()*h,axis=1).imag
    Y=[];var=np.zeros(N);covs=[]
    for s0 in (0,1):
        hs=h[:,4*s0:4*s0+4];gs=Gs[s0];ys=Gh[:,4*s0:4*s0+4]
        Y.append((8*gs.trace().real+g2*np.sum(abs(ys)**2))/N)
        var+=gs.diagonal().real*np.sum(abs(hs)**2,axis=1)
    out=[np.mean(var+mu*mu)]
    for lag in (1,2):
        j=(ids+lag)%N;co=np.zeros(N)
        for s0 in (0,1):
            hs=h[:,4*s0:4*s0+4];gs=Gs[s0]
            co+=np.real(gs[j,ids]*np.sum(hs[j].conj()*hs[ids],axis=1))
        out.append(np.mean(co+mu[j]*mu))
        covs.append(sign_cross(mu,var,mu[j],var[j],co))
    return np.r_[out,Y,covs,mu.mean()]

def joint_active(m,S,rec,g2,seed):
    N=int(m['N']);t=float(m['t']);rg=np.random.default_rng(seed);idx=rg.permutation(len(rec))
    n=min(len(S),len(rec));rows=[];lw=[]
    for j,k in enumerate(idx[:n]):
        q1,e1,u1,q2,e2,u2,lr,fl=S[j];z,h,Gh0,W0=rec[k]
        Gs=[invq(e2,u2,l) for l in (18.,16.)]
        Gh=np.column_stack([Gs[0]@h[:,:4],Gs[1]@h[:,4:]])
        W=.25*np.sum(abs(h)**2)-.5*np.vdot(h,Gh).real
        Q0z=8*t*(2*z-np.roll(z,1,axis=0)-np.roll(z,-1,axis=0))
        dz=.5*np.vdot(z,q1@z-Q0z).real
        lw.append(lr-dz-g2*(W-W0))
        rows.append(np.r_[fl,conditional(g2,h,Gs,Gh)])
    lw=np.array(lw);ww=np.exp(lw-lw.max());ww/=ww.sum();out=ww@np.array(rows)
    print('finite chart literal active reweight N,g²,n',N,g2,n,'log ratio range',lw.min(),lw.max(),'ESS',1/(ww@ww),
          'F2/d²,Avar,C1/C0,C2/C0,Y3,Y5,Y5share,signcross1/2,mean A',
          out[0],out[1],out[2]/out[1],out[3]/out[1],out[4],out[5],out[5]/(out[4]+out[5]),out[6:8].tolist(),out[8],flush=True)
    print('  split groups',[(np.mean(np.array(rows)[i::4,4:6],axis=0)).tolist() for i in range(4)],flush=True)
    return out

if __name__=='__main__':
    root=sys.argv[2];m=dict(np.load(Path(root)/'matrices.npz'));N=int(m['N']);A=chain_diagnostics(root)
    S=reweight(m,A,d,512,9122+N)
    # Larger radius sensitivity as diagnostic, not model selection.
    reweight(m,A,2*d,256,9122+N)
    for g2 in (0.,1.):
        rec,W,se=flat_source(N,float(m['t']),g2,7331+N,2400)
        joint_active(m,S,rec,g2,9931+N)
    print('periodic 49-null joint active chart completed',flush=True)

```

## entropy_periodic_metric_response.py

```python
#!/usr/bin/env python3
"""Exact shape virial and normalized log-metric response from soft
49-null reference. Includes independent finite reweight derivative."""
from entropy_periodic_joint_soft import *
import glob

def beta_data(m,w,k,t):
    N=int(m['N']);C=np.einsum('tiv,mv->mti',m['C'],w);V=np.einsum('tsv,mv->mts',m['V'],w)
    L=C@bits.T+V;L-=L.mean(2,keepdims=True)
    # C0-fixed x* minimizes both terms, since B^TB=2I
    x=-(k*C.sum(1)+t*np.einsum('mts,si->mi',L,bits-.5))/(N*(k+2*t))
    C=C+x[:,None,:];L=L+x[:,None,:]@(bits-.5).T
    K=np.sum(C*C,axis=(1,2));T=np.sum(L*L,axis=(1,2))
    return k*K+t*T,k*K,t*T

def metrics(root):
    m=dict(np.load(Path(root)/'matrices.npz'));N=int(m['N']);k=float(m['k']);t=float(m['t'])
    a=chain_diagnostics(root);f=a[:,:,1].ravel();w=a[:,:,3:].reshape(-1,int(m['M']))
    be,aK,aT=beta_data(m,w,k,t)
    assert np.max(abs(be-a[:,:,2].ravel()))<1e-8
    R=w@m['R'].T
    vir=(abs(R)/(1-abs(R))).sum(1)
    v=vir.reshape(len(a),-1);num=v.shape[1]//80;bs=v[:,:num*80].reshape(len(a),num,80).mean(2);se=bs.std(1,ddof=1)/np.sqrt(num)
    print('radial virial exact target',int(m['M'])-94,'chains',v.mean(1).tolist(),'block SE',se.tolist(),flush=True)
    K=aK/be;T=aT/be;assert np.max(abs(K+T-1))<1e-10
    # derivative of log soft partition leading coefficient with all
    # positive spectators/free active determinants included.
    fl=eflat(N,t);l=np.r_[zp,yp];activeT=-np.sum(fl[:,None]/(fl[:,None]+l[None,:]))
    dK=-1.5*k/(k+2*t)-47*K.mean()
    dT=-49*(N-1)-.5-3*t/(k+2*t)-47*T.mean()+activeT
    cK=-47*np.mean((f-f.mean())*(K-K.mean()));cT=-47*np.mean((f-f.mean())*(T-T.mean()))
    print('shape metric fractions k,t',K.mean(),T.mean(),'shape only derivatives',-47*K.mean(),-47*T.mean(),
          'full free logZ coefficient derivatives k,t',dK,dT,'active temporal determinant',activeT,
          'flux metric derivatives k,t',cK,cT,'sum',cK+cT,flush=True)
    # Independently recompute perturbed beta and partition-shape
    # ratios; finite difference tends to covariance identity.
    for eps in (.01,.002):
        vals=[];F=[]
        for s in (-1,1):
            k1=k*np.exp(s*eps);b1,*_=beta_data(m,w,k1,t)
            ww=np.exp(-47*np.log(b1/be));vals.append(np.log(ww.mean())-1.5*np.log((k1+2*t)/(k+2*t)))
            F.append(np.dot(ww,f)/ww.sum())
        print('metric logk finite difference',eps,'log coefficient',(vals[1]-vals[0])/(2*eps),'flux',(F[1]-F[0])/(2*eps),
              'residuals',(vals[1]-vals[0])/(2*eps)-dK,(F[1]-F[0])/(2*eps)-cK,flush=True)

if __name__=='__main__':
    for root in sys.argv[2:]:metrics(root)
    print('metric response and radial virial replay complete',flush=True)

```

## entropy_spatial_torus_rank.py

```python
#!/usr/bin/env python3
"""Native v61 square + 24 oriented triangle relations on periodic
shear graph. Exact modular ranks, real upper bound by grad + torons.
H^1 reduction yields compact flat T^4, no horizon identification."""
import numpy as np
from itertools import product,combinations
from fractions import Fraction

bits=list(product((0,1),repeat=3))
def graph(L):
    sites=list(product(*(range(n) for n in L)));idx={x:i for i,x in enumerate(sites)}
    V=len(sites);E=11*V;pairs=[tuple([0]+[int(j==i) for j in range(3)]) for i in range(3)]
    steps=pairs+[tuple([1]+list(s)) for s in bits]
    def add(x,y):return tuple((a+b)%l for a,b,l in zip(x,y,L))
    def edge(x,k):return idx[x]*11+k
    inc=np.zeros((V,E),int);tor=np.zeros((E,4),int)
    for x in sites:
        for k,st in enumerate(steps):
            e=edge(x,k);y=add(x,st);inc[idx[x],e]-=1;inc[idx[y],e]+=1;tor[e]=st
    rows=[]
    def row(terms):
        a=np.zeros(E,int)
        for x,k,s in terms:a[edge(x,k)]+=s
        rows.append(a)
    for x in sites:
        for i,j in combinations(range(3),2):
            row([(x,i,1),(add(x,pairs[i]),j,1),(add(x,pairs[j]),i,-1),(x,j,-1)])
        for i in range(3):
            for s in bits:
                if s[i]:continue
                sp=list(s);sp[i]=1;sp=tuple(sp);km=3+bits.index(s);kp=3+bits.index(sp)
                # bottom x→x+e_i→x+future(sp); top x→future(s)→future(sp)
                row([(x,i,1),(add(x,pairs[i]),km,1),(x,kp,-1)])
                row([(x,km,1),(add(x,steps[km]),i,1),(x,kp,-1)])
    F=np.array(rows);assert len(F)==27*V and not np.any(inc@F.T) and not np.any(F@tor)
    return inc,F,tor

def rankmod(A,p=1009):
    B=A.astype(np.int64)%p;m,n=B.shape;r=0
    for j in range(n):
        k=np.flatnonzero(B[r:,j])
        if not len(k):continue
        k=k[0]+r
        if k!=r:B[[r,k]]=B[[k,r]]
        B[r,j:]=(B[r,j:]*pow(int(B[r,j]),-1,p))%p
        rows=np.flatnonzero(B[r+1:,j])+r+1
        if len(rows):B[rows,j:]=(B[rows,j:]-B[rows,j,None]*B[r,None,j:])%p
        r+=1
        if r==m:break
    return r

if __name__=='__main__':
    for L in ((10,1,1,1),(4,2,1,1),(3,2,2,1),(2,2,2,2),(3,2,2,2),(3,3,2,1)):
        I,F,T=graph(L);V,E=I.shape;D=E-V+1;rf=rankmod(F);ri=rankmod(I)
        assert ri==V-1 and rf==D-4
        # prove gradients and torons independent: 4 straight cycles
        # sum on edges of each direction = length_i, gauge exact zero.
        assert rankmod(np.column_stack((I.T,T)))==V-1+4
        print('periodic extent',L,'vertices edges faces',V,E,len(F),'rank grad/curl',ri,rf,'cycle D,b1',D,D-rf,
              'one-cell formula exponent general',D-98,'integrability',D>98,flush=True)
    print('4D torus boundary rank replay complete',flush=True)

```

## entropy_periodic_global_toron.py

```python
#!/usr/bin/env python3
"""Finite-d free all49-null importance sampler with near-exact
periodized 4D Student proposal plus all charge2 root charts and uniform.
Rare complement checks are numerical, not interval bounds."""
from entropy_periodic_joint_soft import *
from scipy.special import gammaln,logsumexp
from itertools import product

def wrap(a):return (a+pi)%(2*pi)-pi
images=2*pi*np.array(list(product((-1,0,1),repeat=4)))
def wc_log(x,s):
    r=np.exp(-s);om=-np.expm1(-s)
    return np.log(-np.expm1(-2*s))-np.log(2*pi)-np.log(om*om+4*r*np.sin(x/2)**2)
def wcdraw(rg,s):return 2*np.arctan(np.tanh(s/2)*np.tan(pi*(rg.random(4)-.5)))

def run(root,seed,n):
    m=dict(np.load(Path(root)/'matrices.npz'));N=int(m['N']);k=float(m['k']);t=float(m['t'])
    assert N%2==0
    A=np.concatenate([np.loadtxt(f) for f in sorted(Path(root).glob('chain_*.txt'))])
    rg=np.random.default_rng(seed);ix=rg.integers(len(A),size=n);e0=eflat(N,t)
    alpha=N*(k+2*t);hh=8*t/N;scale=np.sqrt(np.r_[np.repeat(alpha,3),hh]);coef=np.array([.65,.30,.05])
    rows=[];logs=[];classes=[];imfrac=[]
    for ix0 in ix:
        w=A[ix0,3:];be=w@m['B']@w;x0=-m['L']@w
        c=np.einsum('tiv,v->ti',m['C'],w);v=np.einsum('tsv,v->ts',m['V'],w)
        center=d*np.r_[x0,0.];typ=rg.choice(3,p=coef)
        scales=np.array([1.,10.,100.])[:,None]*(d*np.sqrt(be)/scale)[None,:]
        if typ==0:
            z=rg.normal(size=4)*np.sqrt(be/(2*rg.gamma(47.)));ang=wrap(center+d*z/scale)
        elif typ==1:
            ang=wrap(center+pi*rg.integers(0,2,4)+wcdraw(rg,scales[rg.integers(3)]))
        else:ang=rg.uniform(-pi,pi,size=4)
        D=wrap(ang-center);L=be+np.sum(((D+images)*scale/d)**2,axis=1)
        logc=gammaln(49)-gammaln(47)-2*np.log(pi)+np.log(scale).sum()+47*np.log(be)-4*np.log(d)
        ll=logc-49*np.log(L);lp=logsumexp(ll);imfrac.append(1-np.exp(ll.max()-lp))
        # 81 nearest images; further tail O(|j|^-98). Main core
        # dominates by vast margins; truncate only numerical proposal
        # evaluation. Cauchy mixture gives independent complete support.
        lwc=[]
        for s in scales:
            lwc.append(np.sum(np.logaddexp(wc_log(D,s),wc_log(D-pi,s))-np.log(2)))
        lwc=logsumexp(lwc)-np.log(3)
        lprop=logsumexp([np.log(coef[0])+lp,np.log(coef[1])+lwc,np.log(coef[2])-4*np.log(2*pi)])
        a=ang[:3]/d+c;u=a@bits.T+v;eta=ang[3]/d-u.mean(1).sum()
        _,e1,u1,ld1=mag(a,u,eta,d,1,k,t);_,e2,u2,ld2=mag(a,u,eta,d,2,k,t)
        lI=-49*(np.log(d*d*N)+(N-1)*np.log(8*t))-2*np.log(4)-logc
        # -logc already includes -47 log beta + 4 log d and factors.
        lweights=-47*ld1-2*ld2-lI-lprop
        lweights-=logdet_positive(e1,zp)-logdet_positive(e0,zp)+logdet_positive(e2,yp)-logdet_positive(e0,yp)
        logs.append(lweights);classes.append((typ,np.max(abs(D))>0.05,tuple((abs(wrap(ang-center))>pi/2).astype(int))))
        rows.append(free_observables(e1,u1,e2,u2))
    logs=np.array(logs);w=np.exp(logs-logs.max());p=w/w.sum()
    f=np.array(rows);v=p@f
    outside=np.array([x[1] for x in classes]);typ=np.array([x[0] for x in classes])
    print('global mixed toron proposal N,seed,n',N,seed,n,'ESS',1/(p@p),'log normalization relative soft',logs.max()+np.log(w.mean()),
          'logweight min/max',logs.min(),logs.max(),'outside .05 count',sum(outside),
          'outside observed normalized mass',p[outside].sum(),'max outside individual log weight',logs[outside].max(),
          'corner coverage',len(set(x[2] for x in classes)),'largest nearest-image fraction correction',max(imfrac),flush=True)
    print('  component counts/masses',[(sum(typ==i),p[typ==i].sum()) for i in range(3)],
          'A var, C1/C0,C2/C0,Ys',v[0],v[1]/v[0],v[2]/v[0],v[3:].tolist(),flush=True)

if __name__=='__main__':
    for root in sys.argv[2:]:
        for seed in (7221,7222):run(root,seed,2048)
    print('global finite-d mixture check completed',flush=True)

```

## entropy_periodic_renyi.py

```python
#!/usr/bin/env python3
"""Same compact periodic measure: radius dependence of normalized
positive-even-power quantum Renyi entropy vs reversible Doob entropy.
Finite-d paired reweight on joint chart, leading exact from theorem."""
from entropy_periodic_joint_soft import *

def corrections(root,seed,n):
    m=dict(np.load(Path(root)/'matrices.npz'));N=int(m['N']);k=float(m['k']);t=float(m['t'])
    A=np.concatenate([np.loadtxt(f) for f in sorted(Path(root).glob('chain_*.txt'))])
    rg=np.random.default_rng(seed);ix=rg.choice(len(A),size=n,replace=False);e0=eflat(N,t)
    ans=[]
    radii=np.array([d/2,d,2*d,4*d])
    for j in ix:
        w=A[j,3:];a,u,eta,L=soft_fields(m,w,rg);rs=[]
        for width in radii:
            Q1,e1,u1,ld1=mag(a,u,eta,width,1,k,t);Q2,e2,u2,ld2=mag(a,u,eta,width,2,k,t)
            lead=np.log(width*width*N*L)+(N-1)*np.log(8*t)
            lw=-47*(ld1-lead)-2*(ld2-lead-np.log(4))
            lw-=logdet_positive(e1,zp)-logdet_positive(e0,zp)+logdet_positive(e2,yp)-logdet_positive(e0,yp)
            rs.append(lw)
        ans.append(rs)
    A=np.array(ans);l=np.log(np.exp(A).mean(0))
    print('paired free log-radius corrections N,seed,n',N,seed,n,l.tolist(),
          'correction/d²', (l/radii**2).tolist(),flush=True)
    return l
if __name__=='__main__':
    # Positive density rho=T^12/Tr T^12; use Z24 to get purity.
    for seed in (4701,4702):
        a=corrections(sys.argv[2],seed,512);b=corrections(sys.argv[3],seed+1,512)
        delta=2*a-b
        for j in (0,1,2):
            ds=-97*np.log(2)+delta[j+1]-delta[j]
            print('Renyi2 S(2d)-S(d) joint chart, interval marker',j,'delta',ds,
                  'leading exact',-97*np.log(2),'correction',delta[j+1]-delta[j],
                  'slope',ds/np.log(2),flush=True)
    # Interaction contribution to same Renyi relative to free, leading
    # radius power cancels. Integrate d/ds log Z_s=-<W>_s with s=g².
    # Simpson coarse vs fine is a diagnostic, not certified quadrature.
    for seed in (8411,8412):
        ans=[]
        for N in (12,24):
            w=[];se=[]
            for g2 in np.linspace(0,1,9):
                _,aa,bb=flat_source(N,1/8,g2,seed+N,1200);w.append(aa);se.append(bb)
            w=np.array(w);se=np.array(se);v=-simpson(w,x=np.linspace(0,1,9));co=-simpson(w[::2],x=np.linspace(0,1,5))
            coeff=np.array([1,4,2,4,2,4,2,4,1])/24
            er=np.sqrt(np.sum((coeff*se)**2))
            print('interaction log ratio N,seed',N,seed,'fine',v,'coarse',co,'MC SE independent markers',er,'per slab',v/N,flush=True)
            ans.append((v,er,co))
        print('interaction Renyi2 shift leading small radius',seed,2*ans[0][0]-ans[1][0],
              'rough MC SE',np.sqrt(4*ans[0][1]**2+ans[1][1]**2),
              'coarse shift',2*ans[0][2]-ans[1][2],flush=True)
    print('Renyi radius and literal interaction comparison complete',flush=True)

```

## entropy_periodic_free_W.py

```python
#!/usr/bin/env python3
"""Exact full free active portal moment at g=0; compare thermodynamic
integration initial derivative to independent FFT Wick and direct covariance."""
from entropy_periodic_joint_soft import *

for N in (10,12,24,48):
    t=1/8;ef=eflat(N,t)
    C=2*np.fft.ifft(1/(ef[:,None]+lev[None,:]),axis=0).real
    G=np.fft.ifft(1/(ef[:,None]+np.array([18.,16.])[None,:]),axis=0).real
    hh=2*np.einsum('sij,ki,kj->ks',Gram,C,C)
    W=N*(.25*hh[0].sum()-.5*np.sum(G*hh))
    # direct spatial eigenspace matrix contraction independent of Gram formula
    K=np.array([np.einsum('i,ifg->fg',C[j],BB) for j in range(N)])
    # source vector covariance: 2 P_s Hadamard-square contractions.
    direct=2*np.array([[np.sum(P*Z*Z) for P in (P3,P5)] for Z in K])
    assert np.max(abs(direct-hh))<1e-9
    print('free exact W mean used in logZ derivative',N,W,'per slab',W/N,
          'direct quartic',N*.25*hh[0].sum(),'virtual response',N*.5*np.sum(G*hh),
          'Gram independent residual',np.max(abs(direct-hh)),flush=True)
print('full free W derivative check complete')

```

## entropy_dec_neutral_spectrum.py

```python
#!/usr/bin/env python3
"""T1: neutral one-cell DEC transfer at pinned toron; full geometric
source, all spectators. Compact finite-width neutral negative form
test. This is J1's explicit DEC extension, not native physical time.
"""
from entropy_compact_trace import *
from scipy.integrate import quad
from scipy.special import iv as bessel_iv, roots_legendre
from scipy.stats import qmc
from scipy.special import ndtri, gammaln
from itertools import product

ks=3/4;kt=1/8;d=.0005609749687209334
bits=np.array(list(product((0,1),repeat=3)),int)
edges=[(i,j,int(np.argmax(bits[j]-bits[i]))) for i in range(8) for j in range(8)
       if (bits[j]-bits[i]).sum()==1 and np.all(bits[j]>=bits[i])]
assert len(edges)==12
DE=np.zeros((12,8));axis=[]
for k,(i,j,c) in enumerate(edges):DE[k,i]=-1;DE[k,j]=1;axis.append(c)
axis=np.array(axis);tree=[]
for j in range(1,8):
    i=next(i for i in range(3) if bits[j,i])
    par=np.where(np.all(bits==bits[j]-np.eye(3,dtype=int)[i],axis=1))[0][0]
    tree.append((par,j,i,edges.index((par,j,i))))
rt=[edges.index((0,np.where(np.all(bits==e,axis=1))[0][0],i)) for i,e in enumerate(np.eye(3,dtype=int))]
assert len(set(rt))==3
rs=np.array([e[-1] for e in tree])
nonbot=np.setdiff1d(np.arange(12),rs);nontop=np.setdiff1d(np.arange(12),rt)
assert len(nonbot)+len(nontop)==14
def tent_sample(x):return np.where(x<.5,np.sqrt(2*x)-1,1-np.sqrt(2*(1-x)))
def radial(b,m,R0):
    # R_m(b)=int r dr int r' dr' I_m(b r r') with cut R0.
    # Positive terms; for our b<=1, R0<=2, 36 terms suffice numerically.
    k=np.arange(36);ell=2*k+m
    pref=np.exp(-gammaln(k+1)-gammaln(k+m+1)-2*np.log(ell+2))
    return R0**4*np.sum(pref[None,:]*(b[:,None]*R0**2/2)**ell,axis=1)

def form_sample(a0,seed,pow2=17):
    # Draw a in chart |a-a0|_inf<d and 10 independent tent residuals.
    # Integrate remaining 14 tent factors exactly by importance weights.
    rng=qmc.Sobol(13,scramble=True,seed=seed);x=rng.random_base2(pow2)
    a=a0+d*(2*x[:,:3]-1);r=tent_sample(x[:,3:]);u=np.zeros((len(x),8))
    for k,(i,j,c,l) in enumerate(tree):u[:,j]=u[:,i]+a[:,c]+d*r[:,k]
    du=u@DE.T;ap=du[:,rt]-d*r[:,7:]
    rb=(du-a[:,axis])/d;rp=(du-ap[:,axis])/d
    assert np.max(abs(rb[:,rs]-r[:,:7]))<1e-10 and np.max(abs(rp[:,rt]-r[:,7:]))<1e-10
    w=np.prod(np.maximum(0,1-abs(rb[:,nonbot])),axis=1)*np.prod(np.maximum(0,1-abs(rp[:,nontop])),axis=1)
    w*=np.max(abs(ap-a0),axis=1)<d
    good=w>0;w=w[good];u=u[good]
    S1=np.exp(1j*u).sum(1);S2=np.exp(2j*u).sum(1)
    phase=(S1**2*S2.conj()).real/np.maximum(abs(S1)**2*abs(S2),1e-100)
    b1=kt*abs(S1);b2=kt*abs(S2)
    print('finite tent chart',a0.tolist(),'seed',seed,'nonzero nodes',good.sum(),'reference weight mean',w.sum()/len(x),
          'phase min/max',phase.min(),phase.max(),flush=True)
    if abs(a0[0]-2*pi/3)<1e-8:assert phase.max()<-.9
    else:assert phase.min()>.9
    # Full 190 charge-one, 64 charge-two coordinates, boundary
    # multiplier cancelled by compact-supported test; unchanged norm.
    for rad in (.5,1.,2.):
        l1=radial(b1,0,rad);l2=radial(b2,0,rad);lw=190*np.log(l1)+64*np.log(l2)
        w0=w*np.exp(lw-lw.max());z=w0.sum()
        ratio=radial(b1,2,rad)/l1*radial(b2,1,rad)/l2*phase
        print('  radius',rad,'neutral harmonic quadratic form ratio',np.dot(w0,ratio)/z,
              'node ratio min/max',ratio.min(),ratio.max(),'ESS weight only',z*z/np.dot(w0,w0),flush=True)

def blocks():
    kv,ev=eigh(KN[np.ix_(iv,iv)]);V0=Fz@ev
    a=[];b=[];i=0
    while i<len(kv):
        j=i+1
        while j<len(kv) and abs(kv[j]-kv[i])<1e-9:j+=1
        M0=V0[:,i:j]@V0[:,i:j].T
        if np.linalg.norm(M0)>1e-8:a.append(kv[i]);b.append(M0)
        i=j
    a=np.array(a);b=np.array(b);Gram=np.einsum('sfg,ifg,jfg->sij',np.array([P3,P5]),b,b)
    assert Gram.min()>-1e-10 and np.max(abs(b.sum(0)-Fz@Fz.T))<1e-10
    return a,b,np.maximum(Gram,0.)
lev,BB,Gram=blocks()
def toron(a,charge):
    v=4*ks*np.sum(np.sin(charge*a/2)**2)
    # remove common gauge phase; exact static u_s=s.a
    b=8*kt*np.prod(np.cos(charge*a/2))
    return v,b
def frequencies(a,lam,q,dec=True):
    v,b=toron(a,q)
    W=lam+v
    if dec:
        A=8*kt+W/2
        e=np.arccosh(A/abs(b));w=np.sqrt(A*A-b*b)
        return e,w,np.sign(b)
    return np.sqrt(W),np.sqrt(W),1.
def neutral_trace(es,qs,n):
    t=np.exp(-n*es);om=-np.expm1(-n*es);acc=4*t/om**2
    v=.5*np.dot(acc,qs**2)
    # scale the narrow peak; charge-2 seam included, quadrature comparison.
    ep=[0.,min(pi,1/np.sqrt(max(v,1e-10)))]
    while ep[-1]<pi:ep.append(min(pi,2*ep[-1]))
    def fn(x):
        f=np.exp(-np.log1p(acc*np.sin(qs*x/2)**2).sum())
        z=t*np.exp(1j*qs*x);occ=z/(1-z)
        return np.r_[f,f*(2*np.dot(es,occ.real))]
    from scipy.integrate import quad_vec
    val=sum((quad_vec(fn,lo,hi,epsabs=2e-13,epsrel=1e-11)[0] for lo,hi in zip(ep[:-1],ep[1:])),start=np.zeros(2))/pi
    logZ=-2*np.log(om).sum()+np.log(val[0]);energy=val[1]/val[0]
    return val[0],logZ,energy,logZ+n*energy

def spectral(a,mode,dec=True):
    # J1 uses full D^2+C; actual NOV7 geom_energy omitted exact edge
    # stiffness. Keep both full traces separate, source vertex same.
    Kgeom=KH if mode=='J1' else KN
    lz=np.maximum(np.linalg.eigvalsh(Kgeom),0.);ly=np.maximum(np.linalg.eigvalsh(H),0.)
    e_z,w_z,sg1=frequencies(a,lz,1,dec);e_y,w_y,sg2=frequencies(a,ly,2,dec)
    ea,wa,_=frequencies(a,lev,1,dec);eb,wb,_=frequencies(a,np.array([18.,16.]),2,dec)
    eps=ea[None,:,None]+ea[None,None,:]+eb[:,None,None]
    # For A=Im(y†h), proper complex Wick, E A²=sum Gram/(w_i w_j w_s).
    W=Gram/(wb[:,None,None]*wa[None,:,None]*wa[None,None,:])
    Var=W.sum();m=sg1**2*sg2
    print('pinned toron',a.tolist(),mode,'DEC' if dec else 'canonical',
          'signs',sg1,sg2,'min e',min(e_z),min(e_y),'source variance',Var,
          'ground source norm by hidden',W.sum((1,2)).tolist(),
          'mean gap',np.sum(W*eps)/Var,'gap2',np.sum(W*eps**2)/Var,flush=True)
    print('  Euclidean C(l)/C0',[(l,float(np.sum(W*np.exp(-l*eps))/Var*m**l)) for l in (0,1,2,3,4)],flush=True)
    print('  positive |T| or canonical real-time C(t)/C0',[(t,float(np.sum(W*np.cos(t*eps))/Var)) for t in (.125,.25,.5,1.,2.,4.)],flush=True)
    es=np.r_[e_z,e_y];qs=np.r_[np.ones(len(e_z)),2*np.ones(len(e_y))]
    for n in (2,4,8,24):
        print('  neutral vacuum-sub trace n,P0,logZ,E,S',n,*neutral_trace(es,qs,n),flush=True)
    return (ea,wa,eb,wb,m,Var,eps,W)

def crossing(a,dec,seed,pow2=16):
    # Full source active geometry, conditional free ground two-time
    # Gaussian. Integrate history exactly via sign of a bivariate Gaussian.
    kv,ev=eigh(KN[np.ix_(iv,iv)]);M=Fz@ev;take=np.linalg.norm(M,axis=0)>1e-9
    kv=kv[take];M=M[:,take]
    ea,wa,sg1=frequencies(a,kv,1,dec);eb,wb,sg2=frequencies(a,np.array([18.,16.]),2,dec)
    P=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]])
    assert np.max(abs(P@P.T-Ph))<1e-10
    r=len(kv);sq=qmc.Sobol(4*r,scramble=True,seed=seed)
    G=ndtri(sq.random_base2(pow2)).reshape(-1,4,r)
    z0=(G[:,0]+1j*G[:,1])/np.sqrt(2*wa)
    innov=(G[:,2]+1j*G[:,3])/np.sqrt(2*wa)
    h0=(z0@M.T)**2@P
    vy=np.repeat(1/wb,4)
    v0=np.sum(abs(h0)**2*vy,axis=1)
    for lag in (1,2,3):
        corrz=sg1**lag*np.exp(-lag*ea);corry=sg2**lag*np.repeat(np.exp(-lag*eb),4)
        z1=z0*corrz+innov*np.sqrt(1-corrz**2);h1=(z1@M.T)**2@P
        v1=np.sum(abs(h1)**2*vy,axis=1)
        cov=np.sum((h0.conj()*h1).real*vy*corry,axis=1)
        rr=np.clip(cov/np.sqrt(v0*v1),-1.,1.)
        p=np.mean(np.arccos(rr)/pi)
        # independent Wick estimate should match spectral prediction.
        print('  equilibrium sign crossing',a.tolist(),'DEC',dec,'seed',seed,'lag',lag,
              'Pcross',p,'rate/slab',p/lag,'conditional range',rr.min(),rr.max(),
              'sample mean A²',v0.mean()/2,'sample normalized lag corr',cov.mean()/v0.mean(),flush=True)

if __name__=='__main__':
    # Exact nonpositivity certificate using elementary rational bounds.
    # |delta S1| <=24 d <.024, |delta S2| <=48 d <.048.
    er=.024*(8+.024)*(4+.048)+16*.048
    phase_upper=(-64+er)/((4+.024)**2*(4+.048))
    assert phase_upper<-.9
    bmin=(4-.048)*kt;bmax=(4+.048)*kt
    lo2=4*(bmin/2)**2/(2*16*np.exp(bmax));lo1=4*(bmin/2)/(9*np.exp(bmax))
    print('analytic phase upper',phase_upper,'r=1 negative form ratio upper',-.9*lo2*lo1,flush=True)
    for a0 in (np.array([2*pi/3,0.,0.]),np.array([pi/3,0.,0.])):
        for seed in (171,172):form_sample(a0,seed)
        for dec in (True,False):
            for mode in ('J1','NOV7'):spectral(a0,mode,dec)
            for seed in (213,214):crossing(a0,dec,seed)
    print('T1 fixed-toron and full compact neutral form checks complete',flush=True)

```

## entropy_compact_trace.py

```python
#!/usr/bin/env python3
"""Finite-step compact temporal transport on actual NOV7 190+64.
New gauge extension; no physical clock, plaquette coefficient or target.
Run with pinned nov7.py as argv[1]."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_native_null_clock.py').read_text().split('# Exact Laguerre')[0])
from itertools import combinations
from scipy.linalg import block_diag,eigh
from scipy.special import i0e,i1e
from collections import Counter
from math import ceil

rows=[];types=[]
for name,h in g.items():
    o,v,e,f=map(h.get,('offset','V','E','F'))
    for offset,block,typ in ((o,h['b1'].T,'vertex'),(o+v,h['b2'].T,'edge'),(o+v+e,h['b2'],'face')):
        for row in block:
            r=np.zeros(254);r[offset:offset+len(row)]=row;rows.append(r);types.append(typ)
for a in range(64):
    for i,j in combinations(range(6),2):
        b=a^(1<<i)^(1<<j)
        if a<b:
            r=np.zeros(254);r[190+a]=1;r[190+b]=-1;rows.append(r);types.append('history')
rows=np.asarray(rows);typ=np.array(types)
assert Counter(types)=={'vertex':90,'edge':50,'face':90,'history':480}
H=rows[typ=='history',190:].T@rows[typ=='history',190:]
assert np.array_equal(np.diag(H),np.full(64,15))
K=block_diag(KN,H)
assert np.max(abs(rows.T@rows+block_diag(C,np.zeros((64,64)))-K))<1e-10
S=(rows!=0).astype(int);adj=S.T@S;np.fill_diagonal(adj,0)
adj=adj>0
# DSATUR deterministic (no target, ordinary combinatorial certificate).
lab=np.full(254,-1,int)
for j in range(254):
    rem=np.flatnonzero(lab<0)
    i=max(rem,key=lambda i:(len(set(lab[adj[i]])-{-1}),int(adj[i].sum()),-i))
    bad=set(lab[adj[i]]);lab[i]=next(c for c in range(254) if c not in bad)
kcol=int(lab.max()+1)
# Explicit 8-colour certificate for six-bit pair-flip graph.
for a in range(64):
    c=0
    for i in range(6):
        if (a>>i)&1:c^=i+1
    lab[190+a]=c
kcol=int(lab.max()+1)
for r in S:
    cs=lab[r>0];assert len(set(cs))==len(cs)
assert kcol<=8 and N>kcol
choices=np.argmax(S,axis=0);assert np.all(S[choices,np.arange(254)]==1)
for c in range(kcol):assert len(set(choices[lab==c]))==sum(lab==c)
print('incidence row counts',Counter(types),'row arities',Counter(S.sum(1)),'coordinate occurrences',Counter(S.sum(0)))
print('proper colour count',kcol,'sizes',np.bincount(lab),'geometry colours',np.bincount(lab[:190]),'history colours',np.bincount(lab[190:]),'max graph degree',adj.sum(1).max())
print('trace tail individual coordinate upper power',1-N/kcol,'time slices per colour (integer alternative)',N//kcol)

# Actual portal, reconstructed from native prefix (no frozen inputs).
ico=g['icosahedron'];Cico=np.zeros((20,12))
for i,f in enumerate(ico['faces']):Cico[i,f]=1
Lf=3*np.eye(20)-(Cico@Cico.T==2)
Ph=np.eye(20)-Cico@np.linalg.inv(Cico.T@Cico)@Cico.T
P3=Ph@(5*np.eye(20)-Lf)/2;P5=Ph@(Lf-3*np.eye(20))/2
M=np.zeros((64,20));pairs=[];remain=set(range(12))
while remain:
    i=min(remain);j=min(remain-{i},key=lambda j:np.linalg.norm(ico['points'][i]+ico['points'][j]))
    pairs.append((i,j));remain.remove(i);remain.remove(j)
for a in range(64):
    chosen={pairs[i][(a>>i)&1] for i in range(6)}
    for i,f in enumerate(ico['faces']):M[a,i]=set(f)<=chosen
Uh=M@Ph/np.sqrt(2);assert np.linalg.norm(Uh.T@Uh-Ph)<1e-10
assert np.linalg.norm(H@Uh@P3-18*Uh@P3)<1e-10 and np.linalg.norm(H@Uh@P5-16*Uh@P5)<1e-10
U=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]])
F=np.zeros((20,190));F[:,deg==0]=Cico@s['Iico']@s['Eglobal'].T
assert np.linalg.norm(F@eigh(KN)[1][:,:47])<1e-9
V=Uh@U;Fz=F[:,deg==0]
iv=np.flatnonzero(deg==0)

def potential(x,gradient=True):
    # Flat spatial links in the central/root gauge (new temporal extension).
    # HMC coordinates retain all 254 fields, local relative temporal
    # transporters integrated exactly with independent Haar, kappa=0.
    n=x.shape[0];z=x[:,:,:190];y=x[:,:,190:]
    kz=z@KN;hy=y@H
    f=z[:,:,iv]@Fz.T
    h=(f*f)@U
    yy=y@V
    raw=.5*np.sum((z.conj()*kz).real+(0*z.real),axis=(1,2))+.5*np.sum((y.conj()*hy).real,axis=(1,2))
    raw+=.25*np.sum(abs(h)**2,axis=(1,2))-np.sum((yy.conj()*h).real,axis=(1,2))
    r=abs(x);s=np.roll(r,-1,axis=1);u=R*r*s
    raw+=np.sum(.5*R*(r-s)**2-np.log(i0e(u)),axis=(1,2))
    if not gradient:return raw
    gz=kz;gz[:,:,iv]+=2*(f.conj()*((.5*h-yy)@U.T))@Fz
    gy=hy-h@V.T
    ir=i1e(u)/i0e(u)
    d=R*((r-s)+s*(1-ir)+(r-np.roll(r,1,axis=1))+np.roll(r*(1-ir),1,axis=1))
    grad=np.concatenate((gz,gy),axis=2)+d*x/np.maximum(r,1e-300)
    return raw,grad

def obs(x,virial=False):
    y=x[:,:,190:];z=x[:,:,:190];v=y@V
    n3=np.sum(abs(v[:,:,:4])**2,axis=2);n5=np.sum(abs(v[:,:,4:])**2,axis=2)
    b=(n5>n3);nc=b.sum(1);cross=(b!=np.roll(b,-1,axis=1)).sum(1)
    rec=(b!=np.roll(b,-1,axis=1))&(np.roll(b,-1,axis=1)!=np.roll(b,-2,axis=1))
    h=((z[:,:,iv]@Fz.T)**2)@U
    r=abs(x);s=np.roll(r,-1,axis=1);u=R*r*s
    kinetic=.5*R*(r-s)**2+u*(1-i1e(u)/i0e(u))
    # Signed rooted relative phase of portal and history, invariant centre
    # phase, odd under conjugation; temporal event rate is not real time.
    zz=np.sum(v.conj()*h,axis=2)
    sign=zz.imag>0
    ev=(sign!=np.roll(sign,-1,axis=1)).mean(1)
    q=np.column_stack((nc/N,(nc/N)**2,cross/N,rec.mean(1),n3.mean(1),n5.mean(1),ev,
                       kinetic.mean((1,2)),(r[:,:,:190]**2).mean((1,2)),(r[:,:,190:]**2).mean((1,2)),r.max((1,2))))
    if virial:
        d=254*N
        gz=.5*np.sum((z.conj()*(z@KN)).real,axis=(1,2))/d
        hy=.5*np.sum((y.conj()*(y@H)).real,axis=(1,2))/d
        cu=-np.sum((v.conj()*h).real,axis=(1,2))/d
        qu=.25*np.sum(abs(h)**2,axis=(1,2))/d
        kt=kinetic.mean((1,2))
        corr=i1e(u)/i0e(u)
        cvar=np.maximum(0.,1-corr/np.maximum(u,1e-300)-corr*corr)
        var_cond=np.sum(u*u*cvar,axis=(1,2))/d
        vv=2*(gz+hy+kt)+3*cu+4*qu
        # Numerically centering squares at a fixed diagnostic value
        # avoids cancellation; variance invariant under this shift.
        q=np.column_stack((q,gz,hy,cu,qu,vv,var_cond,d*(kt-.4)**2,d*(gz-.25)**2,d*(gz-.25)*(kt-.4)))
    j=np.array([np.bincount(2*b0.astype(int)+np.roll(b0,-1).astype(int),minlength=4).reshape(2,2) for b0 in b])
    assert np.all(j[:,0,1]==j[:,1,0])
    return q,j

def simulate(steps,seed,virial=False):
    rg=np.random.default_rng(seed);nc=6
    def gauss():return rg.normal(size=(nc,N,254))+1j*rg.normal(size=(nc,N,254))
    x=gauss()*np.array([.08,.4,.8,1.6,.35,.7])[:,None,None]
    # Two initial states carry coherent displacements in native flat sectors.
    Q=eigh(KN)[1][:,:47];Y=eigh(H)[1][:,:2]
    x[4,:,:190]+=2*(rg.normal(size=47)@Q.T)[None,:]
    x[5,:,190:]+=3*(rg.normal(size=2)@Y.T)[None,:]
    a,gr=potential(x)
    print('initial actions',a.tolist(),'initial observables',obs(x)[0].tolist(),flush=True)
    dx=gauss();eps=1e-6
    derr=(potential(x+eps*dx,False)-potential(x-eps*dx,False))/(2*eps)
    aerr=np.sum((dx.conj()*gr).real,axis=(1,2))
    print('directional derivative FD relative max',np.max(abs(derr-aerr)/np.maximum(1,abs(aerr))))
    assert np.max(abs(derr-aerr)/np.maximum(1,abs(aerr)))<2e-5
    # Step sizes are solver parameters, not model coefficients. Check
    # two sizes against each other and exact Metropolis reversibility.
    ac=np.zeros(nc);js=np.zeros((nc,2,2));batches=[];tab=[];sample=0
    for it in range(steps):
        step=.012 if it<80 else (.032 if seed%2 else .025)
        leaps=rg.integers(12,20) if it<80 else rg.integers(8,15)
        p=gauss();q=x.copy();v=p.copy()
        old=a+.5*np.sum(abs(p)**2,axis=(1,2));v-=step*gr/2
        for j in range(leaps):
            q+=step*v;aa,gg=potential(q);v-=step*gg*(.5 if j==leaps-1 else 1)
        new=aa+.5*np.sum(abs(v)**2,axis=(1,2))
        yes=np.isfinite(new)&(np.log(rg.random(nc))<old-new)
        x[yes]=q[yes];a[yes]=aa[yes];gr[yes]=gg[yes];ac+=yes
        # Irreducibility aided by independent phase proposals? A global
        # charge-invariant common rotation is exact symmetry but not needed.
        if it>=steps//3 and it%4==0:
            o,j=obs(x,virial);tab.append(o);js+=j;sample+=1
            if len(tab)==20:batches.append(np.mean(tab,axis=0));tab=[]
        if (it+1)%200==0:print('progress',it+1,'accept',ac/(it+1),'current mean',obs(x)[0].mean(0),flush=True)
    batches=np.asarray(batches);m=batches.mean((0,1));chain=batches.mean(0)
    se=batches.reshape(-1,batches.shape[-1]).std(0,ddof=1)/np.sqrt(len(batches)*nc)
    print('steps',steps,'seed',seed,'retained',sample,'blocks',len(batches),'accept',ac/steps)
    assert np.min(ac/steps)>.2, 'failed chain: not a stationary estimate'
    print('means p5win,p5win2,event,recross joint,P3 norm,P5 norm,phase sign event,kinetic/coord,radialZ2,radialY2,maxr',m.tolist())
    print('batch SE heuristic',se.tolist(),'chains',chain.tolist())
    print('discrete susceptibility',N*(m[1]-m[0]**2),'recross conditional',m[3]/m[2],'actual pair entry counts',js.tolist())
    if virial:
        d=254*N
        vv=m[16]+m[17]-d*(m[7]-.4)**2
        vg=m[18]-d*(m[11]-.25)**2
        cov=m[19]-d*(m[11]-.25)*(m[7]-.4)
        print('virial added columns geom,history,cubic,quartic,virial,conditional varT/d,centred T2/d,G2/d,cross/d',m[11:].tolist())
        print('exact virial target 2 from dimension, sample',m[15],'batch SE',se[15])
        print('single-measure response Var(T)/d,Var(G)/d,Cov(T,G)/d',vv,vg,cov)
        print('normalized heat logR derivative/d',1-m[7],'second/d',vv-m[7],'mixed logR/logG/d',cov,'logG second/d',vg-m[11])
    print('stationary pair entropy production exactly zero (cyclic); path law reversible by symmetric radial kernel')

if __name__=='__main__':
    if len(sys.argv)>2:
        simulate(int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 601,'--virial' in sys.argv)

```

## entropy_native_null_clock.py

```python
#!/usr/bin/env python3
"""Actual NOV7 missing-edge/null sector: exact Gaussian neutral trace,
relational crossing law, entropy divergence and small-regulator scaling.
No physical regulator or clock identified. Includes free active comparison.
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_full190_gauge.py').read_text().split('# Two declared spanning-tree')[0])
import numpy as np
from scipy.integrate import quad_vec,quad
from scipy.special import ellipk,ellipe,hyp2f1
from scipy.stats import qmc
from scipy.special import ndtri
from math import comb,pi,log,sqrt,tan,atan
from fractions import Fraction

N=int(s['N']);R=s['r']**2;assert N==24
# Rebuild actual geom_energy Hessian (edge term B2 B2^T only).
KN=C.copy();KH=D0@D0+C;G=np.zeros((190,190));edge_ranks=[]
for name,z in g.items():
    o=z['offset'];nv,ne,nf=z['V'],z['E'],z['F'];b1=z['b1'].astype(int);b2=z['b2'].astype(int)
    KN[o:o+nv,o:o+nv]+=b1@b1.T
    KN[o+nv:o+nv+ne,o+nv:o+nv+ne]+=b2@b2.T
    KN[o+nv+ne:o+nv+ne+nf,o+nv+ne:o+nv+ne+nf]+=b2.T@b2
    G[o+nv:o+nv+ne,o+nv:o+nv+ne]=b1.T@b1
    assert np.all(b1@b2==0) and np.linalg.matrix_rank(b1)==nv-1 and np.linalg.matrix_rank(b2)==nf-1
    edge_ranks.append(nv-1)
assert np.max(abs(KN+G-KH))<1e-12
lam=np.linalg.eigvalsh(KN);lh=np.linalg.eigvalsh(KH);active=lam[lam>1e-9]
assert len(active)==143 and sum(lh<=1e-9)==2
print('actual null ranks geometry/history',190-len(active),2,'edge ranks',edge_ranks,'traces',np.trace(KN),np.trace(KH),'positive minimum',active[0])
ds=np.r_[np.repeat(10.,12),np.repeat(16.,30),np.repeat(18.,20)]
qa=np.r_[np.ones(len(active),int),np.full(len(ds),2,int)];la=np.r_[active,ds]
ea=np.arccosh(1+la/(2*R));ta=np.exp(-N*ea)
d1=190-len(active);d2=2
k=2*pi*np.fft.fftfreq(N)


```

## entropy_full190_gauge.py

```python
#!/usr/bin/env python3
"""Native full 190 incidence graph, compact Gauss routing, and clock discriminators.
Requires pinned original NOV7 source argv[1]; execute its geometry prefix only.
The alternative Hamiltonian interpretations D, D^2, K are declared, not native time.
"""
import sys,hashlib
from pathlib import Path
from collections import deque,defaultdict,Counter
from fractions import Fraction as Fr
from itertools import product
from math import sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.stats import qmc
path=Path(sys.argv[1]);raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd"
s={};exec("\n".join(l for l in raw.decode().split("# Original six-bit")[0].splitlines()
                   if not l.startswith(("Delta=","eta="))),s)
g=s["geom"];D0=s["D"].astype(int);C=s["Cbridge"];n=190
deg=np.zeros(n,int);solid=np.zeros(n,int);roots=[]
blocks=[]
for j,(name,h) in enumerate(g.items()):
    o=h["offset"];v,e,f=h["V"],h["E"],h["F"];roots.append(o)
    deg[o+v:o+v+e]=1;deg[o+v+e:o+v+e+f]=2
    solid[o:o+v+e+f]=j
    blocks.append((o,v,e,f))
assert np.bincount(deg).tolist()==[50,90,50]
links=[(i,j) for i in range(n) for j in range(i+1,n) if D0[i,j]]
assert len(links)==360
# Four explicit tree joins, carry gauge paths but no incidence spring.
links += [(roots[0],i) for i in roots[1:]]
assert len(links)==364
lookup={e:i for i,e in enumerate(links)}
div=np.zeros((n,len(links)),int)
for l,(i,j) in enumerate(links):
    div[i,l]=1;div[j,l]=-1
def route(i,j): # source j -> destination i; phase lambda_i-lambda_j
    l=lookup[tuple(sorted((i,j)))]
    return (l+1) if i<j else -(l+1)
def vector(path):
    z=np.zeros(len(links),int)
    for tok in path:z[abs(tok)-1]+=1 if tok>0 else -1
    return z
def token_key(path):
    c=Counter()
    for tok in path:c[abs(tok)-1]+=1 if tok>0 else -1
    return tuple(sorted((k,v) for k,v in c.items() if v))
def path_div(key):
    a=np.zeros(n,int)
    for l,v in key:a+=v*div[:,l]
    return a
F=[];fsol=[];corner=[]
for j,(o,nv,ne,nf) in enumerate(blocks):
    for a in range(o,o+nv):
        for b in range(o+nv+ne,o+nv+ne+nf):
            mids=np.flatnonzero(D0[a,:]*D0[:,b])
            if not len(mids):continue
            assert len(mids)==2
            i,k=mids
            assert D0[a,i]*D0[i,b]==-D0[a,k]*D0[k,b]
            key=[route(a,i),route(i,b),-route(a,k),-route(k,b)]
            f0=vector(key);assert not np.any(div@f0) and f0@f0==4
            F.append(f0);fsol.append(j);corner.append((a,b))
F=np.array(F);fsol=np.array(fsol)
assert F.shape==(180,364) and np.bincount(fsol).tolist()==[12,24,24,60,60]
assert np.all(np.count_nonzero(F,axis=0)[:360]==2)
# Consistently orient each diamond surface; each graph incidence edge
# receives two opposite diamond incidences. Tree joins no flux.
sg=np.zeros(180,int)
for j in range(5):
    st=int(np.flatnonzero(fsol==j)[0]);sg[st]=1;q=[st]
    for a in q:
        for l in np.flatnonzero(F[a]):
            b=next(b for b in np.flatnonzero(F[:,l]) if b!=a)
            v=-sg[a]*F[a,l]*F[b,l]
            if not sg[b]:sg[b]=v;q.append(b)
            else:assert sg[b]==v
assert np.all(sg)
F=F*sg[:,None];assert np.all(F.sum(0)==0)
Ld=F@F.T
assert np.all(np.diag(Ld)==4) and np.all(Ld.sum(0)==0) and np.max(Ld-np.diag(np.diag(Ld)))<=0
assert np.count_nonzero(Ld<0)==720
print("native 190,364 links,180 oriented diamonds, cycle rank175, per solid",np.bincount(fsol).tolist(),
      "dual graph degree-four; all exact corner cancellation at flat")
for j in range(5):
    a=np.flatnonzero(fsol==j);w=np.linalg.eigvalsh(Ld[np.ix_(a,a)])
    assert sum(abs(w)<1e-9)==1
    print("diamond dual per solid",j,"size",len(a),"spectral gap",w[1],"max",w[-1])
assert int(np.trace(D0@D0))==720 and int(np.trace(np.linalg.matrix_power(D0,4)))==3456
print("Haar trace D^4",3456+4*2*180,"flat",3456)


```
