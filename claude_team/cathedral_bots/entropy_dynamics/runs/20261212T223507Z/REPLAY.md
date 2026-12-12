# Reproduce 20261212T223507Z

Public NOV7 source `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`; save as nov7.py, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd.
Immutable helper sources: [184120Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cb9d217170d404c46723e8cef62434b387e4a5a2/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md) includes entropy_compact_trace.py, entropy_dec_neutral_spectrum.py, entropy_periodic_shape_driver.py, entropy_spatial_torus_rank.py, entropy_periodic_joint_soft.py, entropy_screw_graph_shapes.py, entropy_screw_shape_bridge.py. [203524Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/799e8c955d4c09060855313920d2e12c374c1bee/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T203524Z/REPLAY.md) includes entropy_split_replica_graph.py. [213936Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/5dc366693b55f2666beb3dc31ac17d93ccfd899f/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T213936Z/REPLAY.md) has preceding topology and collision proofs/tests. Copy named Python code blocks plus new code below. No old chains needed. Python3.12.16, NumPy2.3.5, SciPy1.17.0; C++17. Random seeds reproducible modulo library/compiler differences. Initial unsegmented integration retained as a diagnostic failure, final segmented and soft-centered version below.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python entropy_high_seam_223507.py 8 swap
g++ -O3 -std=c++17 entropy_high_shape_sampler.cpp -o entropy_high_shape_sampler
for mode in swap swap0; do
  root=entropy_high_223507_$mode
  python entropy_high_seam_223507.py 96 "$mode" "$root" 3000
  for k in 0 1 2; do
    ./entropy_high_shape_sampler "$root/shape_sparse.txt" $((223550+k)) "$k" "$root/chain_$k.txt" 2>"$root/log_$k.txt"
  done
done
python -u entropy_high_seam_integrate.py nov7.py entropy_high_223507_swap 32 16 223560
python -u entropy_high_seam_integrate.py nov7.py entropy_high_223507_swap 24 8 223570 segmented shifted
python -u entropy_high_seam_integrate.py nov7.py entropy_high_223507_swap0 16 8 223571 segmented shifted
python -u entropy_high_seam_shape_ratio.py nov7.py entropy_high_223507_swap0 entropy_high_223507_swap/radial_223570.npz entropy_high_223507_swap0/radial_223571.npz
python -u entropy_high_seam_portal.py nov7.py entropy_high_223507_swap entropy_high_223507_swap/radial_223570.npz entropy_high_223507_swap0 entropy_high_223507_swap0/radial_223571.npz
python -u entropy_high_seam_crossover.py nov7.py entropy_high_223507_swap entropy_high_223507_swap/radial_223570.npz entropy_high_223507_swap0 entropy_high_223507_swap0/radial_223571.npz
python -u entropy_high_seam_critical.py nov7.py entropy_high_223507_swap entropy_high_223507_swap/radial_223570.npz
```

## entropy_high_seam_223507.py

```python
#!/usr/bin/env python3
"""Sparse exact thin checkerboard split-seam chart, N=2, full native
11 links and 27 faces per original cell (including period-one loops).
All compact holons retained. Works beyond h=98 without negative gamma.
"""
from itertools import product,combinations
from collections import deque
from pathlib import Path
import sys,numpy as np
from scipy.sparse import coo_matrix,csc_matrix,diags
from scipy.sparse.linalg import splu
from scipy.linalg import eigh

def sparse_rows(rows,n):
    i=[];j=[];v=[]
    for k,row in enumerate(rows):
        for a,b in row:i.append(k);j.append(a);v.append(b)
    a=coo_matrix((v,(i,j)),shape=(len(rows),n),dtype=np.int64).tocsr();a.sum_duplicates();a.eliminate_zeros();return a

def make(L,mode='swap'):
    assert L%2==0 and L>=6;N=2;V=2*L;E=11*V;nv=2*V;C=L;extra=C*(2 if mode=='swap0' else 1);J=2*E+extra
    bits=list(product((0,1),repeat=3));A=lambda x:int(x%2==0)
    def site(r,t,x):return r*V+t*L+x%L
    def old(r,t,x,k):return 11*site(r,t,x)+k
    def tmp(s):return 3+bits.index(tuple(s))
    h=4+2*L-1 if mode=='swap0' else 4+L
    hh=np.eye(h,dtype=np.int64);zero=np.zeros(h,np.int64)
    # independent torons hx0,hx1,hy,hz, plus f0[1..L-1],
    # either c and f1=c-f0 or independent f1. Relative gauge f0[0]=0.
    c=np.array([[hh[0],hh[2],hh[3]],[hh[1],hh[2],hh[3]]]);f0=np.vstack((zero,hh[4:4+L-1]))
    f1=hh[4+L-1:4+L-1+L] if mode=='swap0' else hh[-1][None,:]-f0
    f=np.stack((f0,f1));assert f.shape==(2,L,h)
    psrc=[];pdst=[];w=[];rows=[];Hvar=np.zeros((J,h),np.int64);Hocc=[];rep=np.full(J,-1,int);inc={}
    def add(i,j,weight,row,hol):
        t=len(w);psrc.append(i);pdst.append(j);w.append(weight);rows.append(row);Hocc.append(hol);return t
    for r,t,x in product(range(2),range(2),range(L)):
        for k in range(11):
            i=site(r,t,x);v=old(r,t,x,k)
            if k<3:
                y=x+(k==0);j=site(r,t,y);phase=c[r,k]*(int(x==L-1) if k==0 else 1);wt=.375 if t==0 else .75
            else:
                s=bits[k-3];shift=t;raw=x+s[0]-shift;y=raw%L;j=site(r^(A(y) if t else 0),1-t,y)
                phase=c[r,0]*(raw//L)+c[r,1]*(s[1]-shift)+c[r,2]*(s[2]-shift)+(f[r,y] if t else zero);wt=.125
            ix=add(i,j,wt,[(v,1)],phase);assert ix==v;rep[v]=ix;Hvar[v]=phase
    for r,x,k in product(range(2),range(L),range(3)):
        y=(x+(k==0))%L;i=site(r^A(x),0,x);j=site(r^A(y),0,y)
        phase=c[r,k]*(int(x==L-1) if k==0 else 1)+f[r,y]-f[r,x]
        if k!=0:row=[(old(r^A(x),0,x,k),1)];v=None
        elif mode=='swap0' or r==0:
            v=2*E+(r*L+x if mode=='swap0' else x);row=[(v,1)]
        else:v=None;row=[(old(0,0,x,0),1),(old(1,0,x,0),1),(2*E+x,-1)]
        ix=add(i,j,.375,row,phase);inc[r,x,k]=ix
        if v is not None:rep[v]=ix;Hvar[v]=phase
    assert min(rep)>=0
    U=sparse_rows(rows,J);H0=U@Hvar;assert np.array_equal(H0,Hocc)
    src=np.array(psrc);dst=np.array(pdst);wt=np.array(w);P=len(wt);D=sparse_rows([[(i,-1),(j,1)] for i,j in zip(src,dst)],nv).T.tocsr();Dv=D[:,rep]
    assert (U@Dv.T-D.T).nnz==0
    tr=[];sq=[];sw=[]
    for r,t,x in product(range(2),range(2),range(L)):
        for k in range(3):
            for s in bits:
                if s[k]:continue
                ss=list(s);ss[k]=1;y=(x+s[0]-t)%L
                tr.append([(old(r,t,x,k),1),(old(r,t,x+(k==0),tmp(s)),1),(old(r,t,x,tmp(ss)),-1)])
                te=inc[r,y,k] if t else old(r,1,y,k)
                tr.append([(old(r,t,x,tmp(s)),1),(te,1),(old(r,t,x,tmp(ss)),-1)])
        for i,j in combinations(range(3),2):
            terms=[(x,i,1),(x+(i==0),j,1),(x+(j==0),i,-1),(x,j,-1)]
            sq.append([(old(r,t,a,k),b) for a,k,b in terms]);sw.append(.25 if t==0 else .5)
            if t==0:sq.append([(inc[r,a%L,k],b) for a,k,b in terms]);sw.append(.25)
    tri=sparse_rows(tr,P);S=sparse_rows(sq,P)
    assert (D@tri.T).nnz==0 and (D@S.T).nnz==0 and not np.any(tri@H0) and not np.any(S@H0)
    # Gauge tree on independent representative edges. Tree-fix integer
    # holon matrix; extract primitive pin minor by exact unit pivots.
    par=np.arange(nv)
    def root(i):
        while par[i]!=i:i=par[i]
        return i
    tree=[];adj=[[] for _ in range(nv)]
    for k,e in enumerate(rep):
        i,j=src[e],dst[e];a,b=root(i),root(j)
        if a!=b:par[a]=b;tree.append(k);adj[i].append((j,k,1));adj[j].append((i,k,-1))
    assert len(tree)==nv-1
    hf=np.zeros((nv,h),np.int64);seen={0};q=deque([0])
    while q:
        i=q.popleft()
        for j,k,s in adj[i]:
            if j not in seen:seen.add(j);hf[j]=hf[i]-s*Hvar[k];q.append(j)
    Hg=Hvar+Dv.T@hf;assert not np.any(Hg[tree]);ch=np.setdiff1d(np.arange(J),tree)
    B=Hg[ch].T.copy();cp=np.arange(len(ch));rank=0
    for k in range(h):
        p=np.argwhere(abs(B[k:,k:])==1);assert len(p),('nonunit',k)
        i,j=p[0]+k;B[[k,i]]=B[[i,k]];B[:,[k,j]]=B[:,[j,k]];cp[[k,j]]=cp[[j,k]];B[k]*=B[k,k];v=B[:,k].copy();v[k]=0;B-=v[:,None]*B[k];rank+=1
    assert rank==h and np.array_equal(B[:,:h],np.eye(h,dtype=int))
    pin=ch[cp[:h]];shape=ch[cp[h:]];minor=Hg[pin];inv=np.rint(np.linalg.inv(minor)).astype(np.int64);assert np.array_equal(minor@inv,np.eye(h,dtype=int))
    Z=U[:,shape].tocsc();R=(tri@Z).tocsc();F=(S@Z).tocsc();M=len(shape);Ddim=len(ch)
    assert Ddim==J-(nv-1) and M==Ddim-h and np.all(np.diff(R.indptr)>0)
    # For a thin checker each vertex is a component (with y,z loops),
    # W_A rank2: exact reduced rank from previous theorem.
    assert h==(L+4 if mode=='swap' else 2*L+3)
    Q0=(D@diags(wt)@D.T).tocsc();Qc=Q0[1:,1:];lu=splu(Qc)
    WH=wt[:,None]*H0;DH=(D@WH)[1:];G=H0.T@WH-DH.T@lu.solve(DH);G=(G+G.T)/2
    ev=eigh(G,eigvals_only=True);assert ev[0]>1e-10
    print('sparse high seam',L,mode,'D M h',Ddim,M,h,'physical/independent',P,J,'tri/shape nnz',R.shape,R.nnz,'flat G min/max',ev[[0,-1]].tolist(),'pin det unit',flush=True)
    return dict(L=L,mode=mode,V=nv,src=src,dst=dst,weights=wt,H=H0,Z=Z,R=R,F=F,tri=tri,S=S,sw=np.array(sw),U=U,D=D,G=G,Q0=Q0,Ddim=Ddim,M=M,h=h,pin=pin,shape=shape,rep=rep)

def save(m,root,steps):
    p=Path(root);p.mkdir(exist_ok=True);R=m['R'];M=m['M'];
    with (p/'shape_sparse.txt').open('w') as f:
        f.write(f'{R.shape[0]} {M} {steps}\n')
        for j in range(M):
            z=slice(R.indptr[j],R.indptr[j+1]);f.write(str(len(R.indices[z]))+' '+' '.join(f'{i} {v}' for i,v in zip(R.indices[z],R.data[z]))+'\n')
    # Store sparse matrices by named CSR arrays, no object pickle.
    arr={k:v for k,v in m.items() if not hasattr(v,'tocsr')}
    for k in ['Z','R','F','tri','S','U','D','Q0']:
        a=m[k].tocsr();arr[k+'_data']=a.data;arr[k+'_indices']=a.indices;arr[k+'_indptr']=a.indptr;arr[k+'_dims']=a.shape
    np.savez(p/'sparse.npz',**arr)

def load(root):
    from scipy.sparse import csr_matrix
    m=dict(np.load(Path(root)/'sparse.npz'));ks=['Z','R','F','tri','S','U','D','Q0']
    for k in ks:m[k]=csr_matrix((m.pop(k+'_data'),m.pop(k+'_indices'),m.pop(k+'_indptr')),shape=tuple(m.pop(k+'_dims')))
    return m

if __name__=='__main__':
    L=int(sys.argv[1]);m=make(L,sys.argv[2]);
    if len(sys.argv)>3:save(m,sys.argv[3],int(sys.argv[4]))
```

## entropy_high_shape_sampler.cpp

```cpp
// Native sparse triangle-shape sampler in supercritical compact flat
// chart. Shape law product tents only; ZERO inverse-power/gamma.
// Every coordinate line slice and radial slice preserves this law.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
using V=vector<double>;
struct Link{vector<int> ix;V v;};
int main(int argc,char**argv){
 if(argc!=5)return 2;ifstream in(argv[1]);int p,n,steps;in>>p>>n>>steps;vector<Link> ds(n);
 for(auto &a:ds){int m;in>>m;a.ix.resize(m);a.v.resize(m);for(int k=0;k<m;k++)in>>a.ix[k]>>a.v[k];}if(!in)return 3;
 mt19937_64 rng(stoull(argv[2]));uniform_real_distribution<double> uni(0,1);normal_distribution<double> norm(0,1);
 auto U=[&](){return max(uni(rng),numeric_limits<double>::min());};V x(n),r(p);int init=stoi(argv[3]);
 auto calc=[&](){V z(p);for(int j=0;j<n;j++)for(int k=0;k<(int)ds[j].ix.size();k++)z[ds[j].ix[k]]+=x[j]*ds[j].v[k];return z;};
 if(init){for(double &a:x)a=norm(rng);r=calc();double mx=0;for(double a:r)mx=max(mx,abs(a));double s=(init==1?.3:.8)/mx;for(double &a:x)a*=s;r=calc();}
 vector<int> order(n);iota(order.begin(),order.end(),0);long long tries=0,moves=0,radtries=0;double drift=0;
 ofstream out(argv[4]);out<<setprecision(17);
 for(int j=0;j<steps;j++){
  shuffle(order.begin(),order.end(),rng);
  for(int col:order){auto &a=ds[col];double lo=-1e300,hi=1e300,old=0;for(int k=0;k<(int)a.ix.size();k++){double x0=r[a.ix[k]],v=a.v[k];double l=(-1-x0)/v,h=(1-x0)/v;lo=max(lo,min(l,h));hi=min(hi,max(l,h));old+=log1p(-abs(x0));}
   if(!(lo<0&&hi>0))throw runtime_error("slice support");double lev=log(U()),s=0;
   for(int q=0;q<10000;q++){tries++;s=lo+(hi-lo)*U();double z=-old;for(int k=0;k<(int)a.ix.size();k++){double b=abs(r[a.ix[k]]+a.v[k]*s);if(b>=1){z=-INFINITY;break;}z+=log1p(-b);}if(z>=lev)break;if(s<0)lo=s;else hi=s;if(q==9999)throw runtime_error("slice fail");}
   x[col]+=s;for(int k=0;k<(int)a.ix.size();k++)r[a.ix[k]]+=a.v[k]*s;moves++;
  }
  double mx=0,old=0;for(double a:r){mx=max(mx,abs(a));old+=log1p(-abs(a));}double lo=0,hi=1/mx,lev=log(U()),s=1;
  for(int q=0;q<10000;q++){radtries++;s=lo+(hi-lo)*U();double z=(n-1)*log(s)-old;for(double a:r){double b=abs(a*s);if(b>=1){z=-INFINITY;break;}z+=log1p(-b);}if(z>=lev)break;if(s<1)lo=s;else hi=s;if(q==9999)throw runtime_error("radial fail");}
  for(double &a:x)a*=s;for(double &a:r)a*=s;
  if(j%20==0){auto rr=calc();for(int k=0;k<p;k++)drift=max(drift,abs(r[k]-rr[k]));r.swap(rr);}
  if(j>=steps/5&&j%50==0){double vi=0,ss=0;for(double a:r){vi+=abs(a)/(1-abs(a));ss+=a*a;}out<<j<<' '<<vi<<' '<<ss/p;for(double a:x)out<<' '<<a;out<<'\n';}
  if((j+1)%500==0)cerr<<"seed "<<argv[2]<<" sweep "<<j+1<<" tries/move "<<(double)tries/moves<<" drift "<<drift<<'\n';
 }
 cerr<<"COMPLETE seed "<<argv[2]<<" dimensions "<<n<<" moves "<<moves<<" tries/move "<<(double)tries/moves<<" radial trials "<<radtries<<" drift "<<drift<<'\n';
}
```

## entropy_high_seam_integrate.py

```python
#!/usr/bin/env python3
"""Full all-254 Gaussian compact holon integration for high-h thin
checker split. Stable sparse magnetic determinants and exact radial
Jacobi quadrature; shape is independent tent measure only in ref.
Finite-d paired reweight, no alpha<=0 analytic continuation.
"""
from entropy_periodic_joint_soft import *
from entropy_high_seam_223507 import load,make
from scipy.sparse import coo_matrix,diags,eye
from scipy.sparse.linalg import splu
from scipy.special import roots_jacobi,logsumexp
from scipy.special import roots_legendre
import time

def groups():
    z,zc=np.unique(np.round(zp,10),return_counts=True);y,yc=np.unique(np.round(yp,10),return_counts=True)
    return ((1,47,z,zc),(2,2,y,yc))

def matrix(m,a,q):
    src=m['src'];dst=m['dst'];v=m['weights'];n=int(m['V']);e=len(a);ph=np.exp(1j*q*a)
    B=coo_matrix((np.r_[-ph,np.ones(e)],(np.r_[np.arange(e),np.arange(e)],np.r_[src,dst])),shape=(e,n)).tocsr();B.sum_duplicates()
    Q=(B.conj().T@diags(v)@B).tocsc();return B,Q

def ldpos(Q):return np.log(abs(splu(Q.tocsc(),permc_spec='MMD_AT_PLUS_A').U.diagonal())).sum()

def logdet(m,a,q,debug=False):
    B,Q=matrix(m,a,q);v=m['weights'];n=int(m['V']);c=-np.expm1(1j*q*a);# B 1 exact
    bb=(B[:,1:].conj().T@(v*c));s0=np.sum(v*abs(c)**2);lu=splu(Q[1:,1:].tocsc(),permc_spec='MMD_AT_PLUS_A');s=s0-np.vdot(bb,lu.solve(bb)).real
    if not s>0:raise ArithmeticError(('nonpositive stable Schur',s,s0,float(max(abs(a)))))
    l=np.log(abs(lu.U.diagonal())).sum()+np.log(s)
    if debug:
        ref=ldpos(Q);print('stable null q',q,'Schur',s,'ordinary LU diff',ref-l,flush=True)
    return Q,l,s

def action(m,a,base=None):
    l=0.;info=[];n=int(m['V']);I=eye(n,format='csc')
    for q,c,lam,mul in groups():
        Q,ld,s=logdet(m,a,q);l-=c*ld
        ls=np.array([ldpos(Q+l0*I) for l0 in lam]);l-=mul@ls;info.append((ld,s,float(mul@ls)))
    if base is not None:return l-base,info
    return l,info

def base_log(m):
    q=m['Q0'].astype(complex);n=int(m['V']);I=eye(n,format='csc');co=ldpos(q[1:,1:]);l=-49*co-2*np.log(4)
    for _,_,lam,mul in groups():l-=mul@np.array([ldpos(q+u*I) for u in lam])
    return l,co

def check(m):
    t=time.monotonic();rng=np.random.default_rng(223551);h=int(m['h']);x=rng.normal(size=h);x/=np.sqrt(x@m['G']@x);a=m['H']@x;base,co=base_log(m)
    for r in (1e-5,1e-3,.1,.5,1.):
        l,info=action(m,r*a);err=l-base+98*np.log(r)
        print('radial native sparse det diagnostic',str(m['mode']),'r',r,'relative log correction',err,'null q1/q2 log corrections',[info[i][0]-co-2*np.log(r)-i*np.log(4) for i in range(2)],flush=True)
    print('det group count',[(x[0],len(x[2])) for x in groups()],'seconds 5 full eval',time.monotonic()-t,'base normalized log determinant',base,flush=True)

def shape_data(root):
    A=np.array([np.loadtxt(f) for f in sorted(Path(root).glob('chain_*.txt'))]);print('shape virial target/means',A.shape[-1]-3,A[:,:,1].mean(1).tolist(),'triangle square means',A[:,:,2].mean(1).tolist(),flush=True);return A

def shape_center(m,shape):
    # Haar toron translation minimizes quadratic soft energy at fixed
    # curvature (does not change compact domain or physical gain).
    z=m['Z']@shape;D=m['D'];w=m['weights'];Q=m['Q0'][1:,1:].tocsc();lu=splu(Q)
    p=z-D[1:].T@lu.solve((D@(w*z))[1:]);cross=m['H'].T@(w*p);tx=np.linalg.solve(m['G'],cross)
    a=z-m['H']@tx;ap=a-D[1:].T@lu.solve((D@(w*a))[1:]);beta=np.dot(w,ap*ap)
    assert beta>0 and max(abs(m['H'].T@(w*ap)))<1e-7
    return a,float(beta),tx

def nodes(rmax,p,order,seg):
    if not seg:
        z,w=roots_jacobi(order,0,p-1);return (z+1)/2*rmax,np.log(w)-p*np.log(2)+p*np.log(rmax)
    # Numerical integration partitions, not physical choices. Jacobi
    # exactly handles radial power on the initial tiny segment; GL
    # resolves the steep native determinant at intermediate radius.
    pp=np.r_[0,np.array([.005,.01,.02,.04,.08,.16,.32,.64,1.28,2.56,5.12,10.24,20.48,40.96])];pp=np.r_[pp[pp<rmax],rmax];R=[];W=[]
    z0,w0=roots_jacobi(order,0,p-1);R.extend((z0+1)/2*pp[1]);W.extend(np.log(w0)-p*np.log(2)+p*np.log(pp[1]));z,w=roots_legendre(order)
    for lo,hi in zip(pp[1:-1],pp[2:]):
        r=(hi+lo)/2+(hi-lo)*z/2;R.extend(r);W.extend(np.log(w*(hi-lo)/2)+(p-1)*np.log(r))
    return np.array(R),np.array(W)

def radial(m,u,evec,evals,base,order,shape=None,dval=0.,seg=False,shift=False):
    h=int(m['h']);p=h-98;assert p>0
    x=evec@(u/np.sqrt(evals));rmax=pi/max(abs(x));a=m['H']@x
    rr,ww=nodes(rmax,p,order,seg)
    v0=np.zeros(len(a)) if shape is None else dval*(shape_center(m,shape)[0] if shift else m['Z']@shape)
    square=0. if shape is None else np.sum(m['sw']*2*np.sin(dval*(m['F']@shape)/2)**2)
    ll=[];zdata=[]
    for r in rr:
        l,info=action(m,r*a+v0);ll.append(l-base+98*np.log(r)-square);zdata.append([r,float(np.sqrt(np.mean((r*x)**2))),info[0][1],info[1][1]])
    lw=np.array(ll)+ww;ln=logsumexp(lw);p0=np.exp(lw-ln);return ln,p0@np.array(zdata),rmax,np.array(ll)

def run(root,nd,order,seed,seg=False,shift=False):
    m=load(root);check(m);A=shape_data(root);rg=np.random.default_rng(seed);ev,U=eigh(m['G']);base,co=base_log(m);h=int(m['h']);out=[];dirs=[]
    for j in range(nd):
        u=rg.normal(size=h);u/=np.linalg.norm(u);v,obs,rm,ll=radial(m,u,U,ev,base,order,seg=seg)
        out.append(np.r_[v,obs,rm]);dirs.append(u)
        if j%4==0:print('flat angular sample',j,'logI',v,'radial stats',obs.tolist(),'rmax',rm,'delta range',[ll.min(),ll.max()],flush=True)
    R=np.array(out);lw=R[:,0];z=logsumexp(lw)-np.log(nd);w=np.exp(lw-logsumexp(lw));C=h/2*np.log(pi)+np.log(2)-gammaln(h/2)-.5*np.log(ev).sum()-h*np.log(2*pi)
    print('flat compact angular integral mode',str(m['mode']),'directions',nd,'order',order,'logI angular mean',z,'normalized toron log factor relative base',C+z,'ESS',1/(w@w),'weighted radius,rms angle,soft pivots,rmax',(w@R[:,1:]).tolist(),'log weights min/max',[lw.min(),lw.max()],flush=True)
    # Paired exact finite-d radial recomputation (same direction) from
    # independent pure-tent shape chain. Shape normalization cancels.
    # Select 8 directions uniformly by seed (no tuning to weight).
    j0=rg.choice(nd,min(nd,8),replace=False);rows=[]
    for j in j0:
        wshape=A[rg.integers(len(A)),rg.integers(A.shape[1]),3:];u=dirs[j];q0=R[j,0];q=[]
        for dd in (d/2,d,2*d):
            l,o,_,_=radial(m,u,U,ev,base,order,wshape,dd,seg,shift);q.append(l-q0)
        ref=radial(m,u,U,ev,base,2*order,seg=seg)[0]
        print('finite-width paired radial direction',int(j),'flat refinement log diff',ref-q0,'log I(d)/I(0)',q,'shape beta',shape_center(m,wshape)[1],flush=True);rows.append(np.r_[q0,q])
    Y=np.array(rows);a=Y[:,0];v=logsumexp(a[:,None]+Y[:,1:],axis=0)-logsumexp(a)
    print('paired finite-width ratio log (half,base,double)',str(m['mode']),v.tolist(),'paired angular ESS',float(np.exp(2*logsumexp(a)-logsumexp(2*a))),flush=True)
    # No inferred constant if uniform angular proposal unresolved.
    np.savez(Path(root)/f'radial_{seed}.npz',rows=R,dirs=np.array(dirs),finite=Y,logfactor=C+z)

if __name__=='__main__':
    run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),len(sys.argv)>6,len(sys.argv)>7)
```

## entropy_high_seam_shape_ratio.py

```python
#!/usr/bin/env python3
"""Primitive transverse twist density in pure tent shape law. The
checkerboard swap0 has one extra curvature direction eta=sum chi.
Conditional line quadrature avoids subtracting huge shape constants.
"""
from entropy_high_seam_integrate import *
from scipy.optimize import minimize_scalar
from scipy.special import roots_legendre
from entropy_split_replica_graph import make as oldmake

def eta(m):
    L=int(m['L']);V=2*L;E=11*V;p=len(m['weights']);v=np.zeros(p,int)
    for r in range(2):
        for x in range(L):v[2*E+r*3*L+3*x]+=1;v[r*E+11*x]-=1
    assert not np.any(v@m['H']);return np.asarray(v@m['Z']).ravel()

def check_small():
    for mode in ('swap','swap0'):
        m=make(8,mode);o=oldmake((2,8,1,1),tuple(range(0,8,2)),mode)
        assert np.array_equal(m['U'].toarray(),o['U']) and np.array_equal(m['tri'].toarray(),o['tri']) and np.array_equal(m['S'].toarray(),o['sq'])
        assert np.max(abs(m['Q0'].toarray()-o['Q0']))<1e-12 and int(m['h'])==o['hdim']
        print('independent sparse vs old dense literal incidence',mode,'logdetG difference',np.linalg.slogdet(m['G'])[1]-np.linalg.slogdet(o['G'])[1],flush=True)
        assert abs(np.linalg.slogdet(m['G'])[1]-np.linalg.slogdet(o['G'])[1])<1e-8

def cond_density(m,A):
    e=eta(m);assert int(np.gcd.reduce(e))==1;R=m['R'];rr=(R.T@R).tocsc();v=splu(rr).solve(e.astype(float));v/=e@v;rv=R@v;idx=abs(rv)>1e-13;print('eta primitive nonzero coordinates',int(np.count_nonzero(e)),'coeff max',max(abs(e)),'line active rows',idx.sum(),'eta coordinates variance linear direction',e@v,flush=True)
    zz=[];seed=np.random.default_rng(223586)
    for a in A:
        rows=[];checks=[];en=[]
        for row in a[:,3:]:
            s=e@row;x=row-s*v;res=R@x;t=-res[idx]/rv[idx];f=(-1-res[idx])/rv[idx];g=(1-res[idx])/rv[idx];lo=np.minimum(f,g).max();hi=np.maximum(f,g).min();assert lo<s<hi
            en.append(s)
            if not lo<0<hi:rows.append(0.);continue
            def lf(s):return np.log1p(-np.minimum(abs(res+s*rv),1-1e-15)).sum()
            b=minimize_scalar(lambda x:-lf(x),bounds=(lo,hi),method='bounded');peak=lf(b.x)
            # Piecewise smooth concave conditional. Adaptive subcells
            # around mode, quadrature 128 vs256 (not interval-certified).
            def integ(n):
                x,w=roots_legendre(n);z=(lo+hi)/2+(hi-lo)/2*x;f=np.array([lf(vv)-peak for vv in z]);return logsumexp(f+np.log(w))+np.log((hi-lo)/2)+peak
            n1=integ(128);n2=integ(256);checks.append(abs(n1-n2));rows.append(np.exp(lf(0)-n2))
        zz.append(np.mean(rows));print('eta density at0 conditional RB',np.mean(rows),'SE naive',np.std(rows,ddof=1)/np.sqrt(len(rows)),'eta sample mean/std',np.mean(en),np.std(en,ddof=1),'max quad difference',max(checks,default=0),'n',len(rows),flush=True)
    return np.array(zz)

if __name__=='__main__':
    check_small();m=load(sys.argv[2]);A=shape_data(sys.argv[2]);z=cond_density(m,A)
    # Input verified radial run outputs, not a fit. The normalized
    # difference of flat toron integrals uses identical Q0 base factors.
    p=np.load(sys.argv[3]);q=np.load(sys.argv[4]);l0=float(p['logfactor']);l1=float(q['logfactor']);lp=np.log(d)-np.log(2*pi)-np.log(z)+l1-l0
    print('leading swap0/swap electric zero log probability estimates',lp.tolist(),'shape f_eta(0)',z.tolist(),'toron log ratio',l1-l0,'derived width power',1,flush=True)
```

## entropy_high_seam_portal.py

```python
#!/usr/bin/env python3
"""Literal all-active conditional portal ratio on actual high-h graph.
Sparse site-coordinate HMC, exact conditional history elimination,
complex Gaussian transport bridge; all free spectators external exact.
NOT full g1 toron integration: selected quadrature directions only.
"""
from entropy_high_seam_integrate import *
from entropy_screw_shape_bridge import bridge

class Active:
    def __init__(self,m,a):
        self.n=int(m['V']);self.Q=matrix(m,a,1)[1];self.R=matrix(m,a,2)[1];I=eye(self.n,format='csc');self.sol=[splu(self.R+v*I,permc_spec='MMD_AT_PLUS_A') for v in (18.,16.)]
        self.scale=np.sqrt(la+4.)
    def pot(self,x,grad=True):
        z=x/self.scale;f=z@M0.T;h=(f*f)@U
        Gh=np.column_stack((self.sol[0].solve(h[:,:4]),self.sol[1].solve(h[:,4:])))
        W=.25*np.vdot(h,h).real-.5*np.vdot(h,Gh).real
        if not grad:return z,W
        g=self.Q@z+z*la+2*(f.conj()*((.5*h-Gh)@U.T))@M0
        A=.5*(np.vdot(z,self.Q@z).real+np.sum(abs(z)**2*la))+W
        return A,g/self.scale
    def fromz(self,z):return self.pot(z*self.scale,False)[1]

def sample(a,seed,steps):
    rng=np.random.default_rng(seed);x=rng.normal(size=(a.n,len(la)))+1j*rng.normal(size=(a.n,len(la)));x*=.5;s,g=a.pot(x)
    dz=rng.normal(size=x.shape)+1j*rng.normal(size=x.shape);fd=(a.pot(x+1e-6*dz)[0]-a.pot(x-1e-6*dz)[0])/2e-6
    assert abs(fd-np.vdot(dz,g).real)<max(.001,abs(fd)*1e-6)
    acc=0;rec=[];dt=.035
    for i in range(steps):
        p=rng.normal(size=x.shape)+1j*rng.normal(size=x.shape);v=p.copy();y=x.copy();v-=dt*g/2;n=rng.integers(10,19)
        for j in range(n):y+=dt*v;b,h=a.pot(y);v-=dt*h*(.5 if j==n-1 else 1.)
        ll=s+.5*np.vdot(p,p).real-b-.5*np.vdot(v,v).real
        if np.log(rng.random())<ll:x=y;s=b;g=h;acc+=1
        if i>=steps//4 and i%4==0:rec.append(a.pot(x,False))
    w=np.array([v[1] for v in rec])/a.n;print('literal active HMC seed',seed,'accept',acc/steps,'samples',len(rec),'W/site mean and halves',w.mean(),w[:len(w)//2].mean(),w[len(w)//2:].mean(),flush=True)
    return np.array([v[0] for v in rec]),w*a.n

def transport(a,b,z):
    e,u=eigh(a.Q.toarray());f,v=eigh(b.Q.toarray());e=np.maximum(e,0);f=np.maximum(f,0)
    # Complex Gaussian transport with exact covariance normalization.
    x=np.einsum('ij,sjk->sik',u.conj().T,z)*np.sqrt(e[:,None]+la)
    x=np.einsum('ij,sjk->sik',u,x);x=np.einsum('ij,sjk->sik',v.conj().T,x)/np.sqrt(f[:,None]+la)
    return np.einsum('ij,sjk->sik',v,x)

def ratio(a,b,X,Y,Wx,Wy):
    u=transport(a,b,X);v=transport(b,a,Y);assert max(abs(transport(b,a,u[:1])-X[:1]).ravel())<1e-9
    aa=Wx-np.array([b.fromz(z) for z in u]);bb=np.array([a.fromz(z) for z in v])-Wy
    z,ov,es,et=bridge(aa,bb);print('selected holon active log normalized g1 ratio',z,'overlap',ov,'ESS',es,et,'split',[bridge(aa[i::3],bb[i::3])[0] for i in range(3)],'ranges',aa.min(),aa.max(),bb.min(),bb.max(),flush=True)
    return z

if __name__=='__main__':
    for root,radialfile,r in [(sys.argv[2],sys.argv[3],.09),(sys.argv[4],sys.argv[5],.79)]:
        m=load(root);zero=np.zeros(len(m['weights']));ar=Active(m,zero);X,Wx=sample(ar,223600,480)
        ff=np.load(radialfile);u=ff['dirs'][0];e,v=eigh(m['G']);x=v@(u/np.sqrt(e));a=r*(m['H']@x)
        b=Active(m,a);Y,Wy=sample(b,223601,480);z=ratio(ar,b,X,Y,Wx,Wy)
        A=shape_data(root);s=A[0,0,3:];p,beta,tx=shape_center(m,s);c=Active(m,a+d*p);Z,Wz=sample(c,223602,480);z2=ratio(b,c,Y,Z,Wy,Wz)
        print('selected high-h literal conditional portal',str(m['mode']),'radius',r,'beta',beta,'flat nonzero vs joint active logratio',z,'finite width vs same flat',z2,flush=True)
```

## entropy_high_seam_crossover.py

```python
#!/usr/bin/env python3
"""Direct radial finite-width crossover vs soft-null-only prediction.
Exact magnetic log determinants; compact origin-centred radial chart.
Also test other charge-two flat roots, which are NOT deleted.
"""
from entropy_high_seam_integrate import *

def run(root,file,seed):
    m=load(root);A=shape_data(root);ff=np.load(file);rng=np.random.default_rng(seed);h=int(m['h']);p=h-98;e,U=eigh(m['G']);base,_=base_log(m);D=[]
    for j in range(4):
        u=ff['dirs'][j];x=U@(u/np.sqrt(e));a=m['H']@x;R,W=nodes(pi/max(abs(x)),p,8,True);shape=A[j%3,rng.integers(A.shape[1]),3:];b,beta,_=shape_center(m,shape)
        f=np.array([action(m,r*a)[0]-base+98*np.log(r) for r in R]);l0=logsumexp(f+W);vals=[];pred=[]
        for dd in (d/8,d/4,d/2,d,2*d):
            p0=logsumexp(f+W-49*np.log1p(dd*dd*beta/(R*R)))-l0
            square=np.sum(m['sw']*2*np.sin(dd*(m['F']@shape)/2)**2)
            v=np.array([action(m,r*a+dd*b)[0]-base+98*np.log(r)-square for r in R]);l=logsumexp(v+W)-l0
            vals.append(l);pred.append(p0)
        D.append(np.r_[l0,vals]);print('width crossover',str(m['mode']),'direction',j,'beta',beta,'actual',vals,'soft-null-only',pred,'residual',(np.array(vals)-pred).tolist(),flush=True)
    X=np.array(D);z=logsumexp(X[:,0,None]+X[:,1:],axis=0)-logsumexp(X[:,0]);print('width crossover paired mean',str(m['mode']),z.tolist(),'width multiples',[.125,.25,.5,1,2],flush=True)
    # Separate charge-two-only roots: all toron parameters are 0 or pi,
    # so U(1) phases double to trivial. Do not evaluate singular root
    # itself, check determinant scaling on nearby actual connections.
    u=ff['dirs'][0];x=U@(u/np.sqrt(e));a=m['H']@x
    for ix in (0,1,2):
        rootparam=np.zeros(h) if ix==0 else pi*(rng.integers(0,2,size=h));
        if ix==1:rootparam[:]=0;rootparam[0]=pi
        b=m['H']@rootparam;vals=[]
        for r in (.001,.002,.004):
            l,i=action(m,b+r*a);vals.append(l-base)
        print('compact root order diagnostic',str(m['mode']),'root',ix,'nonzero torons',int(np.count_nonzero(rootparam)),'relative logdet weight',vals,'local slopes',(np.diff(vals)/np.log(2)).tolist(),flush=True)
    return z

if __name__=='__main__':
    a=run(sys.argv[2],sys.argv[3],223610);b=run(sys.argv[4],sys.argv[5],223611);r=np.array([.125,.25,.5,1,2]);lw=np.log(r)+b-a
    print('derived electric w0 log relative to leading-at-d reference',lw.tolist(),'local log-slope',np.diff(lw).tolist(), 'slope per log2',(np.diff(lw)/np.log(2)).tolist(),flush=True)
```

## entropy_high_seam_critical.py

```python
#!/usr/bin/env python3
"""Critical h=100 soft determinant correction, evaluated without fitting."""
from entropy_high_seam_integrate import *
from scipy.integrate import quad

if __name__=='__main__':
    root=sys.argv[2];m=load(root);A=shape_data(root)
    B=np.array([[shape_center(m,w[3:])[1] for w in chain] for chain in A]);
    print('beta mean by chain',B.mean(1).tolist(),'pooled mean',B.mean(),'pooled range',[B.min(),B.max()])
    R=np.load(sys.argv[3]);ir=np.exp(logsumexp(R['rows'][:,0])-np.log(len(R['rows'])))
    print('critical radial normalizer',ir,'estimated coefficient',49*B.mean()/ir,'native d',d,'leading log correction estimate at native d',-49*B.mean()/ir*d*d*np.log(1/d))
    # Integral on r in [0,1]; in x=log(r), integrand r^2 * expm1(-49 log(1+b/r^2)).
    # Truncation at x=-100 is bounded by exp(-200)/2.
    for dd in (1e-4,1e-6,1e-9,1e-12):
        beta=B.mean();b=beta*dd*dd
        fun=lambda x: np.exp(2*x)*np.expm1(-49*np.logaddexp(0,np.log(b)-2*x))/b
        z,err=quad(fun,-100,0,points=[np.log(b)/2],epsabs=1e-9)
        print('local scaled integral',dd,z,'log-leading ratio',z/(-49*np.log(1/dd)),'quad absolute error',err)
```

