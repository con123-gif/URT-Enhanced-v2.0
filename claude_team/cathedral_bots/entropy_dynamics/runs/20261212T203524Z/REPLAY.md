# Executable replay — T1 20261212T203524Z
New scripts below. Prior helper code immutable: [184120Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cb9d217170d404c46723e8cef62434b387e4a5a2/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md), [193132Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/e24d27533b612cd3639628e3b32530358bd9cd1f/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T193132Z/REPLAY.md). Copy named source blocks (including their dependencies) and regenerate denominator chain files from recorded commands. Public native NOV7 path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. No private source bytes or target values. Python 3.12.16 / NumPy2.3.5 / SciPy1.17.0 / g++ C++17. Chain sequences depend on C++ RNG implementation and numeric BLAS. Use exact pinned scripts. Commands in Bash, output chain directories can be large (>600MB); original scripts executed in parallel independent chains. All final calculations completed; not interval-certified MC estimates.

```bash
# Obtain pinned helper source files from earlier two immutable REPLAYs:
# 184120Z: cb9d217170d404c46723e8cef62434b387e4a5a2
# 193132Z: e24d27533b612cd3639628e3b32530358bd9cd1f
# Exact command prerequisites: regenerate three directories (same chain and active seeds):
# entropy_screw_184120_N4_screw (V12), entropy_193132_N2_screw (V16),
# entropy_193132_N4_screw (V32). See prior REPLAY shell blocks.
# No previous private data needed: public NOV7 only, see SHA256 in REPORT.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -std=c++17 entropy_split_shape_sampler.cpp -o entropy_split_shape_sampler
for spec in 'swap 0 14000' 'swap0 0 14000' 'single0 0 20000' 'swap 0,1,2,3 14000' 'swap0 0,1,2,3 14000' 'single0 0,1,2,3 20000' 'swap 0,3,5,6 14000'; do
  set -- $spec
  root=entropy_split_203524_$1_${2//,/}
  python entropy_split_replica_graph.py 2 2 2 2 "$1" "$2" "$root" "$3"
done
for spec in swap_0 swap0_0 single0_0 swap_0123 swap0_0123 single0_0123 swap_0356; do
  root=entropy_split_203524_$spec
  for k in 0 1 2; do
    ./entropy_split_shape_sampler "$root/shape_input.txt" $((203550+k)) $k "$root/chain_$k.txt"
  done
done
for spec in '2 2 2 2 swap 1,2,3,4,5,6,7 14000 complement' '2 2 2 2 swap 0,1 14000 adjacent' '4 3 1 1 swap 0 14000 thin' '4 3 1 1 single0 0 20000 thin_single0' '4 3 1 1 swap0 0 14000 thin_swap0'; do
  set -- $spec
  root=entropy_split_203524_$8
  python entropy_split_replica_graph.py "$1" "$2" "$3" "$4" "$5" "$6" "$root" "$7"
done
for spec in complement adjacent thin thin_single0 thin_swap0; do
  root=entropy_split_203524_$spec
  for k in 0 1 2; do
    ./entropy_split_shape_sampler "$root/shape_input.txt" $((203570+k)) $k "$root/chain_$k.txt"
  done
done
python -u entropy_split_replica_check.py
python -u entropy_split_replica_eval.py nov7.py entropy_split_203524 entropy_193132_N2_screw swap_0 swap0_0 single0_0 swap_0123 swap0_0123 single0_0123 swap_0356
python -u entropy_split_replica_eval.py nov7.py entropy_split_203524 entropy_193132_N2_screw complement adjacent
python -u entropy_split_replica_eval.py nov7.py entropy_split_203524 entropy_screw_184120_N4_screw thin thin_swap0 thin_single0
python -u entropy_split_replica_sector.py nov7.py entropy_split_203524_single0_0 entropy_split_203524_swap0_0 entropy_split_203524_single0_0123 entropy_split_203524_swap0_0123
python -u entropy_split_replica_width.py nov7.py entropy_193132_N2_screw entropy_split_203524 entropy_193132_N4_screw
```

## entropy_split_replica_graph.py

```python
#!/usr/bin/env python3
"""Exact compact split-link replica constraints and soft chart.
Modes: base (one trace), single0 (one trace, all-zero boundary electric
projector), swap (two traces with split-link swap), swap0 (swap with
all-zero boundary electric projector). No matter truncation in geometry.
"""
import sys
from pathlib import Path
from itertools import product,combinations
import numpy as np
from scipy.linalg import eigh
from entropy_screw_graph_shapes import graph,rankmod

def make(L,region,mode):
    g=graph(L,True);N,*sp=L;V=len(g['D']);Vs=V//N;E=11*V
    R=1 if mode in ('base','single0') else 2
    swap=R==2;zero=mode in ('single0','swap0')
    A=np.zeros(Vs,int);A[list(region)]=1
    cut=[e for e in range(11*Vs) if e%11<3 and A[g['src'][e]]!=A[g['dst'][e]]]
    C=len(cut);cutset=set(cut)
    # Independent variable old edges; additional independent incoming0
    # per cut for swap, or each incoming edge for zero-sector average.
    extra=(R if zero else int(swap))*C;J=R*E+extra
    psrc=[];pdst=[];weights=[];ang=[];out={};inc={};vind=[None]*J
    def vec(*pairs):
        v=np.zeros(J,np.int64)
        for i,h in pairs:v[i]+=h
        return v
    def add(i,j,w,v):
        idx=len(psrc);psrc.append(i);pdst.append(j);weights.append(w);ang.append(v);return idx
    def vertex(r,i,incoming=False):
        if incoming and i<Vs and swap:r^=A[i]
        return r*V+i
    for r in range(R):
        for e,(i,j) in enumerate(zip(g['src'],g['dst'])):
            # Source time always the outgoing side, destination crosses
            # actual positive screw seam iff time-link at last slice.
            seam=e%11>=3 and i//Vs==N-1
            w=.125 if e%11>=3 else (.375 if i<Vs else .75)
            v=vec((r*E+e,1));ix=add(vertex(r,i),vertex(r,j,seam),w,v)
            out[r,e]=ix;vind[r*E+e]=ix
    for r in range(R):
        for e in range(11*Vs):
            if e%11>=3:continue
            i,j=g['src'][e],g['dst'][e]
            if e not in cutset or (not swap and not zero):
                rr=r^(A[i] if swap else 0);v=vec((rr*E+e,1))
            else:
                a=cut.index(e)
                if zero:
                    k=R*E+r*C+a;v=vec((k,1))
                elif r==0:
                    k=R*E+a;v=vec((k,1))
                else:v=vec((e,1),(E+e,1),(R*E+a,-1))
            ix=add(vertex(r,i,True),vertex(r,j,True),.375,v);inc[r,e]=ix
            if e in cutset and (zero or (swap and r==0)):vind[k]=ix
    assert all(x is not None for x in vind)
    U=np.array(ang);psrc=np.array(psrc);pdst=np.array(pdst);w=np.array(weights)
    P=len(w);D=np.zeros((R*V,P),np.int64)
    D[psrc,np.arange(P)]-=1;D[pdst,np.arange(P)]+=1
    Dv=D[:,vind];assert np.array_equal(U@Dv.T,D.T)
    tri=[];sq=[];sw=[]
    def face(r,row,ins=False):
        res=np.zeros(P,np.int64)
        for e in np.flatnonzero(row):
            jj=inc[r,e] if ins and e in range(11*Vs) and e%11<3 else out[r,e]
            res[jj]+=row[e]
        return res
    # Last slab TOP triangles use incoming seam link. Row ordering
    # from graph: bottom,top alternating; 24 rows per base cell.
    for r in range(R):
        for l,row in enumerate(g['tri']):tri.append(face(r,row,l%2==1 and l//24//Vs==N-1))
        for l,row in enumerate(g['sq']):
            seam=l//3<Vs;sq.append(face(r,row));sw.append(.25 if seam else .5)
            if seam:sq.append(face(r,row,True));sw.append(.25)
    tri=np.array(tri);sq=np.array(sq);sw=np.array(sw)
    assert not np.any(D@tri.T) and not np.any(D@sq.T)
    twist=np.zeros((C,P),np.int64)
    for i,e in enumerate(cut):
        for r in range(R):
            twist[i,inc[r,e]]+=1;twist[i,out[r,e]]-=1
    assert not np.any(twist@D.T)
    if not zero:assert not np.any(twist@U)
    T=tri@U;F=sq@U
    # Gauge tree on independent variable representative edges.
    parent=np.arange(R*V)
    def root(i):
        while parent[i]!=i:i=parent[i]
        return i
    tree=[]
    for k,jj in enumerate(vind):
        i,j=psrc[jj],pdst[jj];a,b=root(i),root(j)
        if a!=b:parent[a]=b;tree.append(k)
    comps=R*V-len(tree);assert comps==1
    chord=np.setdiff1d(np.arange(J),tree);Ddim=len(chord)
    Ta=T[:,chord];Torig=Ta.copy();rowperm=np.arange(len(Ta));cp=np.arange(Ddim)
    # Exact row Gauss-Jordan with only unit pivots, no division except
    # sign. Selected original rank minor is unimodular. No SNF guess.
    rank=0
    for j in range(min(Ta.shape)):
        sub=Ta[j:,j:];nz=np.argwhere(abs(sub)==1)
        if not len(nz):
            assert not np.any(sub), ('nonunit residual',L,mode,region,j,np.max(abs(sub)))
            break
        a,b=nz[0]+j;Ta[[j,a]]=Ta[[a,j]];rowperm[[j,a]]=rowperm[[a,j]]
        Ta[:,[j,b]]=Ta[:,[b,j]];cp[[j,b]]=cp[[b,j]]
        Ta[j]*=Ta[j,j];v=Ta[:,j].copy();v[j]=0;Ta-=v[:,None]*Ta[j];rank=j+1
        assert np.max(abs(Ta))<10**8
    assert rankmod(Torig)==rank and np.array_equal(Ta[:rank,:rank],np.eye(rank,dtype=int))
    hdim=Ddim-rank
    H=np.zeros((J,hdim),np.int64);Z=np.zeros((J,rank),np.int64)
    H[chord[cp]]=np.vstack((-Ta[:rank,rank:],np.eye(hdim,dtype=int)))
    Z[chord[cp[:rank]],np.arange(rank)]=1
    assert not np.any(T@H);assert not np.any(F@H), 'square flatness not automatic'
    Rmat=T@Z;Fmat=F@Z
    hdim=H.shape[1];assert hdim<98 and Ddim>98
    # Express every tent/square row using selected original rank minor.
    # Residual bounds imply single real branch for sufficiently small d.
    sel=Rmat[rowperm[:rank]];inv=np.rint(np.linalg.inv(sel)).astype(np.int64)
    assert np.array_equal(sel@inv,np.eye(rank,dtype=int))
    crows=Rmat@inv;frows=Fmat@inv
    # Positive weighted magnetic soft form, gradient projection.
    W=w[:,None]*D.T[:,1:];Q0=(D*w)@D.T
    ph=np.column_stack((U@Z,U@H)).astype(float);WP=w[:,None]*ph
    DWP=D@WP
    Qsoft=ph.T@WP-DWP[1:].T@np.linalg.solve(Q0[1:,1:],DWP[1:]);Qsoft=(Qsoft+Qsoft.T)/2
    G=Qsoft[rank:,rank:];T0=np.linalg.solve(G,Qsoft[rank:,:rank])
    B=Qsoft[:rank,:rank]-Qsoft[:rank,rank:]@T0;B=(B+B.T)/2
    ev,EE=eigh(B);eg=eigh(G,eigvals_only=True);assert ev[0]>1e-10 and eg[0]>1e-10
    eq=eigh(Q0,eigvals_only=True);assert abs(eq[0])<1e-9 and eq[1]>1e-9
    logcof=np.log(eq[1:]).sum()-np.log(R*V);alpha=49-hdim/2
    print('split graph',L,'mode',mode,'region',list(region),'C',C,'sites',R*V,'phys/variables',P,J,
          'D,M,h',Ddim,rank,hdim,'alpha',alpha,'power D-98',Ddim-98,'logdetG',np.linalg.slogdet(G)[1],
          'logcof',logcof,'beta min/max',ev[[0,-1]].tolist(),'lift max row1',int(abs(crows).sum(1).max()),int(abs(frows).sum(1).max()),flush=True)
    return dict(L=np.array(L),region=np.array(region),mode=mode,C=C,D=D,src=psrc,dst=pdst,weights=w,U=U,
                Z=U@Z,H=U@H,tri=tri,sq=sq,sw=sw,B=B,R=Rmat,F=Fmat,G=G,T=T0,Q0=Q0,logcof=logcof,
                Ddim=Ddim,hdim=hdim,alpha=alpha,eig=ev,E=EE,cut=np.array(cut),twist=twist)

def save(m,root,steps):
    root=Path(root);root.mkdir(parents=True,exist_ok=True);B,R,F=m['B'],m['R'],m['F'];M=len(B)
    with (root/'shape_input.txt').open('w') as f:
        f.write(f'{M} {len(R)} {len(F)} {steps} {m["alpha"]}\n')
        for a in (B,R,F,np.column_stack((np.eye(M),m['E'])).T):np.savetxt(f,a,fmt='%.17g')
    np.savez(root/'matrices.npz',**m)

if __name__=='__main__':
    N,Lx,Ly,Lz=map(int,sys.argv[1:5]);mode=sys.argv[5];reg=tuple(map(int,sys.argv[6].split(','))) if sys.argv[6]!='-' else ()
    m=make((N,Lx,Ly,Lz),reg,mode)
    if len(sys.argv)>7:save(m,sys.argv[7],int(sys.argv[8]))
```

## entropy_split_shape_sampler.cpp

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
    ifstream in(argv[1]);int n,p,f,steps;double alpha;in>>n>>p>>f>>steps>>alpha;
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
        double ae=n-1-2*alpha;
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
        gamma_distribution<double> ga(alpha,1/beta);double lambda=ga(rg);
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

## entropy_split_replica_eval.py

```python
#!/usr/bin/env python3
"""Split-link replica absolute and projected constants, actual full
all-mode scalar compact model, finite equal gain portal bridge. Numerical
finite-d corrections local joint-root chart only; no fitted input."""
from entropy_screw_constants import *
from entropy_screw_shape_bridge import bridge
from entropy_split_replica_graph import make

def shape_f(w,m):
    be=np.einsum('ij,jk,ik->i',w,m['B'],w);r=abs(w@m['R'].T);ok=r.max(1)<1
    out=np.full(len(w),-np.inf);out[ok]=-float(m['alpha'])*np.log(be[ok])+np.log1p(-r[ok]).sum(1);return out

def prop(train,alpha,power):
    M=train.shape[1];pd=M-2*alpha;E,U=eigh(train.T@train/len(train));assert min(E)>0
    mom=np.exp(gammaln((pd+2)/power)-gammaln(pd/power));E=E*M/mom
    root=U*np.sqrt(E);iv=U/np.sqrt(E)
    lc=-.5*np.log(E).sum()-np.log(2)-M/2*np.log(pi)+gammaln(M/2)-gammaln(pd/power)+np.log(power)
    def sample(rg,n):
        x=rg.normal(size=(n,M));x/=np.linalg.norm(x,axis=1)[:,None];return (x*rg.gamma(pd/power,size=n)[:,None]**(1/power))@root.T
    def lq(z):
        r=np.linalg.norm(z@iv,axis=1);return lc-2*alpha*np.log(r)-r**power
    return sample,lq

def absolute(m,A,seed):
    out=[];X=A[:,:,3:];alpha=float(m['alpha']);V=len(m['D'])
    for i in range(3):
        train=np.concatenate([x for j,x in enumerate(X) if j!=i]);test=X[i]
        s,lq=prop(train,alpha,1.);rg=np.random.default_rng(seed+i);q=s(rg,40000)
        qr=shape_f(q,m)-lq(q);pr=shape_f(test,m)-lq(test)
        z,ov,eq,ep=bridge(qr,pr);out.append(z)
        print('absolute shape',str(m['mode']),m['region'].tolist(),'heldout',i,'logI',z,'overlap',ov,'ESS',eq,ep,'support',np.isfinite(qr).mean(),flush=True)
    x=X.reshape(-1,X.shape[-1]);r=abs(x@m['R'].T);vir=(r/(1-r)).sum(1)
    print('virial',str(m['mode']),m['region'].tolist(),'target',X.shape[-1]-2*alpha,'chains',vir.reshape(X.shape[:2]).mean(1).tolist(),'beta',A[:,:,2].mean(1).tolist(),flush=True)
    return np.array(out)

def constant(m,li):
    V=len(m['D']);D=int(m['Ddim']);h=int(m['hdim']);alpha=float(m['alpha']);ev=np.maximum(eigh(m['Q0'],eigvals_only=True),0.)
    p=-(logdet_positive(ev,zp)+logdet_positive(ev,yp))
    nul=-49*float(m['logcof'])-2*np.log(4)
    hol=h/2*np.log(pi)+gammaln(alpha)-gammaln(49)-.5*np.linalg.slogdet(m['G'])[1]
    return (254*V-D)*np.log(2*pi)+p+nul+hol+li

def mag(m,a,q,width):
    V=len(m['D']);E=len(a);v=m['weights'];src=m['src'];dst=m['dst'];ph=1j*q*width*a
    U0=np.zeros((E,V),complex);U0[np.arange(E),src]-=np.exp(ph);U0[np.arange(E),dst]+=1
    B=np.sqrt(v)[:,None]*U0;c0=-np.sqrt(v)*np.expm1(ph)/np.sqrt(V)
    X,Rq=np.linalg.qr(B@contrast(V),mode='reduced');c=c0-X@(X.conj().T@c0)
    ld=2*np.log(abs(np.diag(Rq))).sum()+np.log(np.vdot(c,c).real)
    Q=B.conj().T@B;e,u=eigh(Q);return Q,e,u,ld

def soft_draw(m,w,rg):
    b=w@m['B']@w;v=rg.normal(size=int(m['hdim']))*np.sqrt(b/(2*rg.gamma(float(m['alpha']))))
    g,U=eigh(m['G']);x=-(m['T']@w)+(U/np.sqrt(g))@v
    return m['Z']@w+m['H']@x,b+v@v

def finite(m,A,rec,seed,ns=512,width=None):
    d=globals()['d'] if width is None else float(width)
    rg=np.random.default_rng(seed);X=A[:,:,3:].reshape(-1,A.shape[-1]-3);ix=rg.choice(len(X),ns,replace=False)
    e0=np.maximum(eigh(m['Q0'],eigvals_only=True),0.);r=[];lws=[];angles=[];maxerr=0.
    zz=rg.permutation(len(rec))[:ns];assert len(zz)==ns
    for j,jj in zip(ix,zz):
        z,h,Gh0,W0=rec[jj];a,L=soft_draw(m,X[j],rg)
        q1,e1,u1,ld1=mag(m,a,1,d);q2,e2,u2,ld2=mag(m,a,2,d)
        lead=np.log(d*d*L)+m['logcof'];err=np.array([ld1-lead,ld2-lead-np.log(4)]);maxerr=max(maxerr,np.max(abs(err)))
        ln=-47*err[0]-2*err[1]
        lfree=ln-(logdet_positive(e1,zp)-logdet_positive(e0,zp)+logdet_positive(e2,yp)-logdet_positive(e0,yp))
        fs=m['sq']@a;lsq=-np.sum(m['sw']*2*np.sin(d*fs/2)**2)
        assert np.max(abs(m['tri']@a))<1+1e-9
        lsp=ln-(logdet_positive(e1,zt)-logdet_positive(e0,zt)+logdet_positive(e2,yp)-logdet_positive(e0,yp))
        Gs=[invq(e2,u2,l) for l in (18.,16.)];Gh=np.column_stack([Gs[0]@h[:,:4],Gs[1]@h[:,4:]])
        W=.25*np.sum(abs(h)**2)-.5*np.vdot(h,Gh).real
        lact=lsp-.5*np.vdot(z,(q1-m['Q0'])@z).real-(W-W0)
        lws.append([lfree+lsq,lact+lsq]);angles.append(m['twist']@a)
    lw=np.array(lws);ang=np.array(angles);corr=logsumexp(lw,axis=0)-np.log(ns)
    wei=np.exp(lw-logsumexp(lw,axis=0));ess=1/(wei**2).sum(0)
    print('finite-d compact chart',str(m['mode']),m['region'].tolist(),'g0/g1 log corrections',corr.tolist(),'ESS',ess.tolist(),'max null logdet discrepancy',maxerr,flush=True)
    # Single0 marginal law of boundary shift chi/d for unconditioned
    # diagonal electric zero projector; swap0 for squared state.
    c=int(m['C']);rad=np.max(abs(ang),axis=1)
    out=[]
    if str(m['mode']) in ('single0','swap0'):
        for u in (.1,.2,.5,1.,2.,4.):
            q=wei[rad<=u].sum(0);out.append((u,q))
        print('scaled boundary shift cube masses, g0/g1',[(r,v.tolist()) for r,v in out],'chi/d rms',np.sqrt((wei[:,1,None]*ang**2).sum(0)).tolist(),flush=True)
    return corr,out

if __name__=='__main__':
    prefix=sys.argv[2];base=sys.argv[3];m0,A0=load(base);m0['mode']=np.array('base');m0['region']=np.array([0]);m0['alpha']=np.array(47.);m0['Ddim']=np.array(10*len(m0['D'])+1);m0['hdim']=np.array(4)
    # Prior chart has spatial squares once per slice with weight .5.
    m0['weights']=np.tile([.75]*3+[.125]*8,len(m0['D']));m0['twist']=np.zeros((1,len(m0['weights'])));m0['sw']=np.full(len(m0['sq']),.5);m0['C']=0
    C0=constant(m0,absolute(m0,A0,203601));print('base logCs',C0.tolist(),flush=True)
    z0=np.load(Path(base)/'active_1.npz')['z'];rec0=flat_hmc(m0,1.,203603,3600);z1=np.array([r[0] for r in rec0]);assert len(z1)>=len(z0)
    # Recompute paired records independently from existing HMC, not use
    # previously saved gauge-specific source samples for two replicas.
    corr0,_=finite(m0,A0,rec0,203605);consts={};corrections={};cubes={};data={};act={}
    for key in sys.argv[4:]:
        m,A=load(prefix+'_'+key);data[key]=(m,A)
        if str(m['mode'])=='single0':
            assert np.max(abs(m['Q0']-m0['Q0']))<1e-9;rec=rec0;shift=0.
        elif str(m['mode'])=='swap0':
            sk=next(k for k,(mm,_) in data.items() if str(mm['mode'])=='swap' and np.array_equal(mm['region'],m['region']));ms=data[sk][0];assert np.max(abs(m['Q0']-ms['Q0']))<1e-9;rec,shift=act[sk]
        else:
            m['screw']=1;rec=flat_hmc(m,1.,203610+int(m['C']),3600);rb=np.array([v[0] for v in rec])[:len(z0)]
            shift=activity_ratio(block_diag(m0['Q0'],m0['Q0']),m['Q0'],np.concatenate((z0,z1[:len(z0)]),axis=1),rb);act[key]=(rec,shift)
        cs=constant(m,absolute(m,A,203612));consts[key]=cs
        cor,cube=finite(m,A,rec,203614);corrections[key]=cor;cubes[key]=cube
        print('graph finite LEADING logC',key,cs.tolist(),'portal join log ratio',shift,flush=True)
        mode=str(m['mode']);c=int(m['C']);logd=np.log(d)
        if mode=='swap':
            s=2*C0-cs-(97+c)*logd
            print('actual split-link Renyi2 A',key,'C',c,'leading free',s.tolist(),'g1 chart estimate',(s-shift+2*corr0[1]-cor[1]).tolist(),flush=True)
        if mode=='single0':
            lp=cs-C0+c*logd;lp1=lp+cor[1]-corr0[1]
            print('boundary probability all zero',key,'free leading logp',lp.tolist(),'g1 chart logp',lp1.tolist(),flush=True)
            for u,q in cube:
                if q[1]<=0:continue
                # collision=sum p_e², upper p0; lower via Cauchy-Schwarz
                # over chi cube, Haar volume (u*d/pi)^C.
                hc=-2*(lp1+np.log(q[1]))+c*np.log(u*d/pi)
                print('classical boundary H2 chart bounds u',u,'lower',(-lp1).tolist(),'upper',hc.tolist(),flush=True)
        if mode=='swap0':
            lp=cs-consts[sk]+c*logd;lp1=lp+cor[1]-corrections[sk][1]
            print('normalized squared-reduced boundary zero label',key,'free leading logp',lp.tolist(),'g1 chart logp',lp1.tolist(),flush=True)
    print('split-link replica evaluation complete',flush=True)
```

## entropy_split_replica_sector.py

```python
#!/usr/bin/env python3
"""Electric boundary sector ratios from zero-projector shift ensembles.
At leading small-width chart: p_e/p_0 = E cos(e·chi), and similarly
the squared reduced-state sector weights. Finite-twist contour is
integrated exactly in the chart, not a fitted parametric density.
"""
from entropy_split_replica_eval import *

def sectors(root,seed):
    m,A=load(root);c=int(m['C']);alpha=float(m['alpha']);rng=np.random.default_rng(seed);S=[]
    dirs=np.zeros((4,c),int);dirs[0,0]=1;dirs[1,:2]=[1,1];dirs[2,:2]=[1,-1];dirs[3]=1
    scales=np.array([.5,1.,2.,4.,8.]);kk=np.rint(scales/d).astype(np.int64)
    for arr in A:
        shots=[]
        for w in arr[:,3:]:
            a,_=soft_draw(m,w,rng);shots.append(m['twist']@a)
        S.append(np.array(shots))
    S=np.array(S);ff=[]
    for a in S:
        ph=(a@dirs.T)[:,:,None]*kk[None,None,:]*d
        ff.append(np.cos(ph).mean(0))
    ff=np.array(ff)
    print('sector Fourier ratios',str(m['mode']),m['region'].tolist(),'cut',m['cut'].tolist(),'scales',scales.tolist(),'integer coefficients',kk.tolist(),flush=True)
    print('  per chain ratios',ff.tolist(),'mean',ff.mean(0).tolist(),'between-chain sd',ff.std(0,ddof=1).tolist(),flush=True)
    return ff

if __name__=='__main__':
    for ii in range(2,len(sys.argv),2):
        p=sectors(sys.argv[ii],203581);w=sectors(sys.argv[ii+1],203582)
        p0=p.mean(0);w0=w.mean(0);ratio=w0/(p0*p0)
        print('relative conditional within-boundary-sector purity estimates',ratio.tolist(),flush=True)
        print('  negative MC Fourier coefficients (not clipped)',int((p0<0).sum()),int((w0<0).sum()),flush=True)
```

## entropy_split_replica_check.py

```python
#!/usr/bin/env python3
"""Independent split-link Haar constraint action and full-region seam
relabel check, all axial and temporal native incidences retained."""
from entropy_split_replica_graph import *
from collections import Counter,defaultdict

def check(L,region):
    g=graph(L,True);N,*sp=L;V=len(g['D']);Vs=V//N;E=11*V
    a=np.zeros(Vs,int);a[list(region)]=1
    m=make(L,region,'swap');C=int(m['C']);rg=np.random.default_rng(203590)
    # Literal independent link-halves (one pair for both replicas).
    u=rg.uniform(-np.pi,np.pi,(2,E));halves=rg.uniform(-np.pi,np.pi,(2,C));other=np.empty((2,C));inc=np.empty((2,3*Vs))
    def axial(es):return 3*(es//11)+es%11
    for j,e in enumerate(m['cut']):other[:,j]=u[:,e]-halves[:,j]
    for r in range(2):
        for e in range(11*Vs):
            if e%11>=3:continue
            i,j=g['src'][e],g['dst'][e];ai,aj=a[i],a[j]
            if ai==aj:inc[r,axial(e)]=u[r^ai,e]
            else:
                k=list(m['cut']).index(e);inc[r,axial(e)]=halves[r^ai,k]+other[r^aj,k]
    v=np.r_[u.ravel(),inc[0,list(map(axial,m['cut']))]];ph=m['U']@v
    np.testing.assert_allclose(ph[:2*E].reshape(2,E),u,atol=1e-12)
    np.testing.assert_allclose(ph[2*E:].reshape(2,3*Vs),inc,atol=1e-12)
    # Compare literal endpoint-swapped action directly, with random
    # charge-one and charge-two fields, independent of graph incidence.
    for q in (1,2):
        z=rg.normal(size=(2,V,4))+1j*rg.normal(size=(2,V,4));act=0
        for r in range(2):
            top=z[r].copy()
            for j in region:top[j]=z[1-r,j]
            for e,(i,j) in enumerate(zip(g['src'],g['dst'])):
                w=.125 if e%11>=3 else (.375 if i<Vs else .75)
                dst=top[j] if i//Vs==N-1 and e%11>=3 else z[r,j]
                act+=w*np.sum(abs(dst-np.exp(1j*q*u[r,e])*z[r,i])**2)
                if i<Vs and e%11<3:act+=.375*np.sum(abs(top[j]-np.exp(1j*q*inc[r,axial(e)])*top[i])**2)
        z=z.reshape(2*V,4);b=np.sum(m['weights'][:,None]*abs(z[m['dst']]-np.exp(1j*q*ph)[:,None]*z[m['src']])**2)
        print('literal split-half scalar action q',q,'residual',act-b,flush=True);assert abs(act-b)<1e-10
    t=[];s=[]
    for r in range(2):
        for l,row in enumerate(g['tri']):
            w=u[r].copy()
            if l%2 and l//24//Vs==N-1:
                for e in range(11*Vs):
                    if e%11<3:w[e]=inc[r,axial(e)]
            t.append(row@w)
        for l,row in enumerate(g['sq']):
            s.append(row@u[r])
            if l//3<Vs:
                w=u[r].copy()
                for e in range(11*Vs):
                    if e%11<3:w[e]=inc[r,axial(e)]
                s.append(row@w)
    assert np.max(abs(m['tri']@ph-t))<1e-12 and np.max(abs(m['sq']@ph-s))<1e-12
    print('literal split-half triangle and square residuals',np.max(abs(m['tri']@ph-t)),np.max(abs(m['sq']@ph-s)),flush=True)

def full(L):
    N,*sp=L;Vs=np.prod(sp);m=make(L,tuple(range(Vs)),'swap');g=graph((2*N,*sp),True);V=N*Vs
    sites=list(product(*(range(v) for v in L)));allsite=list(product(*(range(v) for v in (2*N,*sp))));ix={x:i for i,x in enumerate(allsite)}
    perm=[]
    for r in range(2):
        for t,*x in sites:perm.append(ix[(r*N+t,*tuple((np.array(x)+r*N//2)%sp))])
    ep=(np.array(perm)[:,None]*11+np.arange(11)[None,:]).ravel();ip=np.argsort(ep);vp=np.argsort(perm)
    # Whole-region swap equals one doubled positive screw trace.
    assert Counter(map(tuple,(m['tri']@m['U'])[:,ip]))==Counter(map(tuple,g['tri']))
    s=defaultdict(float)
    for row,k in zip((m['sq']@m['U'])[:,ip],m['sw']):s[tuple(row)]+=k
    gg=defaultdict(float)
    for row in g['sq']:gg[tuple(row)]+=.5
    assert s==gg
    ww=np.tile([.75]*3+[.125]*8,len(g['D']));Q=(g['D']*ww)@g['D'].T
    assert np.max(abs(m['Q0'][vp][:,vp]-Q))<1e-12
    print('exact full-region swap gluing matches doubled positive screw',L,'D',int(m['Ddim']),'h',int(m['hdim']),flush=True)

if __name__=='__main__':
    for L,reg in [((2,2,2,2),(0,)),((4,3,1,1),(0,)),((2,2,2,2),(0,1,2,3))]:check(L,reg);full(L)
    print('all split-link independent assertions passed',flush=True)
```

## entropy_split_replica_width.py

```python
#!/usr/bin/env python3
"""Same-shape finite-radius correction scan. Predicted exponent is
derived from chart dimensions, not fitted. Also full-region global
positive trace with same base normalizer for I2 comparison."""
from entropy_split_replica_eval import *

def old(root,mode):
    m,A=load(root);m['mode']=np.array(mode);m['region']=np.array([0]);m['alpha']=np.array(47.);m['Ddim']=np.array(10*len(m['D'])+1);m['hdim']=np.array(4)
    m['weights']=np.tile([.75]*3+[.125]*8,len(m['D']));m['twist']=np.zeros((1,len(m['weights'])));m['sw']=np.full(len(m['sq']),.5);m['C']=0
    return m,A

if __name__=='__main__':
    base= sys.argv[2];pref=sys.argv[3];m,A=old(base,'base');r=flat_hmc(m,1.,203681,1800);m['screw']=1
    widths=(d*2,d,d/2);cs=np.array([finite(m,A,r,203682,256,w)[0] for w in widths]);print('base width corrections',cs.tolist(),flush=True)
    for key in ('swap_0','single0_0','swap0_0','swap_0123','single0_0123','swap0_0123'):
        mm,AA=load(pref+'_'+key);mode=str(mm['mode']);mm['screw']=1
        if mode=='single0':rr=r
        elif mode=='swap':rr=flat_hmc(mm,1.,203683+int(mm['C']),1800);srec=rr
        else:rr=srec
        c=np.array([finite(mm,AA,rr,203682,256,w)[0] for w in widths]);C=int(mm['C'])
        if mode=='swap':ex=97+C;dc=2*cs-c;last=c
        elif mode=='single0':ex=C;dc=cs-c
        else:ex=C;dc=last-c
        s=-ex*np.log(widths)[:,None]+dc
        print('corrected small-width log ratio slope',key,'expected',ex,'slopes',((s[2]-s[0])/np.log(4)).tolist(),flush=True)
    if len(sys.argv)>4:
        gg,GG=old(sys.argv[4],'global');cc=constant(m,absolute(m,A,203601));gc=constant(gg,absolute(gg,GG,203690));rec=flat_hmc(gg,1.,203692,3600)
        z0=np.load(Path(base)/'active_1.npz')['z'];z1=np.array([v[0] for v in flat_hmc(m,1.,203603,3600)])[:len(z0)];z2=np.array([v[0] for v in rec])[:len(z0)]
        shift=activity_ratio(block_diag(m['Q0'],m['Q0']),gg['Q0'],np.concatenate((z0,z1),axis=1),z2)
        gcorr=finite(gg,GG,rec,203682,256,d)[0];s=2*cc-gc-97*np.log(d)
        print('same-base global S2 leading free',s.tolist(),'g1 chart',(s-shift+2*cs[1,1]-gcorr[1]).tolist(),flush=True)
```
