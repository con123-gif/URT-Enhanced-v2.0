# Executable replay and exact stdout — T1 20261212T113653Z

See REPORT.md in the same run for assumptions, proofs, commands and interpretation. The following files are the executed final source, with earlier pilot and error logs retained.

### entropy_full190_gauge.py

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

# Two declared spanning-tree routes for original bridge C.
adj=[[] for _ in range(n)]
for i,j in links:adj[i].append(j);adj[j].append(i)
def tree(reverse):
    parent={0:None};q=[0]
    for i in q:
        for j in sorted(adj[i],reverse=reverse):
            if j not in parent:parent[j]=i;q.append(j)
    assert len(parent)==n
    rootkey={}
    rootkey[0]=()
    for i in q[1:]:
        j=parent[i];rootkey[i]=rootkey[j]+(route(i,j),)
    return rootkey
trees=[tree(False),tree(True)]
def Kpaths(tr):
    rows=[defaultdict(float) for _ in range(n)]
    for src in range(n):
        for mid in np.flatnonzero(D0[:,src]):
            if deg[src]==1 and deg[mid]!=2:continue
            for dst in np.flatnonzero(D0[:,mid]):
                if deg[dst]!=deg[src]:continue
                key=token_key((route(mid,src),route(dst,mid)))
                rows[src][(dst,key)]+=int(D0[dst,mid]*D0[mid,src])
        for dst in np.flatnonzero(abs(C[:,src])>1e-13):
            assert deg[dst]==deg[src]
            key=token_key(tuple(-x for x in tr[src])+tr[dst])
            rows[src][(dst,key)]+=C[dst,src]
    W=np.zeros((n,n));flat=np.zeros((n,n))
    for src,rr in enumerate(rows):
        for (dst,key),c in rr.items():
            a=path_div(key);b=np.eye(n,dtype=int)[:,dst]-np.eye(n,dtype=int)[:,src]
            assert np.array_equal(a,b)
            assert abs(c-rows[dst][(src,tuple((l,-v) for l,v in key))])<1e-12
            W[dst,src]+=c*c;flat[dst,src]+=c
    # Actual native geom_energy includes B1B1^T, B2B2^T, B2^TB2 only.
    K0=C.copy()
    for o,v,e,f in blocks:
        b1=D0[o:o+v,o+v:o+v+e];b2=D0[o+v:o+v+e,o+v+e:o+v+e+f]
        K0[o:o+v,o:o+v]+=b1@b1.T
        K0[o+v:o+v+e,o+v:o+v+e]+=b2@b2.T
        K0[o+v+e:o+v+e+f,o+v+e:o+v+e+f]+=b2.T@b2
    assert np.max(abs(flat-K0))<1e-12
    return rows,W,flat
K1,W1,K0=Kpaths(trees[0]);K2,W2,_=Kpaths(trees[1])
def coefficients(W,label):
    area0=deg[:,None]!=deg[None,:];sol=solid[:,None]!=solid[None,:]
    np.fill_diagonal(W,0.)
    print("uniform initial leading tick coefficients",label,"all cell changes",W.sum()/n,
          "degree changes",np.sum(W*area0)/n,"solid changes",np.sum(W*sol)/n,
          "by initial degree",[W[:,deg==j].sum()/sum(deg==j) for j in range(3)])
coefficients(D0.astype(float)**2,"D")
coefficients(K0**2,"native K flat")
coefficients(W1.copy(),"native K rotor tree F")
coefficients(W2.copy(),"native K rotor tree R")
print("route leading coefficient differences max",np.max(abs(W1-W2)),"F-R L1",np.sum(abs(W1-W2)))

# Operator evaluation from the exact path routes, gauge-fixed by each tree.
def matrix_from(rows,A):
    K=np.zeros((n,n),complex)
    for src,rr in enumerate(rows):
        for (dst,key),w in rr.items():
            K[dst,src]+=w*np.exp(1j*sum(v*A[l] for l,v in key))
    assert np.max(abs(K-K.conj().T))<1e-11
    return K
def Dmat(A):
    Z=np.zeros((n,n),complex)
    for l,(i,j) in enumerate(links[:360]):
        Z[i,j]=D0[i,j]*np.exp(1j*A[l]);Z[j,i]=Z[i,j].conjugate()
    return Z
def moment(D,A):
    f=F@A
    actual=float(np.trace(np.linalg.matrix_power(D,4)).real)
    ref=3456+4*np.sum(2-2*np.cos(f))
    assert abs(actual-ref)<1e-8
    z=D@D
    w=np.sum(abs(z[np.ix_(deg==2,deg==0)])**2)
    assert abs(w-np.sum(2-2*np.cos(f)))<1e-9
    return w

# Compare three operator clocks on same geometry; random-phase Haar
# integral of reduced probabilities, fixed deterministic Sobol nodes
# for numerical estimate (not a fit or rigorous interval).
def propagator(H,t):
    w,Q=eigh(H)
    return (Q*np.exp(-1j*t*w))@Q.conj().T
def measure(U):
    P=abs(U)**2
    i0=deg==0;i2=deg==2
    p=float(P[np.ix_(i2,i0)].sum()/50)
    d=float(P[deg[:,None]!=deg[None,:]].sum()/n)
    z=float(P[solid[:,None]!=solid[None,:]].sum()/n)
    # Edge/charge readout entropy of a uniform basis preparation,
    # conditional on initial site, not von Neumann total-state entropy.
    h=-float(np.sum(P*np.log(np.maximum(P,1e-300)))/n)
    return np.array([p,d,z,h])
ts=(1/32,1/16,1/8,.25)
phases=qmc.Sobol(d=364,scramble=True,seed=20261212).random_base2(6)*2*np.pi
acc=np.zeros((4,4,4));acc2=np.zeros_like(acc)
for A0 in [np.zeros(364),phases[0]]:
    D=Dmat(A0);w=moment(D,A0)
    for t in ts[:2]:
        p=measure(propagator(D,t))[0]
        print("single connection vertex->face D",t,p,"normalized quartic",p/t**4,"exact leading",w/200)
        if w==0:assert p<1e-25
    print("native K exact positive gauge sample min",np.linalg.eigvalsh(matrix_from(K1,A0)).min())
for i,A0 in enumerate(phases):
    D=Dmat(A0);moment(D,A0)
    Hs=[D,D@D,matrix_from(K1,A0),matrix_from(K2,A0)]
    for j,H in enumerate(Hs):
        w,Q=eigh(H)
        for k,t in enumerate(ts):
            val=measure((Q*np.exp(-1j*t*w))@Q.conj().T)
            acc[j,k]+=val/len(phases);acc2[j,k]+=val*val/len(phases)
    if i in (15,31,63):print("Haar quadrature prefix",i+1,"D t1/8",acc[0,2]*len(phases)/(i+1),flush=True)
for j,label in enumerate(("D","D²","K treeF","K treeR")):
    for k,t in enumerate(ts):
        print("Haar diagnostic",label,t,"v->face,dimension-change,solid-change,static-A conditional H",acc[j,k].tolist(),
              "sample scatter",np.sqrt(np.maximum(acc2[j,k]-acc[j,k]**2,0)).tolist())
assert np.max(abs(acc[2:,:,:2]))<1e-22
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_contact_routes.py

```python
#!/usr/bin/env python3
"""R1-CONTACT-CURV exact path-count projection and pair Gram.
Native NOV7 geometry; fixed isolated dodeca quintet, equal stripped gains.
Independent endpoint shortest paths, reference tree gauge. No target fit.
"""
from pathlib import Path
exec(Path(__file__).with_name("entropy_full190_gauge.py").read_text().split("# Two declared spanning-tree")[0])
from itertools import combinations_with_replacement,product
from collections import Counter,defaultdict
from math import sqrt
import sympy as sy
import mpmath as mp
import numpy as np
from scipy.linalg import eigh

ico=g["icosahedron"];Cico=np.zeros((20,12),int)
for i,f in enumerate(ico["faces"]):Cico[i,f]=1
Cs=sy.Matrix(Cico);Lf=3*sy.eye(20)-sy.Matrix((Cico@Cico.T==2).astype(int))
Ph=sy.eye(20)-Cs*(Cs.T*Cs).inv()*Cs.T
P3=Ph*(5*sy.eye(20)-Lf)/2;P5=Ph*(Lf-3*sy.eye(20))/2
assert P3*P3==P3 and P5*P5==P5 and sy.trace(P3)==sy.trace(P5)==4
P3n=np.array(P3,float);P5n=np.array(P5,float)
U=np.column_stack([eigh(P)[1][:,-4:] for P in (P3n,P5n)])
X=Cico@s["Plinear"]
dod=g["dodecahedron"];o=dod["offset"];vo=dod["v_offset"];nv=dod["V"];ne=dod["E"]
assert nv==20
B=D0[o:o+nv,o+nv:o+nv+ne]
L=sy.Matrix(B@B.T);Wrat=sy.Matrix.hstack(*(L-2*sy.eye(20)).nullspace())
assert Wrat.shape==(20,5)
chosen=[1,2,3,9,13];assert abs(Wrat[chosen,:].det())==1
W0=np.array(Wrat,float);w,Q=eigh(W0.T@W0);W=W0@(Q/np.sqrt(w))@Q.T
assert np.linalg.norm(W.T@W-np.eye(5))<1e-12
W50=np.zeros((50,5));W50[vo:vo+20]=W
allverts=[i for i in range(n) if deg[i]==0]
Kvertex=s["Cbridge"][np.ix_(allverts,allverts)].copy()
for a,v,ee,f in blocks:
    ix0=[allverts.index(i) for i in range(a,a+v)]
    BB=D0[a:a+v,a+v:a+v+ee];Kvertex[np.ix_(ix0,ix0)]+=BB@BB.T
assert np.linalg.norm(Kvertex@W50-2*W50)<1e-11
print("exact dodeca eigen2 basis determinant",Wrat[chosen,:].det(),"full native residual",np.linalg.norm(Kvertex@W50-2*W50))

# Independent interval reconstruction of X coefficient support.
# Source point alphabets exact integer, phi, inverse phi; q4+q3 moments.
iv=mp.iv;iv.dps=50
phi=(1+iv.sqrt(5))/2
z=iv.mpf(0);one=iv.mpf(1)
def alph(name):
    if name=="tetrahedron":return [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    if name=="cube":return list(product((-1,1),repeat=3))
    if name=="octahedron":return [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    if name=="dodecahedron":
        return list(product((-1,1),repeat=3))+[(0,a/phi,b*phi) for a,b in product((-1,1),repeat=2)]+[(a/phi,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b/phi) for a,b in product((-1,1),repeat=2)]
    return [(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]
def mom(v):
    xyz=[iv.mpf(x) for x in v];d=iv.sqrt(sum(x*x for x in xyz));x,y,q=[a/d for a in xyz]
    return [x,y,q,(x*x-y*y)/iv.sqrt(2),(x*x+y*y-2*q*q)/iv.sqrt(6),iv.sqrt(2)*x*y,iv.sqrt(2)*x*q,iv.sqrt(2)*y*q]
vv=[];ii=[]
for name in g:
    aa=alph(name);rows=[mom(v) for v in aa];vv.extend(rows)
    if name=="icosahedron":ii=rows
def gram(rows):
    return [[sum(r[i]*r[j] for r in rows) for j in range(8)] for i in range(8)]
G=gram(vv)
gd=[iv.mpf(50)/3]*3+[iv.mpf(94)/15]*2+[iv.mpf(104)/15]*3
cross=4*iv.sqrt(6)/9
pairs0=[(0,7),(1,6),(2,5)]
for i in range(8):
    for j in range(8):
        v=gd[i] if i==j else cross if (i,j) in pairs0 or (j,i) in pairs0 else z
        diff=G[i][j]-v
        assert float(diff.a)<1e-40 and float(diff.b)>-1e-40
R=[[z for j in range(8)] for i in range(8)]
for i in (3,4):R[i][i]=1/iv.sqrt(gd[i])
for i,j in pairs0:
    a,b=gd[i],gd[j];c=cross;t=iv.sqrt(a*b-c*c);f=iv.sqrt(a+b+2*t)
    den=(a+t)*(b+t)-c*c
    R[i][i]=f*(b+t)/den;R[j][j]=f*(a+t)/den;R[i][j]=R[j][i]=-f*c/den
Eg=[[sum(v[k]*R[k][j] for k in range(8)) for j in range(8)] for v in vv]
Ic=[[v[i]/iv.sqrt(4 if i<3 else iv.mpf(8)/5) for i in range(8)] for v in ii]
Xi=[[sum(Cico[a,b].item()*sum(Ic[b][k]*Eg[i][k] for k in range(8)) for b in range(12)) for i in range(vo,vo+20)] for a in range(20)]
def ivq(v):return iv.mpf(int(v.p))/int(v.q)
mn=[]
for P in (P3,P5):
    pp=[[ivq(P[i,j]) for j in range(20)] for i in range(20)]
    low=[]
    for a,b in combinations_with_replacement(range(20),2):
        v=[sum(pp[i][j]*Xi[j][a]*Xi[j][b] for j in range(20)) for i in range(20)]
        def lb(x):
            lo,hi=float(x.a),float(x.b)
            return min(abs(lo),abs(hi)) if lo*hi>0 else 0.
        q=max(map(lb,v));assert q>1e-6;low.append(q)
    mn.append(min(low))
print("interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower",mn)

# Exact shortest path enumeration in reference-tree gauge. Each
# covariant vertex coordinate uses the same reference transport; path
# ratios reduce to integer cotree phase vectors. No gauge-dependent band.
adj=[[] for _ in range(n)]
for a,b in links:adj[a].append(b);adj[b].append(a)
dist={0:0};paths={0:[()]};ref={0:()};q=[0]
for i in q:
    for j in sorted(adj[i]):
        if j not in dist:
            dist[j]=dist[i]+1;q.append(j);paths[j]=[];ref[j]=ref[i]+(route(j,i),)
        if dist[j]==dist[i]+1:paths[j].extend(p+(route(j,i),) for p in paths[i])
assert len(dist)==n
treelinks=set(abs(p[-1])-1 for i,p in ref.items() if i)
cotree=sorted(set(range(len(links)))-treelinks);ct={l:k for k,l in enumerate(cotree)}
assert len(cotree)==175
def key(path):
    z=[0]*len(cotree)
    for tok in path:
        l=abs(tok)-1
        if l in ct:z[ct[l]]-=1 if tok>0 else -1
    return bytes(v+128 for v in z)
zkey=bytes([128]*175)
def plus(a,b):return bytes(x+y-128 for x,y in zip(a,b))
def minus(a,b):return bytes(x-y+128 for x,y in zip(a,b))
def scale(a,k):return bytes(128+k*(x-128) for x in a)
Pth=[Counter(key(p) for p in paths[o+i]) for i in range(20)]
counts=[sum(x.values()) for x in Pth]
print("dodeca shortest path counts",counts,"selected",[(i,counts[i]) for i in chosen])
assert all(counts[i]>=3 for i in chosen)
# Pair embedding, map whose evaluation on u⊗u equals native h(u).
sites=list(combinations_with_replacement(range(20),2));modes=list(combinations_with_replacement(range(5),2))
Bpair=np.zeros((210,15));Fpair=np.zeros((8,210))
for a,(i,j) in enumerate(sites):
    Fpair[:,a]=sqrt(2 if i!=j else 1)*(U.T@(X[:,vo+i]*X[:,vo+j]))
    for b,(k,l) in enumerate(modes):
        Bpair[a,b]=(W[i,k]*W[j,l]+W[i,l]*W[j,k])/sqrt((1+(i==j))*(1+(k==l)))
assert np.linalg.norm(Bpair.T@Bpair-np.eye(15))<1e-12
maps=np.einsum("ai,ib->iab",Fpair,Bpair)
A0=maps.sum(0)
assert np.linalg.matrix_rank(A0,tol=1e-10)==8
e0,V0=eigh(A0.T@A0);dark=V0[:,:7];bright=V0[:,-1]
print("flat contact singular values squared",e0.tolist(),"nullity7")

def conv(D,E):
    a=Counter()
    for x,c in D.items():
        for y,d in E.items():a[plus(x,y)]+=c*d
    return a
Dpair=[Counter({scale(k,2):v for k,v in Pth[i].items()}) if i==j else conv(Pth[i],Pth[j]) for i,j in sites]
den=np.array([counts[i]*(counts[j] if i!=j else 1) for i,j in sites],np.int64)
assert all(sum(D.values())==d for D,d in zip(Dpair,den))
print("monomial phase distributions",len(Dpair),"unique count sum",sum(map(len,Dpair)),"max",max(map(len,Dpair)))

# Exact Haar mean of ensemble Gram at a given Fourier difference. Shared
# endpoints cancel their powers FIRST (same random path at endpoint).
def reduced(a,b):
    d=Counter(sites[b]);d.subtract(sites[a])
    pos=[];neg=[]
    for i,k in d.items():
        if k>0:pos.append((i,k))
        if k<0:neg.append((i,-k))
    def side(v):
        if not v:return {zkey:1},1
        if len(v)==1:
            i,k=v[0];return {scale(x,k):c for x,c in Pth[i].items()},counts[i]
        (i,k),(j,l)=v;assert k==l==1
        idx=siteidx[tuple(sorted((i,j)))];return Dpair[idx],int(den[idx])
    return side(neg),side(pos)
siteidx={s:i for i,s in enumerate(sites)}
def dotcount(D,E):
    if len(D)>len(E):D,E=E,D
    return sum(c*E.get(k,0) for k,c in D.items())
Haar=np.empty((210,210));MeanHaar=np.empty_like(Haar)
for a in range(210):
    for b in range(a,210):
        (D,da),(E,db)=reduced(a,b)
        v=dotcount(D,E)/(da*db)
        w=dotcount(Dpair[a],Dpair[b])/(int(den[a])*int(den[b]))
        Haar[a,b]=Haar[b,a]=v;MeanHaar[a,b]=MeanHaar[b,a]=w
assert np.max(abs(np.diag(Haar)-1))==0
assert np.min(np.linalg.eigvalsh(Haar-MeanHaar))>-1e-10
def gram(H,weight):
    Fw=Fpair.T@(weight[:,None]*Fpair)
    return Bpair.T@(H*Fw)@Bpair
Gh=gram(Haar,np.ones(8));Gbar=gram(MeanHaar,np.ones(8))
G_eff=Gh/4-gram(MeanHaar,np.repeat([1/36,1/32],4))
assert np.linalg.eigvalsh(G_eff).min()>0
print("exact-count Haar ensemble Gram eig",eigh(Gh,eigvals_only=True).tolist())
print("coherent mean Haar Gram eig",eigh(Gbar,eigvals_only=True).tolist())
print("Haar minimized-history contact eig",eigh(G_eff,eigvals_only=True).tolist(),
      "former flat dark compressed eig",eigh(dark.T@G_eff@dark,eigvals_only=True).tolist())

# Exact full fixed-connection independent path average (all endpoint
# moments): evaluate q^k for every distinct path; compare coherent mean.
def evalkey(k,A):return np.exp(1j*np.dot(np.frombuffer(k,dtype=np.uint8).astype(int)-128,A))
def matrix_fixed(A):
    Uq=[{k:sum(c*evalkey(scale(x,k),A) for x,c in z.items())/counts[i]
          for k in (-2,-1,0,1,2)} for i,z in enumerate(Pth)]
    m=np.array([Uq[i][2] if i==j else Uq[i][1]*Uq[j][1] for i,j in sites])
    H=np.ones((210,210),complex)
    for i in range(210):
        for j in range(i+1,210):
            cp=Counter(sites[j]);cp.subtract(sites[i]);z=1.
            for a,k in cp.items():z*=Uq[a][k]
            H[i,j]=z;H[j,i]=z.conjugate()
    Aba=np.einsum("i,iab->ab",m,maps)
    return gram(H,np.ones(8))/4-Aba.conj().T@(np.repeat([1/36,1/32],4)[:,None]*Aba),Aba
rng=np.random.default_rng(20261212)
aa=rng.uniform(-1,1,175)
for v in (0.,.01,.1,1.):
    X0,Aba=matrix_fixed(v*aa);ev=eigh(X0,eigvals_only=True)
    print("fixed curved average",v,"min/max",ev[0],ev[-1],"former dark",eigh(dark.T@X0@dark,eigvals_only=True).tolist())
    if v>0:assert ev[0]>0
print("ALL REACHED ASSERTIONS PASSED")
```

### entropy_contact_finite_energy_bound.py

```python
#!/usr/bin/env python3
"""Relative interacting/contact-free ground bound on all 175 rotors.
Uses prior independent endpoint path measure, fixed reference-dressed band,
stiffness Hamiltonian, and unit electric kinetic (explicit hypotheses).
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_routes.py').read_text().split('# Exact full fixed-connection')[0])
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np
from scipy.linalg import eigh

# Integer full Gauss chart, with physical link fields rather than a
# diagonal approximation in cotree coordinates.
treeflux=[vector(ref[i]) for i in range(n)]
cycles=[]
for l in cotree:
    a,b=links[l];c=np.zeros(len(links),int);c[l]=1;c-=treeflux[a]-treeflux[b]
    cycles.append(c)
cycles=np.array(cycles)
assert np.array_equal(cycles[:,cotree],np.eye(175,dtype=int)) and not np.any(div@cycles.T)
Fv=np.array([treeflux[o+i] for i in range(20)])
Fs=np.array([Fv[i]+Fv[j] for i,j in sites])
assert not np.any(Fs[:,cotree])
print('actual cotree rank',len(cotree),'active path axes',sum(any(x[k]!=128 for d in Pth for x in d) for k in range(175)))
print('physical cycle length histogram',dict(Counter(np.sum(cycles*cycles,axis=1))))

# Exact Haar vacuum one-particle vertex stiffness. Incidence piece has
# integer coefficient; dodeca Cbridge= (1+raw_i.dot(raw_j))/5 exactly.
K0i=[[iv.mpf(0) for j in range(20)] for i in range(20)]
K0n=np.zeros((20,20))
raw_d=alph('dodecahedron')
for i in range(20):
    for j in range(20):
        lap=0
        for mid in np.flatnonzero(D0[:,o+j]):
            if D0[o+i,mid] and key((route(mid,o+j),route(o+i,mid)))==zkey:
                lap+=int(D0[o+i,mid]*D0[mid,o+j])
        prob=Fr(1) if i==j else Fr(dotcount(Pth[i],Pth[j]),counts[i]*counts[j])
        c=(iv.mpf(1)+sum(iv.mpf(a)*iv.mpf(b) for a,b in zip(raw_d[i],raw_d[j])))/5
        K0i[i][j]=lap+c*iv.mpf(prob.numerator)/prob.denominator
        K0n[i,j]=lap+float(c.mid)*float(prob)
        assert abs(float(K0i[i][j].mid)-K0n[i,j])<1e-13
assert np.max(abs(K0n-K0n.T))<1e-12
def unpair(v):
    b=np.zeros((5,5))
    for z,(i,j) in zip(v,modes):b[i,j]=b[j,i]=z/sqrt(1+(i!=j))
    return b
def pairmat(L):
    bs=np.array([unpair(v) for v in np.eye(15)])
    return 2*np.einsum('aij,ik,bkj->ab',bs,L,bs)
E0=Bpair.T@(np.sum(Fs*Fs,axis=1)[:,None]*Bpair)/2
H0=pairmat(W.T@K0n@W)+E0
ee,V=eigh(H0)
print('free full-Haar zero-mode Ritz eigenvalues',ee.tolist())

# Convert a numerical minimizer to a rational test vector before
# certifying its energy by interval sums; no numerical eigenvalue used
# as a lower bound or as a value of a physical constant.
b=unpair(V[:,0]);T=np.linalg.solve(W0.T@W0,W0.T@W)
b0=T@b@T.T;Dnr=2**20
Bi=np.round(b0*Dnr).astype(np.int64)
assert np.array_equal(Bi,Bi.T)
S=np.array(Wrat,dtype=np.int64)@Bi@np.array(Wrat,dtype=np.int64).T
norm=int(sum(int(a)**2 for a in S.flat))
ss=S@S.T
ek_num=sum(int(S[i,j])**2*int((Fv[i]+Fv[j])@(Fv[i]+Fv[j])) for i in range(20) for j in range(20))
ritz=(2*sum(int(ss[i,j])*K0i[i][j] for i in range(20) for j in range(20))+iv.mpf(ek_num)/2)/norm
print('rational trial integer tensor coordinates',Bi.tolist(),'norm',norm,'energy interval',ritz)
assert ritz.b < iv.mpf(27)/2

# Every phase pair used by independent interpolation is a nontrivial
# character after reference gauge fixing; selected 3 paths fixed by
# lexicographic ordering, no sampled target or angle selection.
for i in chosen:
    ss0=sorted(Pth[i])[:3];assert len(ss0)==3
    for p,q in combinations(ss0,2):assert p!=q
    print('basis row',i,'path count',counts[i],'three relative character supports',[[k for k,v in enumerate(x) if v!=128] for x in ss0])
detgram=int((Wrat.T*Wrat).det());pmin=Fr(1,np.prod([counts[i] for i in chosen],dtype=np.int64).item())
# Outward interval checks rather than relying on the prior displayed
# floating lower magnitude.
pp=[[ivq(P5[i,j]) for j in range(20)] for i in range(20)]
qmin=iv.mpf(1)/100
for i,j in combinations_with_replacement(chosen,2):
    proj=[sum(pp[a][l]*Xi[l][i]*Xi[l][j] for l in range(20)) for a in range(20)]
    assert any(v.a>qmin.b or v.b<(-qmin).a for v in proj)
assert detgram>0
print('det exact mode Gram',detgram,'minimum conditional sample probability',pmin)

# Strengthen full tensor-product interpolation using total degree TWO.
# Certify a rational lower on sigma_min(Wchosen)^2 by exact LDL in
# the unwhitened metric. At least one coefficient >= s2/500 ||b||_F.
minsv2=float(np.linalg.svd(W[chosen],compute_uv=False)[-1]**2)
s2=Fr(1,2**int(np.ceil(-np.log2(minsv2))+1))
Qcert=Wrat[chosen,:].T*Wrat[chosen,:]-sy.Rational(s2.numerator,s2.denominator)*(Wrat.T*Wrat)
_,diagcert=Qcert.LDLdecomposition(hermitian=False);assert all(diagcert[i,i]>0 for i in range(5))
# For diag q_i² use 3-point leading-coefficient interpolation (sum
# of reciprocal denominators <=3/r²). For offdiag q_i q_j use the
# mixed difference at two points per endpoint (<=4/r²). Hold every
# other endpoint fixed; these coefficients don't depend on them.
# Sample probability for at most two selected independent endpoints
# is >=1/(max count)^2. This gives r^4 rather than r^20 or r^40.
r=Fr(1,2048);p2=Fr(1,max(counts[i] for i in chosen)**2)
goodG=p2*(s2/500)**2*(r*r/4)**2
print('exact selected-row singular-square lower',s2,'LDL pivots',[str(diagcert[i,i]) for i in range(5)],'pair sampling floor',p2)
# 1D Sobolev concentration: each bad character set has normalized Haar
# fraction <=r/2 on a coordinate fibre. For kinetic<=14, derivative
# norm <=sqrt(28)<6 and 1+4*pi*6 <97. Union of 15 events.
bad=15*r*97/2
assert bad<Fr(1,2)
# Target energy E<=13.75, hidden diagonal block >=16. True Schur
# coefficient >=1/4 - 1/(2*(16-13.75))=1/36.
schur=Fr(1,36);gap=schur*goodG/2
assert gap<Fr(1,4)
print('bad mass bound exact',bad,'good Gram lower exact fraction',goodG)
print('full infinite rotor strict ground shift lower bound',gap,'decimal',float(gap))
print('relative bound holds against actual contact-free ground, not bridge-only baseline; no truncation or fitted constant')
```

### entropy_contact_bounded_transfer.py

```python
#!/usr/bin/env python3
"""Exact bounded-sandwich transfer construction, projected native band,
full positive/negative charge oscillator excitations up to reference cut.
Quadrature numerical, analytic tail for exact quadrature. Unit Gauss
electric insertion is a separate declared hypothesis, not native inertia.
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_finite_energy_bound.py').read_text().split('# Convert a numerical minimizer')[0])
from scipy.special import ndtri, factorial
from scipy.stats import qmc
from scipy.sparse import coo_matrix,csr_matrix
from scipy.linalg import eigh
from itertools import product,combinations_with_replacement
from math import comb, factorial as fact
import time

Rclock=s['r']**2; nc=13
# Complete square of original equal-gain polynomial:
# V=quadratic(2,18-2,16-2)+ E||h-2y||^2/4 + extra curved stiffness.
lam=np.repeat([2.,16.,14.],[5,4,4]);eps=np.arccosh(1+lam/(2*Rclock));om=np.sqrt(lam*Rclock+lam**2/4)
assert np.all(lam>0)
print('bounded-transfer reference gaps',eps[[0,5,9]].tolist(),'widths',om[[0,5,9]].tolist())
Az=np.einsum('i,iab->ab',np.array([D.get(zkey,0)/d for D,d in zip(Dpair,den)]),maps)
Lextra=W.T@K0n@W-2*np.eye(5)
assert eigh(Lextra,eigvals_only=True).min()>0
print('curved Haar extra matter stiffness eig',eigh(Lextra,eigvals_only=True).tolist())

def occ(n,d):
    return [tuple(np.bincount(x,minlength=d)) for x in combinations_with_replacement(range(d),n)]
def states(Q,cut):
    out=[];ee=[];classes=[]
    for c in product(*(range(int(cut/x)+1) for x in (eps[0],eps[0],eps[5],eps[5],eps[9],eps[9]))):
        np_,nm,h3p,h3m,h5p,h5m=c
        if np_-nm+2*(h3p-h3m+h5p-h5m)!=Q:continue
        E=(np_+nm)*eps[0]+(h3p+h3m)*eps[5]+(h5p+h5m)*eps[9]
        if E>cut+1e-12:continue
        i0=len(out)
        for a,b,d,e,f,g0 in product(occ(np_,5),occ(nm,5),occ(h3p,4),occ(h3m,4),occ(h5p,4),occ(h5m,4)):
            out.append(a+d+f+b+e+g0);ee.append(E)
        classes.append((c,E,i0,len(out)))
    assert len(set(out))==len(out)
    return out,np.array(ee),classes

def mult(v,i):
    # z_i=(a_i^dagger + anti_i)/sqrt(Omega), charge positive.
    q=list(v);q[i]+=1;out=[(tuple(q),sqrt(v[i]+1)/sqrt(om[i]))]
    if v[nc+i]:
        q=list(v);q[nc+i]-=1;out.append((tuple(q),sqrt(v[nc+i])/sqrt(om[i])))
    return out
def rect(st,seqs):
    target={};triples=[]
    for seq in seqs:
        ii=[];jj=[];xx=[]
        for j,v in enumerate(st):
            D={v:1.}
            for k in seq:
                Dnew=defaultdict(float)
                for q,w in D.items():
                    for u,a in mult(q,k):Dnew[u]+=w*a
                D=Dnew
            for q,w in D.items():
                i=target.setdefault(q,len(target));ii.append(i);jj.append(j);xx.append(w)
        triples.append((ii,jj,xx))
    return [coo_matrix((xx,(ii,jj)),shape=(len(target),len(st))).tocsr() for ii,jj,xx in triples]
def dg(st,L,sign):
    ids={q:i for i,q in enumerate(st)};ii=[];jj=[];vv=[];off=nc if sign<0 else 0
    for j,q in enumerate(st):
        for b in range(5):
            if q[off+b]==0:continue
            v=list(q);v[off+b]-=1
            for a in range(5):
                if abs(L[a,b])<1e-14:continue
                v[off+a]+=1;i=ids[tuple(v)];v[off+a]-=1
                ii.append(i);jj.append(j);vv.append(L[a,b]*sqrt(q[off+b]*(v[off+a]+1)))
    return coo_matrix((vv,(ii,jj)),shape=(len(st),len(st))).tocsr()
def electric(st):
    # Compression of *full site* electric charge square: square of
    # compressed charge + one-body excursion correction (both signs).
    d=len(st);K=csr_matrix((d,d));hist=Counter(map(tuple,Fv.T))
    for f,mul in hist.items():
        if not any(f):continue
        f=np.array(f);M=W.T@(f[:,None]*W);D=W.T@((f*f)[:,None]*W)-M@M
        ch=dg(st,M,1)-dg(st,M,-1)
        K+=mul*(ch@ch+dg(st,D,1)+dg(st,D,-1))/2
    K=K.toarray();assert np.max(abs(K-K.T))<1e-10 and eigh(K,eigvals_only=True).min()>-1e-9
    return K
def residual(st,G,A,L):
    ZY=rect(st,list(modes)+[(i,) for i in range(5,nc)])
    Z=[a*sqrt(2/(1+(i==j))) for a,(i,j) in zip(ZY[:15],modes)];Y=ZY[15:]
    d=len(st);R=csr_matrix((d,d));
    for a in range(8):
        C=sum((A[a,b]*Z[b] for b in range(15)),start=csr_matrix(Z[0].shape))-2*Y[a]
        R+=C.T@C/4
    Gv=G-A.T@A;ev,Q=eigh(Gv);assert ev.min()>-1e-10
    for e,u in zip(ev,Q.T):
        if e>1e-14:
            C=sum((u[b]*Z[b] for b in range(15)),start=csr_matrix(Z[0].shape));R+=e*(C.T@C)/4
    Z1=rect(st,[(i,) for i in range(5)])
    e,Q=eigh(L);assert e.min()>-1e-10
    for lam,u in zip(e,Q.T):
        if lam>1e-14:
            C=sum((u[b]*Z1[b] for b in range(5)),start=csr_matrix(Z1[0].shape));R+=lam*(C.T@C)/2
    R=R.toarray();assert np.max(abs(R-R.T))<1e-10 and eigh(R,eigvals_only=True).min()>-1e-9
    return R

def gram_sample(st,G,A,L,lg,seed):
    # Sobol in all 26 real standard normal coordinates; hidden
    # precision shift and mean integrated analytically in importance
    # density, leaving polynomial evaluation in conditional y.
    d=len(st);Z=np.zeros((d,d),complex);n=2**lg;bs=1024
    sob=qmc.Sobol(2*nc,scramble=True,seed=seed)
    wsz=om[5:]/(om[5:]+1);pref=float(np.prod(wsz));sumw=0.
    pairs=np.array(st,dtype=int);needed=[sorted(set(zip(pairs[:,i],pairs[:,nc+i]))) for i in range(nc)]
    for off in range(0,n,bs):
        u=ndtri(sob.random(bs));w=(u[:,:nc]+1j*u[:,nc:])/sqrt(2)
        v=w[:,:5]/np.sqrt(om[:5]);P=np.column_stack([sqrt(2/(1+(i==j)))*v[:,i]*v[:,j] for i,j in modes]);h=P@A.T
        # exp[-E||h-2y||²/4-.5 z*Lz] after analytic hidden shift.
        x=.25*(np.einsum('bi,ij,bj->b',P.conj(),G,P).real-np.sum(abs(h)**2/(om[5:]+1),axis=1))+.5*np.einsum('bi,ij,bj->b',v.conj(),L,v).real
        assert x.min()>-1e-10
        wt=pref*np.exp(-x);sumw+=wt.sum()
        w[:,5:]=np.sqrt(wsz)*w[:,5:]+np.sqrt(om[5:])*h/(2*(om[5:]+1))
        F=np.ones((bs,d),complex)
        for i in range(nc):
            u=w[:,i]
            for a,b in needed[i]:
                if not(a or b):continue
                pol=sum((-1)**k*fact(k)*comb(a,k)*comb(b,k)*u**(a-k)*u.conj()**(b-k) for k in range(min(a,b)+1))/sqrt(fact(a)*fact(b))
                mask=(pairs[:,i]==a)&(pairs[:,nc+i]==b);F[:,mask]*=pol[:,None]
        F*=np.sqrt(wt[:,None]);Z+=F.conj().T@F/n
    return Z,sumw/n

def gaussian_gram(st,var):
    """Exact polynomial moments for diagonal proper Gaussian scales.
    Only floating evaluation of factorial sums, no quadrature."""
    p=np.array(st,dtype=int);d=len(st);S=np.ones((d,d))
    for i in range(nc):
        inds=sorted(set(zip(p[:,i],p[:,nc+i])));ix={a:k for k,a in enumerate(inds)}
        ind=np.array([ix[(a,b)] for a,b in zip(p[:,i],p[:,nc+i])]);M=np.zeros((len(inds),len(inds)))
        for j,(a,b) in enumerate(inds):
            for k,(c,e) in enumerate(inds):
                if a-b!=c-e:continue
                for x in range(min(a,b)+1):
                    for y in range(min(c,e)+1):
                        n=a+e-x-y;assert n==b+c-x-y
                        M[j,k]+=(-1)**(x+y)*fact(x)*fact(y)*comb(a,x)*comb(b,x)*comb(c,y)*comb(e,y)*fact(n)*var[i]**n/sqrt(fact(a)*fact(b)*fact(c)*fact(e))
        S*=M[np.ix_(ind,ind)]
    return S

def gram_control(st,G,A,L,lg,seed):
    # Rotate to diagonal extra matter stiffness before call.  The
    # uncoupled h=0 Gaussian Gram is analytic, then sample only the
    # correlated difference caused by portal h and its conditional shift.
    assert np.max(abs(L-np.diag(np.diag(L))))<1e-11
    var=np.r_[om[:5]/(om[:5]+np.diag(L)/2),om[5:]/(om[5:]+1)]
    pref=float(np.prod(var));d=len(st);n=2**lg;bs=1024
    Z=pref*gaussian_gram(st,var).astype(complex);pairs=np.array(st,dtype=int)
    assert np.max(abs(gaussian_gram(st,np.ones(nc))-np.eye(d)))<1e-10
    needed=[sorted(set(zip(pairs[:,i],pairs[:,nc+i]))) for i in range(nc)]
    groups=[[(a,b,(pairs[:,i]==a)&(pairs[:,nc+i]==b)) for a,b in needed[i] if a or b] for i in range(nc)]
    def feat(w):
        F=np.ones((bs,d),complex)
        for i in range(nc):
            u=w[:,i]
            for a,b,mask in groups[i]:
                pol=sum((-1)**k*fact(k)*comb(a,k)*comb(b,k)*u**(a-k)*u.conj()**(b-k) for k in range(min(a,b)+1))/sqrt(fact(a)*fact(b))
                F[:,mask]*=pol[:,None]
        return F
    sob=qmc.Sobol(2*nc,scramble=True,seed=seed);sw=0.
    for off in range(0,n,bs):
        u=ndtri(sob.random(bs));w0=(u[:,:nc]+1j*u[:,nc:])*np.sqrt(var/2)
        v=w0[:,:5]/np.sqrt(om[:5]);P=np.column_stack([sqrt(2/(1+(i==j)))*v[:,i]*v[:,j] for i,j in modes]);h=P@A.T
        x=.25*(np.einsum('bi,ij,bj->b',P.conj(),G,P).real-np.sum(abs(h)**2/(om[5:]+1),axis=1));assert x.min()>-1e-10
        w=w0.copy();w[:,5:]+=np.sqrt(om[5:])*h/(2*(om[5:]+1))
        wt=np.exp(-x);sw+=wt.sum();F=feat(w)*np.sqrt(wt[:,None]);F0=feat(w0)
        Z+=pref*(F.conj().T@F-F0.conj().T@F0)/n
    return Z,pref*sw/n

def run(Q,model,cut,lg,control=False):
    global W
    st,E,classes=states(Q,cut);d=len(st)
    assert d>0
    G,A,L=(A0.T@A0,A0,np.zeros((5,5))) if model=='flat' else (Gh,Az,Lextra)
    Wsave=W.copy()
    if control and model!='flat':
        l,Rm=eigh(L);L=np.diag(l);W=W@Rm
        S2=np.column_stack([np.array([b[k,l]*sqrt(1+(k!=l)) for k,l in modes]) for b in [Rm@unpair(v)@Rm.T for v in np.eye(15)]])
        assert np.max(abs(S2.T@S2-np.eye(15)))<1e-12
        G=S2.T@G@S2;A=A@S2
    K=np.zeros((d,d)) if model=='flat' else electric(st)
    assert np.max(abs((E[:,None]-E[None,:])*K))<1e-9 # count block preservation
    Href=np.diag(E)+K;er,Uref=eigh(Href);R=residual(st,G,A,L)
    print('Q',Q,model,'cut',cut,'dimension',d,'classes',classes,'reference bottom',er[:8].tolist(),'R norm',eigh(R,eigvals_only=True)[-1],flush=True)
    # Positive-only subspace versus inclusion of neutral particle-antiparticle pairs.
    mask=np.array([sum(q[nc:])==0 for q in st]);i0=np.flatnonzero(mask)
    ca=eigh(Href+R,eigvals_only=True)[:8];cap=eigh((Href+R)[np.ix_(i0,i0)],eigvals_only=True)[:8]
    print('additive Mehler+residual ground eig',ca.tolist(),'no-antiparticle',cap.tolist(),flush=True)
    f0=np.exp(-er[0]);V=(Uref*np.exp(-(er-er[0])/2))@Uref.T
    ep,Vp=eigh(Href[np.ix_(i0,i0)]);Vp=(Vp*np.exp(-(ep-er[0])/2))@Vp.T
    estimates=[]
    for seed in (201,202,203):
        tic=time.monotonic();S,sw=(gram_control if control else gram_sample)(st,G,A,L,lg,seed)
        # Nonzero eigenvalues of exact finite-rank W F_L W equal
        # those of F_L^(1/2) <W²> F_L^(1/2), not exp(-P R P/2).
        T=V@S@V;v,Z=eigh(T,subset_by_index=(d-8,d-1));vg=eigh(Vp@S[np.ix_(i0,i0)]@Vp,eigvals_only=True)[-8:]
        Es=er[0]-np.log(v[::-1]);Esp=er[0]-np.log(vg[::-1]);tail=np.exp(-cut+er[0]);elb=er[0]-np.log(v[::-1]+tail)
        print('scramble',seed,'mean importance weight',sw,'finite-rank energy',Es.tolist(),'no-anti energy',Esp.tolist(),'exact-tail lower diagnostic',elb.tolist(),'elapsed',time.monotonic()-tic,flush=True)
        estimates.append(Es)
    a=np.array(estimates);print('QMC across scramble energies mean',a.mean(0).tolist(),'sample sd',a.std(0,ddof=1).tolist(),'analytic transfer operator tail',np.exp(-cut),flush=True)
    W=Wsave

if __name__=='__main__':
    # Q2 includes first neutral pair shell; Q4 positive-only plus first
    # matter antiparticle shell. Comparable computational diagnostics.
    import sys
    lg=int(sys.argv[2]) if len(sys.argv)>2 else 15
    run(2,'flat',5.4,lg,True);run(2,'Haar+strings',5.4,lg,True)
    run(4,'flat',7.,lg,True);run(4,'Haar+strings',7.,lg,True)
    print('BOUNDED TRANSFER CALCULATIONS COMPLETE; numerical quadrature not an interval proof')
```

### entropy_contact_transfer_tail.py

```python
#!/usr/bin/env python3
"""Exact Gauss charge-string excursion lower certificate and omitted
Gaussian count-class energy floor for bounded transfer rank truncation."""
import sys
from entropy_contact_bounded_transfer import *
import sympy as sp
from fractions import Fraction
import mpmath as mp

Wr=Wrat;Mr=Wr.T*Wr;D=0*Mr
for f,c in Counter(map(tuple,Fv.T)).items():
    Z=sp.diag(*map(int,f));M=Wr.T*Z*Wr
    D+=c*(Wr.T*Z*Z*Wr-M*Mr.inv()*M)/2
mu=sp.Rational(11,8)
_,d=(D-mu*Mr).LDLdecomposition(hermitian=False)
assert all(d[i,i]>0 for i in range(5))
print('full exact excursion D',D,'metric',Mr,'lower mu',mu,'LDL pivots',[str(d[i,i]) for i in range(5)])
# The star bridge shared by every site has unit reference flow. Its
# compressed charge square is exactly (n_p+ - n_p-)²; excursion=0.
shared=[(i,np.unique(Fv[:,i]).tolist()) for i in range(Fv.shape[1]) if np.all(abs(Fv[:,i])==1) and len(set(Fv[:,i]))==1]
assert len(shared)>=1
print('shared bridge links',shared)

iv=mp.iv;iv.dps=45;R=(iv.pi/iv.e)**2
def acosh(x):return iv.log(x+iv.sqrt(x*x-1))
ep=acosh(1+1/R);e3=acosh(1+8/R);e5=acosh(1+7/R)
assert ep.a>1 and e3.a>2 and e5.a>2
# All count classes outside per-species 13 are above both minima below;
# use 14 integer count values per class (each costs >1 or >2), and
# prove selected minimum below 14.  A basis class lies entirely in/out.
ec=[ep,ep,e3,e3,e5,e5]
for Q,cut in [(2,5.4),(4,7.)]:
    st,E,classes=states(Q,cut);included={c for c,*_ in classes};out=[]
    cutexact=iv.mpf(str(cut))
    for c in product(range(14),repeat=6):
        a,b,h3p,h3m,h5p,h5m=c
        if a-b+2*(h3p-h3m+h5p-h5m)!=Q:continue
        ei=sum(v*e for v,e in zip(c,ec))
        if c in included:assert ei.b<=cutexact.a;continue
        assert ei.a>cutexact.b
        exc=iv.mpf(11)*(a+b)/8+iv.mpf((a-b)**2)/2
        out.append((ei,ei+exc,c))
    for model,j in [('flat',0),('Haar+strings',1)]:
        q=min(out,key=lambda v:float(v[j].a))
        # Exact lower to grid 1/1000 with outward checks over all classes.
        v0=int(np.floor(float(q[j].a)*1000));lo=iv.mpf(v0)/1000
        assert lo.b<14 and all(v[j].a>=lo.b for v in out)
        print('Q',Q,model,'class floor witness',q[2],'value interval',q[j],'certified omitted reference energy >=',Fraction(v0,1000),'operator norm tail <=',iv.exp(-lo))
print('EXACT RATIONAL EXCURSION + OUTWARD COUNT FLOOR CHECK PASSED')
```

### entropy_contact_rotation_ordering.py

```python
#!/usr/bin/env python3
"""Native common cyclic xyz rotation, finite-charge additive and
bounded-transfer symmetry sectors (flat only). Exact degeneracy is
conditional on the sector, not an eigenvalue certification by QMC."""
from entropy_contact_bounded_transfer import *
from scipy.linalg import block_diag,eigh,svdvals

def rotperm(pts):
    # cyclic coordinate permutation is a common rotation of all five
    # actual source point sets (not an imposed independent symmetry).
    rot=pts[:,[2,0,1]];perm=np.argmin(np.linalg.norm(rot[:,None,:]-pts[None,:,:],axis=2),axis=1)
    assert np.max(np.linalg.norm(rot-pts[perm],axis=1))<1e-12 and len(set(perm))==len(pts)
    return perm
for name,geo in g.items():
    p=rotperm(geo['points']);assert np.array_equal(p[p[p]],np.arange(len(p)))
p=rotperm(dod['points']);Pd=np.eye(20)[:,p];Rm=W.T@Pd@W
ip=rotperm(ico['points']);fac={tuple(sorted(f)):i for i,f in enumerate(ico['faces'])};fp=[fac[tuple(sorted(ip[f]))] for f in ico['faces']];Rh=U.T@np.eye(20)[:,fp]@U
assert np.max(abs(Rh[:4,4:]))<1e-12 and np.max(abs(Rh[4:,:4]))<1e-12
def sympow(R,n):
    d=len(R);oo=occ(n,d);idx={p:i for i,p in enumerate(oo)};M=np.zeros((len(oo),len(oo)))
    for j,p in enumerate(oo):
        x={(0,)*d:1.}
        for b in range(d):
            for m in range(p[b]):
                y=defaultdict(float)
                for v,w in x.items():
                    for a in range(d):
                        u=list(v);u[a]+=1;y[tuple(u)]+=w*R[a,b]*sqrt(u[a]/(m+1))
                x=y
        for u,w in x.items():M[idx[u],j]=w
    assert np.max(abs(M.T@M-np.eye(len(M))))<1e-10
    return M
S2=sympow(Rm,2);assert np.linalg.norm(A0@S2-Rh@A0)<1e-11
print('common native cyclic rotation matter trace',np.trace(Rm),'hidden traces',np.trace(Rh[:4,:4]),np.trace(Rh[4:,4:]),'portal intertwining residual',np.linalg.norm(A0@S2-Rh@A0))
import sys
lg=int(sys.argv[2]) if len(sys.argv)>2 else 15
selection=int(sys.argv[3]) if len(sys.argv)>3 else 0
for Q,cut in [(2,5.4),(4,7.)]:
    if selection and Q!=selection:continue
    st,E,cl=states(Q,cut);d=len(st);rot=[]
    RR=[Rm,Rm,Rh[:4,:4],Rh[:4,:4],Rh[4:,4:],Rh[4:,4:]]
    for c,*_ in cl:
        M=np.ones((1,1))
        for r,n in zip(RR,c):M=np.kron(M,sympow(r,n))
        rot.append(M)
    O=block_diag(*rot);assert np.max(abs(O@O@O-np.eye(d)))<1e-10
    P=(np.eye(d)+O+O@O)/3
    P=(P+P.T)/2;ep,v=eigh(P);V1=v[:,ep>.5];V2=v[:,ep<.5]
    H0=np.diag(E);Vres=residual(st,A0.T@A0,A0,np.zeros((5,5)));H=H0+Vres
    assert np.max(abs(H@O-O@H))<1e-10
    ev1=eigh(V1.T@H@V1,eigvals_only=True);ev2=eigh(V2.T@H@V2,eigvals_only=True)
    print('Q',Q,'cyclic real/complex-pair sector dims',V1.shape[1],V2.shape[1],'additive eig first trivial',ev1[:4].tolist(),'nontrivial',ev2[:6].tolist())
    assert np.max(abs(ev2[::2]-ev2[1::2]))<1e-10
    w=np.exp(-E/2);vals=[]
    for seed in (301,302,303):
        S,sw=gram_control(st,A0.T@A0,A0,np.zeros((5,5)),lg,seed)
        T=(w[:,None]*S.real)*w[None,:];T=(T+O.T@T@O+(O@O).T@T@(O@O))/3
        e1=-np.log(eigh(V1.T@T@V1,eigvals_only=True)[-4:][::-1]);e2=-np.log(eigh(V2.T@T@V2,eigvals_only=True)[-6:][::-1]);assert np.max(abs(e2[::2]-e2[1::2]))<1e-10
        vals.append(e1[0]-e2[0]);print('Q',Q,'scramble',seed,'C3-projected transfer trivial energies',e1.tolist(),'paired energies',e2.tolist(),'trivial-minus-pair',e1[0]-e2[0],flush=True)
    print('sector ordering diagnostics mean,sd',np.mean(vals),np.std(vals,ddof=1))
print('EXACT COMMON ROTATION INTERTWINING VERIFIED NUMERICALLY; transfer sector pairing conditional algebra, ground ordering not certified')
```

### entropy_contact_continuum_comparison.py

```python
#!/usr/bin/env python3
"""Direct canonical continuous-time interpolation of the same polynomial
potential versus exact discrete Mehler reference, identical occupation
classes and physical charge strings. Both quantizations conditional."""
from entropy_contact_bounded_transfer import *
import entropy_contact_bounded_transfer as btmod
from scipy.linalg import eigh

ec=np.sqrt(lam/Rclock);oc=np.sqrt(lam*Rclock)
print('continuous canonical frequencies and widths',ec[[0,5,9]].tolist(),oc[[0,5,9]].tolist(),'Mehler comparison',eps[[0,5,9]].tolist(),om[[0,5,9]].tolist())
print('continuous pair detunings', (ec[[5,9]]-2*ec[0]).tolist())
for Q,cut in [(2,5.4),(4,7.)]:
    st,E,cl=states(Q,cut);Ecan=np.array([np.dot(ec,np.array(v[:nc])+np.array(v[nc:])) for v in st]);ix=np.flatnonzero([sum(v[nc:])==0 for v in st])
    for name in ('flat','Haar+strings'):
        G,A,L=(A0.T@A0,A0,np.zeros((5,5))) if name=='flat' else (Gh,Az,Lextra)
        K=np.zeros((len(st),len(st))) if name=='flat' else electric(st)
        try:
            btmod.om=oc;Vr=btmod.residual(st,G,A,L)
        finally:btmod.om=om
        H=np.diag(Ecan)+K+Vr;f=eigh(H,eigvals_only=True)[:8];fp=eigh(H[np.ix_(ix,ix)],eigvals_only=True)[:8]
        print('Q',Q,name,'continuous canonical six energies',f.tolist(),'no-anti',fp.tolist(),'anti virtual shift',f[0]-fp[0],flush=True)
print('CONTINUUM COMPARISON PASSED; no choice of physical time inferred')
```

### entropy_contact_native_loop_events.py

```python
#!/usr/bin/env python3
"""Same native 24-slice polynomial trace, actual positive coordinate loop.
Independent event/readout and gauge-reversal tests; no physical chronology
or temperature claimed. Flat 188 quotient and fixed 5-band route models.
"""
from pathlib import Path
exec(Path(__file__).with_name('entropy_contact_finite_energy_bound.py').read_text().split('# Convert a numerical minimizer')[0])
import numpy as np
from scipy.linalg import eigh
from collections import defaultdict
from math import log,pi

N=24;R=s['r']**2;theta0=s['theta'];k=2*pi*np.fft.fftfreq(N)
assert abs(theta0-2*pi/((1+sqrt(5))/2)**2)<1e-12
Az=np.einsum('i,iab->ab',np.array([D.get(zkey,0)/d for D,d in zip(Dpair,den)]),maps)

def setup(model):
    if model=='full188-flat':
        ll,Q=eigh(D0@D0+C);keep=ll>1e-8;assert sum(keep)==188;ll=ll[keep];Q=Q[:,keep]
        # Only the native 8 portal coordinates affect quartic weight.
        J=np.zeros((190,8));J[np.array(allverts)]=s['Eglobal'];B=J.T@Q
        assert np.linalg.norm(J.T@eigh(D0@D0+C)[1][:,:2])<1e-10
        Y=Cico@s['Iico']
        def source(u):
            h=((u@Y.T)**2)@U;return h,np.sum(abs(h)**2,axis=(1,2))
    else:
        K=2*np.eye(5) if model=='band-flat' else W.T@K0n@W
        ll,Q=eigh(K);B=Q
        G,A=(A0.T@A0,A0) if model=='band-flat' else (Gh,Az)
        def source(u):
            P=np.stack([sqrt(2/(1+(i==j)))*u[:,:,i]*u[:,:,j] for i,j in modes],axis=2)
            h=P@A.T;raw=np.einsum('bti,ij,btj->b',P.conj(),G,P).real;return h,raw
    return ll,B,source

def calc(model,theta,seed,steps=6000):
    ll,B,source=setup(model);d=len(ll);p=B.shape[0];nc=6
    a=ll[None,:]+2*R*(1-np.cos(k[:,None]-theta));inv=1/a
    CP=np.einsum('id,kd,jd->kij',B,inv,B);chol=np.linalg.cholesky(CP)
    Pm=np.einsum('kd,id,kij->kdj',inv,B,np.linalg.inv(CP));
    PP=np.einsum('kdi,kdj->kij',Pm,Pm)
    cv=np.sum(inv,axis=1)-np.einsum('kdi,kd,id->k',Pm,inv,B)
    assert cv.min()>-1e-8
    mus=np.repeat([18.,16.],4);ah=mus[None,:]+2*R*(1-np.cos(k[:,None]-2*theta));
    # Remaining 54 positive native histories: exactly free spectators.
    rem=np.r_[np.repeat(10.,12),np.repeat(16.,26),np.repeat(18.,16)]
    arem=rem[None,:]+2*R*(1-np.cos(k[:,None]-2*theta));freeh=2*np.sum(1/arem,axis=1)
    rng=np.random.default_rng(seed)
    def noise():return rng.normal(size=(nc,N,p))+1j*rng.normal(size=(nc,N,p))
    def state(xi):
        u=np.einsum('kij,bkj->bki',chol,xi);ut=np.fft.ifft(u,axis=1,norm='ortho')
        h,raw=source(ut);hk=np.fft.fft(h,axis=1,norm='ortho')
        v=raw/4-np.sum(abs(hk)**2/ah[None,:,:],axis=(1,2))/2
        assert v.min()>-1e-10;return v,u,hk
    xi=noise();v,u,h=state(xi);b=.15 if model=='full188-flat' else .35
    jcnt=np.zeros((nc,2,2));tcnt=np.zeros((nc,2,2,2));psum=np.zeros((nc,2,N));joint_phase=np.zeros((nc,2));
    bstats=[];block=np.zeros((nc,9));bn=0;count=0;accept=np.zeros(nc);Ssource=0.
    small=theta-2*pi*round(N*theta/(2*pi))/N;wind=round(N*theta/(2*pi));
    # Exact gauge-equivalent relabeling, not refitting the twist.
    assert abs(np.exp(1j*N*theta)-np.exp(1j*N*small))<1e-10
    for step in range(steps):
        proposal=sqrt(1-b*b)*xi+b*noise();vn,un,hn=state(proposal)
        ok=np.log(rng.random(nc))<v-vn;xi[ok]=proposal[ok];v[ok]=vn[ok];u[ok]=un[ok];h[ok]=hn[ok];accept+=ok
        if step<steps//4 or step%6:continue
        count+=1;Ssource+=v.sum()
        zpow=np.einsum('bki,kij,bkj->bk',u.conj(),PP,u).real+2*cv[None,:]
        ypow=np.sum(abs(h/ah[None,:,:])**2+2/ah[None,:,:],axis=2)+freeh[None,:]
        psum[:,0]+=zpow;psum[:,1]+=ypow
        sr=2*R*(np.sin(theta)*(zpow@np.sin(k))+np.sin(2*theta)*(ypow@np.sin(k)))/N
        zp=np.roll(zpow,-wind,axis=1);yp=np.roll(ypow,-2*wind,axis=1)
        ss=2*R*(np.sin(small)*(zp@np.sin(k))+np.sin(2*small)*(yp@np.sin(k)))/N
        c1=zpow@np.sin(k-theta)/N;c2=ypow@np.sin(k-2*theta)/N
        assert np.max(abs(c1-zp@np.sin(k-small)/N))<1e-10 and np.max(abs(c2-yp@np.sin(k-2*small)/N))<1e-10
        # Draw exact active conditional complex Gaussian y, not just
        # source coordinate mean.  This readout compares equal quartets.
        yk=h/ah[None,:,:]+(rng.normal(size=h.shape)+1j*rng.normal(size=h.shape))/np.sqrt(ah)[None,:,:]
        yt=np.fft.ifft(yk,axis=1,norm='ortho');q3=np.sum(abs(yt[:,:,:4])**2,axis=2);q5=np.sum(abs(yt[:,:,4:])**2,axis=2)
        a0=(q5>q3).astype(int);an=np.roll(a0,-1,axis=1);ap=np.roll(a0,1,axis=1)
        for z0 in range(nc):
            j=np.bincount(2*a0[z0]+an[z0],minlength=4).reshape(2,2)
            assert j[0,1]==j[1,0] # exact closed binary event balance
            jcnt[z0]+=j;tcnt[z0]+=np.bincount(4*ap[z0]+2*a0[z0]+an[z0],minlength=8).reshape(2,2,2)
        direction=np.imag(np.einsum('bti,bti->bt',yt.conj(),np.roll(yt,-1,axis=1))*np.exp(-2j*theta))
        # Gauge transform relabeling explicitly on same coordinate draw.
        yt2=yt*np.exp(-2j*(theta-small)*np.arange(N))[None,:,None]
        d2=np.imag(np.einsum('bti,bti->bt',yt2.conj(),np.roll(yt2,-1,axis=1))*np.exp(-2j*small))
        assert np.max(abs(direction-d2))<1e-10
        ph=(direction>0).mean(axis=1);evt=(a0!=an).mean(axis=1)
        block+=np.column_stack([sr,ss,c1,c2,q3.mean(1),q5.mean(1),a0.mean(1),evt,ph]);bn+=1
        if bn==50:bstats.extend(block/bn);block[:]=0;bn=0
    tab=np.array(bstats);avg=tab.mean(axis=0);se=tab.std(axis=0,ddof=1)/sqrt(len(tab));
    J=jcnt.sum(0)/(nc*count*N);tr=tcnt.sum(0)/(nc*count*N);pi0=J.sum(1);M=(J/pi0[:,None]).T
    assert np.max(abs(J-J.T))<1e-12 and np.max(abs(M@pi0-pi0))<1e-12
    fact=tr.sum(2)[:,:,None]*tr.sum(0)[None,:,:]/pi0[None,:,None]
    cmi=float(np.sum(tr*np.log(tr/fact)))
    e=eigh(J/np.sqrt(pi0[:,None]*pi0[None,:]),eigvals_only=True)
    # Actual relative entropy for full closed coordinate path with
    # fixed uniform twist equals S_-theta-S_theta. Reverse links too
    # and path reversal is exact, so physical protocol-reversed KL=0.
    # Gauge-equivalent uniform frames change the fixed-frame path KL.
    freepow=2*np.sum(inv,axis=1);fy=2*np.sum(1/ah,axis=1)+freeh
    gfree=2*R*(np.sin(theta)*(freepow@np.sin(k))+np.sin(2*theta)*(fy@np.sin(k)))/N
    gfree_small=2*R*(np.sin(small)*(np.roll(freepow,-wind)@np.sin(k))+np.sin(2*small)*(np.roll(fy,-2*wind)@np.sin(k)))/N
    print('model',model,'theta',theta,'gauge equivalent small theta',small,'d,p,chains,samples each',d,p,nc,count,'pcn accept', (accept/steps).tolist(), 'mean reduced action',Ssource/(nc*count),flush=True)
    print('means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction',avg.tolist(),'batch-SE',se.tolist(),flush=True)
    print('free exact coordinate KL/slice (two frames)',gfree,gfree_small,'protocol reversed KL exactly zero',flush=True)
    print('actual binary closed-loop joint',J.tolist(),'stationary pi',pi0.tolist(),'reversible coarse entropy production 0','conditional eigenvalues',e.tolist(),'triple count joint',tr.tolist(),'conditional mutual information',cmi,flush=True)
    print('non-Markov next conditional P(1|previous,current)',(tr[:,:,1]/tr.sum(2)).tolist(),'P(1|current)',M[1].tolist(),flush=True)
    def kl(a,b):
        ix=a>0;return float(a[ix]@np.log(a[ix]/b[ix]))
    for init in (np.array([1.,0.]),np.array([0.,1.])):
        q=init
        for i in range(1,9):
            qn=M@q;F=q[:,None]*M.T;Brev=(qn[:,None]*M.T).T;sig=kl(F.ravel(),Brev.ravel());assert abs(sig-kl(q,pi0)+kl(qn,pi0))<1e-10
            q=qn
            if i in (1,4,8):print('iterated two-point conditional model',init.tolist(),i,'p',q.tolist(),'KL',kl(q,pi0),'last-sigma',sig,flush=True)

if __name__=='__main__':
    import sys
    steps=int(sys.argv[2]) if len(sys.argv)>2 else 6000
    for model in ('band-flat','band-Haar','full188-flat'):
        calc(model,0.,301,steps);calc(model,theta0,302,steps)
    print('NATIVE LOOP EVENT CHECKS COMPLETE; trajectory is Euclidean not physical time')
```

### Executed stdout: Rejected raw QMC pilot

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
Q 2 flat cut 5.4 dimension 398 classes [((0, 0, 0, 0, 1, 0), np.float64(2.5177537448834113), 0, 4), ((0, 0, 1, 0, 0, 0), np.float64(2.632376432256414), 4, 8), ((1, 1, 0, 0, 1, 0), np.float64(4.833518319537349), 8, 108), ((1, 1, 1, 0, 0, 0), np.float64(4.948141006910353), 108, 208), ((2, 0, 0, 0, 0, 0), np.float64(2.3157645746539384), 208, 223), ((3, 1, 0, 0, 0, 0), np.float64(4.631529149307877), 223, 398)] reference bottom [2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384] R norm 1.4378661871217786
additive Mehler+residual ground eig [3.3842623000363483, 3.3842623000363554, 3.385025795575072, 3.3850257955750758, 3.3850257955750767, 3.3860248194079157, 3.3867597355400343, 3.3867597355400347] no-antiparticle [3.3937156050118467, 3.3937156050118484, 3.3945191758717383, 3.3945191758717406, 3.3945191758717437, 3.395384695719893, 3.3965320788132094, 3.3965320788132134]
scramble 201 mean importance weight 0.3882266563979825 finite-rank energy [3.1848978433791855, 3.2504299559307515, 3.2681023929569655, 3.276881581306753, 3.293671618551155, 3.300341137570766, 3.310452879810644, 3.3158887385878435] no-anti energy [3.1943676550285662, 3.2597475367039843, 3.2784208188921875, 3.2859872867593545, 3.3020771828259274, 3.308887818522761, 3.320162115551109, 3.325355873645014] exact-tail lower diagnostic [3.0813107716864527, 3.140200486453188, 3.156013760847596, 3.1638583867135095, 3.178840558631024, 3.184784391710438, 3.1937876563089773, 3.1986234851289597] elapsed 0.29405619200042565
scramble 202 mean importance weight 0.38795403338419543 finite-rank energy [3.197937019967555, 3.2484629553149924, 3.2928032453926206, 3.2984141410299648, 3.3046016266627696, 3.3109543550874383, 3.31588215342272, 3.3190052701432258] no-anti energy [3.205502057689926, 3.257599697552143, 3.30143559041574, 3.3066053282602903, 3.3120699944084446, 3.319620420454283, 3.3235307871136106, 3.326671814434847] exact-tail lower diagnostic [3.093059292481289, 3.13843860371696, 3.178066352963434, 3.183067507853359, 3.188579050359615, 3.1942338983375205, 3.1986176286151036, 3.2013946918683645] elapsed 0.2028203879999637
scramble 203 mean importance weight 0.3881176164392687 finite-rank energy [3.196225140746861, 3.2555027563147068, 3.287257134414915, 3.305859140114929, 3.3080738032124812, 3.3118897251101185, 3.3158805373284492, 3.3203706454352817] no-anti energy [3.2027973691271145, 3.263774302716451, 3.2958826865150854, 3.313308738635118, 3.3158336207185117, 3.3190593908827664, 3.3239322864797805, 3.327439202461206] exact-tail lower diagnostic [3.091517725871429, 3.144742627160567, 3.1731199522559606, 3.189698732500414, 3.1916702792132234, 3.1950661794035735, 3.198616191341686, 3.2026084761353935] elapsed 0.19996931099740323
QMC across scramble energies mean [3.193020001364534, 3.25146522252015, 3.282720924254834, 3.293718287483882, 3.302115682808802, 3.307728405922774, 3.314071856853938, 3.318421551388784] sample sd [0.007085881763816007, 0.003632290215860895, 0.012960167040756896, 0.015048687949951543, 0.007516027433993636, 0.006414634015146173, 0.0031341261593712875, 0.0022972631402375238] analytic transfer operator tail 0.004516580942612666
Q 2 Haar+strings cut 5.4 dimension 398 classes [((0, 0, 0, 0, 1, 0), np.float64(2.5177537448834113), 0, 4), ((0, 0, 1, 0, 0, 0), np.float64(2.632376432256414), 4, 8), ((1, 1, 0, 0, 1, 0), np.float64(4.833518319537349), 8, 108), ((1, 1, 1, 0, 0, 0), np.float64(4.948141006910353), 108, 208), ((2, 0, 0, 0, 0, 0), np.float64(2.3157645746539384), 208, 223), ((3, 1, 0, 0, 0, 0), np.float64(4.631529149307877), 223, 398)] reference bottom [2.5177537448834113, 2.5177537448834113, 2.5177537448834113, 2.5177537448834113, 2.632376432256414, 2.632376432256414, 2.632376432256414, 2.632376432256414] R norm 5.992308154461814
additive Mehler+residual ground eig [5.384879060861513, 5.384879464434469, 5.384879607077111, 5.384882223346475, 5.486172827163475, 5.486186643566902, 5.486187053526366, 5.486197781694892] no-antiparticle [5.521419271330683, 5.521419862236273, 5.521419942952886, 5.521423347473338, 5.62270664560706, 5.622724656516858, 5.622724899853986, 5.622738925542502]
scramble 201 mean importance weight 0.08205051149849754 finite-rank energy [5.110341713487015, 5.122271579263117, 5.1295110846479846, 5.136963303690695, 5.219061803210433, 5.230656658846092, 5.239131989738446, 5.2482793578888804] no-anti energy [5.112600053521337, 5.124391267064794, 5.1315843763770435, 5.138927813532263, 5.221251608761174, 5.232753728601588, 5.241221117203689, 5.250220872127111] exact-tail lower diagnostic [4.551572396265101, 4.55837780323461, 4.562490575109299, 4.566710751336086, 4.612296962394531, 4.618600778021752, 4.62318748172123, 4.62811785980038] elapsed 0.20965366100062965
scramble 202 mean importance weight 0.08198116511018375 finite-rank energy [5.114423601720958, 5.124770215419618, 5.133155340210905, 5.148367809043652, 5.2223069569688665, 5.227869477417277, 5.240074352302985, 5.245881867679424] no-anti energy [5.116544430355614, 5.126848727876895, 5.1352284483327075, 5.150353148180995, 5.2245086040651, 5.229978658280123, 5.242086864802407, 5.24783984938785] exact-tail lower diagnostic [4.5539048390207855, 4.55979873466465, 4.5645560136392, 4.573142672886334, 4.6140646273750665, 4.617088506790687, 4.623696370187712, 4.626827637215406] elapsed 0.17611228900204878
scramble 203 mean importance weight 0.08213873020979993 finite-rank energy [5.100240339053175, 5.121209324310539, 5.135060086221209, 5.159898519266941, 5.218040469848759, 5.226594713315844, 5.2366944392633865, 5.2487706174806465] no-anti energy [5.10249513091488, 5.123336672491588, 5.137112936890995, 5.161809933362083, 5.220321768276465, 5.22872779960142, 5.238697644021178, 5.250703848672053] exact-tail lower diagnostic [4.545782809441677, 4.557773253252773, 4.565634260233732, 4.579613231953216, 4.61174009246588, 4.616396201708543, 4.621870148498491, 4.628382057495044] elapsed 0.1875015400000848
QMC across scramble energies mean [5.108335218087049, 5.122750372997758, 5.132575503693366, 5.148409877333763, 5.21980307667602, 5.2283736165264045, 5.238633593768273, 5.247643947682984] sample sd [0.0073014212875571385, 0.0018280916150259937, 0.0028195766358117716, 0.01146766565993206, 0.0022277438922814114, 0.002077370345819207, 0.0017442052477062053, 0.0015456482299779563] analytic transfer operator tail 0.004516580942612666
Q 4 flat cut 7.0 dimension 856 classes [((0, 0, 0, 0, 2, 0), np.float64(5.035507489766823), 0, 10), ((0, 0, 1, 0, 1, 0), np.float64(5.150130177139825), 10, 26), ((0, 0, 2, 0, 0, 0), np.float64(5.264752864512828), 26, 36), ((2, 0, 0, 0, 1, 0), np.float64(4.833518319537349), 36, 96), ((2, 0, 1, 0, 0, 0), np.float64(4.948141006910353), 96, 156), ((4, 0, 0, 0, 0, 0), np.float64(4.631529149307877), 156, 226), ((5, 1, 0, 0, 0, 0), np.float64(6.947293723961815), 226, 856)] reference bottom [4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877] R norm 1.642432713440466
additive Mehler+residual ground eig [5.7696052059531855, 5.769605205953193, 5.769785341700376, 5.769785341700377, 5.769785341700381, 5.770305625226041, 5.770305625226042, 5.770305625226046] no-antiparticle [5.780829521830255, 5.780829521830262, 5.781041084017965, 5.781041084017968, 5.781041084017971, 5.781654286938202, 5.781654286938204, 5.781654286938207]
scramble 201 mean importance weight 0.3882266563979825 finite-rank energy [5.001947062348138, 5.04948956287774, 5.159285023482339, 5.167798950368437, 5.21902768782976, 5.252333877902643, 5.263441288604638, 5.296665864174116] no-anti energy [5.242358350025429, 5.290163573475846, 5.306713689538144, 5.344848006594868, 5.359331538170426, 5.3678049114622555, 5.3959245298344545, 5.407720236227304] exact-tail lower diagnostic [4.8747867566674525, 4.916532050259462, 5.011982956852051, 5.019326465732979, 5.063328842999224, 5.091763859680308, 5.101215763302947, 5.129394117582531] elapsed 0.5799294380012725
scramble 202 mean importance weight 0.38795403338419543 finite-rank energy [4.913624617331752, 5.097824705422177, 5.117969086634018, 5.189171654743054, 5.244029302141837, 5.2641948404470815, 5.316696693938961, 5.3276015213544445] no-anti energy [5.246253896911214, 5.271641669633943, 5.302917503507711, 5.340850689197852, 5.35387872264761, 5.381571380620386, 5.395662142627839, 5.410199859514037] exact-tail lower diagnostic [4.796609638486374, 4.958720703762432, 4.976226044502271, 5.037722938386228, 5.084686851734845, 5.101856434170983, 5.146313330077908, 5.155501948054103] elapsed 0.6669557380009792
scramble 203 mean importance weight 0.3881176164392687 finite-rank energy [4.862172807810927, 5.166269028612589, 5.175417455444886, 5.237255309612597, 5.2747674251524845, 5.319574087308487, 5.337013172383129, 5.348381690454979] no-anti energy [5.278266609668623, 5.314084342180999, 5.3295497042250695, 5.3544746977015825, 5.3809698553712915, 5.399346220785205, 5.409080307508229, 5.419232937884598] exact-tail lower diagnostic [4.750711255302436, 5.018007497734595, 5.025890339811143, 5.078907762069468, 5.110837616095701, 5.148739407885481, 5.1634196652496165, 5.172967800277984] elapsed 0.8265661269979319
QMC across scramble energies mean [4.925914829163605, 5.104527765637502, 5.150890521853747, 5.19807530490803, 5.2459414717080275, 5.278700935219404, 5.305717051642243, 5.32421635866118] sample sd [0.07069298082562459, 0.05867758657713273, 0.029629875344855904, 0.03557390475557414, 0.0279190235061863, 0.03589054930470036, 0.037994998741964006, 0.02602356944815609] analytic transfer operator tail 0.0009118819655545162
Q 4 Haar+strings cut 7.0 dimension 856 classes [((0, 0, 0, 0, 2, 0), np.float64(5.035507489766823), 0, 10), ((0, 0, 1, 0, 1, 0), np.float64(5.150130177139825), 10, 26), ((0, 0, 2, 0, 0, 0), np.float64(5.264752864512828), 26, 36), ((2, 0, 0, 0, 1, 0), np.float64(4.833518319537349), 36, 96), ((2, 0, 1, 0, 0, 0), np.float64(4.948141006910353), 96, 156), ((4, 0, 0, 0, 0, 0), np.float64(4.631529149307877), 156, 226), ((5, 1, 0, 0, 0, 0), np.float64(6.947293723961815), 226, 856)] reference bottom [5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823] R norm 7.466435199365981
additive Mehler+residual ground eig [8.160702689336361, 8.160703280238327, 8.160703360955319, 8.160703871146172, 8.16070395186409, 8.16070403257936, 8.160706765478544, 8.16070735638443] no-antiparticle [8.16070268933639, 8.160703280238367, 8.160703360955363, 8.160703871146211, 8.160703951864114, 8.160704032579378, 8.160706765478556, 8.16070735638445]
scramble 201 mean importance weight 0.08205051149849754 finite-rank energy [7.637422956029061, 7.664590864269288, 7.691945392798133, 7.711279120385685, 7.718868763360637, 7.7282679337913285, 7.73894994613924, 7.753905572372422] no-anti energy [7.637422956029068, 7.664590864269295, 7.69194539279814, 7.711279120385695, 7.718868763360643, 7.72826793379134, 7.738949946139249, 7.753905572372428] exact-tail lower diagnostic [6.5756130234440615, 6.584925227355419, 6.594134135472718, 6.600542416066708, 6.603035453164747, 6.606105297171789, 6.609570580822433, 6.6143803236398675] elapsed 0.9056485699984478
scramble 202 mean importance weight 0.08198116511018375 finite-rank energy [7.6751078217216495, 7.690878118654457, 7.716775391833661, 7.724840525000374, 7.732962707931364, 7.737129696039467, 7.751581796074488, 7.762938741751817] no-anti energy [7.6751078217216575, 7.690878118654464, 7.716775391833666, 7.724840525000381, 7.732962707931371, 7.7371296960394735, 7.751581796074497, 7.7629387417518245] exact-tail lower diagnostic [6.588485542527059, 6.593777965707866, 6.602349093642899, 6.604988128579194, 6.607631379442085, 6.608981851980738, 6.613636195215657, 6.617261807098801] elapsed 0.8536854409976513
scramble 203 mean importance weight 0.08213873020979993 finite-rank energy [7.648586939223866, 7.666941701212011, 7.687047331557278, 7.705820542944128, 7.71741557289173, 7.731972795030287, 7.749976252796296, 7.765327369822747] no-anti energy [7.64858693922387, 7.666941701212018, 7.687047331557283, 7.705820542944135, 7.717415572891737, 7.731972795030294, 7.749976252796301, 7.7653273698227565] exact-tail lower diagnostic [6.579459774221718, 6.585723208387974, 6.59249747185344, 6.598741525216387, 6.602559094091377, 6.607310000820124, 6.613121375214878, 6.618020792777891] elapsed 0.8077925979996508
QMC across scramble energies mean [7.653705905658192, 7.674136894711919, 7.698589372063023, 7.71398006277673, 7.723082348061244, 7.732456808287028, 7.746835998336675, 7.7607238946489945] sample sd [0.01935691449027778, 0.014545894365884828, 0.01593882797771792, 0.009793428751197758, 0.008587436987078175, 0.004450663901055691, 0.006876540318360488, 0.006024410760872874] analytic transfer operator tail 0.0009118819655545162
BOUNDED TRANSFER CALCULATIONS COMPLETE; numerical quadrature not an interval proof

```

### Executed stdout: Control-variate transfer final

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
Q 2 flat cut 5.4 dimension 398 classes [((0, 0, 0, 0, 1, 0), np.float64(2.5177537448834113), 0, 4), ((0, 0, 1, 0, 0, 0), np.float64(2.632376432256414), 4, 8), ((1, 1, 0, 0, 1, 0), np.float64(4.833518319537349), 8, 108), ((1, 1, 1, 0, 0, 0), np.float64(4.948141006910353), 108, 208), ((2, 0, 0, 0, 0, 0), np.float64(2.3157645746539384), 208, 223), ((3, 1, 0, 0, 0, 0), np.float64(4.631529149307877), 223, 398)] reference bottom [2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384, 2.3157645746539384] R norm 1.4378661871217786
additive Mehler+residual ground eig [3.3842623000363483, 3.3842623000363554, 3.385025795575072, 3.3850257955750758, 3.3850257955750767, 3.3860248194079157, 3.3867597355400343, 3.3867597355400347] no-antiparticle [3.3937156050118467, 3.3937156050118484, 3.3945191758717383, 3.3945191758717406, 3.3945191758717437, 3.395384695719893, 3.3965320788132094, 3.3965320788132134]
scramble 201 mean importance weight 0.3881817638698938 finite-rank energy [3.3054551754588486, 3.311782981441481, 3.3142902986234017, 3.316576209893912, 3.3179479935720835, 3.3186102622598472, 3.3210005376866816, 3.3216662937631414] no-anti energy [3.3067807455149802, 3.3132004273802647, 3.3158517633206754, 3.318244642996074, 3.319645360623242, 3.3203372101113446, 3.3228615929123735, 3.323585034141871] exact-tail lower diagnostic [3.189339061714345, 3.1949712045004612, 3.1972017880676775, 3.199234863966944, 3.2004546732622376, 3.2010435054965196, 3.203168372448509, 3.2037601046549744] elapsed 1.4134542270003294
scramble 202 mean importance weight 0.38807955068903227 finite-rank energy [3.3063683618470123, 3.3151752445630396, 3.3166551509363087, 3.3174401105999722, 3.3183080468690442, 3.3200529443740763, 3.321284617960001, 3.3224518493939206] no-anti energy [3.3077541824666716, 3.3167744556342216, 3.3183148937568587, 3.319110227599773, 3.319956290898131, 3.3220934693184656, 3.323241740520912, 3.3245207285407075] exact-tail lower diagnostic [3.190152096443992, 3.197988914703156, 3.199305064475748, 3.200003078209577, 3.2007748069838806, 3.2023260643161042, 3.203420871854396, 3.204458259831072] elapsed 1.2432495360008033
scramble 203 mean importance weight 0.388050197225271 finite-rank energy [3.3079105912810043, 3.314422052637736, 3.3154965248739763, 3.3168651800894935, 3.318069347184737, 3.3196437330635895, 3.3207147593342285, 3.3217004150995066] no-anti energy [3.3093872762616066, 3.315948318090233, 3.317148588792435, 3.3185147299701634, 3.319826474374019, 3.3215420335928565, 3.3226255598726073, 3.323712010146849] exact-tail lower diagnostic [3.1915250003642264, 3.197318983261326, 3.1982746625849043, 3.1994918357303654, 3.200562573670447, 3.201962292237004, 3.2029143556920356, 3.2037904309391747] elapsed 1.155119127000944
QMC across scramble energies mean [3.3065780428622884, 3.3137934262140853, 3.3154806581445624, 3.3169605001944595, 3.318108462541955, 3.3194356465658377, 3.3209999716603034, 3.3219395194188563] sample sd [0.001241064587782817, 0.0017813592161198928, 0.0011825059958799628, 0.00043976760827834504, 0.00018318597801359067, 0.0007435105336100253, 0.00028492973455076495, 0.0004440186582914476] analytic transfer operator tail 0.004516580942612666
Q 2 Haar+strings cut 5.4 dimension 398 classes [((0, 0, 0, 0, 1, 0), np.float64(2.5177537448834113), 0, 4), ((0, 0, 1, 0, 0, 0), np.float64(2.632376432256414), 4, 8), ((1, 1, 0, 0, 1, 0), np.float64(4.833518319537349), 8, 108), ((1, 1, 1, 0, 0, 0), np.float64(4.948141006910353), 108, 208), ((2, 0, 0, 0, 0, 0), np.float64(2.3157645746539384), 208, 223), ((3, 1, 0, 0, 0, 0), np.float64(4.631529149307877), 223, 398)] reference bottom [2.5177537448834113, 2.5177537448834113, 2.5177537448834113, 2.5177537448834113, 2.632376432256414, 2.632376432256414, 2.632376432256414, 2.632376432256414] R norm 5.992308154461815
additive Mehler+residual ground eig [5.384879060861509, 5.384879464434481, 5.384879607077104, 5.384882223346468, 5.486172827163473, 5.486186643566905, 5.486187053526361, 5.486197781694891] no-antiparticle [5.521419271330681, 5.521419862236269, 5.521419942952881, 5.521423347473337, 5.622706645607054, 5.622724656516865, 5.622724899853986, 5.6227389255424844]
scramble 201 mean importance weight 0.08207431263412245 finite-rank energy [5.1303811522692495, 5.13044212709689, 5.130515368666456, 5.130633341295766, 5.232813051949012, 5.233073068799871, 5.233268221738959, 5.233490871099857] no-anti energy [5.132432013746508, 5.132493554927291, 5.132567134668456, 5.132688305853788, 5.234860609691566, 5.235124705372423, 5.235321412001959, 5.2355482105544935] exact-tail lower diagnostic [4.562983995792328, 4.563018568022363, 4.563060094188316, 4.5631269789942035, 4.619769472590768, 4.619910315235931, 4.620016012189792, 4.6201365899572] elapsed 1.3065938020008616
scramble 202 mean importance weight 0.08207312190899507 finite-rank energy [5.130352284341707, 5.1304475072142015, 5.130616034574926, 5.1307194580437105, 5.233004307738872, 5.233127123464248, 5.233202021457014, 5.23334015143301] no-anti energy [5.1324029578990835, 5.132499329560121, 5.132669722137962, 5.1327748450303226, 5.2350533356720845, 5.23517926484916, 5.235254688833547, 5.235395741764657] exact-tail lower diagnostic [4.562967627594446, 4.563021618461182, 4.563117167129876, 4.563175800890184, 4.619873071244946, 4.61993959277671, 4.619980158456942, 4.6200549677094624] elapsed 1.1260605770003167
scramble 203 mean importance weight 0.08207361233907028 finite-rank energy [5.130366687099885, 5.1304659875631256, 5.130595730807889, 5.130670785203979, 5.232919139816522, 5.233163168776578, 5.233234154834635, 5.2333488075635] no-anti energy [5.132415198054411, 5.132518203472262, 5.132649363501331, 5.1327277136566725, 5.234967465290535, 5.235215539153097, 5.235288571294545, 5.235404653324392] exact-tail lower diagnostic [4.5629757940253, 4.563032096463658, 4.563105656027817, 4.56314820717458, 4.619826938954596, 4.619959115538007, 4.619997561865187, 4.62005965559028] elapsed 1.131252454000787
QMC across scramble energies mean [5.1303667079036135, 5.130451873958072, 5.130575711349757, 5.130674528181152, 5.232912166501468, 5.233121120346898, 5.233234799343536, 5.233393276698789] sample sd [1.4433975015502603e-05, 1.2515262732804587e-05, 5.323523560503587e-05, 4.31802151188728e-05, 9.581839401087934e-05, 4.534897478538142e-05, 3.310484671716999e-05, 8.462997393719148e-05] analytic transfer operator tail 0.004516580942612666
Q 4 flat cut 7.0 dimension 856 classes [((0, 0, 0, 0, 2, 0), np.float64(5.035507489766823), 0, 10), ((0, 0, 1, 0, 1, 0), np.float64(5.150130177139825), 10, 26), ((0, 0, 2, 0, 0, 0), np.float64(5.264752864512828), 26, 36), ((2, 0, 0, 0, 1, 0), np.float64(4.833518319537349), 36, 96), ((2, 0, 1, 0, 0, 0), np.float64(4.948141006910353), 96, 156), ((4, 0, 0, 0, 0, 0), np.float64(4.631529149307877), 156, 226), ((5, 1, 0, 0, 0, 0), np.float64(6.947293723961815), 226, 856)] reference bottom [4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877, 4.631529149307877] R norm 1.642432713440466
additive Mehler+residual ground eig [5.7696052059531855, 5.769605205953193, 5.769785341700376, 5.769785341700377, 5.769785341700381, 5.770305625226041, 5.770305625226042, 5.770305625226046] no-antiparticle [5.780829521830255, 5.780829521830262, 5.781041084017965, 5.781041084017968, 5.781041084017971, 5.781654286938202, 5.781654286938204, 5.781654286938207]
scramble 201 mean importance weight 0.3881817638698938 finite-rank energy [5.633733416950543, 5.635598682761196, 5.641314895905772, 5.643542342537483, 5.644684669165982, 5.646433433575384, 5.647293551644816, 5.649117446513825] no-anti energy [5.6352090441720595, 5.637435008185877, 5.642770513165157, 5.645554818129844, 5.64643725892199, 5.647976507112018, 5.648814429693342, 5.650822148242778] exact-tail lower diagnostic [5.406552092496089, 5.408038010288339, 5.412588174625671, 5.414359807003242, 5.415268059855374, 5.4166580734800345, 5.417341559365133, 5.4187905031049395] elapsed 4.023599050000485
scramble 202 mean importance weight 0.38807955068903227 finite-rank energy [5.634366592220957, 5.639962813596064, 5.642327825937899, 5.64533975915366, 5.646795761523192, 5.6513602197998525, 5.65312394073595, 5.654232363380689] no-anti energy [5.635827604129663, 5.6414940877898, 5.643930684421125, 5.647166409570362, 5.648575235618214, 5.653189841938998, 5.654773224852235, 5.6562562025830205] exact-tail lower diagnostic [5.407056559079024, 5.4115123824396045, 5.413393923509749, 5.415788819626813, 5.416946009176971, 5.420571468197354, 5.421971444303603, 5.422851008308836] elapsed 3.8501651030019275
scramble 203 mean importance weight 0.388050197225271 finite-rank energy [5.634663804974917, 5.640037929274023, 5.641404357333961, 5.6434210149912705, 5.646261071736138, 5.6484958795171405, 5.650205897471132, 5.651993210995952] no-anti energy [5.636381630919889, 5.641722924055158, 5.643183395309842, 5.644970019594918, 5.648324267285423, 5.65033870708346, 5.6525194412783595, 5.654421270523203] exact-tail lower diagnostic [5.407293333522978, 5.4115721564642545, 5.412659344648038, 5.414263328157344, 5.4165210930163665, 5.418296777115256, 5.41965493445275, 5.421073971656878] elapsed 4.076073289001215
QMC across scramble energies mean [5.634254604715473, 5.638533141877094, 5.641682359725877, 5.644101038894138, 5.64591383414177, 5.648763177630793, 5.650207796617299, 5.651781006963489] sample sd [0.00047519613846607026, 0.0025415936572213047, 0.0005607769698638397, 0.0010744770841578473, 0.0010975464433791219, 0.002474245710630883, 0.0029151950095269194, 0.0025640527592613333] analytic transfer operator tail 0.0009118819655545162
Q 4 Haar+strings cut 7.0 dimension 856 classes [((0, 0, 0, 0, 2, 0), np.float64(5.035507489766823), 0, 10), ((0, 0, 1, 0, 1, 0), np.float64(5.150130177139825), 10, 26), ((0, 0, 2, 0, 0, 0), np.float64(5.264752864512828), 26, 36), ((2, 0, 0, 0, 1, 0), np.float64(4.833518319537349), 36, 96), ((2, 0, 1, 0, 0, 0), np.float64(4.948141006910353), 96, 156), ((4, 0, 0, 0, 0, 0), np.float64(4.631529149307877), 156, 226), ((5, 1, 0, 0, 0, 0), np.float64(6.947293723961815), 226, 856)] reference bottom [5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823, 5.035507489766823] R norm 7.466435199365973
additive Mehler+residual ground eig [8.16070268933636, 8.160703280238316, 8.160703360955313, 8.160703871146177, 8.160703951864082, 8.16070403257935, 8.160706765478547, 8.160707356384417] no-antiparticle [8.160702689336388, 8.160703280238359, 8.16070336095536, 8.160703871146216, 8.160703951864114, 8.16070403257938, 8.160706765478556, 8.160707356384444]
scramble 201 mean importance weight 0.08207431263412245 finite-rank energy [7.7643991507682015, 7.764474441139804, 7.764612797012624, 7.7646986672007845, 7.764831057309177, 7.76500802652313, 7.76507170754447, 7.76524657041087] no-anti energy [7.764399150768202, 7.7644744411398054, 7.764612797012624, 7.764698667200786, 7.764831057309177, 7.76500802652313, 7.76507170754447, 7.7652465704108735] exact-tail lower diagnostic [6.61772599844909, 6.617749916977872, 6.617793867189006, 6.617821142678795, 6.617863191453044, 6.617919393182888, 6.6179396152859535, 6.617995139004212] elapsed 4.040041919000942
scramble 202 mean importance weight 0.08207312190899507 finite-rank energy [7.764021729489945, 7.764315623829425, 7.764490092068984, 7.764842410378258, 7.764936338757151, 7.765059366755128, 7.765380430588114, 7.765544663130888] no-anti energy [7.764021729489945, 7.764315623829427, 7.764490092068985, 7.764842410378259, 7.764936338757153, 7.76505936675513, 7.765380430588115, 7.765544663130889] exact-tail lower diagnostic [6.61760607931697, 6.617699461858886, 6.617754888869735, 6.617866797154648, 6.61789662746204, 6.617935696499212, 6.618037638775347, 6.618089776278964] elapsed 4.146928810001555
scramble 203 mean importance weight 0.08207361233907028 finite-rank energy [7.76422275935486, 7.764418801361704, 7.764581966897445, 7.764847215008318, 7.764869106635736, 7.765091050345857, 7.7651492975867615, 7.765350101115535] no-anti energy [7.76422275935486, 7.764418801361707, 7.764581966897445, 7.76484721500832, 7.764869106635736, 7.765091050345857, 7.765149297586765, 7.765350101115535] exact-tail lower diagnostic [6.617669956949018, 6.617732241242134, 6.6177840740350415, 6.617868323082719, 6.617875275698031, 6.617945757477675, 6.617964253053453, 6.618028009697233] elapsed 4.214222754002549
QMC across scramble energies mean [7.764214546537668, 7.764402955443644, 7.764561618659684, 7.764796097529121, 7.764878834234021, 7.765052814541373, 7.765200478573116, 7.765380444885764] sample sd [0.0001888446268623574, 8.058569574262194e-05, 6.383309395160815e-05, 8.441133085806496e-05, 5.331055662970073e-05, 4.189794044916738e-05, 0.00016059918879716804, 0.00015134522035981475] analytic transfer operator tail 0.0009118819655545162
BOUNDED TRANSFER CALCULATIONS COMPLETE; numerical quadrature not an interval proof

```

### Executed stdout: Rational/interval tail

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
full exact excursion D Matrix([[211/12, 37/4, 209/24, 9, 9], [37/4, 49/4, 3, 47/8, 51/8], [209/24, 3, 139/12, 6, 139/24], [9, 47/8, 6, 73/6, 37/12], [9, 51/8, 139/24, 37/12, 12]]) metric Matrix([[12, 6, 6, 6, 6], [6, 8, 2, 4, 4], [6, 2, 8, 4, 4], [6, 4, 4, 8, 2], [6, 4, 4, 2, 8]]) lower mu 11/8 LDL pivots ['13/12', '17/52', '81/272', '439/1296', '17129/47412']
shared bridge links [(362, [-1])]
Q 2 flat class floor witness (4, 2, 0, 0, 0, 0) value interval [6.9472937239618146263463138792253826116031446896502, 6.9472937239618146263463138792253826116031446966567] certified omitted reference energy >= 6947/1000 operator norm tail <= [0.00096151537733038925284301733491764009291402071035502, 0.00096151537733038925284301733491764009291402071112478]
Q 2 Haar+strings class floor witness (0, 0, 0, 0, 2, 1) value interval [7.5532612346502342449490445684070469471743658074172, 7.5532612346502342449490445684070469471743658116211] certified omitted reference energy >= 7553/1000 operator norm tail <= [0.00052453416186456644266766605214744542984213469102397, 0.00052453416186456644266766605214744542984213469145161]
Q 4 flat class floor witness (3, 1, 0, 0, 1, 0) value interval [7.1492828941912878325472241089526040567935517284388, 7.1492828941912878325472241089526040567935517354452] certified omitted reference energy >= 7149/1000 operator norm tail <= [0.00078564933795512688858778151653105880672973313960657, 0.00078564933795512688858778151653105880672973314020527]
Q 4 Haar+strings class floor witness (0, 0, 0, 0, 3, 1) value interval [10.07101497953364565993205942454272926289915440989, 10.071014979533645659932059424542729262899154415495] certified omitted reference energy >= 10071/1000 operator norm tail <= [0.000042288304479023923064839432496477596202788675822691, 0.000042288304479023923064839432496477596202788675886837]
EXACT RATIONAL EXCURSION + OUTWARD COUNT FLOOR CHECK PASSED

```

### Executed stdout: C3 rotation 2^15

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
common native cyclic rotation matter trace -1.0 hidden traces 1.0 1.0 portal intertwining residual 1.867306304278955e-15
Q 2 cyclic real/complex-pair sector dims 134 264 additive eig first trivial [3.3850257955750758, 3.386024819407908, 3.386759735540029, 3.3962660762006283] nontrivial [3.3842623000363514, 3.3842623000363523, 3.3850257955750713, 3.3850257955750758, 3.3867597355400347, 3.3867597355400365]
Q 2 scramble 301 C3-projected transfer trivial energies [3.3183610985736047, 3.3213528798726397, 3.323749249767347, 3.3311052295493964] paired energies [3.316993753002933, 3.316993753002934, 3.3186252698417187, 3.31862526984172, 3.32065158844293, 3.3206515884429315] trivial-minus-pair 0.0013673455706717519
Q 2 scramble 302 C3-projected transfer trivial energies [3.3149860219124463, 3.320373679551324, 3.3214271922324667, 3.3293198604690395] paired energies [3.317164467433538, 3.31716446743354, 3.318036009999892, 3.3180360099998936, 3.32035070378577, 3.320350703785771] trivial-minus-pair -0.0021784455210918097
Q 2 scramble 303 C3-projected transfer trivial energies [3.319157539101613, 3.319354534013613, 3.3228216954764163, 3.3295439187034575] paired energies [3.3181247035721935, 3.3181247035721935, 3.3194786993249594, 3.3194786993249603, 3.3216178902764955, 3.321617890276497] trivial-minus-pair 0.0010328355294193514
sector ordering diagnostics mean,sd 7.391185966643121e-05 0.001957756259067191
Q 4 cyclic real/complex-pair sector dims 286 570 additive eig first trivial [5.769785341700377, 5.770305625226042, 5.770924667222014, 5.771835862762304] nontrivial [5.769605205953184, 5.769605205953197, 5.769785341700373, 5.769785341700377, 5.770305625226041, 5.770305625226045]
Q 4 scramble 301 C3-projected transfer trivial energies [5.671746790497509, 5.678139399043847, 5.684240699224751, 5.687852547451308] paired energies [5.674952156123081, 5.674952156123083, 5.678286215406576, 5.678286215406576, 5.68198278266392, 5.68198278266392] trivial-minus-pair -0.003205365625571943
Q 4 scramble 302 C3-projected transfer trivial energies [5.6678021346607785, 5.6785042079332335, 5.679290831183299, 5.681648581057782] paired energies [5.671307646748919, 5.671307646748921, 5.67316398118053, 5.673163981180531, 5.677284198593653, 5.677284198593654] trivial-minus-pair -0.003505512088140428
Q 4 scramble 303 C3-projected transfer trivial energies [5.674183131178593, 5.682399309907429, 5.684030752300868, 5.688291885194672] paired energies [5.677646993642944, 5.677646993642945, 5.682327911152027, 5.6823279111520275, 5.683677504259203, 5.683677504259203] trivial-minus-pair -0.003463862464351486
sector ordering diagnostics mean,sd -0.003391580059354619 0.00016260545594226538
EXACT COMMON ROTATION INTERTWINING VERIFIED NUMERICALLY; transfer sector pairing conditional algebra, ground ordering not certified

```

### Executed stdout: C3 rotation 2^17 Q4

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
common native cyclic rotation matter trace -1.0 hidden traces 1.0 1.0 portal intertwining residual 1.867306304278955e-15
Q 4 cyclic real/complex-pair sector dims 286 570 additive eig first trivial [5.769785341700377, 5.770305625226042, 5.770924667222014, 5.771835862762304] nontrivial [5.769605205953184, 5.769605205953197, 5.769785341700373, 5.769785341700377, 5.770305625226041, 5.770305625226045]
Q 4 scramble 301 C3-projected transfer trivial energies [5.690554405977144, 5.691064641567794, 5.693768918366632, 5.697500198884465] paired energies [5.6885167977099025, 5.688516797709904, 5.6918728095466395, 5.69187280954664, 5.693422275411574, 5.693422275411575] trivial-minus-pair 0.0020376082672415308
Q 4 scramble 302 C3-projected transfer trivial energies [5.686442241725789, 5.687039352405635, 5.690893693378814, 5.693681626824004] paired energies [5.6840587795600195, 5.684058779560021, 5.686584751817281, 5.686584751817283, 5.689083858466142, 5.689083858466142] trivial-minus-pair 0.0023834621657696786
Q 4 scramble 303 C3-projected transfer trivial energies [5.688075354704662, 5.6896397910953525, 5.692949696019397, 5.695299721701909] paired energies [5.688772531196376, 5.688772531196377, 5.6901506944233455, 5.690150694423346, 5.691658811181061, 5.691658811181064] trivial-minus-pair -0.000697176491714302
sector ordering diagnostics mean,sd 0.0012412979804323025 0.0016876510863193322
EXACT COMMON ROTATION INTERTWINING VERIFIED NUMERICALLY; transfer sector pairing conditional algebra, ground ordering not certified

```

### Executed stdout: Initial canonical alias failure

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
continuous canonical frequencies and widths [1.223656741037525, 3.4610239177290603, 3.237491426893056] [1.6344452924798356, 4.622909399163687, 4.324335775441873] Mehler comparison [1.1578822873269692, 2.632376432256414, 2.5177537448834113] [1.9160927467399629, 9.239658614520126, 8.227993673962473]
continuous pair detunings [1.0137104356540103, 0.790177944818006]
Traceback (most recent call last):
  File "/workspace/scratch/82f93566bafd/entropy_contact_continuum_comparison.py", line 18, in <module>
    b.om=oc;Vr=b.residual(st,G,A,L)
    ^^^^
AttributeError: 'int' object has no attribute 'om'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/workspace/scratch/82f93566bafd/entropy_contact_continuum_comparison.py", line 19, in <module>
    finally:b.om=om
            ^^^^
AttributeError: 'int' object has no attribute 'om'

```

### Executed stdout: Corrected canonical

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
bounded-transfer reference gaps [1.1578822873269692, 2.632376432256414, 2.5177537448834113] widths [1.9160927467399629, 9.239658614520126, 8.227993673962473]
curved Haar extra matter stiffness eig [0.9594438057409443, 1.1540051481938145, 1.453954377740754, 1.588872924685882, 2.165699618442958]
continuous canonical frequencies and widths [1.223656741037525, 3.4610239177290603, 3.237491426893056] [1.6344452924798356, 4.622909399163687, 4.324335775441873] Mehler comparison [1.1578822873269692, 2.632376432256414, 2.5177537448834113] [1.9160927467399629, 9.239658614520126, 8.227993673962473]
continuous pair detunings [1.0137104356540103, 0.790177944818006]
Q 2 flat continuous canonical six energies [4.4387774489077945, 4.438777448907797, 4.439850321720883, 4.439850321720888, 4.439850321720888, 4.44136290724629, 4.4420841733745755, 4.4420841733745835] no-anti [4.45593405152655, 4.455934051526554, 4.457103156918228, 4.45710315691823, 4.457103156918231, 4.458441530665514, 4.459822227645187, 4.45982222764519] anti virtual shift -0.017156602618755734
Q 2 Haar+strings continuous canonical six energies [7.389935086129563, 7.389936126405747, 7.389936576134991, 7.389943752989645, 7.598467830626467, 7.598507982484023, 7.598509348133075, 7.5985407107296705] no-anti [7.5709164738549894, 7.570918043757843, 7.570918317553298, 7.570927932542463, 7.779427940674047, 7.779481789485803, 7.779482679529799, 7.779524844463104] anti virtual shift -0.18098138772542605
Q 4 flat continuous canonical six energies [6.981961012842581, 6.981961012842596, 6.982195103219012, 6.982195103219016, 6.982195103219023, 6.982929971726435, 6.982929971726438, 6.982929971726446] no-anti [7.001501992601341, 7.001501992601342, 7.001796771465248, 7.001796771465252, 7.001796771465252, 7.002689297259638, 7.00268929725964, 7.0026892972596455] anti virtual shift -0.01954097975875957
Q 4 Haar+strings continuous canonical six energies [11.039638625433762, 11.039640195305676, 11.039640469105798, 11.039641765228103, 11.039642039034305, 11.03964231281814, 11.03965008411613, 11.039651654021338] no-anti [11.03963862543414, 11.039640195306154, 11.03964046910627, 11.039641765228511, 11.039642039034652, 11.039642312818554, 11.039650084116301, 11.039651654021489] anti virtual shift -3.7836400679225335e-13
CONTINUUM COMPARISON PASSED; no choice of physical time inferred

```

### Executed stdout: 24-slice events and entropy

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
exact dodeca eigen2 basis determinant 1 full native residual 1.0286010819428577e-15
interval reconstructed all 210 dodeca monomials nonzero in both quartets; conservative lower [0.00014280608355518506, 0.010569894824513294]
dodeca shortest path counts [1, 5, 5, 21, 5, 21, 21, 72, 1, 21, 5, 4, 1, 21, 5, 4, 1, 5, 21, 4] selected [(1, 5), (2, 5), (3, 21), (9, 21), (13, 21)]
flat contact singular values squared [-1.1533066095752698e-17, -3.156893660660195e-18, -2.865986745110858e-18, -2.593518788708977e-18, 7.233547038937892e-18, 1.2360074427956052e-17, 2.705102852417045e-17, 0.0015015238663007387, 0.0015015238663007439, 0.0015015238663007673, 0.001732881971651891, 0.16034848109896813, 0.16034848109896835, 0.16034848109896846, 0.16983590413954203] nullity7
monomial phase distributions 210 unique count sum 24109 max 1376
exact-count Haar ensemble Gram eig [0.016315326887585795, 0.016365460280167124, 0.018319102698648275, 0.01954718465617169, 0.01962746027531952, 0.021914887505476103, 0.025324891966521886, 0.025340186290745508, 0.0257790587543641, 0.02697918974060819, 0.027164771986208505, 0.0292008214241039, 0.034465222553136075, 0.034603146313811776, 0.04397433100483439]
coherent mean Haar Gram eig [0.00048235871959661, 0.0004980566963855451, 0.0006225653270396636, 0.0009602892116747428, 0.0010063194219501006, 0.0015544996683219978, 0.00178802358913712, 0.0020054321817201625, 0.0022863020987066236, 0.0025847840491905185, 0.0027967789279929574, 0.004991509032953883, 0.012733003870815307, 0.012857587260741904, 0.02239906555934964]
Haar minimized-history contact eig [0.004054258458549731, 0.004066321731860713, 0.004548838984294611, 0.004852725810200513, 0.00487224308315076, 0.005407356061867842, 0.00627164136163805, 0.006276430081371043, 0.006343468097631214, 0.006674377688941317, 0.006715836176721281, 0.007171388151401281, 0.008271803565978201, 0.00830232884184649, 0.010417195401097952] former flat dark compressed eig [0.004146737763752496, 0.00415375113749071, 0.0054127917704279134, 0.00543190434179867, 0.006469388082018139, 0.006876055398805635, 0.006918759760801329]
actual cotree rank 175 active path axes 59
physical cycle length histogram {np.int64(6): 34, np.int64(4): 74, np.int64(8): 34, np.int64(10): 16, np.int64(12): 15, np.int64(14): 2}
free full-Haar zero-mode Ritz eigenvalues [13.384570277003276, 13.529956345234586, 13.662825225608549, 13.869462793087758, 14.005092609598965, 14.200966609259636, 14.351682980296912, 14.424891351271185, 14.572056924724878, 14.89425046850295, 15.118994095268018, 15.17975039874876, 15.40626936607905, 15.651779749367362, 16.582083832551987]
model band-flat theta 0.0 gauge equivalent small theta 0.0 d,p,chains,samples each 5 5 6 750 pcn accept [0.9103333333333333, 0.9206666666666666, 0.9115, 0.9153333333333333, 0.9148333333333334, 0.916] mean reduced action 1.754824327134326
means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction [0.0, 0.0, 0.003561234272388095, 2.9065024494721564e-06, 0.3905179929840657, 0.43282957553652424, 0.5565462962962967, 0.49237037037037046, 0.5009907407407406] batch-SE [0.0, 0.0, 0.003893270589779483, 1.4684845679724853e-06, 0.0006867922309930785, 0.0006340825744157358, 0.0016539024914085413, 0.0017660697838607802, 0.0015895547898566995]
free exact coordinate KL/slice (two frames) 0.0 0.0 protocol reversed KL exactly zero
actual binary closed-loop joint [[0.1972685185185185, 0.24618518518518517], [0.24618518518518517, 0.3103611111111111]] stationary pi [0.4434537037037037, 0.5565462962962963] reversible coarse entropy production 0 conditional eigenvalues [0.002501316433288936, 1.0] triple count joint [[[0.08755555555555555, 0.10971296296296296], [0.10774074074074073, 0.13844444444444445]], [[0.10971296296296296, 0.13647222222222222], [0.13844444444444445, 0.17191666666666666]]] conditional mutual information 2.0527573691257343e-05
non-Markov next conditional P(1|previous,current) [[0.5561605256981929, 0.5623589589288401], [0.5543478260869565, 0.553924639756556]] P(1|current) [0.5551541978994843, 0.5576555143327732]
iterated two-point conditional model [1.0, 0.0] 1 p [0.4448458021005157, 0.5551541978994843] KL 3.92526091001536e-06 last-sigma 0.8131579459126633
iterated two-point conditional model [1.0, 0.0] 4 p [0.4434537037254896, 0.5565462962745104] KL 1.7967042846824498e-17 last-sigma 1.2830943485314078e-16
iterated two-point conditional model [1.0, 0.0] 8 p [0.44345370370370363, 0.5565462962962962] KL -1.7281135370431588e-16 last-sigma 2.733204609142005e-17
iterated two-point conditional model [0.0, 1.0] 1 p [0.4423444856672268, 0.5576555143327732] KL 2.4930341113352335e-06 last-sigma 0.5860024267855897
iterated two-point conditional model [0.0, 1.0] 4 p [0.4434537036863447, 0.556546296313655] KL -2.3544788150698726e-16 last-sigma 2.329803450078993e-16
iterated two-point conditional model [0.0, 1.0] 8 p [0.4434537037037036, 0.5565462962962962] KL -2.2204460492503126e-16 last-sigma 0.0
model band-flat theta 2.399963229728653 gauge equivalent small theta 0.04376873953630822 d,p,chains,samples each 5 5 6 750 pcn accept [0.918, 0.9168333333333333, 0.9155, 0.919, 0.9181666666666667, 0.9145] mean reduced action 1.7411469065273972
means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction [2.437364999155114, 0.015287787025549084, -0.0017020733756668309, 1.021903568478491e-09, 0.3903464939203315, 0.4335039298300473, 0.5563888888888888, 0.49259259259259247, 0.4991203703703704] batch-SE [0.007965049499998595, 0.00046780170975118746, 0.003974291384574977, 1.4262571451713123e-06, 0.0005684264645846049, 0.0006761783741320763, 0.001538057009568578, 0.0015614102216796166, 0.001551546527717491]
free exact coordinate KL/slice (two frames) 2.5014537910198125 0.015762823886246297 protocol reversed KL exactly zero
actual binary closed-loop joint [[0.1973148148148148, 0.2462962962962963], [0.2462962962962963, 0.3100925925925926]] stationary pi [0.44361111111111107, 0.5563888888888888] reversible coarse entropy production 0 conditional eigenvalues [0.0021229895920052977, 1.0] triple count joint [[[0.08777777777777777, 0.10953703703703704], [0.10858333333333334, 0.13771296296296295]], [[0.10953703703703704, 0.13675925925925925], [0.13771296296296295, 0.17237962962962963]]] conditional mutual information 2.9204937520405835e-06
non-Markov next conditional P(1|previous,current) [[0.5551384326607226, 0.5591353383458646], [0.5552631578947368, 0.5558972827709764]] P(1|current) [0.5552076810686705, 0.5573306706606758]
iterated two-point conditional model [1.0, 0.0] 1 p [0.4447923189313296, 0.5552076810686705] KL 2.8259472965183655e-06 last-sigma 0.8128041502818926
iterated two-point conditional model [1.0, 0.0] 4 p [0.4436111111224137, 0.5563888888775868] KL 5.497456931387575e-16 last-sigma 7.489151147645529e-17
iterated two-point conditional model [1.0, 0.0] 8 p [0.4436111111111115, 0.5563888888888895] KL 1.1102230246251571e-15 last-sigma -1.7279387797152108e-16
iterated two-point conditional model [0.0, 1.0] 1 p [0.4426693293393244, 0.5573306706606758] KL 1.7970173320680077e-06 last-sigma 0.5862859917610513
iterated two-point conditional model [0.0, 1.0] 4 p [0.4436111111020999, 0.5563888888979006] KL 5.723509732261628e-16 last-sigma -6.973304255417221e-17
iterated two-point conditional model [0.0, 1.0] 8 p [0.4436111111111115, 0.5563888888888895] KL 1.1102230246251571e-15 last-sigma -1.7279387797152108e-16
model band-Haar theta 0.0 gauge equivalent small theta 0.0 d,p,chains,samples each 5 5 6 750 pcn accept [0.9725, 0.9763333333333334, 0.9723333333333334, 0.9746666666666667, 0.9786666666666667, 0.9745] mean reduced action 0.5950248820955719
means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction [0.0, 0.0, 0.0017196848558579793, 3.404464400518518e-08, 0.3905272845544821, 0.4317526912492978, 0.5552314814814815, 0.49248148148148146, 0.5006666666666668] batch-SE [0.0, 0.0, 0.002772536063597837, 4.579513158638421e-08, 0.0006867252055345541, 0.0006350296382755842, 0.0016837981263043277, 0.001709244820312968, 0.0015879889719051877]
free exact coordinate KL/slice (two frames) -0.0 -0.0 protocol reversed KL exactly zero
actual binary closed-loop joint [[0.19852777777777778, 0.24624074074074073], [0.24624074074074073, 0.30899074074074073]] stationary pi [0.4447685185185185, 0.5552314814814815] reversible coarse entropy production 0 conditional eigenvalues [0.002869990666548111, 1.0] triple count joint [[[0.08841666666666667, 0.11011111111111112], [0.10818518518518519, 0.13805555555555554]], [[0.11011111111111112, 0.13612962962962963], [0.13805555555555554, 0.1709351851851852]]] conditional mutual information 1.6127855277858522e-05
non-Markov next conditional P(1|previous,current) [[0.5546383097803274, 0.5606527788222907], [0.5528314657441528, 0.5532048784873094]] P(1|current) [0.553637972311856, 0.556507962978404]
iterated two-point conditional model [1.0, 0.0] 1 p [0.4463620276881441, 0.553637972311856] KL 5.140064835466691e-06 last-sigma 0.8101961751976825
iterated two-point conditional model [1.0, 0.0] 4 p [0.44476851855618854, 0.5552314814438114] KL -5.651570270869461e-17 last-sigma 3.3928711753082327e-16
iterated two-point conditional model [1.0, 0.0] 8 p [0.44476851851851845, 0.5552314814814814] KL -1.7266537993626331e-16 last-sigma 2.7338213997112412e-17
iterated two-point conditional model [0.0, 1.0] 1 p [0.4434920370215959, 0.556507962978404] KL 3.299697151763511e-06 last-sigma 0.5883668687433835
iterated two-point conditional model [0.0, 1.0] 4 p [0.4447685184883428, 0.5552314815116569] KL -2.9776922343524415e-16 last-sigma 2.144264976878866e-16
iterated two-point conditional model [0.0, 1.0] 8 p [0.44476851851851834, 0.5552314814814813] KL -3.947099848612946e-16 last-sigma 2.7338213997112406e-17
model band-Haar theta 2.399963229728653 gauge equivalent small theta 0.04376873953630822 d,p,chains,samples each 5 5 6 750 pcn accept [0.9758333333333333, 0.978, 0.9735, 0.9751666666666666, 0.9761666666666666, 0.9761666666666666] mean reduced action 0.5915578446671755
means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction [2.00701890463906, 0.013420970355556311, -0.0021850530434452506, -3.198001104703328e-08, 0.3903575713476901, 0.4325309759986137, 0.5557037037037037, 0.49281481481481454, 0.4990833333333333] batch-SE [0.005482224211246917, 0.0003359330287936979, 0.0028694617107832567, 4.8680958227820586e-08, 0.0005691526470599513, 0.0006776588641508362, 0.0015540338949885614, 0.0015255816571833798, 0.0015759239209885967]
free exact coordinate KL/slice (two frames) 2.0174623883964826 0.013732103371769363 protocol reversed KL exactly zero
actual binary closed-loop joint [[0.1978888888888889, 0.2464074074074074], [0.2464074074074074, 0.3092962962962963]] stationary pi [0.4442962962962963, 0.5557037037037037] reversible coarse entropy production 0 conditional eigenvalues [0.0019833768458676904, 1.0] triple count joint [[[0.08817592592592592, 0.10971296296296296], [0.10882407407407407, 0.13758333333333334]], [[0.10971296296296296, 0.13669444444444445], [0.13758333333333334, 0.17171296296296296]]] conditional mutual information 2.8417531832688548e-06
non-Markov next conditional P(1|previous,current) [[0.554416994198016, 0.5583571321208477], [0.5547497369607696, 0.5551730331696803]] P(1|current) [0.5546015338446149, 0.5565849106904825]
iterated two-point conditional model [1.0, 0.0] 1 p [0.44539846615538514, 0.5546015338446149] KL 2.4596847713608202e-06 last-sigma 0.8112611454327951
iterated two-point conditional model [1.0, 0.0] 4 p [0.44429629630489564, 0.5557037036951044] KL -2.8257082189769464e-17 last-sigma 1.0622425868153931e-16
iterated two-point conditional model [1.0, 0.0] 8 p [0.44429629629629624, 0.5557037037037037] KL -4.9326797790382875e-17 last-sigma 2.7356717714189502e-17
iterated two-point conditional model [0.0, 1.0] 1 p [0.44341508930951745, 0.5565849106904825] KL 1.5727789270325054e-06 last-sigma 0.5875184610057612
iterated two-point conditional model [0.0, 1.0] 4 p [0.44429629628942097, 0.555703703710579] KL -9.340666807703506e-17 last-sigma 7.869468408920014e-17
iterated two-point conditional model [0.0, 1.0] 8 p [0.44429629629629624, 0.5557037037037037] KL -4.9326797790382875e-17 last-sigma 2.7356717714189502e-17
model full188-flat theta 0.0 gauge equivalent small theta 0.0 d,p,chains,samples each 188 8 6 750 pcn accept [0.5818333333333333, 0.5841666666666666, 0.5931666666666666, 0.6016666666666667, 0.5885, 0.5875] mean reduced action 21.908929305764484
means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction [0.0, 0.0, -0.00505581086177352, 3.148966931232635e-05, 0.39844304510427225, 0.4342937534901749, 0.5465833333333332, 0.49492592592592594, 0.49935185185185205] batch-SE [0.0, 0.0, 0.006807156678875735, 2.6023036783880007e-05, 0.0005855270752016716, 0.0006550333693795701, 0.0015142575058906627, 0.0016330167576697717, 0.001398207055060101]
free exact coordinate KL/slice (two frames) 0.0 0.0 protocol reversed KL exactly zero
actual binary closed-loop joint [[0.2059537037037037, 0.24746296296296297], [0.24746296296296297, 0.29912037037037037]] stationary pi [0.4534166666666667, 0.5465833333333333] reversible coarse entropy production 0 conditional eigenvalues [0.0014809752769121831, 0.9999999999999999] triple count joint [[[0.09330555555555556, 0.11264814814814815], [0.11152777777777778, 0.1359351851851852]], [[0.11264814814814815, 0.1348148148148148], [0.1359351851851852, 0.16318518518518518]]] conditional mutual information 4.942565689742385e-06
non-Markov next conditional P(1|previous,current) [[0.5469585937148767, 0.549315273516426], [0.5447878470403352, 0.5455502244234639]] P(1|current) [0.5457738569298944, 0.5472548322068066]
iterated two-point conditional model [1.0, 0.0] 1 p [0.45422614307010556, 0.5457738569298944] KL 1.3218454163536286e-06 last-sigma 0.7909424604387957
iterated two-point conditional model [1.0, 0.0] 4 p [0.45341666666929603, 0.546583333330704] KL -5.541849316046312e-18 last-sigma -5.773235569263707e-17
iterated two-point conditional model [1.0, 0.0] 8 p [0.4534166666666667, 0.5465833333333333] KL 0.0 last-sigma 2.7473907922344384e-17
iterated two-point conditional model [0.0, 1.0] 1 p [0.45274516779319346, 0.5472548322068066] KL 9.097946846558029e-07 last-sigma 0.6040675876817173
iterated two-point conditional model [0.0, 1.0] 4 p [0.45341666666448555, 0.5465833333355146] KL 1.547373436557227e-16 last-sigma -2.640822384867642e-18
iterated two-point conditional model [0.0, 1.0] 8 p [0.45341666666666675, 0.5465833333333334] KL 2.220446049250313e-16 last-sigma 0.0
model full188-flat theta 2.399963229728653 gauge equivalent small theta 0.04376873953630822 d,p,chains,samples each 188 8 6 750 pcn accept [0.5798333333333333, 0.5891666666666666, 0.5771666666666667, 0.581, 0.5996666666666667, 0.5815] mean reduced action 21.76438479084718
means labels fixed-frame KL/slice, small-frame KL/slice, covariant currents1/2, Y3/Y5, P5win, switch rate, phase-positive fraction [19.992754307071888, 0.0891293120108835, -0.0003051222069676362, -5.94772554622475e-06, 0.3980553758745167, 0.43454619831625374, 0.5478796296296297, 0.4948703703703705, 0.5000462962962964] batch-SE [0.01557458309290375, 0.0008538030094710449, 0.007339046683475806, 2.557194324000603e-05, 0.0006183495459105675, 0.000683671076786959, 0.0017105723890868028, 0.0015295734034781302, 0.0015046260283576752]
free exact coordinate KL/slice (two frames) 20.508633281350747 0.09131693398933205 protocol reversed KL exactly zero
actual binary closed-loop joint [[0.2046851851851852, 0.24743518518518517], [0.24743518518518517, 0.30044444444444446]] stationary pi [0.45212037037037034, 0.5478796296296297] reversible coarse entropy production 0 conditional eigenvalues [0.001099505813071583, 1.0] triple count joint [[[0.09234259259259259, 0.11234259259259259], [0.11226851851851852, 0.13516666666666666]], [[0.11234259259259259, 0.1350925925925926], [0.13516666666666666, 0.16527777777777777]]] conditional mutual information 5.919261313602005e-06
non-Markov next conditional P(1|previous,current) [[0.5488555143399981, 0.5462710025072035], [0.5459716349212289, 0.5501109467455622]] P(1|current) [0.5472772327919884, 0.5483767386050599]
iterated two-point conditional model [1.0, 0.0] 1 p [0.4527227672080117, 0.5472772327919884] KL 7.324239535293417e-07 last-sigma 0.7938060960499976
iterated two-point conditional model [1.0, 0.0] 4 p [0.45212037037117103, 0.5478796296288289] KL -6.785415721182815e-17 last-sigma 6.257376946935378e-17
iterated two-point conditional model [1.0, 0.0] 8 p [0.4521203703703703, 0.5478796296296295] KL -1.7184916041630741e-16 last-sigma 2.7470823969498195e-17
iterated two-point conditional model [0.0, 1.0] 1 p [0.45162326139494, 0.5483767386050599] KL 4.988406989024338e-07 last-sigma 0.6016991712814167
iterated two-point conditional model [0.0, 1.0] 4 p [0.45212037036970953, 0.5478796296302902] KL -2.4334957828944025e-16 last-sigma 9.688458701930779e-17
iterated two-point conditional model [0.0, 1.0] 8 p [0.4521203703703702, 0.5478796296296293] KL -4.547206232951305e-16 last-sigma 1.2165371590758352e-16
NATIVE LOOP EVENT CHECKS COMPLETE; trajectory is Euclidean not physical time

```
