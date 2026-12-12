# Reproduce T1 20261212T213936Z
Immutable helper source and chain regeneration from prior [184120Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cb9d217170d404c46723e8cef62434b387e4a5a2/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T184120Z/REPLAY.md), [193132Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/e24d27533b612cd3639628e3b32530358bd9cd1f/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T193132Z/REPLAY.md), and [203524Z REPLAY](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/799e8c955d4c09060855313920d2e12c374c1bee/claude_team/cathedral_bots/entropy_dynamics/runs/20261212T203524Z/REPLAY.md). Copy their named source blocks including dependencies; regenerate required arrays, no private source bytes. Pinned public NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Python3.12.16 NumPy2.3.5 SciPy1.17.0 SymPy and C++17. Random seeds reproducible up to BLAS/C++ version. New files below, final repaired versions; all successful commands executed. Large-split topology uses connected contracted tree rather than dense Smith across all components. Quadrature radial intervals split to avoid missed peak. No fitted or measured inputs.
```bash
# Regenerate prerequisites from immutable earlier REPLAY (listed above):
# entropy_screw_184120_N4_screw (base V12);
# entropy_split_203524_thin, thin_single0, thin_swap0, single0_0,
# single0_0123 and remaining 12 split-graph arrays from 203524Z.
# Prior 203524Z generator and C++ sampler required, not new files.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -std=c++17 entropy_split_shape_sampler.cpp -o entropy_split_shape_sampler
python -u entropy_boundary_topology_213936.py
python -u entropy_boundary_collision_graph.py
python -u entropy_boundary_collision_density.py nov7.py entropy_split_203524_thin_single0 entropy_split_203524_single0_0 entropy_split_203524_single0_0123 entropy_split_203524_thin_swap0
python -u entropy_boundary_collision_fiber.py nov7.py entropy_split_203524_thin_single0 entropy_split_203524_thin_swap0
python -u entropy_boundary_collision_fourier.py nov7.py entropy_split_203524_thin_single0 entropy_split_203524_thin_swap0
for mode in single0 swap0; do
  root=entropy_boundary_213936_thin_$mode
  python entropy_split_replica_graph.py 4 3 1 1 "$mode" 0 "$root" 24000
  for k in 0 1 2; do
    ./entropy_split_shape_sampler "$root/shape_input.txt" $((214910+k)) $k "$root/chain_$k.txt"
  done
done
python -u entropy_boundary_collision_fourier.py nov7.py entropy_boundary_213936_thin_single0 entropy_boundary_213936_thin_swap0
python -u entropy_boundary_scaling_radial.py
python -u entropy_boundary_collision_summary.py nov7.py entropy_screw_184120_N4_screw entropy_split_203524_thin entropy_boundary_213936_thin_single0 entropy_boundary_213936_thin_swap0
```

## entropy_boundary_topology_213936.py

```python
#!/usr/bin/env python3
"""Exact seam holon rank from spatial winding subgroups. No mass or
charge truncation. Test against full prior split-link triangle graphs.
Large checkerboards and nonprimitive winding are genuine alternatives.
"""
from itertools import product,combinations
from collections import deque
from math import gcd
import numpy as np
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
from pathlib import Path

def spatial(L):
    X=list(product(*(range(i) for i in L)));ix={p:i for i,p in enumerate(X)};E=[]
    for i,x in enumerate(X):
        for k in range(3):
            e=np.eye(3,dtype=int)[k];j=ix[tuple((np.array(x)+e)%L)];E.append((i,j,e))
    return X,E

def components(L,region,E):
    region=set(region);adj={i:[] for i in region};inside=[]
    for i,j,e in E:
        if i in region and j in region:
            adj[i].append((j,e));adj[j].append((i,-e));inside.append((i,j,e))
    ll={};comp={};count=0
    for root in sorted(region):
        if root in ll:continue
        ll[root]=np.zeros(3,dtype=int);comp[root]=count;q=deque([root]);count+=1
        while q:
            i=q.popleft()
            for j,e in adj[i]:
                if j not in ll:ll[j]=ll[i]+e;comp[j]=comp[i];q.append(j)
    wind=[]
    for i,j,e in inside:
        d=ll[i]+e-ll[j];assert not np.any(d%L);v=d//L
        if np.any(v):wind.append(tuple(v))
    W=np.array(wind,dtype=int).reshape(-1,3)
    if len(W):
        sn=smith_normal_form(Matrix(W),domain=ZZ);s=[abs(int(sn[i,i])) for i in range(min(sn.shape)) if sn[i,i]]
    else:s=[]
    return count,comp,W,s

def invariants(L,A):
    L=np.array(L);X,E=spatial(L);V=len(X);A=set(A);B=set(range(V))-A;assert A and B
    ca,ma,wa,sa=components(L,A,E);cb,mb,wb,sb=components(L,B,E)
    c=ca+cb;k=c-1;r=len(sa);C=sum((i in A)!=(j in A) for i,j,e in E)
    # Exact incidence image of cut edges, component phase gradient.
    Q=np.zeros((C,c),int);q=0
    for i,j,e in E:
        if (i in A)==(j in A):continue
        ii=ma[i] if i in A else ca+mb[i];jj=ma[j] if j in A else ca+mb[j];Q[q,ii]-=1;Q[q,jj]+=1;q+=1
    # Contracted adjacency is connected; spanning tree gives a unit
    # incidence minor, so Smith factors all 1. Avoid huge dense SNF.
    adj=[set() for _ in range(c)]
    for row in Q:
        i,j=np.flatnonzero(row);adj[i].add(j);adj[j].add(i)
    seen={0};queue=deque([0])
    while queue:
        for j in adj[queue.popleft()]:
            if j not in seen:seen.add(j);queue.append(j)
    assert len(seen)==c
    if c<=64:
        sn=smith_normal_form(Matrix(Q),domain=ZZ);ss=[abs(int(sn[i,i])) for i in range(min(sn.shape)) if sn[i,i]];assert ss==[1]*k
    hs=6-r+c;hs0=6-r+2*c-1;h1=3+c;hc=7+c
    # Asymptotic exponents at fixed graph (no uniform volume claim).
    s2=C+195-max(98,hs);p0=C+98-max(98,h1);w0=C+max(98,hs)-max(98,hs0)
    h2=C-max(0,k-188)
    return dict(V=V,C=C,ca=ca,cb=cb,k=k,rankA=r,smithA=sa,smithB=sb,
                hswap=hs,hswap0=hs0,hsingle0=h1,hcollision=hc,
                s2=s2,p0=p0,w0=w0,H2=h2,conditionalS2=s2-h2,
                loglog_s2=-int(hs==98),loglog_p0=-int(h1==98),loglog_w0=int(hs==98)-int(hs0==98),loglog_H2=-int(k==188))

def check_previous():
    for p in sorted(Path('.').glob('entropy_split_203524_*/matrices.npz')):
        m=dict(np.load(p));L=tuple(m['L'][1:]);A=m['region'];v=invariants(L,A);mode=str(m['mode']);pred=v['h'+mode]
        assert pred==m['hdim'] and v['C']==m['C']
        print('prior full graph',p.parent.name,'rank/flat formula',pred,int(m['hdim']),'C',v['C'],'rankA',v['rankA'],'components',v['ca'],v['cb'],flush=True)

def check_new():
    from entropy_split_replica_graph import make
    rng=np.random.default_rng(213951);cases=[]
    for L in [(2,2,2),(3,2,1),(4,3,1)]:
        V=np.prod(L);N=2 if 2*V>=10 else 4
        for _ in range(2):
            a=tuple(sorted(rng.choice(V,int(rng.integers(1,V)),replace=False)));cases.append(((N,*L),a))
    for L,a in cases:
        v=invariants(L[1:],a);assert np.prod(v['smithA'],dtype=int)==1
        for mode in ('swap','swap0','single0'):
            g=make(L,a,mode);assert int(g['hdim'])==v['h'+mode] and int(g['C'])==v['C']
        print('new full-graph topology passed',L,a,'reduced',v,flush=True)

def braid():
    # 2 strands braid around a square in transverse 9x9 plane;
    # after one x period they exchange, hence one simple cycle winding 2x.
    L=(8,9,9);X,E=spatial(L);ix={x:i for i,x in enumerate(X)}
    per=[(1+i,1) for i in range(4)]+[(5,1+i) for i in range(4)]+[(5-i,5) for i in range(4)]+[(1,5-i) for i in range(4)]
    A=set()
    for x in range(8):
        for s in (0,8):
            for y,z in [per[(x+s)%16],per[(x+s+1)%16]]:A.add(ix[(x,y,z)])
    v=invariants(L,A);assert v['ca']==1 and v['smithA']==[2]
    print('nonprimitive embedded winding braid',L,'A size',len(A),'invariants',v,'A coordinates',[X[i] for i in sorted(A)],flush=True)

if __name__=='__main__':
    check_previous();check_new();braid()
    for L in [(2,2,2),(2,2,24),(4,4,6),(6,6,6),(10,10,10)]:
        X,E=spatial(L);A=[i for i,x in enumerate(X) if sum(x)%2==0];v=invariants(L,A);print('checker topology',L,v,flush=True)
    for L in [(2,2,2),(4,4,6),(6,6,6),(10,10,10)]:
        X,E=spatial(L);A=[i for i,x in enumerate(X) if x[0]<L[0]//2];print('connected slab topology',L,invariants(L,A),flush=True)
    print('all reduced seam topology assertions passed',flush=True)
``

## entropy_boundary_collision_graph.py

```python
#!/usr/bin/env python3
"""Independent direct two-copy electric collision graph (no matter swap)
and exact flat seam verification of a nonprimitive winding component.
"""
from entropy_boundary_topology_213936 import *
from scipy.linalg import block_diag
from entropy_spatial_torus_rank import rankmod

def collision(root):
    m=dict(np.load(Path(root)/'matrices.npz'));assert str(m['mode'])=='single0'
    V=len(m['D']);C=int(m['C']);E=11*V;J=E+C;P=len(m['weights']);cut=m['cut'];Vmap=np.zeros((2*J,2*E+C),np.int64)
    Vmap[:E,:E]=np.eye(E,dtype=int);Vmap[J:J+E,E:2*E]=np.eye(E,dtype=int)
    for i,e in enumerate(cut):
        Vmap[E+i,e]=1;Vmap[E+i,2*E+i]=1
        Vmap[J+E+i,E+e]=1;Vmap[J+E+i,2*E+i]=-1
    U=block_diag(m['U'],m['U'])@Vmap
    D=block_diag(m['D'],m['D']);tri=block_diag(m['tri'],m['tri']);T=tri@U
    # Gauge covariance of common twist; sum shift exactly zero.
    twist=np.column_stack((m['twist'],m['twist']))@U;assert not np.any(twist)
    # Unit pivot rank on full independent angles (includes gauge zeros).
    A=T.copy();r=0
    for j in range(min(A.shape)):
        p=np.argwhere(abs(A[j:,j:])==1)
        if not len(p):assert not np.any(A[j:,j:]);break
        i,k=p[0]+j;A[[i,j]]=A[[j,i]];A[:,[k,j]]=A[:,[j,k]];A[j]*=A[j,j];a=A[:,j].copy();a[j]=0;A-=a[:,None]*A[j];r+=1
        assert abs(A).max()<10**8
    assert r==rankmod(T)
    DD=2*E+C-2*(V-1);h=DD-r;pred=invariants(tuple(m['L'][1:]),m['region']);assert h==pred['hcollision']
    # No scalar fields swapped: actual graph cofactor twice, Q0 block.
    Q=(D*np.tile(m['weights'],2))@D.T;assert np.array_equal(Q,block_diag(m['Q0'],m['Q0']))
    print('direct electric collision graph',root,'two connected components',2,'independent angles',2*E+C,'D,rank,h',DD,r,h,'predicted h',pred['hcollision'],'classical coefficient',pred['H2'],flush=True)

def torsion_witness():
    L=np.array((8,9,9));N=2;n=1;X,E=spatial(L);ix={p:i for i,p in enumerate(X)};V=len(X)
    per=[(1+i,1) for i in range(4)]+[(5,1+i) for i in range(4)]+[(5-i,5) for i in range(4)]+[(1,5-i) for i in range(4)]
    A=set(ix[(x,y,z)] for x in range(8) for s in (0,8) for y,z in [per[(x+s)%16],per[(x+s+1)%16]])
    # Use integer numerator phase units pi/Lx; all exact mod 2Lx.
    period=2*L[0];c=np.array([[0,0,0],[1,0,0]],int);f=np.zeros((2,V),int)
    adj={i:[] for i in A}
    for i,j,e in E:
        if i in A and j in A:adj[i].append((j,int(e[0])));adj[j].append((i,-int(e[0])))
    seen={min(A)};q=deque(seen)
    while q:
        i=q.popleft()
        for j,v in adj[i]:
            if j not in seen:seen.add(j);f[0,j]=f[0,i]+v;q.append(j)
    assert seen==A;f[1]=-f[0]
    def add(i,s,slip=0):return ix[tuple((np.array(X[i])+np.asarray(s)-slip)%L)]
    def inc(r,i,axis):
        j=add(i,np.eye(3,dtype=int)[axis]);return c[r,axis]+f[r,j]-f[r,i]
    for i,j,e in E:
        a=int(np.argmax(e));assert (inc(0,i,a)+inc(1,i,a)-c[0,a]-c[1,a])%period==0
        for r in range(2):
            if (i in A)==(j in A):assert (inc(r,i,a)-c[r^(i in A),a])%period==0
    bits=list(product((0,1),repeat=3));count=0
    for r in range(2):
        for i in range(V):
            for axis in range(3):
                ax=np.eye(3,dtype=int)[axis];j=add(i,ax)
                for s in bits:
                    if s[axis]:continue
                    s=np.array(s);sp=s+ax;y=add(i,s,n);yp=add(i,sp,n)
                    u0=c[r]@s+f[r,y];u1=c[r]@sp+f[r,yp]
                    bot=c[r,axis]+c[r]@s+f[r,add(j,s,n)]-u1
                    top=u0+inc(r,y,axis)-u1
                    assert bot%period==0 and top%period==0;count+=2
    print('exact nonprimitive flat replica branch',tuple(L),'last slab triangle rows checked',count,'relative x holonomy pi (mod 2pi), branch order2',flush=True)

if __name__=='__main__':
    for root in ['entropy_split_203524_thin_single0','entropy_split_203524_single0_0','entropy_split_203524_single0_0123']:collision(root)
    torsion_witness();print('all collision topology and torsion assertions passed',flush=True)
``

## entropy_boundary_collision_density.py

```python
#!/usr/bin/env python3
"""Nonoscillatory electric collision-spectrum integral using the exact
Gamma-normal holon conditional of the compact joint-root ensemble.
Boundary twist density smoothed only in transverse coordinates; estimates
are monotone in expectation as smoothing vanishes, no physical fit.
"""
from entropy_split_replica_eval import *
from scipy.spatial.distance import cdist
from scipy.special import kve
from itertools import combinations

def prep(m,A,seed):
    # chi = twist*(Z w + H(-T w + G^-1/2 v)); holon rank1 for
    # connected A and B; choose primitive unimodular coordinates.
    X=m['twist']@m['Z'];Y=m['twist']@m['H'];C=len(Y);j=np.flatnonzero(Y[0])[0];sign=Y[:,j]//Y[0,j]
    assert np.array_equal(Y,sign[:,None]*Y[0]) and np.all(abs(sign)==1)
    J=np.eye(C,dtype=int);J[1:,0]=-sign[1:];assert round(np.linalg.det(J))==1
    M=J@(X-Y@m['T']);Z=J@Y;assert not np.any(Z[1:]);g=Z[0]@np.linalg.solve(m['G'],Z[0]);alpha=float(m['alpha'])
    print('primitive twist basis C',C,'sign',sign.tolist(),'holon rank',np.linalg.matrix_rank(Y),'G variance direction',g,'alpha',alpha,flush=True)
    rng=np.random.default_rng(seed);rec=[]
    for a in A:
        w=a[:,3:];beta=np.einsum('ij,jk,ik->i',w,m['B'],w);xx=w@M.T;v=beta*g/(2*rng.gamma(alpha,size=len(w)))
        rec.append((xx[:,0],xx[:,1:],v,beta,w))
    return rec,J,M,Z,g

def overlaps(a,b,widths,block=128):
    ma,va,sa,_,_=a;mb,vb,sb,_,_=b;p=va.shape[1];s=np.zeros(len(widths));s2=np.zeros(len(widths));count=0
    # Conditional z Gaussian overlap integrated exactly, no additional
    # z sampling. Product Gaussian kernel in transverse v. No histogram.
    for i in range(0,len(ma),block):
        j=min(i+block,len(ma));ss=sa[i:j,None]+sb[None,:];dz=(ma[i:j,None]-mb[None,:])**2
        t=np.exp(-dz/(2*ss))/np.sqrt(2*pi*ss);dr=cdist(va[i:j],vb,'sqeuclidean')
        for l,e in enumerate(widths):
            ww=t*np.exp(-dr/(4*e*e))/(4*pi*e*e)**(p/2);s[l]+=ww.sum();s2[l]+=np.sum(ww**2)
        count+=(j-i)*len(mb)
    return s/count,s*s/s2

def bessel_char(m,rec,J,M,Z,g,seed):
    alpha=float(m['alpha']);C=int(m['C']);scale=np.array([.5,1,2,4,8,12,16,24]);ee=np.round(scale/d).astype(int)
    dirs=np.zeros((3,C),int);dirs[0,0]=1;dirs[1,:2]=[1,1];dirs[2,:2]=[1,-1]
    # Exact characteristic conditional on w, integrating all holons.
    # E exp(i k X)=2^(1-alpha) t^alpha K_alpha(t)/Gamma(alpha).
    ki=np.linalg.solve(J.T,dirs.T).T;res=[]
    for ma,va,sa,beta,w in rec:
        mean=np.column_stack((ma,va));K=(ki[:,:,None]*ee[None,None,:]*d).transpose(0,2,1);f=mean@K.reshape(-1,C).T
        arg=np.sqrt(beta[:,None]*(K[:,:,0].ravel()[None,:]**2)*g);cf=np.ones_like(arg);sel=arg>0;t=arg[sel]
        cf[sel]=np.exp((1-alpha)*np.log(2)-gammaln(alpha)+alpha*np.log(t)+np.log(kve(alpha,t))-t)
        assert cf.max()<1+1e-10;v=(np.cos(f)*cf).mean(0).reshape(3,-1);res.append(v)
    res=np.array(res);print('Rao-Blackwell sector Fourier direction results scales',scale.tolist(),'integer',ee.tolist(),'mean',res.mean(0).tolist(),'chain SD',res.std(0,ddof=1).tolist(),flush=True)
    return res

def run(root,seed):
    m,A=load(root);C=int(m['C']);rec,J,M,Z,g=prep(m,A,seed)
    if C==2:widths=np.array([.001,.002,.004,.008,.016,.032,.064])
    elif C==6:widths=np.array([.012,.02,.03,.04,.06,.08,.12])
    elif C==8:widths=np.array([.02,.03,.04,.06,.08,.12,.16])
    else:raise ValueError(C)
    # Independent chain comparisons; pair ESS is diagnostic, not iid
    # error bar (shared samples in U statistic). No use same-chain pairs.
    rows=[];ess=[]
    for i,j in combinations(range(3),2):
        v,e=overlaps(rec[i],rec[j],widths);rows.append(v);ess.append(e)
    vals=np.array(rows);ess=np.array(ess)
    print('positive density L2 overlap',root.name,'widths',widths.tolist(),'each independent chain pair',vals.tolist(),'pair ESS',ess.tolist(),flush=True)
    print('positive density L2 mean',vals.mean(0).tolist(),'between pairs SD',vals.std(0,ddof=1).tolist(),flush=True)
    bessel_char(m,rec,J,M,Z,g,seed)
    return vals

if __name__=='__main__':
    for root in sys.argv[2:]:run(Path(root),213966)
``

## entropy_boundary_collision_fiber.py

```python
#!/usr/bin/env python3
"""Independent non-smoothed electric collision density in C=2,
sharing transverse twist exactly and integrating holon Student overlap.
Only one-dimensional numerical quadratures and chain projections.
"""
from entropy_boundary_collision_density import *
from scipy.special import roots_genlaguerre,roots_legendre

class Line:
    def __init__(self,m,M,g):
        self.R=m['R'];self.B=m['B'];self.a=float(m['alpha']);self.M=M;self.g=g
        L=M[1];v=np.linalg.solve(self.B,L);v/=L@v;self.v=v;self.dv=self.R@v;self.bv=v@self.B@v;self.mv=M[0]@v
        assert abs(L@v-1)<1e-10
        self.nz=abs(self.dv)>1e-13
        print('exact transverse line lift beta coefficient',self.bv,'z mean coefficient',self.mv,'active tent rows',int(self.nz.sum()),flush=True)
    def prep(self,w):
        s=self.M[1]@w;p=w-s*self.v;b=p@self.B@p;r=self.R@p;mu=self.M[0]@p
        a=self.dv[self.nz];x=r[self.nz];q=(-1-x)/a;t=(1-x)/a;lo=np.minimum(q,t).max();hi=np.maximum(q,t).min()
        assert lo<s<hi and b>0
        br=-x/a;br=br[(br>lo)&(br<hi)];return b,r,mu,lo,hi,np.sort(br)
    def quadrature(self,lo,hi,br,n):
        b=np.r_[lo,np.sort(np.unique(br[(br>lo)&(br<hi)])),hi];x,w=roots_legendre(n);a=b[:-1,None];c=b[1:,None];s=((a+c)/2+(c-a)*x/2).ravel();wt=((c-a)*w/2).ravel();return s,wt
    def logf(self,row,s):
        b,r,mu,*_=row;ff=np.abs(r[None,:]+s[:,None]*self.dv[None,:]);assert ff.max()<1+1e-11
        beta=b+self.bv*s*s;return -self.a*np.log(beta)+np.log1p(-np.minimum(ff,1-1e-15)).sum(1),beta,mu+self.mv*s
    def norm(self,row,n):
        b,r,mu,lo,hi,br=row;s,w=self.quadrature(lo,hi,br,n);f,_,_=self.logf(row,s);return logsumexp(f+np.log(w))
    def pair(self,x,y,n,ng):
        b,r,mu,lo,hi,br=x;c,t,nu,ll,hh,cr=y;lo=max(lo,ll);hi=min(hi,hh)
        if hi<=lo:return 0.
        s,w=self.quadrature(lo,hi,np.r_[br,cr],n);fx,bx,mx=self.logf(x,s);fy,by,my=self.logf(y,s)
        zx=self.norm(x,n);zy=self.norm(y,n);lam,h=roots_genlaguerre(ng,self.a-1);h/=h.sum()
        sx=bx[:,None]*self.g/(2*lam);sy=by[:,None]*self.g/(2*lam);ss=sx[:,:,None]+sy[:,None,:]
        jj=np.exp(-(mx-my)[:,None,None]**2/(2*ss))/np.sqrt(2*pi*ss);J=np.einsum('sij,i,j->s',jj,h,h)
        return float(np.exp(logsumexp(fx+fy-zx-zy+np.log(w)+np.log(J))))

def run(root,seed):
    m,A=load(root);assert int(m['C'])==2;rec,J,M,Z,g=prep(m,A,seed);line=Line(m,M,g);rng=np.random.default_rng(seed)
    est=[];errs=[]
    for i,j in combinations(range(3),2):
        a=rec[i][-1];b=rec[j][-1];n=1600;p=rng.integers(len(a),size=n);q=rng.integers(len(b),size=n);x=[];check=[]
        for k,(u,v) in enumerate(zip(p,q)):
            r=line.prep(a[u]);s=line.prep(b[v]);f=line.pair(r,s,8,8);x.append(f)
            if k<96:
                ff=line.pair(r,s,16,16);check.append(abs(ff-f)/max(ff,1e-300))
        x=np.array(x);est.append(x.mean());errs.append(x.std(ddof=1)/np.sqrt(n))
        print('unsmoothed independent fiber pair',root.name,i,j,'n',n,'L2',float(x.mean()),'pair resampling SE',float(errs[-1]),'quad8/16 max relative discrepancy',max(check),'mean',np.mean(check),flush=True)
    print('unsmoothed fiber final',root.name,'mean',np.mean(est),'between pairs SD',np.std(est,ddof=1),'pairs',est,'pair SE',errs,flush=True)
    # p0 coefficient from previous independently held-out integral is
    # recomputed with same data, no physical calibration.
    return np.mean(est)

if __name__=='__main__':
    for root in sys.argv[2:]:run(Path(root),213978)
``

## entropy_boundary_collision_fourier.py

```python
#!/usr/bin/env python3
"""Independent cross-chain Parseval estimate of electric collision
density; integrate exact conditional holon char function in 2D.
Finite-frequency tails and smoothing compared, no clipping."""
from entropy_boundary_collision_density import *

def run(root):
    m,A=load(root);assert int(m['C'])==2;rec,J,M,Z,g=prep(m,A,213984);alpha=float(m['alpha']);kk=np.linspace(-128,128,513);ph=[]
    for ma,va,sa,beta,w in rec:
        kz=kk;kv=kk;arg=np.sqrt(beta[:,None]*g)*abs(kz[None,:]);cf=np.ones_like(arg);sel=arg>0;t=arg[sel]
        cf[sel]=np.exp((1-alpha)*np.log(2)-gammaln(alpha)+alpha*np.log(t)+np.log(kve(alpha,t))-t)
        yy=np.exp(1j*ma[:,None]*kz)*cf;xx=np.exp(1j*va[:,0,None]*kv)
        phi=yy.T@xx/len(ma);assert abs(phi[256,256]-1)<1e-12;ph.append(phi)
    ph=np.array(ph);pairs=[(ph[i]*ph[j].conj()).real for i,j in combinations(range(3),2)]
    for K in (16,32,48,64,96,128):
        idx=np.flatnonzero(abs(kk)<=K);cut=kk[idx];vals=[];disc=[]
        for q in pairs:
            qq=q[idx][:,idx];v=np.trapezoid(np.trapezoid(qq,cut,axis=0),cut)/(2*pi)**2
            v2=np.trapezoid(np.trapezoid(qq[::2,::2],cut[::2],axis=0),cut[::2])/(2*pi)**2;vals.append(v);disc.append(abs(v-v2))
        print('cross-chain finite Parseval box',root.name,K,'L2 estimates',vals,'mean',np.mean(vals),'SD',np.std(vals,ddof=1),'mesh .5 vs1 error',max(disc),flush=True)
    print('cross-chain Parseval no tail clip complete',root.name,flush=True)
    return np.array(vals)

if __name__=='__main__':
    for root in sys.argv[2:]:run(Path(root))
``

## entropy_boundary_scaling_radial.py

```python
#!/usr/bin/env python3
"""Independent radial comparison integrals for threshold powers.
These are analytic comparison integrals, NOT full large-volume traces.
Use y=log(r/d) so tiny d and high dimension remain stable."""
from scipy.integrate import quad
from scipy.special import logsumexp
import numpy as np

def logI(m,p,d):
    # integral_0^1 r^(m-1)/(d²+r²)^p dr
    t=np.log(1/d);x=np.linspace(-50,t,1000);f=m*x-p*np.logaddexp(0,2*x);b=np.max(f)
    # Broad interval adaptive quadrature can miss a narrow interior
    # maximum at high dimension. Split into intervals of length <=1.
    pts=np.linspace(-50,t,int(np.ceil(t+50))+1)
    res=sum(quad(lambda y:np.exp(m*y-p*np.logaddexp(0,2*y)-b),a,c,epsabs=1e-12,epsrel=1e-11,limit=100)[0] for a,c in zip(pts[:-1],pts[1:]))
    return (m-2*p)*np.log(d)+b+np.log(res)

if __name__=='__main__':
    for p,ms in [(49,[90,97,98,99,102,222]),(94,[95,187,188,189,215])]:
        for m in ms:
            ds=np.exp(-np.array([6.,12.,24.,48.]));l=np.array([logI(m,p,d) for d in ds]);power=max(0,2*p-m)
            ren=l-power*np.log(1/ds)-(np.log(np.log(1/ds)) if m==2*p else 0.)
            print('radial check p,m',p,m,'pred divergent power',power,'critical log',m==2*p,'log I',l.tolist(),'renormalized log constant',ren.tolist())
    print('radial comparison checks done')
``

## entropy_boundary_collision_summary.py

```python
#!/usr/bin/env python3
"""New held-out shape constants plus independently sampled Fourier
collision integral, same native V12 positive density as earlier run."""
from entropy_boundary_collision_fourier import *
from entropy_split_replica_width import old

if __name__=='__main__':
    base,A=old(sys.argv[2],'base');sw,SA=load(sys.argv[3]);s,SS=load(sys.argv[4]);w,WW=load(sys.argv[5]);C=int(s['C'])
    c0=constant(base,absolute(base,A,214925));c1=constant(s,absolute(s,SS,214926));c2=constant(sw,absolute(sw,SA,214927));c3=constant(w,absolute(w,WW,214928))
    p_log=c1-c0+C*np.log(d);w_log=c3-c2+C*np.log(d)
    # Finite-g leading factors cancel within zero-projector ratio; use
    # previous finite-radius diagnostics as scope, not part of constant.
    lp=run(Path(sys.argv[4]));lw=run(Path(sys.argv[5]));
    def summarize(tag,log0,l2):
        value=-2*log0-C*np.log(2*pi)+C*np.log(d)-np.log(l2)
        p0=np.exp(log0);print('new leading collision entropy',tag,'log p_zero',log0.tolist(),'p_zero',p0.tolist(),'L2',l2.tolist(),'H2',value.tolist(),'finite constant H2-C log1/d',(value+C*np.log(d)).tolist(),flush=True)
    summarize('single boundary p',p_log,lp);summarize('squared boundary weights w',w_log,lw)
``
