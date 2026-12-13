# Reproduce T1/T2 20261213T003432Z

Public NOV7 source `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, save as nov7.py; SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd verified. Copy named source blocks from immutable previous [223507Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/4942f757e25db1c1ac787a0a318b1f2dc5933ade/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T223507Z/REPLAY.md): entropy_high_seam_223507.py, entropy_high_shape_sampler.cpp, entropy_high_seam_integrate.py and prerequisite L96 swap/swap0 chart + pure shape chain regeneration. [233156Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/d10b87fc5a72260b09eb50733c10ec6fcd16eb6e/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T233156Z/REPLAY.md): entropy_high_folded_233156.py and entropy_high_metric_233156.py. [184120Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cb9d217170d404c46723e8cef62434b387e4a5a2/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md): entropy_compact_trace.py, entropy_dec_neutral_spectrum.py, entropy_periodic_shape_driver.py, entropy_spatial_torus_rank.py, entropy_periodic_joint_soft.py, entropy_screw_graph_shapes.py, entropy_screw_shape_bridge.py. [203524Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/799e8c955d4c09060855313920d2e12c374c1bee/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T203524Z/REPLAY.md): entropy_split_replica_graph.py. Prior [213936Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/5dc366693b55f2666beb3dc31ac17d93ccfd899f/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T213936Z/REPLAY.md) includes earlier topology/collision results. Python3.12.16 NumPy2.3.5 SciPy1.17.0 SymPy, C++17. Host timing/RNG/compiler differences expected. No private source bytes. Same all-254 fields; g=0 numerical. Shape dynamics are computational MCMC only.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
# From 223507Z REPLAY regenerate entropy_high_223507_swap and swap0,
# sparse.npz, shape_sparse.txt and three chain_k.txt each.
g++ -O3 -std=c++17 entropy_high_shape_sampler.cpp -o entropy_high_shape_sampler
python -u entropy_high_tube_003432.py entropy_high_223507_swap entropy_high_223507_swap0
for L in 92 94 98; do
  root=entropy_cross_003432_L$L
  python entropy_high_seam_223507.py "$L" swap "$root" 2400
  for k in 0 1 2; do
    ./entropy_high_shape_sampler "$root/shape_sparse.txt" "$((3432+L*10+k))" "$k" "$root/chain_$k.txt" 2>"$root/log_$k.txt"
  done
done
for L in 92 94 96 98; do
  root=entropy_cross_003432_L$L
  if [ "$L" = 96 ]; then root=entropy_high_223507_swap; fi
  python -u entropy_threshold_crossover_003432.py nov7.py "$root" 12 "$((3500+L))" 8
done
python -u entropy_critical_finitepart_003432.py nov7.py entropy_cross_003432_L94 3594 12 8
for mode in swap swap0; do
  root=entropy_conn_003432_$mode
  python entropy_connected_003432.py 96 "$mode" "$root" 3000
  for k in 0 1 2; do
    ./entropy_high_shape_sampler "$root/shape_sparse.txt" "$((3600+k))" "$k" "$root/chain_$k.txt" 2>"$root/log_$k.txt"
  done
done
python -u entropy_square_local_003432.py entropy_high_223507_swap entropy_high_223507_swap0 entropy_cross_003432_L92 entropy_cross_003432_L94 entropy_cross_003432_L98 entropy_conn_003432_swap entropy_conn_003432_swap0
python -u entropy_high_tube_003432.py entropy_cross_003432_L92 entropy_cross_003432_L94 entropy_cross_003432_L98 entropy_conn_003432_swap entropy_conn_003432_swap0
g++ -O3 -std=c++17 entropy_connected_aux_sampler_003432.cpp -o entropy_connected_aux_sampler_003432
for mode in swap swap0; do
  root=entropy_conn_003432_$mode
  python entropy_connected_aux_003432.py "$root" 1600
  a=46; if [ "$mode" = swap0 ]; then a=45.5; fi
  for k in 0 1; do
    ./entropy_connected_aux_sampler_003432 "$root/aux_003432.txt" "$a" "$((3700+k))" "$k" "$root/aux_${a}_$k.txt" 2>"$root/aux_${a}_$k.log"
  done
  for a in 4 8 16 24 32 40; do
    for k in 0 1; do
      ./entropy_connected_aux_sampler_003432 "$root/aux_003432.txt" "$a" "$((3800+a*2+k))" "$k" "$root/aux_${a}_$k.txt" 2>"$root/aux_${a}_$k.log"
    done
  done
done
python -u entropy_connected_ratio_003432.py nov7.py entropy_conn_003432_swap entropy_conn_003432_swap0
python -u entropy_connected_coarea_003432.py nov7.py entropy_conn_003432_swap0 entropy_conn_003432_swap
root=entropy_conn_003432_swap0
python entropy_connected_aux_003432.py "$root" 8000
for k in 0 1 2 3; do
  ./entropy_connected_aux_sampler_003432 "$root/aux_003432.txt" 45.5 "$((4000+k))" "$((k%2))" "$root/long_45.5_$k.txt" 2>"$root/long_45.5_$k.log"
done
python -u entropy_connected_coarea_003432.py nov7.py entropy_conn_003432_swap0 entropy_conn_003432_swap long 4
python -u entropy_connected_reverse_003432.py nov7.py entropy_conn_003432_swap0 entropy_conn_003432_swap
python entropy_connected_aux_global_003432.py "$root"
g++ -O3 -std=c++17 entropy_connected_aux_global_sampler_003432.cpp -o entropy_connected_aux_global_sampler_003432
for k in 0 1 2 3; do
  ./entropy_connected_aux_global_sampler_003432 "$root/aux_003432.txt" 45.5 "$((4100+k))" "$((k%2))" "$root/global_45.5_$k.txt" "$root/global_003432.txt" 2>"$root/global_45.5_$k.log"
done
python -u entropy_connected_coarea_003432.py nov7.py entropy_conn_003432_swap0 entropy_conn_003432_swap global 4
python -u entropy_connected_stress_003432.py nov7.py entropy_conn_003432_swap entropy_conn_003432_swap0
```
All commands executed, some in parallel. Initial square script omitted repeated physical occurrences and was repaired; final code below. First thermodynamic ladder computed but inconsistent with direct coarea; not claimed as final. See report and exact numeric outputs.

## entropy_high_tube_003432.py

```python
#!/usr/bin/env python3
"""Exact compact tube certificate for the actual sparse native seam chart.
Select an integer unit determinant maximal row minor using sparse unit
elimination. Verify every dependent row as an exact integer combination.
No floating rank or assumed absence of wrapped branches."""
from entropy_high_seam_223507 import load,make
import heapq,sys,time
import numpy as np
from scipy.sparse.linalg import splu

def unit_minor(A):
    A=A.tocsr();n,m=A.shape;rows=[dict(zip(A.indices[A.indptr[i]:A.indptr[i+1]].tolist(),A.data[A.indptr[i]:A.indptr[i+1]].tolist())) for i in range(n)];cols=[set() for _ in range(m)];heap=[];active=np.ones(n,bool)
    for i,r in enumerate(rows):
        if r:heap.append((len(r),i))
        for j in r:cols[j].add(i)
    heapq.heapify(heap);I=[];J=[];maxfill=0;maxentry=0
    while len(I)<m:
        bad=[]
        while heap:
            k,i=heapq.heappop(heap)
            if not active[i] or k!=len(rows[i]) or k==0:continue
            js=[j for j,v in rows[i].items() if abs(v)==1]
            if js:break
            bad.append((k,i))
        else:raise ArithmeticError(('no unit pivot',len(I),len(bad)))
        for v in bad:heapq.heappush(heap,v)
        r=rows[i];j=min(js,key=lambda q:(len(cols[q]),q));v=r[j];I.append(i);J.append(j);active[i]=False
        affected=list(cols[j]-{i});
        for q in r:cols[q].discard(i)
        for z in affected:
            zz=rows[z];a=zz[j]*v
            for q,b in r.items():
                old=zz.get(q,0);new=old-a*b
                if new:
                    zz[q]=new;cols[q].add(z);maxentry=max(maxentry,abs(new))
                elif old:del zz[q];cols[q].discard(z)
            assert j not in zz
            maxfill=max(maxfill,len(zz));heapq.heappush(heap,(len(zz),z))
        assert not cols[j]
    assert len(set(I))==m and len(set(J))==m and all(not rows[i] for i in range(n) if active[i]);print('exact sparse unit minor',A.shape,'pivots',len(I),'max row fill',maxfill,'max integer entry',maxentry,flush=True)
    return np.array(I),np.array(J)

def combination_bound(B,A,lu):
    # Float solve proposes integer combinations only. Every candidate is
    # then checked in exact int64 arithmetic (with explicit overflow bound).
    B=B.tocsr();A=A.tocsr();mx=0;nn=0;hist={};err=0.;maxcoef=0;m=A.shape[0];maxa=max(abs(A.data));maxrow=max(np.diff(A.indptr))
    for i in range(0,B.shape[0],64):
        C=lu.solve(B[i:i+64].T.toarray().astype(float)).T;Y=np.rint(C).astype(np.int64);err=max(err,float(np.max(abs(C-Y))));coef=int(np.max(abs(Y)));assert m*maxa*coef<2**62
        assert np.array_equal((A.T@Y.T).T,B[i:i+64].toarray()),('nonexact coefficients',i)
        norm=np.sum(abs(Y),axis=1);mx=max(mx,int(norm.max()));nn+=np.count_nonzero(Y);maxcoef=max(maxcoef,coef)
        for k in norm:hist[int(k)]=hist.get(int(k),0)+1
    print('exact row combinations',B.shape,'max l1',mx,'max coef',maxcoef,'nonzeros',nn,'float proposal err',err,'largest norms',sorted(hist.items())[-10:],flush=True);return mx

def check(m):
    t=time.monotonic();R=m['R'].tocsr();I,J=unit_minor(R);A=R[I];lu=splu(A.T.astype(float).tocsc(),permc_spec='COLAMD');r=combination_bound(R,A,lu);sq=combination_bound(m['F'],A,lu)
    b=.0005609749687209334;limit=2*np.pi/(r+1);print('tube certificate',int(m['L']),str(m['mode']),'strict width upper',limit,'test width',b,'margin',limit/b,'max square flux',sq*b,'elapsed',time.monotonic()-t,flush=True);assert b<limit
    return I,J

if __name__=='__main__':
    for root in sys.argv[1:]:
        m=load(root);I,J=check(m);np.savez(root+'/tube_003432.npz',row=I,col=J)
```

## entropy_square_local_003432.py

```python
#!/usr/bin/env python3
"""Literal local square boundary = <=4 signed actual triangle rows.
Exact incidence identities; global flux tube certified separately."""
from entropy_high_seam_223507 import load
import numpy as np,sys,itertools

def check(m):
    T=m['tri'].tocsr();TC=T.tocsc();S=m['S'].tocsr();weights=m['sw'];hist={};n=0;L=int(m['L']);V=2*L;E=11*V
    # Reconstruct the four occurrences before periodic-loop cancellation.
    paths=[]
    for r,t,x in itertools.product(range(2),range(2),range(L)):
        for a,b in itertools.combinations(range(3),2):
            terms=[(x,a,1),(x+(a==0),b,1),(x+(b==0),a,-1),(x,b,-1)]
            paths.append([(11*(r*V+t*L+y%L)+k,s) for y,k,s in terms]);
            if t==0:paths.append([(2*E+3*(r*L+y%L)+k,s) for y,k,s in terms])
    assert len(paths)==S.shape[0]
    for i,path in enumerate(paths):
        js=S.indices[S.indptr[i]:S.indptr[i+1]];cs=S.data[S.indptr[i]:S.indptr[i+1]];row=dict(zip(js,cs));opts=[]
        for j,c in path:
            sl=slice(TC.indptr[j],TC.indptr[j+1]);opts.append([(int(r),int(c*t)) for r,t in zip(TC.indices[sl],TC.data[sl]) if abs(t)==1]);assert opts[-1]
        found=False
        for z in itertools.product(*opts):
            R={}
            for r,sign in z:
                for j,c in zip(T.indices[T.indptr[r]:T.indptr[r+1]],T.data[T.indptr[r]:T.indptr[r+1]]):R[j]=R.get(j,0)+sign*c
            if {j:c for j,c in R.items() if c}==row:found=True;break
        assert found,('square fails local relation',i,row)
        hist[len(js)]=hist.get(len(js),0)+1;n+=(16 if len(js) else 0)*weights[i]
    d=.0005609749687209334;print('exact local square triangle identity',int(m['L']),str(m['mode']),'number by triangle count',hist,'uniform square action upper bound',.5*d*d*n,'min relative square factor',np.exp(-.5*d*d*n),flush=True)

if __name__=='__main__':
    for r in sys.argv[1:]:check(load(r))
```

## entropy_threshold_crossover_003432.py

```python
#!/usr/bin/env python3
"""Actual compact all-field determinant on both sides of h=98, same
native thin checker and finite width. Stable arbitrary even/odd cyclic
Schur elimination, radial nodes adapted to d*sqrt(beta), no gamma
continuation, target insertion, or soft approximation in actual weights."""
from entropy_high_folded_233156 import *
from scipy.special import betaln

class FastAny(Fast):
    @staticmethod
    def cyclic(D,F):
        z=np.zeros(len(D));herm=lambda x:x.conj().swapaxes(-1,-2)
        while D.shape[1]>3:
            n=D.shape[1];idx=np.arange(1,n,2);A=D[:,idx];L=F[:,idx-1];R=F[:,idx];sg,ld=np.linalg.slogdet(A);assert np.max(abs(sg-1))<1e-8;z+=ld.sum(axis=1)
            invL=np.linalg.solve(A,herm(L));invR=np.linalg.solve(A,R)
            k=len(idx);D1=D[:,::2].copy();nr=D1.shape[1];D1[:,:k]-=L@invL;D1[:,(np.arange(k)+1)%nr]-=herm(R)@invR;F1=np.empty_like(D1);F1[:,:k]=-L@invR
            if n%2:F1[:,-1]=F[:,-1]
            D,F=D1,F1
        n=D.shape[1];M=np.zeros((len(D),4*n,4*n),complex)
        for j in range(n):
            M[:,4*j:4*j+4,4*j:4*j+4]=D[:,j];i=(j+1)%n;M[:,4*j:4*j+4,4*i:4*i+4]+=F[:,j];M[:,4*i:4*i+4,4*j:4*j+4]+=herm(F[:,j])
        sg,ld=np.linalg.slogdet(M);assert np.max(abs(sg-1))<1e-8;return z+ld

def radnodes(rmax,h,b,order):
    # b=D sqrt(beta). Geometric log-r intervals including the exact
    # integral near r=0 by a Jacobi rule with radial p=h.
    step=b/4;pp=[0.]
    while step<rmax:pp.append(step);step*=2
    pp.append(rmax);R=[];W=[]
    x,w=roots_jacobi(order,0,h-1);R.extend((x+1)*pp[1]/2);W.extend(np.log(w)+h*np.log(pp[1]/2));x,w=roots_legendre(order)
    for a,c in zip(pp[1:-1],pp[2:]):
        lo,hi=np.log(a),np.log(c);s=(lo+hi)/2+(hi-lo)*x/2;R.extend(np.exp(s));W.extend(np.log(w*(hi-lo)/2)+h*s)
    return np.array(R),np.array(W)

def calc(f,u,shape,width,order):
    m=f.m;x=f.invroot@u;a=m['H']@x;v,beta,_=shape_center(m,shape);b=width*np.sqrt(beta);z=width*v;rmax=pi/max(abs(x));rr,ww=radnodes(rmax,f.h,b,order);sq=np.sum(m['sw']*2*np.sin(width*(m['F']@shape)/2)**2)
    W=np.array([f.logweight(z+r*a)[0]-sq for r in rr])+ww;l=logsumexp(W);p=np.exp(W-l)
    # Pure zero-mode radial model truncated only for diagnostics at
    # fixed R; not the actual result and not used to tune parameters.
    lead=-49*np.log(rr*rr+b*b)+ww;soft=logsumexp(lead)
    if f.h<98:asym=(f.h-98)*np.log(b)+betaln(f.h/2,49-f.h/2)-np.log(2)
    elif f.h==98:asym=np.log(np.log(rmax/b)-.5*np.sum(1/np.arange(1,49))) if np.log(rmax/b)>.5*np.sum(1/np.arange(1,49)) else np.nan
    else:asym=np.nan
    return l+f.pref,float(p@rr),soft+f.pref,asym+f.pref,beta,len(rr)

def run(root,n,seed,order):
    f=FastAny(load(root));f.check();A=shape_data(root);rng=np.random.default_rng(seed);rows=[];t=time.monotonic();widths=d*np.array([1,1/8,1/64,1/512]);
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];vals=np.array([calc(f,u,shape,w,order) for w in widths]);rows.append(vals)
        print('threshold ray',int(f.m['L']),f.h,j,'logJ radius soft asym beta n',vals.tolist(),'elapsed',time.monotonic()-t,flush=True)
        if j==0:
            v=calc(f,u,shape,widths[0],order*2);print('radial order comparison',order,order*2,'log diff',v[0]-vals[0,0],flush=True)
    X=np.array(rows);L=logsumexp(X[:,:,0],axis=0)-np.log(n);E=np.exp(2*logsumexp(X[:,:,0],axis=0)-logsumexp(2*X[:,:,0],axis=0));slope=np.diff(L)/np.log(8);print('threshold complete',int(f.m['L']),f.h,'widths',widths.tolist(),'logJ',L.tolist(),'log-slope per log inverse d',slope.tolist(),'ESS',E.tolist(),'log sum soft', (logsumexp(X[:,:,2],axis=0)-np.log(n)).tolist(),'log asym', (logsumexp(X[:,:,3],axis=0)-np.log(n)).tolist(),flush=True)
    np.savez(Path(root)/f'crossover_003432_{seed}.npz',rows=X,widths=widths,logJ=L,ess=E,pref=f.pref)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_critical_finitepart_003432.py

```python
#!/usr/bin/env python3
"""Independent h=98 finite part from exact flat toron determinant;
coefficient and constant derived, not regressed from finite-d data."""
from entropy_threshold_crossover_003432 import *

def run(root,seed,n,order):
    f=FastAny(load(root));assert f.h==98;A=shape_data(root);rng=np.random.default_rng(seed);vals=[];bs=[]
    for j in range(n):
        u=rng.normal(size=f.h);u/=np.linalg.norm(u);shape=A[j%len(A),rng.integers(A.shape[1]),3:];x=f.invroot@u;a=f.m['H']@x;rmax=pi/max(abs(x));_,beta,_=shape_center(f.m,shape)
        def finitepart(lo,order):
            # d log r integral of exp(ell)-1. The omitted [0,lo]
            # local error is O(lo^2); check two lo/order choices.
            pp=np.r_[np.arange(np.log(lo),np.log(rmax),np.log(2)),np.log(rmax)];z,w=roots_legendre(order);q=0.
            for l,r in zip(pp[:-1],pp[1:]):
                R=np.exp((l+r)/2+(r-l)*z/2);v=np.array([f.logweight(s*a)[0]+98*np.log(s) for s in R]);q+=(r-l)/2*(w@np.expm1(v))
            return np.log(rmax)+q
        c=finitepart(1e-5,order);v=c-.5*np.log(beta)-.5*np.sum(1/np.arange(1,49));vals.append(v);bs.append(beta);print('critical independently derived finite part',j,'ray flat finite part',c,'beta',beta,'total constant',v,'refinement',finitepart(1e-6,2*order)-c if j==0 else None,flush=True)
    V=np.array(vals);t=np.load(Path(root)/f'crossover_003432_{seed}.npz');R=np.exp(t['logJ']-f.pref);l=np.log(1/t['widths']);pred=l+V.mean();print('h98 exact asymptotic leading coefficient 1','independent constant',V.mean(),'sample SD',V.std(ddof=1),'actual radial mean',R.tolist(),'predicted affine log radial mean',pred.tolist(),'difference',(R-pred).tolist(),'observed slopes',(np.diff(R)/np.diff(l)).tolist(),flush=True)

if __name__=='__main__':run(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
```

## entropy_connected_003432.py

```python
#!/usr/bin/env python3
"""Sparse exact thin connected split-seam chart, N=2, full native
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
    assert L%2==0 and L>=6;N=2;V=2*L;E=11*V;nv=2*V;C=2;extra=C*(2 if mode=='swap0' else 1);J=2*E+extra
    bits=list(product((0,1),repeat=3));A=lambda x:int(x<L//2);cuts=[x for x in range(L) if A(x)!=A((x+1)%L)];ci={x:i for i,x in enumerate(cuts)};assert len(cuts)==2
    def site(r,t,x):return r*V+t*L+x%L
    def old(r,t,x,k):return 11*site(r,t,x)+k
    def tmp(s):return 3+bits.index(tuple(s))
    h=7 if mode=='swap0' else 6
    hh=np.eye(h,dtype=np.int64);zero=np.zeros(h,np.int64)
    # independent torons hx0,hx1,hy,hz, plus f0[1..L-1],
    # either c and f1=c-f0 or independent f1. Relative gauge f0[0]=0.
    c=np.array([[hh[0],hh[2],hh[3]],[hh[1],hh[2],hh[3]]]);f0=np.stack([zero if A(x) else hh[4] for x in range(L)])
    f1=np.stack([hh[5] if A(x) else hh[6] for x in range(L)]) if mode=='swap0' else hh[-1][None,:]-f0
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
        if k!=0 or x not in ci:row=[(old(r^A(x),0,x,k),1)];v=None
        elif mode=='swap0' or r==0:
            v=2*E+(r*C+ci[x] if mode=='swap0' else ci[x]);row=[(v,1)]
        else:v=None;row=[(old(0,0,x,0),1),(old(1,0,x,0),1),(2*E+ci[x],-1)]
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
    # For a contiguous half ring A,B each connected (with y,z loops),
    # W_A rank2: exact reduced rank from previous theorem.
    assert h==(6 if mode=='swap' else 7)
    Q0=(D@diags(wt)@D.T).tocsc();Qc=Q0[1:,1:];lu=splu(Qc)
    WH=wt[:,None]*H0;DH=(D@WH)[1:];G=H0.T@WH-DH.T@lu.solve(DH);G=(G+G.T)/2
    ev=eigh(G,eigvals_only=True);assert ev[0]>1e-10
    print('sparse connected seam',L,mode,'D M h',Ddim,M,h,'physical/independent',P,J,'tri/shape nnz',R.shape,R.nnz,'flat G min/max',ev[[0,-1]].tolist(),'pin det unit',flush=True)
    return dict(L=L,C=C,mode=mode,V=nv,src=src,dst=dst,weights=wt,H=H0,Z=Z,R=R,F=F,tri=tri,S=S,sw=np.array(sw),U=U,D=D,G=G,Q0=Q0,Ddim=Ddim,M=M,h=h,pin=pin,shape=shape,rep=rep)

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

## entropy_connected_aux_003432.py

```python
#!/usr/bin/env python3
"""Gaussian auxiliary block for shape density tent(w)*beta(w)^(-alpha).
The sparse raw lift Z, local gauge D and harmonic H are retained; no
dense shape quadratic matrix. Auxiliary s and gauge/holon y exactly
conditionally sampled in C++ block Gibbs. Inputs are geometry only."""
from entropy_high_seam_223507 import load
import numpy as np,sys
from pathlib import Path
from scipy.sparse import hstack,diags,csc_matrix
from scipy.linalg import cholesky

def main(root,steps):
    m=load(root);R=m['R'].tocsc();Z=m['Z'].tocsc();P=hstack((m['D'][1:].T,csc_matrix(m['H'])),format='csc');w=m['weights'];K=(P.T@diags(w)@P).toarray();L=cholesky(K,lower=True)
    assert max(abs(K-L@L.T).ravel())<1e-9
    with open(Path(root)/'aux_003432.txt','w') as f:
        print(R.shape[0],R.shape[1],Z.shape[0],P.shape[1],steps,file=f);print(*w,file=f)
        for A in (R,Z,P):
            for j in range(A.shape[1]):
                s=slice(A.indptr[j],A.indptr[j+1]);print(len(A.indices[s]),' '.join(f'{i} {v}' for i,v in zip(A.indices[s],A.data[s])),file=f)
        for i in range(len(L)): print(*L[i,:i+1],file=f)
    print('aux sparse blocks',root,'shapes R/Z/P',R.shape,Z.shape,P.shape,'nnz',R.nnz,Z.nnz,P.nnz,'min Cholesky pivot',min(np.diag(L)),flush=True)

if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
```

## entropy_connected_aux_sampler_003432.cpp

```cpp
// Exact invariant auxiliary-block slice sampler, conditional Gaussian
// gauge+holon lift. No fitted physical parameters; seed and transition
// count affect numerical accuracy alone. alpha>0.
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
using namespace std;using V=vector<double>;
struct Col{vector<int> i;V v;};
void read(istream &f,vector<Col> &A){for(auto &a:A){int n;f>>n;a.i.resize(n);a.v.resize(n);for(int j=0;j<n;j++)f>>a.i[j]>>a.v[j];}}
void add(V &v,const Col &a,double s){for(int j=0;j<(int)a.i.size();j++)v[a.i[j]]+=s*a.v[j];}
V mult(const vector<Col>&A,const V &x,int n){V v(n);for(int j=0;j<(int)A.size();j++)add(v,A[j],x[j]);return v;}
int main(int argc,char**argv){
 if(argc!=6)return 2;ifstream f(argv[1]);int nr,n,ne,ny,steps;f>>nr>>n>>ne>>ny>>steps;V wt(ne);for(auto &v:wt)f>>v;vector<Col> R(n),Z(n),P(ny);read(f,R);read(f,Z);read(f,P);vector<V> L(ny);for(int i=0;i<ny;i++){L[i].resize(i+1);for(auto &v:L[i])f>>v;}if(!f)return 3;
 double alpha=stod(argv[2]);if(!(alpha>0&&2*alpha<n))return 4;mt19937_64 rng(stoull(argv[3]));uniform_real_distribution<double> uni(0,1);normal_distribution<double> normal(0,1);gamma_distribution<double> gamma(alpha,1.);auto U=[&](){return max(uni(rng),numeric_limits<double>::min());};
 auto backward=[&](V b){for(int i=ny-1;i>=0;i--){b[i]/=L[i][i];for(int j=0;j<i;j++)b[j]-=L[i][j]*b[i];}return b;};
 auto energy=[&](const V &r){double z=0;for(int j=0;j<ne;j++)z+=wt[j]*r[j]*r[j];return z;};
 auto projection=[&](const V &r){V b(ny);for(int j=0;j<ny;j++)for(int k=0;k<(int)P[j].i.size();k++){int i=P[j].i[k];b[j]-=wt[i]*P[j].v[k]*r[i];}for(int i=0;i<ny;i++){for(int j=0;j<i;j++)b[i]-=L[i][j]*b[j];b[i]/=L[i][i];}return backward(b);};
 V x(n);for(auto &v:x)v=normal(rng);V tr=mult(R,x,nr);double mx=0;for(double v:tr)mx=max(mx,abs(v));double sc=(stoi(argv[4])==0?.3:.8)/mx;for(auto &v:x)v*=sc;tr=mult(R,x,nr);V raw=mult(Z,x,ne);vector<int> order(n);iota(order.begin(),order.end(),0);ofstream out(argv[5]);out<<setprecision(17);long long trials=0,moves=0;double drift=0;
 for(int it=0;it<steps;it++){
  // Block draw s|w~Gamma(alpha,1/beta), y|w,s Gaussian with mean
  // -K^-1 P^T W Zw and covariance (2s K)^-1.
  V y=projection(raw),p=mult(P,y,ne);for(int k=0;k<ne;k++)p[k]+=raw[k];double beta=energy(p),s=gamma(rng)/beta;V z(ny);for(auto &a:z)a=normal(rng)/sqrt(2*s);z=backward(z);for(int j=0;j<ny;j++)y[j]+=z[j];V r=mult(P,y,ne);for(int j=0;j<ne;j++)r[j]+=raw[j];
  shuffle(order.begin(),order.end(),rng);
  for(int j:order){auto &a=R[j];auto &b=Z[j];double lo=-1e300,hi=1e300,old=0,lin=0,quad=0;for(int k=0;k<(int)a.i.size();k++){double w=tr[a.i[k]],v=a.v[k],l=(-1-w)/v,h=(1-w)/v;lo=max(lo,min(l,h));hi=min(hi,max(l,h));old+=log1p(-abs(w));}for(int k=0;k<(int)b.i.size();k++){int i=b.i[k];lin+=wt[i]*b.v[k]*r[i];quad+=wt[i]*b.v[k]*b.v[k];}if(!(lo<0&&hi>0))throw runtime_error("invalid support");double level=log(U()),u=0;
   for(int k=0;k<10000;k++){trials++;u=lo+(hi-lo)*U();double v=-old-s*(2*u*lin+u*u*quad);for(int q=0;q<(int)a.i.size();q++){double b=abs(tr[a.i[q]]+u*a.v[q]);if(b>=1){v=-INFINITY;break;}v+=log1p(-b);}if(v>=level)break;if(u<0)lo=u;else hi=u;if(k==9999)throw runtime_error("slice fail");}
   x[j]+=u;add(tr,a,u);add(raw,b,u);add(r,b,u);moves++;
  }
  // Discard auxiliaries, then exact collapsed radial conditional;
  // beta(t*w)^(-alpha)=t^(-2alpha) beta(w)^(-alpha).
  double vmax=0,old=0;for(double v:tr){vmax=max(vmax,abs(v));old+=log1p(-abs(v));}double lo=0,hi=1/vmax,lev=log(U()),t=1;
  for(int k=0;k<10000;k++){t=lo+(hi-lo)*U();double v=(n-1-2*alpha)*log(t)-old;for(double a:tr){double x=abs(t*a);if(x>=1){v=-INFINITY;break;}v+=log1p(-x);}if(v>=lev)break;if(t<1)lo=t;else hi=t;if(k==9999)throw runtime_error("radial fail");}
  for(auto &v:x)v*=t;for(auto &v:tr)v*=t;for(auto &v:raw)v*=t;
  if(it%20==0){V tt=mult(R,x,nr),rr=mult(Z,x,ne);for(int k=0;k<nr;k++)drift=max(drift,abs(tt[k]-tr[k]));for(int k=0;k<ne;k++)drift=max(drift,abs(rr[k]-raw[k]));tr.swap(tt);raw.swap(rr);}
  if(it>=steps/4&&it%25==0){double vi=0;for(double a:tr)vi+=abs(a)/(1-abs(a));y=projection(raw);p=mult(P,y,ne);for(int k=0;k<ne;k++)p[k]+=raw[k];beta=energy(p);out<<it<<' '<<vi<<' '<<beta;for(auto v:x)out<<' '<<v;out<<'\n';}
  if((it+1)%500==0)cerr<<"aux alpha "<<alpha<<" seed "<<argv[3]<<" sweep "<<it+1<<" last beta "<<beta<<" drift "<<drift<<'\n';
 }
 cerr<<"COMPLETE aux alpha "<<alpha<<" seed "<<argv[3]<<" moves "<<moves<<" trials/move "<<(double)trials/moves<<" max drift "<<drift<<'\n';
}
```

## entropy_connected_ratio_003432.py

```python
#!/usr/bin/env python3
"""Connected matched-size absolute leading w0 via primitive transverse
shape density, tempered beta normalization and exact all-mass finite-d
reweight. No cancellation of unexplained normalizer or regulator fit."""
from entropy_threshold_crossover_003432 import *
from entropy_screw_shape_bridge import bridge
from scipy.special import expit
from scipy.optimize import minimize_scalar

def eta(m):
    L=int(m['L']);V=2*L;E=11*V;v=np.zeros(len(m['weights']),int)
    for r in range(2):
        for x in (L//2-1,L-1):v[2*E+3*(r*L+x)]+=1;v[11*(r*V+x)]-=1
    assert not np.any(v@m['H']);e=np.asarray(v@m['Z']).ravel();assert np.gcd.reduce(e)==1;return e

def density(m,A):
    e=eta(m);R=m['R'];v=splu((R.T@R).tocsc()).solve(e.astype(float));v/=e@v;rv=R@v;ix=abs(rv)>1e-13;print('connected eta exact primitive coefficients',e[e!=0].tolist(),'active triangle rows',int(ix.sum()),flush=True);zs=[]
    for a in A:
        X=[];Q=[]
        for wshape in a[:,3:]:
            s=e@wshape;r=R@(wshape-s*v);p=(-1-r[ix])/rv[ix];q=(1-r[ix])/rv[ix];lo=np.minimum(p,q).max();hi=np.maximum(p,q).min();assert lo<s<hi
            if not lo<0<hi:X.append(0.);continue
            def lf(s):return np.log1p(-np.minimum(abs(r+s*rv),1-1e-15)).sum()
            peak=lf(minimize_scalar(lambda z:-lf(z),bounds=(lo,hi),method='bounded').x)
            vals=[]
            for n in (128,256):
                x,w=roots_legendre(n);z=(lo+hi)/2+(hi-lo)/2*x;v0=np.array([lf(u)-peak for u in z]);vals.append(logsumexp(v0+np.log(w))+np.log((hi-lo)/2)+peak)
            X.append(np.exp(lf(0)-vals[-1]));Q.append(abs(vals[-1]-vals[0]))
        X=np.array(X);zs.append(X.mean());print('connected eta conditional line density',X.mean(),'naive SE',X.std(ddof=1)/np.sqrt(len(X)),'max quad log refinement',max(Q,default=0),flush=True)
    return np.array(zs)

def normalized(root,seed):
    m=load(root);f=FastAny(m);rng=np.random.default_rng(seed);A=shape_data(root);h=int(m['h']);alpha=49-h/2.;vals=[0,4,8,16,24,32,40,alpha];B=[];Bs=[]
    B0=np.array([[shape_center(m,w[3:])[1] for w in a] for a in A]);B.append(B0);print('connected pure beta mean by chains',B0.mean(1).tolist(),flush=True)
    for a in vals[1:]:
        av=f'{a:g}';aa=np.array([np.loadtxt(Path(root)/f'aux_{av}_{k}.txt') for k in (0,1)]);Bs.append(aa);b=aa[:,:,2];B.append(b)
        target=len(aa[0,0])-3-2*a;diff=max(abs(shape_center(m,w[3:])[1]-w[2]) for w in aa[:,::13].reshape(-1,aa.shape[2]));assert diff<1e-8
        print('aux shape alpha',a,'beta means',b.mean(1).tolist(),'ranges',b.min(),b.max(),'virial target',target,'observed',aa[:,:,1].mean(1).tolist(),'beta projection cross-check',diff,flush=True)
    R=[];cum=np.zeros(2)
    for j,(a,b) in enumerate(zip(vals[:-1],vals[1:])):
        delta=b-a;rat=[]
        for k in (0,1):
            z0=-delta*np.log(B[j][k]);z1=-delta*np.log(B[j+1][k]);z,ov,es,et=bridge(z0,z1);fw=logsumexp(z0)-np.log(len(z0));bw=-(logsumexp(-z1)-np.log(len(z1)));rat.append(z);print('beta bridge',a,b,k,'log ratio',z,'forward/backward',fw,bw,'overlap',ov,'ESS',es,et,flush=True)
        cum+=rat;R.append(rat)
    const=h/2*np.log(pi)-.5*np.linalg.slogdet(m['G'])[1]-h*np.log(2*pi)+gammaln(alpha)-gammaln(49.)+(h-98)*np.log(d);logJ=const+cum
    print('connected leading toron normalizer',str(m['mode']),'constant',const,'log E beta^-alpha',cum.tolist(),'logJ',logJ.tolist(),flush=True)
    X=Bs[-1];E=[]
    for k,a in enumerate(X):
        lw=[];chart=[];sr=[]
        for w in a:
            z,beta,_=shape_center(m,w[3:]);s=rng.gamma(alpha)/beta;u=rng.normal(size=h)/np.sqrt(2*s);theta=f.invroot@u;outside=max(abs(d*theta))>=pi;v=d*(z+m['H']@theta);square=np.sum(m['sw']*2*np.sin(d*(m['F']@w[3:])/2)**2);l=f.logweight(v)[0]+98*np.log(d)+49*np.log(beta+u@u)-square
            lw.append(-np.inf if outside else l);chart.append(outside);sr.append(np.sqrt(u@u))
        E.append(logsumexp(lw)-np.log(len(lw)));print('connected actual finite d reweight',str(m['mode']),k,'log factor',E[-1],'range',min(lw),max(lw),'outside',sum(chart),'mean soft r',np.mean(sr),'ESS',np.exp(2*logsumexp(lw)-logsumexp(2*np.array(lw))),flush=True)
    np.savez(Path(root)/'connected_ratio_003432.npz',logJ=logJ,cum=cum,finite=E,bridge=R)
    return logJ+E,logJ,A

if __name__=='__main__':
    j,j0,_=normalized(sys.argv[2],3901);k,k0,A=normalized(sys.argv[3],3902);e=density(load(sys.argv[3]),A);pref=np.log(d/(2*pi*e));print('connected leading log w0', (pref[:,None]+k0-j0).tolist(),'finite d log w0',(pref[:,None]+k-j).tolist(),'finite d correction',((k-k0)-(j-j0)).tolist(),'pure eta density',e.tolist(),flush=True)
```

## entropy_connected_coarea_003432.py

```python
#!/usr/bin/env python3
"""Direct absolute w0 from the normalized swap0 soft shape + holon
distribution, eliminating huge partition-function cancellation. Two
cut twists: one toron Student marginal and one transverse shape line.
Rao--Blackwell conditional density in primitive integer coordinates."""
from entropy_connected_ratio_003432 import *

def run(root,base=None,prefix='aux',count=2):
    m=load(root);h=int(m['h']);assert h==7;alpha=49-h/2.;L=int(m['L']);V=2*L;E=11*V;C=np.zeros((2,len(m['weights'])),int)
    for i,x in enumerate((L//2-1,L-1)):
        for r in range(2):C[i,2*E+3*(r*L+x)]+=1;C[i,11*(r*V+x)]-=1
    assert not np.any(C@m['D'].T);assert np.array_equal(C.sum(0)@m['H'],np.zeros(h,int));assert np.linalg.matrix_rank(C@m['H'])==1
    if base is not None:
        a=load(base);CU=C@m['U'];assert np.array_equal(CU[:,-2:],np.eye(2,dtype=int));X=a['U'][m['rep']];assert (m['U']@X-a['U']).nnz==0 and not np.any(C@a['U']);print('exact primitive cut constraint minor and literal swap embedding',CU[:,-2:].tolist(),'dimension difference',m['U'].shape[1]-a['U'].shape[1],flush=True)
    e=np.asarray(C.sum(0)@m['Z']).ravel();assert np.gcd.reduce(e)==1;R=m['R'];v=splu((R.T@R).tocsc()).solve(e.astype(float));v/=e@v;rv=R@v;idx=abs(rv)>1e-13
    f=FastAny(m);c=C[0]@m['H']@f.invroot;lam=c@c;assert lam>0;zv,bv,_=shape_center(m,v);D=m['D'];wt=m['weights'];lu=splu(m['Q0'][1:,1:].tocsc());proj=lambda x:x-D[1:].T@lu.solve((D@(wt*x))[1:]);pv=proj(zv)
    arr=np.array([np.loadtxt(Path(root)/f'{prefix}_{alpha:g}_{k}.txt') for k in range(count)]);res=[]
    for k,A in enumerate(arr):
        Y=[];err=[];S=[]
        for row in A:
            w=row[3:];s=e@w;wo=w-s*v;r=R@wo;l0=(-1-r[idx])/rv[idx];l1=(1-r[idx])/rv[idx];lo=np.minimum(l0,l1).max();hi=np.maximum(l0,l1).min();assert lo<s<hi
            z,beta,_=shape_center(m,wo);p=proj(z);bc=p@(wt*pv);assert abs(np.dot(wt,p*p)-beta)<1e-8;assert abs(beta+2*s*bc+s*s*bv-row[2])<1e-8
            def lf(t):return np.log1p(-np.minimum(abs(r+t*rv),1-1e-15)).sum()-alpha*np.log(beta+2*t*bc+t*t*bv)
            if not lo<0<hi:Y.append(0.);continue
            peak=lf(minimize_scalar(lambda t:-lf(t),bounds=(lo,hi),method='bounded').x);li=[]
            for n in (128,256):
                x,wt0=roots_legendre(n);ti=(lo+hi)/2+(hi-lo)*x/2;v0=np.array([lf(t)-peak for t in ti]);li.append(logsumexp(v0+np.log(wt0))+np.log((hi-lo)/2)+peak)
            lshape=lf(0)-li[-1];g=C[0]@z;lt=gammaln(alpha+.5)-gammaln(alpha)-.5*np.log(pi*beta*lam)-(alpha+.5)*np.log1p(g*g/(beta*lam));Y.append(np.exp(lshape+lt));err.append(abs(li[0]-li[1]));S.append([s,beta,g,lshape,lt])
        Y=np.array(Y);res.append(Y.mean());print('direct connected coarea',k,'scaled joint density',Y.mean(),'naive SE',Y.std(ddof=1)/np.sqrt(len(Y)),'split halves',[a.mean() for a in np.array_split(Y,2)],'quadrature log diff max',max(err,default=0),'toron variance coeff',lam,'log w0',2*np.log(d/(2*pi))-np.log(Y.mean()),flush=True)
    print('connected leading log w0 direct coarea pooled',2*np.log(d/(2*pi))-np.log(np.mean(res)),'chain-specific',(2*np.log(d/(2*pi))-np.log(res)).tolist(),flush=True)

if __name__=='__main__':run(sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None,sys.argv[4] if len(sys.argv)>4 else 'aux',int(sys.argv[5]) if len(sys.argv)>5 else 2)
```

## entropy_connected_reverse_003432.py

```python
#!/usr/bin/env python3
"""Independent constrained shape embedding and forward/reverse bridge.
Actual swap samples mapped into swap0 eta=0 slice. Exact physical edge
constraints and beta identity verified; potential normalization bias in
large independent thermodynamic ladders avoided."""
from entropy_connected_coarea_003432 import *
from collections import deque

def chart(m):
    D=m['D'];H=m['H'];rep=m['rep'];nm=D.shape[0];src=m['src'][rep];dst=m['dst'][rep];par=np.arange(nm);adj=[[] for _ in range(nm)]
    def root(i):
        while par[i]!=i:i=par[i]
        return i
    tree=[]
    for k,(i,j) in enumerate(zip(src,dst)):
        a,b=root(i),root(j)
        if a!=b:par[a]=b;tree.append(k);adj[i].append((j,k,1));adj[j].append((i,k,-1))
    assert len(tree)==nm-1
    def fix(A):
        af=np.zeros((nm,A.shape[1]));seen={0};q=deque([0])
        while q:
            i=q.popleft()
            for j,k,s in adj[i]:
                if j not in seen:seen.add(j);af[j]=af[i]-s*A[k];q.append(j)
        B=A+D[:,rep].T@af;assert abs(B[tree]).max()<1e-8;return B
    HG=fix(H[rep]);pin=m['pin'];sh=m['shape'];I=np.rint(np.linalg.inv(HG[pin])).astype(int);assert np.array_equal(HG[pin]@I,np.eye(len(pin)))
    def get(A):
        B=fix(A[rep]);return B[sh]-HG[sh]@I@B[pin]
    return get

def run(root,base):
    m=load(root);a=load(base);h=int(m['h']);alpha=49-h/2.;L=int(m['L']);V=2*L;E=11*V;C=np.zeros((2,len(m['weights'])),int)
    for i,x in enumerate((L//2-1,L-1)):
        for r in range(2):C[i,2*E+3*(r*L+x)]+=1;C[i,11*(r*V+x)]-=1
    e=np.asarray(C.sum(0)@m['Z']).ravel();R=m['R'];v=splu((R.T@R).tocsc()).solve(e.astype(float));v/=e@v;rv=R@v;ix=abs(rv)>1e-13;f=FastAny(m);c=C[0]@m['H']@f.invroot;lam=c@c;zv,bv,_=shape_center(m,v);D=m['D'];wt=m['weights'];lu=splu(m['Q0'][1:,1:].tocsc());proj=lambda x:x-D[1:].T@lu.solve((D@(wt*x))[1:]);pv=proj(zv);get=chart(m)
    def logr(wo):
        s=e@wo;wo=wo-s*v;z,beta,_=shape_center(m,wo);p=proj(z);bc=p@(wt*pv);g=C[0]@z;r=R@wo;l0=(-1-r[ix])/rv[ix];l1=(1-r[ix])/rv[ix];lo=np.minimum(l0,l1).max();hi=np.maximum(l0,l1).min()
        if not lo<0<hi:return -np.inf,beta+g*g/lam
        def lf(t):return np.log1p(-np.minimum(abs(r+t*rv),1-1e-15)).sum()-alpha*np.log(beta+2*t*bc+t*t*bv)
        peak=lf(minimize_scalar(lambda t:-lf(t),bounds=(lo,hi),method='bounded').x);x,w=roots_legendre(256);ti=(lo+hi)/2+(hi-lo)*x/2;li=logsumexp([lf(t)-peak+l for t,l in zip(ti,np.log(w))])+np.log((hi-lo)/2)+peak
        lt=gammaln(alpha+.5)-gammaln(alpha)-.5*np.log(pi*beta*lam)-(alpha+.5)*np.log1p(g*g/(beta*lam));return lf(0)-li+lt,beta+g*g/lam
    for k in (0,1):
        X=np.loadtxt(Path(root)/f'aux_{alpha:g}_{k}.txt');Y=np.loadtxt(Path(base)/f'aux_{49-int(a["h"])/2:g}_{k}.txt');T=get(a['Z']@Y[:,3:].T).T;assert np.max(abs(T@e))<1e-8 and np.max(abs(R@T.T-a['R']@Y[:,3:].T))<1e-8
        forward=np.array([logr(w[3:])[0] for w in X]);rev=np.array([logr(w) for w in T]);err=max(abs(rev[:,1]-Y[:,2]));assert err<1e-7;z,ov,es,et=bridge(forward,rev[:,0]);fw=logsumexp(forward)-np.log(len(forward));bw=-(logsumexp(-rev[:,0])-np.log(len(rev)));const=2*np.log(d/(2*pi));print('constrained independent beta equality',k,'max error',err,'primitive shape flux equality verified',flush=True);print('direct reverse bridge',k,'log density bridge',z,'forward',fw,'reverse',bw,'overlap',ov,'ESS',es,et,'log w0 bridge/forward/reverse',[const-z,const-fw,const-bw],flush=True)

if __name__=='__main__':run(sys.argv[2],sys.argv[3])
```

## entropy_connected_aux_global_003432.py

```python
#!/usr/bin/env python3
"""Deterministic geometry-preconditioned global line directions on the
connected cut. Exact invariant slice updates accelerate sampled aux law.
Random directions are numerical proposals, not physical terms."""
from entropy_high_seam_223507 import load
import numpy as np,sys
from scipy.sparse.linalg import splu
from scipy.sparse import hstack,csc_matrix,diags
from pathlib import Path

def main(root):
    m=load(root);R=m['R'];Z=m['Z'];L=int(m['L']);E=22*L;C=np.zeros(len(m['weights']),int)
    for r in range(2):
        for x in (L//2-1,L-1):C[2*E+3*(r*L+x)]+=1;C[11*(r*2*L+x)]-=1
    e=np.asarray(C@Z).ravel();assert np.gcd.reduce(e)==1;rlu=splu((R.T@R).tocsc());rg=np.random.default_rng(4032);V=[rlu.solve(e.astype(float))]+[rlu.solve(R.T@rg.normal(size=R.shape[0])) for _ in range(16)];P=hstack((m['D'][1:].T,csc_matrix(m['H'])),format='csc');w=m['weights'];plu=splu((P.T@diags(w)@P).tocsc())
    with open(Path(root)/'global_003432.txt','w') as f:
        print(len(V),file=f)
        for v in V:
            v=v/max(abs(R@v));r=R@v;z=Z@v;p=z-P@plu.solve(P.T@(w*z));assert max(abs(P.T@(w*p)))<1e-7
            for x in (v,r,z,p):print(*x,file=f)
    print('exact-precondition line proposal bank',root,len(V),'eta first direction',e@(V[0]/max(abs(R@V[0]))),flush=True)

if __name__=='__main__':main(sys.argv[1])
```

## entropy_connected_aux_global_sampler_003432.cpp

```cpp
// Exact invariant auxiliary-block slice sampler, conditional Gaussian
// gauge+holon lift. No fitted physical parameters; seed and transition
// count affect numerical accuracy alone. alpha>0.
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
using namespace std;using V=vector<double>;
struct Col{vector<int> i;V v;};
void read(istream &f,vector<Col> &A){for(auto &a:A){int n;f>>n;a.i.resize(n);a.v.resize(n);for(int j=0;j<n;j++)f>>a.i[j]>>a.v[j];}}
void add(V &v,const Col &a,double s){for(int j=0;j<(int)a.i.size();j++)v[a.i[j]]+=s*a.v[j];}
V mult(const vector<Col>&A,const V &x,int n){V v(n);for(int j=0;j<(int)A.size();j++)add(v,A[j],x[j]);return v;}
int main(int argc,char**argv){
 if(argc!=7)return 2;ifstream f(argv[1]);int nr,n,ne,ny,steps;f>>nr>>n>>ne>>ny>>steps;V wt(ne);for(auto &v:wt)f>>v;vector<Col> R(n),Z(n),P(ny);read(f,R);read(f,Z);read(f,P);vector<V> L(ny);for(int i=0;i<ny;i++){L[i].resize(i+1);for(auto &v:L[i])f>>v;}if(!f)return 3;ifstream gf(argv[6]);int ng;gf>>ng;vector<V> gv(ng,V(n)),gt(ng,V(nr)),gz(ng,V(ne)),gp(ng,V(ne));for(int j=0;j<ng;j++){for(auto &a:gv[j])gf>>a;for(auto &a:gt[j])gf>>a;for(auto &a:gz[j])gf>>a;for(auto &a:gp[j])gf>>a;}if(!gf)return 5;
 double alpha=stod(argv[2]);if(!(alpha>0&&2*alpha<n))return 4;mt19937_64 rng(stoull(argv[3]));uniform_real_distribution<double> uni(0,1);normal_distribution<double> normal(0,1);gamma_distribution<double> gamma(alpha,1.);auto U=[&](){return max(uni(rng),numeric_limits<double>::min());};
 auto backward=[&](V b){for(int i=ny-1;i>=0;i--){b[i]/=L[i][i];for(int j=0;j<i;j++)b[j]-=L[i][j]*b[i];}return b;};
 auto energy=[&](const V &r){double z=0;for(int j=0;j<ne;j++)z+=wt[j]*r[j]*r[j];return z;};
 auto projection=[&](const V &r){V b(ny);for(int j=0;j<ny;j++)for(int k=0;k<(int)P[j].i.size();k++){int i=P[j].i[k];b[j]-=wt[i]*P[j].v[k]*r[i];}for(int i=0;i<ny;i++){for(int j=0;j<i;j++)b[i]-=L[i][j]*b[j];b[i]/=L[i][i];}return backward(b);};
 V x(n);for(auto &v:x)v=normal(rng);V tr=mult(R,x,nr);double mx=0;for(double v:tr)mx=max(mx,abs(v));double sc=(stoi(argv[4])==0?.3:.8)/mx;for(auto &v:x)v*=sc;tr=mult(R,x,nr);V raw=mult(Z,x,ne);vector<int> order(n);iota(order.begin(),order.end(),0);ofstream out(argv[5]);out<<setprecision(17);long long trials=0,moves=0;double drift=0;
 for(int it=0;it<steps;it++){
  // Block draw s|w~Gamma(alpha,1/beta), y|w,s Gaussian with mean
  // -K^-1 P^T W Zw and covariance (2s K)^-1.
  V y=projection(raw),p=mult(P,y,ne);for(int k=0;k<ne;k++)p[k]+=raw[k];double beta=energy(p),s=gamma(rng)/beta;V z(ny);for(auto &a:z)a=normal(rng)/sqrt(2*s);z=backward(z);for(int j=0;j<ny;j++)y[j]+=z[j];V r=mult(P,y,ne);for(int j=0;j<ne;j++)r[j]+=raw[j];
  shuffle(order.begin(),order.end(),rng);
  for(int j:order){auto &a=R[j];auto &b=Z[j];double lo=-1e300,hi=1e300,old=0,lin=0,quad=0;for(int k=0;k<(int)a.i.size();k++){double w=tr[a.i[k]],v=a.v[k],l=(-1-w)/v,h=(1-w)/v;lo=max(lo,min(l,h));hi=min(hi,max(l,h));old+=log1p(-abs(w));}for(int k=0;k<(int)b.i.size();k++){int i=b.i[k];lin+=wt[i]*b.v[k]*r[i];quad+=wt[i]*b.v[k]*b.v[k];}if(!(lo<0&&hi>0))throw runtime_error("invalid support");double level=log(U()),u=0;
   for(int k=0;k<10000;k++){trials++;u=lo+(hi-lo)*U();double v=-old-s*(2*u*lin+u*u*quad);for(int q=0;q<(int)a.i.size();q++){double b=abs(tr[a.i[q]]+u*a.v[q]);if(b>=1){v=-INFINITY;break;}v+=log1p(-b);}if(v>=level)break;if(u<0)lo=u;else hi=u;if(k==9999)throw runtime_error("slice fail");}
   x[j]+=u;add(tr,a,u);add(raw,b,u);add(r,b,u);moves++;
  }
  // Discard auxiliaries, then exact collapsed radial conditional;
  // beta(t*w)^(-alpha)=t^(-2alpha) beta(w)^(-alpha).
  double vmax=0,old=0;for(double v:tr){vmax=max(vmax,abs(v));old+=log1p(-abs(v));}double lo=0,hi=1/vmax,lev=log(U()),t=1;
  for(int k=0;k<10000;k++){t=lo+(hi-lo)*U();double v=(n-1-2*alpha)*log(t)-old;for(double a:tr){double x=abs(t*a);if(x>=1){v=-INFINITY;break;}v+=log1p(-x);}if(v>=lev)break;if(t<1)lo=t;else hi=t;if(k==9999)throw runtime_error("radial fail");}
  for(auto &v:x)v*=t;for(auto &v:tr)v*=t;for(auto &v:raw)v*=t;
  // Collapsed global line moves. The first targets the primitive cut
  // sum, the second preconditioned curvature direction is chosen uniformly.
  for(int j:{0,1+int(rng()%(ng-1))}){
   y=projection(raw);p=mult(P,y,ne);for(int k=0;k<ne;k++)p[k]+=raw[k];beta=energy(p);double bc=0,bv=0,lo=-1e300,hi=1e300,old=0;for(int k=0;k<ne;k++){bc+=wt[k]*p[k]*gp[j][k];bv+=wt[k]*gp[j][k]*gp[j][k];}for(int k=0;k<nr;k++){double a=tr[k],v=gt[j][k];old+=log1p(-abs(a));if(abs(v)>1e-14){double l=(-1-a)/v,h=(1-a)/v;lo=max(lo,min(l,h));hi=min(hi,max(l,h));}}
   if(!(lo<0&&hi>0))throw runtime_error("global support");double lev=log(U()),t=0;
   for(int k=0;k<10000;k++){t=lo+(hi-lo)*U();double en=beta+2*t*bc+t*t*bv;double q=-old-alpha*log(en/beta);for(int r=0;r<nr;r++){double a=abs(tr[r]+t*gt[j][r]);if(a>=1){q=-INFINITY;break;}q+=log1p(-a);}if(q>=lev)break;if(t<0)lo=t;else hi=t;if(k==9999)throw runtime_error("global slice fail");}
   for(int k=0;k<n;k++)x[k]+=t*gv[j][k];for(int k=0;k<nr;k++)tr[k]+=t*gt[j][k];for(int k=0;k<ne;k++)raw[k]+=t*gz[j][k];
  }
  if(it%20==0){V tt=mult(R,x,nr),rr=mult(Z,x,ne);for(int k=0;k<nr;k++)drift=max(drift,abs(tt[k]-tr[k]));for(int k=0;k<ne;k++)drift=max(drift,abs(rr[k]-raw[k]));tr.swap(tt);raw.swap(rr);}
  if(it>=steps/4&&it%25==0){double vi=0;for(double a:tr)vi+=abs(a)/(1-abs(a));y=projection(raw);p=mult(P,y,ne);for(int k=0;k<ne;k++)p[k]+=raw[k];beta=energy(p);out<<it<<' '<<vi<<' '<<beta;for(auto v:x)out<<' '<<v;out<<'\n';}
  if((it+1)%500==0)cerr<<"aux alpha "<<alpha<<" seed "<<argv[3]<<" sweep "<<it+1<<" last beta "<<beta<<" drift "<<drift<<'\n';
 }
 cerr<<"COMPLETE aux alpha "<<alpha<<" seed "<<argv[3]<<" moves "<<moves<<" trials/move "<<(double)trials/moves<<" max drift "<<drift<<'\n';
}

```

## entropy_connected_stress_003432.py

```python
#!/usr/bin/env python3
"""Same connected soft/finite-width state: scalar + native raw square
DEC metric score. Triangle tent width fixed; separately test the explicit
hypothesis of constant physical curvature cutoff, not a selected law."""
from entropy_connected_ratio_003432 import *
from entropy_high_metric_233156 import metric

def run(root,seed):
    m=load(root);h=int(m['h']);alpha=49-h/2;f=FastAny(m);rng=np.random.default_rng(seed);L=int(m['L']);V=2*L;E=11*V;D=m['D'];w=m['weights'];i=np.arange(len(w));ax=(i>=2*E)|((i%11)<3);wp=-2/.75*w*ax;lu=splu(m['Q0'][1:,1:].tocsc());proj=lambda x:x-D[1:].T@lu.solve((D@(w[:,None]*x))[1:] if x.ndim==2 else (D@(w*x))[1:]);Hp=proj(m['H']);Gp=Hp.T@(wp[:,None]*Hp);gscore=-.5*np.trace(np.linalg.solve(m['G'],Gp));eps=.0001;F=[FastAny(metric(m,l)) for l in (-eps,eps)];a0=np.array([np.loadtxt(Path(root)/f'aux_{alpha:g}_{k}.txt') for k in (0,1)]);Y=[]
    print('leading connected metric geometric determinant score',str(m['mode']),gscore,'raw square dlog weight=-3, exact square score upper',.5*(4*d)**2*m['sw'].sum()*3,flush=True)
    for k,A in enumerate(a0):
        ret=[]
        for row in A:
            z,beta,_=shape_center(m,row[3:]);p=proj(z);bp=wp@(p*p);leading=gscore-alpha*bp/beta;s=rng.gamma(alpha)/beta;u=rng.normal(size=h)/np.sqrt(2*s);a=z+m['H']@(f.invroot@u);assert max(abs(d*(f.invroot@u)))<pi
            sq=np.sum(m['sw']*2*np.sin(d*(m['F']@row[3:])/2)**2);v0=f.logweight(d*a)[0]+98*np.log(d)+49*np.log(beta+u@u)-sq;lo,hi=[ff.logweight(d*a)[0]-sq*(np.exp(-l)-.5*np.exp(l))/.5 for ff,l in zip(F,(-eps,eps))];score=(hi-lo)/(2*eps);dw=[]
            for l in (-eps,eps):
                dd=d*np.exp(l);s0=np.sum(m['sw']*2*np.sin(dd*(m['F']@row[3:])/2)**2);dw.append(f.logweight(dd*a)[0]-s0+int(m['Ddim'])*np.log(dd/d))
            ret.append([v0,leading,score,(dw[1]-dw[0])/(2*eps),sq])
        ret=np.array(ret);q=np.exp(ret[:,0]-logsumexp(ret[:,0]));z=q@ret[:,1:];Y.append(z);print('connected score',str(m['mode']),k,'analytic leading',ret[:,1].mean(),'weighted [leading,actual logJ score,full log-width score,square action]',z.tolist(),'naive SE score',ret[:,2].std(ddof=1)/np.sqrt(len(ret)),'predicted leading width D-98',int(m['Ddim'])-98,flush=True)
    np.savez(Path(root)/'stress_003432.npz',rows=Y);return np.array(Y)

if __name__=='__main__':
    a=run(sys.argv[2],4190);b=run(sys.argv[3],4191);z=b-a;print('connected same-state relative w0 score (leading; actual fixed width; full log-width; square)',z.tolist(),'conditional constant-physical-curvature cutoff relative metric score',(z[:,1]+4*z[:,2]/3).tolist(),flush=True)
```

