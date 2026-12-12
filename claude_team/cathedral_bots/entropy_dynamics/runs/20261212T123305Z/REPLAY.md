# T1 exact executable replay and console outputs — 20261212T123305Z

See REPORT.md for proof, scope and reproduction commands. All calculations below use original pinned public source; no private original archive material.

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

### entropy_native_null_clock.py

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

# Exact Laguerre expansion coefficients of sign(X-Y), X,Y iid Exp(1).
# Generating function (v-u)/(2-u-v); its degree weights are Catalan/2*4^(d-1).
for d in range(1,31):
    co=[Fraction((comb(d-1,m) if m<=d-1 else 0)-(comb(d-1,m-1) if m>=1 else 0),2**d) for m in range(d+1)]
    w=sum(x*x for x in co);assert w==Fraction(comb(2*d-2,d-1),d*2*4**(d-1))
print('Laguerre degree weights first six',[str(Fraction(comb(2*d-2,d-1),d*2*4**(d-1))) for d in range(1,7)])

def weight_lim(x):return (1+x*x)**(-d1)*(1+4*x*x)**(-d2)
I=2*quad(weight_lim,0,np.inf,epsabs=1e-13)[0]
var=2*quad(lambda x:x*x*weight_lim(x),0,np.inf,epsabs=1e-13)[0]/I
m1=2*quad(lambda x:sqrt(1+x*x)*weight_lim(x),0,np.inf,epsabs=1e-13)[0]/I
m2=2*quad(lambda x:sqrt(1+4*x*x)*weight_lim(x),0,np.inf,epsabs=1e-13)[0]/I
vcheck=2*quad(lambda x:(2*d1/(1+x*x)+2*d2/(1+4*x*x))*weight_lim(x),0,np.inf,epsabs=1e-13)[0]/I
assert abs(vcheck-97)<1e-10
pc_const=[sqrt((N-1)/R)*m/2 for m in (m1,m2)]
decor_const=[(N-1)/(2*R)*(1+q*q*var) for q in (1,2)]
print('limit holonomy norm I,var,mean sqrt1/2',I,var,m1,m2,'a E n limit',vcheck)
print('exact asymptotic coefficients crossing/sqrt(mu), phase decor/(mu log1/mu)',pc_const,decor_const)

def null_cond(mu,psi,q):
    # Stable formula 1-|c|² = 2(1-Re c)-(1-Re c)²-(Im c)².
    D=mu+4*R*np.sin((k-q*psi/N)/2)**2;w=1/D
    w/=w.sum();u=np.dot(w,2*np.sin(k/2)**2);v=np.dot(w,np.sin(k))
    gap=max(0.,2*u-u*u-v*v);r2=1-gap
    # phase correlation of two independent proper Gaussian modes
    # f(r)=(pi/4)r 2F1(1/2,1/2;2;r²); use elliptic relation near 1.
    if gap<1e-12:
        # asymptotic used only below diagnostic range, not for table.
        fd=.5*gap*np.log(1/max(gap,1e-300))
    else:
        f=pi/4*sqrt(max(0,r2))*hyp2f1(.5,.5,2,max(0,r2));fd=1-f*f
    return sqrt(gap)/2,fd,2*np.sum(1/D)/N

def finite(mu,with_active):
    # a=N arccosh(1+mu/2R) using stable asinh formula.
    a=2*N*np.arcsinh(sqrt(mu/(4*R)));t=np.exp(-a);om=-np.expm1(-a)
    # log partition relative to psi=0; stable even at mu->0.
    def integrand(x):
        psi=a*x;D1=om*om+4*t*np.sin(psi/2)**2;D2=om*om+4*t*np.sin(psi)**2
        lw=-d1*np.log(D1/(om*om))-d2*np.log(D2/(om*om))
        na=0.
        if with_active:
            da=(1-ta)**2+4*ta*np.sin(qa*psi/2)**2
            lw-=np.log1p(4*ta*np.sin(qa*psi/2)**2/(1-ta)**2).sum()
            # active thermal excitation energy (N H, no vacuum)
            na=np.sum(N*ea*2*ta*(np.cos(qa*psi)-ta)/da)
        w=np.exp(lw)
        # expectation a*Nexc from logarithmic derivative at fixed psi
        en=a*(2*d1*t*(np.cos(psi)-t)/D1+2*d2*t*(np.cos(2*psi)-t)/D2)
        cross1,dec1,pow1=null_cond(mu,psi,1);cross2,dec2,pow2=null_cond(mu,psi,2)
        return w*np.array([1.,en,na,x*x,cross1,cross2,dec1,dec2,mu*pow1,mu*pow2,np.cos(psi),np.cos(2*psi),np.cos(5*psi)])
    # Split the scaled domain near the dominant peak and retain the
    # charge-two seam region around psi=pi (very small for small mu).
    edge=pi/a;pieces=sorted(set([0.,min(1.,edge),min(4.,edge),min(16.,edge),edge]))
    v=sum((quad_vec(integrand,x,y,epsabs=3e-13,epsrel=3e-12)[0] for x,y in zip(pieces,pieces[1:])),start=np.zeros(13));norm=v[0];v/=norm
    lz=log(a*norm/pi)-2*(d1+d2)*log(om)
    if with_active:lz-=2*np.log1p(-ta).sum()
    S=lz+v[1]+v[2]
    Ren=S+97*log(a)
    print('mu',mu,'free-active',with_active,'a',a,'logZ',lz,'aEnull',v[1],'active E',v[2],'S',S,'S+97log(a)',Ren,'var scaled x',v[3])
    print('  crossing q1,q2',v[4:6].tolist(),'scaled', (v[4:6]/sqrt(mu)).tolist(),'phase decor scaled', (v[6:8]/(mu*log(1/mu))).tolist(),'mu coordinate norms',v[8:10].tolist(),'fixed-charge ratios 1,2,5',v[10:13].tolist())
    return v,S,Ren

Sfree=np.sum(-2*np.log1p(-ta)+2*N*ea*ta/(1-ta))
print('free active trace entropy diagnostic',Sfree,'expected null renormalized constant',97+log(I/(2*pi)),'plus free',97+log(I/(2*pi))+Sfree)
for mu in (1e-1,1e-2,1e-3,1e-4,1e-6,1e-8,1e-10):
    v,S,Rn=finite(mu,False);v2,S2,Rn2=finite(mu,True)
    if mu<=1e-8:
        assert np.max(abs(v[4:6]/sqrt(mu)-pc_const))<1e-3
        assert abs(Rn-(97+log(I/(2*pi))))<1e-3

# Independent simulation of exact crossing law for arbitrary proper
# Gaussian time-pair correlations. Numerical seeds not physical inputs.
for rr in (0.,.3,.8,.95,.999):
    sob=qmc.Sobol(8,scramble=True,seed=111);u=ndtri(sob.random_base2(18));z=(u[:,:4]+1j*u[:,4:])/sqrt(2)
    z0=z[:,:2];z1=rr*z0+sqrt(1-rr*rr)*z[:,2:]
    cross=(np.real(z0[:,0].conj()*z0[:,1])*np.real(z1[:,0].conj()*z1[:,1])<0).mean();exact=sqrt(1-rr*rr)/2
    print('Gaussian crossing replay r',rr,'sample',cross,'exact',exact,'abs error',abs(cross-exact));assert abs(cross-exact)<.004

print('NATIVE NULL RELATIONAL CLOCK AND ENTROPY CHECKS COMPLETE; no physical regulator or time identified')
```

### entropy_native_null_gauge.py

```python
#!/usr/bin/env python3
"""Minimal cochain temporal-compensator completion, exact FP cancellation,
residual null charge selection. Explicit alternative gauge hypothesis,
not original NOV7 additive symmetry."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_native_null_clock.py').read_text().split('# Exact Laguerre')[0])
import sympy as sy
from scipy.linalg import block_diag
from scipy.integrate import quad_vec,quad
from math import pi,log,sqrt

Ls=[];Bs=[];det=[]
for name,geo in g.items():
    # delete one vertex column in exact incidence gradient, basis of
    # all spatial exact edges; graph tree determinant metric.
    L=geo['b1'].astype(int).T[:,1:];B2=geo['b2'].astype(int)
    assert np.all(B2.T@L==0) and sy.Matrix(L).rank()==geo['V']-1
    det.append(int(sy.Matrix(L.T@L).det()));Ls.append(L);Bs.append(B2)
L=block_diag(*Ls);B2=block_diag(*Bs);assert L.shape==(90,45)
assert np.max(abs(B2.T@L))==0
print('exact edge gauge rank',L.shape[1],'integer deleted-gradient metric determinants',det,'det product',np.prod(det,dtype=object))

def cd(x,angles):return np.roll(x,-1,axis=0)-np.exp(1j*angles)[:,None]*x
def delta(angles):return np.roll(np.eye(N),-1,axis=0)-np.diag(np.exp(1j*angles))
def S_edge(a,phi,angles):
    # phi is charged vertex-gradient compensator in independent range
    # coordinates (no source/onsite potential assigned to phi).
    E=cd(a,angles)-phi@L.T
    return R*np.linalg.norm(E)**2/2+np.linalg.norm(a@B2)**2/2
rg=np.random.default_rng(403)
def gauss(shape):return rg.normal(size=shape)+1j*rg.normal(size=shape)
a=gauss((N,90));phi=gauss((N,45));u=gauss((N,45));ang=rg.uniform(-.2,.2,N)+.7/N
base=S_edge(a,phi,ang);ag=a+u@L.T;pg=phi+cd(u,ang)
assert abs(S_edge(ag,pg,ang)-base)<1e-8
alpha=rg.uniform(-pi,pi,N);ph=np.exp(1j*alpha)[:,None];ang2=ang+np.roll(alpha,-1)-alpha
# Compensator belongs to a temporal difference, hence transports to
# destination phase, unlike the original coordinate at site t.
assert abs(S_edge(ag*ph,pg*np.roll(ph,-1,axis=0),ang2)-base)<1e-8
# Two gauges: fix compensator to zero via invertible nontrivial clock
# D; or fix spatial longitudinal a=0, leaving auxiliary phi Gaussian.
Dt=delta(ang);assert abs(np.linalg.det(Dt))>1e-6
ut=-np.linalg.solve(Dt,phi);at=a+ut@L.T;pt=phi+cd(ut,ang)
assert np.max(abs(pt))<1e-10 and abs(S_edge(at,pt,ang)-base)<1e-8
ul=-a@L@np.linalg.inv(L.T@L);al=a+ul@L.T;pl=phi+cd(ul,ang)
assert np.max(abs(al@L))<1e-10 and abs(S_edge(al,pl,ang)-base)<1e-8
print('nonuniform temporal/additive gauge actions',base,S_edge(ag,pg,ang),S_edge(at,pt,ang),S_edge(al,pl,ang),'max temporal gauge residual',np.max(abs(pt)))

# Temporal gauge FP real determinant on complex rank45 parameter:
# |det Dt|^(2*45); exactly cancels longitudinal Gaussian determinant.
for psi in (.0001,.05,1.0504497488713973,pi/2,pi):
    Dt=delta(np.full(N,psi/N));logdet=np.linalg.slogdet(Dt)[1]
    exact=np.log(2*abs(np.sin(psi/2)));assert abs(logdet-exact)<1e-8
    fp=2*45*logdet;lng=-2*45*logdet
    print('total twist',psi,'logFP',fp,'longitudinal log Z holonomy part',lng,'sum',fp+lng)

# General residual null dimensions after additive gauging, no choice
# of physical gauge interpretation assumed. h1,h2 count complex modes.
def counts(mu,N,h1,h2,qmax=20):
    a=2*N*np.arcsinh(sqrt(mu/(4*R)));t=np.exp(-a);om=-np.expm1(-a)
    qv=np.arange(qmax+1);gc=1 if h1 else 2
    if h1+h2==0:return np.r_[1.,np.zeros(qmax)],0.,0.,0.
    def f(x):
        psi=a*x;D1=om*om+4*t*np.sin(psi/2)**2;D2=om*om+4*t*np.sin(psi)**2
        w=np.exp(-h1*np.log(D1/(om*om))-h2*np.log(D2/(om*om)))
        en=a*(2*h1*t*(np.cos(psi)-t)/D1+2*h2*t*(np.cos(2*psi)-t)/D2)
        Dq=[]
        for q in (1,2):
            d=mu+4*R*np.sin((2*pi*np.fft.fftfreq(N)-q*psi/N)/2)**2;r=1/d;r/=r.sum();uu=np.sum(r*2*np.sin(pi*np.fft.fftfreq(N))**2);v=np.sum(r*np.sin(2*pi*np.fft.fftfreq(N)))
            Dq.append(sqrt(max(0,2*uu-uu*uu-v*v))/2)
        return w*np.r_[np.cos(qv*psi),en,Dq]
    end=pi/(gc*a);pieces=sorted(set([0.,min(1.,end),min(4.,end),min(16.,end),max(0.,end-16),max(0.,end-4),max(0.,end-1),end]))
    z=sum((quad_vec(f,u,v,epsabs=3e-12,epsrel=3e-11)[0] for u,v in zip(pieces,pieces[1:])),start=np.zeros(qmax+4));val=z/z[0]
    # exact period selection, evaluate full period by symmetry.
    if gc==2:val[1:qmax+1:2]=0.
    ln=np.log(gc*a*z[0]/pi)-2*(h1+h2)*np.log(om);S=ln+val[qmax+1]
    return val[:qmax+1],S,val[qmax+2],val[qmax+3]

for h1,h2 in ((47,2),(2,2),(0,2),(0,0)):
    for mu in (1e-3,1e-6,1e-9):
        a0=2*N*np.arcsinh(sqrt(mu/(4*R)));rat,S,p1,p2=counts(mu,N,h1,h2)
        ren=S+(2*(h1+h2)-1)*log(a0) if h1+h2 else 0
        print('residual null counts',h1,h2,'mu',mu,'charge ratios Q0..5',rat[:6].tolist(),'neutral null entropy',S,'renorm',ren,'crossing q1/q2 if retained',(p1 if h1>=2 else None,p2 if h2>=2 else None))

# Uncoupled positive-sector charge diagnostic, using actual corrected
# native eigenvalues. Not the interacting charge distribution; limit
# selection theorem applies to any positive trace class active T.
def active_charge(N,m=10):
    p=np.array([1.]);tail=0.
    for x,q in zip(np.exp(-N*ea),qa):
        z=np.zeros(2*m*q+1);z[::q]=(1-x)/(1+x)*x**np.abs(np.arange(-m,m+1));tail+=2*x**(m+1)/(1+x);p=np.convolve(p,z)
    c=(len(p)-1)//2;j=np.arange(-c,c+1);p/=p.sum()
    return j,p,tail
for n0 in (4,24):
    j,p,err=active_charge(n0);print('free positive charge diagnostic N',n0,'tail upper',err,'P0',p[j==0].sum(),'P_even',p[j%2==0].sum())
    keep=abs(j)<=20;assert p[~keep].sum()<1e-10
    for h1,h2 in ((47,2),(2,2),(0,2),(0,0)):
        rat,*_=counts(1e-8,n0,h1,h2);x=p[keep]*rat[abs(j[keep])];x/=x.sum();ix=x>0
        H=-sum(x[ix]*np.log(x[ix]));nz=x[j[keep]!=0].sum();odd=x[j[keep]%2!=0].sum()
        print('  residual',h1,h2,'active charge entropy/mutual information',H,'nonzero',nz,'odd',odd)
print('ADDITIVE GAUGE CONSTRUCTION AND CHARGE-SELECTION CHECKS COMPLETE; hypothesis not native derivation')
```

### entropy_native_joint_null_trace.py

```python
#!/usr/bin/env python3
"""Actual 143 positive NOV7 geometry + 62 positive history, and
retained Gaussian null radial modes, joint regulated/Haar coordinate
trace with two-time event and static covariance. Algorithm not time."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_native_null_clock.py').read_text().split('# Exact Laguerre')[0])
from scipy.linalg import eigh
import numpy as np

ll,Q=eigh(KN);keep=ll>1e-9;ll=ll[keep];Q=Q[:,keep]
allv=np.flatnonzero(deg==0);E=np.zeros((190,8));E[allv]=s['Eglobal'];B=E.T@Q
assert np.linalg.norm(E.T@eigh(KN)[1][:,:47])<1e-10
ico=g['icosahedron'];Cico=np.zeros((20,12))
for i,f in enumerate(ico['faces']):Cico[i,f]=1
Lf=3*np.eye(20)-(Cico@Cico.T==2);Ph=np.eye(20)-Cico@np.linalg.inv(Cico.T@Cico)@Cico.T
P3=Ph@(5*np.eye(20)-Lf)/2;P5=Ph@(Lf-3*np.eye(20))/2
U=np.column_stack([eigh(P3)[1][:,-4:],eigh(P5)[1][:,-4:]]);Y=Cico@s['Iico']
assert np.linalg.norm(U.T@U-np.eye(8))<1e-10
mus=np.repeat([18.,16.],4);rem=np.r_[np.repeat(10.,12),np.repeat(16.,26),np.repeat(18.,16)]
co=np.cos(np.outer(np.arange(N),k));si=np.sin(np.outer(np.arange(N),k))

def calculate(mu,h1,h2,seed,steps):
    nc=6;rg=np.random.default_rng(seed);a=2*N*np.arcsinh(sqrt(mu/(4*R)));t=np.exp(-a);om=-np.expm1(-a)
    # Initial states: distributed holonomy, all near permitted wells
    # for tiny regulator; independent whitened geometry draws.
    if h1+h2==0:psi=rg.uniform(-pi,pi,nc)
    else:
        psi=rg.normal(size=nc)*a/sqrt(h1+h2)
        if h1==0:psi[::2]+=pi
    psi=(psi+pi)%(2*pi)-pi
    def noise():return rg.normal(size=(nc,N,8))+1j*rg.normal(size=(nc,N,8))
    xi=noise()
    def cfg(p):
        theta=p/N;dd=ll[None,None,:]+4*R*np.sin((k[None,:,None]-theta[:,None,None])/2)**2;inv=1/dd
        cp=np.einsum('id,bkd,jd->bkij',B,inv,B,optimize=True);chol=np.linalg.cholesky(cp)
        ah=mus[None,None,:]+4*R*np.sin((k[None,:,None]-2*theta[:,None,None])/2)**2
        # free positive determinant including all spectator modes
        f=-np.log1p(4*ta[None,:]*np.sin(qa[None,:]*p[:,None]/2)**2/(1-ta[None,:])**2).sum(1)
        f-=h1*np.log1p(4*t*np.sin(p/2)**2/om**2)+h2*np.log1p(4*t*np.sin(p)**2/om**2)
        return chol,ah,f
    chol,ah,fr=cfg(psi)
    def evalxi(x,c,ah):
        uk=np.einsum('bkij,bkj->bki',c,x);ut=np.fft.ifft(uk,axis=1,norm='ortho');ht=((ut@Y.T)**2)@U;hk=np.fft.fft(ht,axis=1,norm='ortho')
        Wpot=np.sum(abs(ht)**2,axis=(1,2))/4-np.sum(abs(hk)**2/ah,axis=(1,2))/2
        assert Wpot.min()>-1e-9;return Wpot,hk
    v,h=evalxi(xi,chol,ah);acc=np.zeros(nc);acp=np.zeros(nc);ns=0;js=np.zeros((2,2));blocks=[];bn=0
    # batch columns p,bbar²,event,Y3,Y5,psi²,nullcross1/2,chi1/2,
    # kinetic1/2, reduced potential
    sums=np.zeros((nc,13))
    def null_obs(q):
        dd=mu+4*R*np.sin((k[None,:]-q*psi[:,None]/N)/2)**2;w=(1/dd);w/=w.sum(1)[:,None]
        u=w@(1-co).T;vv=w@si.T;gap=np.maximum(0,2*u-u*u-vv*vv)
        cross=np.sqrt(gap[:,1])/2;chi=(1-np.sqrt(gap)).sum(1)/4;en=1-mu*np.mean(1/dd,axis=1)
        return cross,chi,en
    # pCN and holonomy proposal are algorithms, not physical gains.
    for it in range(steps):
        xn=sqrt(1-.15**2)*xi+.15*noise();vn,hn=evalxi(xn,chol,ah);ok=np.log(rg.random(nc))<v-vn;xi[ok]=xn[ok];v[ok]=vn[ok];h[ok]=hn[ok];acc+=ok
        if it%4==0:
            if h1+h2==0:pnew=rg.uniform(-pi,pi,nc)
            else:
                pnew=psi+rg.normal(size=nc)*a/sqrt(h1+h2)
                pnew+=pi*(rg.random(nc)<.1) # symmetric seam attempt
                pnew=(pnew+pi)%(2*pi)-pi
            cn,an,fn=cfg(pnew);vn,hn=evalxi(xi,cn,an)
            # exact MH conditional ratio
            ok=np.log(rg.random(nc))<fn-fr+v-vn
            psi[ok]=pnew[ok];chol[ok]=cn[ok];ah[ok]=an[ok];fr[ok]=fn[ok];v[ok]=vn[ok];h[ok]=hn[ok];acp+=ok
        if it<steps//4 or it%12:continue
        ns+=1;yt=np.fft.ifft(h/ah+(rg.normal(size=h.shape)+1j*rg.normal(size=h.shape))/np.sqrt(ah),axis=1,norm='ortho')
        q3=np.sum(abs(yt[:,:,:4])**2,axis=2);q5=np.sum(abs(yt[:,:,4:])**2,axis=2);b=(q5>q3).astype(int);bb=np.roll(b,-1,axis=1)
        for z,w in zip(b,bb):
            j=np.bincount(2*z+w,minlength=4).reshape(2,2);assert j[0,1]==j[1,0];js+=j
        p=b.mean(1);c1,x1,e1=null_obs(1);c2,x2,e2=null_obs(2)
        sums+=np.column_stack([p,p*p,(b!=bb).mean(1),q3.mean(1),q5.mean(1),psi*psi,c1,c2,x1,x2,e1,e2,v]);bn+=1
        if bn==25:blocks.extend(sums/bn);sums[:]=0;bn=0
    tab=np.array(blocks);m=tab.mean(0);se=tab.std(0,ddof=1)/sqrt(len(tab));chi=N*(m[1]-m[0]**2);dchi=N*(tab[:,1]-2*m[0]*tab[:,0]);chise=dchi.std(ddof=1)/sqrt(len(tab))
    J=js/(ns*nc*N);pi0=J.sum(1);M=J.T/pi0[None,:];assert np.max(abs(M@pi0-pi0))<1e-10
    print('joint trace mu,h1,h2',mu,h1,h2,'steps',steps,'samples',ns,'pcn acceptance',(acc/steps).tolist(),'psi acceptance',(acp/(steps/4)).tolist())
    print('  means p,p2,event,Y3,Y5,psi²,nullcross1/2,chi1/2,kinetic1/2,V',m.tolist(),'SE',se.tolist(),'active discrete covariance susceptibility',chi,chise)
    print('  actual active joint',J.tolist(),'pi',pi0.tolist(),'stationary event entropy production 0')
    # The null readout chain has transition p_cross by exact exchange
    # symmetry; both stationary and nonstationary entropy balances.
    for q,nr in ((1,h1),(2,h2)):
        if nr<2:continue
        pc=m[5+q];mc=np.array([[1-pc,pc],[pc,1-pc]]);p=np.array([1.,0.]);res=[]
        for i in range(64):
            pn=mc@p;d=lambda z:sum(x*np.log(2*x) for x in z if x>0);F=p[:,None]*mc.T;Br=(pn[:,None]*mc.T).T;ix=F>0;sig=np.sum(F[ix]*np.log(F[ix]/Br[ix]));assert abs(sig-d(p)+d(pn))<1e-10
            p=pn
            if i in (0,7,63):res.append((i+1,p.tolist(),d(p),sig))
        print('  null charge',q,'switch',pc,'mixing eigen',1-2*pc,'discrete susceptibility',m[7+q],'kinetic',m[9+q],'conditional map initial pure',res)

if __name__=='__main__':
    import sys
    steps=int(sys.argv[2]) if len(sys.argv)>2 else 4800
    for i,(mu,h1,h2) in enumerate(((1e-3,47,2),(1e-6,47,2),(1e-6,2,2),(1e-6,0,2),(1e-6,0,0))):calculate(mu,h1,h2,501+i,steps)
    print('CORRECTED FULL JOINT TRACE, NULL EVENT AND COVARIANCE CHECKS COMPLETE; conditional Euclidean model')
```

### entropy_native_null_bkm.py

```python
#!/usr/bin/env python3
"""Exact free-null transfer: fractional-time BKM vs native discrete
source susceptibility of same gauge-invariant binary relational readout."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_native_null_clock.py').read_text().split('# Exact Laguerre')[0])
from scipy.integrate import quad_vec,quad
from numpy.polynomial.legendre import leggauss
import numpy as np

# Mehler fractional powers have covariance ratio in a uniform gauge
# |a+b exp(-iq psi)|, a=sinh(eps(N-t))/sinh(eps N), b=sinh(eps t)/sinh(eps N).
# Stable gap 1-r²=sinh(eps t)sinh(eps(N-t))/cosh²(eps N/2)+4ab sin²(q psi/2).
def gap(eps,t,psi,q):
    h=np.sinh(eps*t)*np.sinh(eps*(N-t));return h/np.cosh(eps*N/2)**2+4*h/np.sinh(eps*N)**2*np.sin(q*psi/2)**2
for mu in (1.,.01,1e-6):
    ep=2*np.arcsinh(sqrt(mu/(4*R)))
    for psi in (.01,1.05,pi):
        for q in (1,2):
            dd=mu+4*R*np.sin((k-q*psi/N)/2)**2;w=(1/dd);w/=w.sum()
            r2=abs(np.exp(1j*np.outer(np.arange(N),k))@w)**2
            assert np.max(abs(1-r2-gap(ep,np.arange(N),psi,q)))<1e-10
print('fractional covariance formula exact-integer time check passed')

# Smooth endpoint substitution t=N sin² u for BKM integral.
u,w=leggauss(100);u=(u+1)*pi/4;w=w*pi/4*N*np.sin(2*u);ts=N*np.sin(u)**2
assert abs(w.sum()-N)<1e-12
I=2*quad(lambda x:(1+x*x)**(-47)*(1+4*x*x)**(-2),0,np.inf,epsabs=1e-13)[0]
mm=[2*quad(lambda x:sqrt(1+q*q*x*x)*(1+x*x)**(-47)*(1+4*x*x)**(-2),0,np.inf,epsabs=1e-13)[0]/I for q in (1,2)]
sumlam=np.sqrt(np.arange(N)*(N-np.arange(N))).sum();intlam=pi*N*N/8
pred=np.array(mm)*(intlam-sumlam)/(4*sqrt(R))
print('predicted (discrete-minus-integrated BKM)/sqrt(mu)',pred.tolist(),'discrete sum',sumlam,'continuous area integral',intlam)
for mu in (1e-2,1e-4,1e-6,1e-8,1e-10):
    ep=2*np.arcsinh(sqrt(mu/(4*R)));a=N*ep;t=np.exp(-a);om=-np.expm1(-a)
    def f(x):
        psi=a*x;wt=np.exp(-47*np.log1p(4*t*np.sin(psi/2)**2/om**2)-2*np.log1p(4*t*np.sin(psi)**2/om**2))
        y=[1.]
        for q in (1,2):
            dsum=np.sqrt(np.maximum(0,gap(ep,np.arange(N),psi,q))).sum();isum=w@np.sqrt(np.maximum(0,gap(ep,ts,psi,q)))
            y.extend([dsum/4,isum/4,(isum-dsum)/4])
        return wt*np.array(y)
    end=pi/a;pieces=sorted(set([0.,min(1.,end),min(4.,end),min(16.,end),end]));v=sum((quad_vec(f,x,y,epsabs=1e-13,epsrel=1e-12)[0] for x,y in zip(pieces,pieces[1:])),start=np.zeros(7));v/=v[0]
    dif=v[[3,6]]/sqrt(mu);print('mu',mu,'disc chi1/2',(N/4-v[[1,4]]).tolist(),'integrated BKM1/2',(N/4-v[[2,5]]).tolist(),'scaled diff',dif.tolist())
    if mu<=1e-8:assert np.max(abs(dif-pred))<1e-4
print('NATIVE NULL BKM COMPARISON PASSED; static susceptibility is not event rate or area')
```

### entropy_native_null_memory.py

```python
#!/usr/bin/env python3
"""Exact three-time binary relational event memory from stationary
Gaussian null coordinate loop; no autonomous Markov assumption."""
from pathlib import Path
exec(Path(__file__).with_name('entropy_native_null_clock.py').read_text().split('# Exact Laguerre')[0])
from scipy.integrate import quad_vec
import numpy as np

def gap(ep,t,psi,q):
    h=np.sinh(ep*t)*np.sinh(ep*(N-t));return h/np.cosh(ep*N/2)**2+4*h/np.sinh(ep*N)**2*np.sin(q*psi/2)**2
limit=1-.5*sqrt(2*(N-2)/(N-1));print('exact conditional recross limit after previous crossing',limit)
for mu in (1e-2,1e-4,1e-6,1e-8,1e-10):
    ep=2*np.arcsinh(sqrt(mu/(4*R)));a=N*ep;t=np.exp(-a);om=-np.expm1(-a)
    def f(x):
        psi=a*x;wt=np.exp(-47*np.log1p(4*t*np.sin(psi/2)**2/om**2)-2*np.log1p(4*t*np.sin(psi)**2/om**2))
        return wt*np.r_[1.,[sqrt(gap(ep,j,psi,q)) for q in (1,2) for j in (1,2)]]
    end=pi/a;pieces=sorted(set([0.,min(1.,end),min(4.,end),min(16.,end),end]));r=sum((quad_vec(f,x,y,epsabs=1e-13,epsrel=1e-12)[0] for x,y in zip(pieces,pieces[1:])),start=np.zeros(5));r/=r[0]
    for q in (1,2):
        g1,g2=r[2*q-1:2*q+1];c1,c2=1-g1,1-g2
        signs=np.array([-1.,1.]);X,Y,Z=np.meshgrid(signs,signs,signs,indexing='ij')
        # Global interchange of the two orthogonal null coordinates
        # w+/w- flips labels on all times, hence odd moments vanish.
        P=(1+c1*(X*Y+Y*Z)+c2*X*Z)/8;assert P.min()>=0 and abs(P.sum()-1)<1e-10
        Markov=P.sum(2)[:,:,None]*P.sum(0)[None,:,:]/.5
        CMI=float(np.sum(P*np.log(P/Markov)))
        recross=1-g2/(2*g1);memory=2*g1-g2-g1*g1
        # Factorization gap_l=sinh(eps*l)sinh(eps*(N-l))*F(psi)
        # gives an EXACT recross result for every holonomy weight,
        # including the interacting active sector, not just its limit.
        rex=1-.5*sqrt(np.sinh(2*ep)*np.sinh((N-2)*ep)/(np.sinh(ep)*np.sinh((N-1)*ep)))
        assert abs(recross-rex)<1e-11
        print('mu',mu,'q',q,'unconditional switch',g1/2,'next switch after switch',recross,'C2-C1²',memory,'CMI',CMI,'triple',P.tolist())
        if mu<=1e-8:assert abs(recross-limit)<1e-5 and memory>0
print('NULL CLOCK MEMORY CERTIFICATE PASSED; exact conditional non-Markov asymptotic')
```

### entropy_native_null_exact_constant.py

```python
#!/usr/bin/env python3
"""Exact rational normalization and second moment of limiting
holonomy weight, independent of numerical integration."""
from fractions import Fraction as F
from math import comb,pi,log
import sympy as s

def calc(h1,h2):
    # For h2=2, Laurent expansion at y=-1 and y=-1/4.
    assert h2==2
    A={h1-n:F(n+1,9)*F(4,3)**n for n in range(h1)}
    B={2:F(4,3)**h1,1:-F(h1,3)*F(4,3)**h1}
    assert A.get(1,0)+B[1]/4==0
    # verify identity by exact polynomial coefficients, not point fits
    y=s.symbols('y');P=sum(s.Rational(v.numerator,v.denominator)*(1+y)**(h1-j)*(1+4*y)**2 for j,v in A.items())+sum(s.Rational(v.numerator,v.denominator)*(1+y)**h1*(1+4*y)**(2-j) for j,v in B.items())
    assert s.Poly(P-1,y).is_zero
    J=lambda j:F(comb(2*j-2,j-1),4**(j-1)) if j>0 else F(0)
    # J_j = (1/pi) integral (1+x²)^(-j) dx; set J_0=0
    # only after cancelling divergent constants in the second moment.
    I=sum(v*J(j) for j,v in A.items())+sum(v*J(j)/2 for j,v in B.items())
    M=sum(v*(J(j-1)-J(j)) for j,v in A.items())+sum(v*(J(j-1)-J(j))/8 for j,v in B.items())
    assert I>0 and M>0
    g=1 if h1 else 2;C=F(g,2)*I;var=M/I
    print('residual',h1,h2,'I/pi exact',I,'var exact',var,'scaled I',float(I)*pi,'var',float(var),'entropy constant',(2*(h1+h2)-1)+log(float(C)))
for h in (47,2,0):calc(h,2)
```

### Executed stdout: Native null clock, entropy and crossing law

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
Laguerre degree weights first six ['1/2', '1/8', '1/16', '5/128', '7/256', '21/1024']
limit holonomy norm I,var,mean sqrt1/2 0.24132003521412357 0.009449761722704465 1.004691334324673 1.0183965560171127 a E n limit 97.00000000000001
exact asymptotic coefficients crossing/sqrt(mu), phase decor/(mu log1/mu) [2.0845445827794293, 2.1129803268320737] [8.691040397969406, 8.935118698834179]
free active trace entropy diagnostic 2.21469430055761e-06 expected null renormalized constant 93.740491654104 plus free 93.74049386879831
mu 0.1 free-active False a 6.54651690709113 logZ 0.004566089180241706 aEnull 0.0598059071088946 active E 0.0 S 0.06437199628913631 S+97log(a) 182.32088641116084 var scaled x 0.07058322645569459
  crossing q1,q2 [0.32418831260179504, 0.3242173038798589] scaled [1.0251734586283394, 1.0252651370993007] phase decor scaled [2.478451773370415, 2.4787517771170458] mu coordinate norms [0.2711452674621808, 0.2710967816166007] fixed-charge ratios 1,2,5 [0.06749266022077538, 0.0051864254904875175, 5.866290506199824e-07]
mu 0.1 free-active True a 6.54651690709113 logZ 0.004566097153910014 aEnull 0.05980595922473488 active E 1.4150206565595493e-07 S 0.06437219788071055 S+97log(a) 182.32088661275242 var scaled x 0.07058322105335946
  crossing q1,q2 [0.3241883125744174, 0.3242173038780163] scaled [1.0251734585417638, 1.0252651370934738] phase decor scaled [2.4784517730871083, 2.4787517770979783] mu coordinate norms [0.2711452675079673, 0.27109678161968215] fixed-charge ratios 1,2,5 [0.06749271905958464, 0.005186429450608175, 5.866298628314277e-07]
mu 0.01 free-active False a 2.0759671062461895 logZ 10.789670356909848 aEnull 27.81456265963172 active E 0.0 S 38.60423301654157 S+97log(a) 109.45566369560093 var scaled x 0.01396764520047203
  crossing q1,q2 [0.17625678650500223, 0.17858168330714685] scaled [1.7625678650500223, 1.7858168330714685] phase decor scaled [5.19100141030734, 5.29442871735304] mu coordinate norms [0.11019176878694442, 0.10749853395440963] fixed-charge ratios 1,2,5 [0.9703777280638437, 0.8869658438363511, 0.47896576404717434]
mu 0.01 free-active True a 2.0759671062461895 logZ 10.789670471551455 aEnull 27.81456266925861 active E 2.0344484144905037e-06 S 38.60423517525848 S+97log(a) 109.45566585431784 var scaled x 0.013967645095577515
  crossing q1,q2 [0.1762567864988096, 0.17858168328548255] scaled [1.762567864988096, 1.7858168328548254] phase decor scaled [5.191001410033409, 5.294428716383577] mu coordinate norms [0.11019176879445633, 0.1074985339783144] fixed-charge ratios 1,2,5 [0.9703777282824033, 0.8869658446271427, 0.478965766542036]
mu 0.001 free-active False a 0.6566626338067059 logZ 67.97786157317925 aEnull 68.28278521765226 active E 0.0 S 136.26064679083152 S+97log(a) 95.46391271805817 var scaled x 0.009823752434239219
  crossing q1,q2 [0.06459167807112944, 0.06547076654795775] scaled [2.0425682059712043, 2.0703674244870602] phase decor scaled [7.060581192227747, 7.222322904210145] mu coordinate norms [0.08550676048175362, 0.08336170331721612] fixed-charge ratios 1,2,5 [0.9978842755196159, 0.9915646808720535, 0.9484644880254841]
mu 0.001 free-active True a 0.6566626338067059 logZ 67.97786169107052 aEnull 68.28278521817101 active E 2.0921173540867e-06 S 136.26064900135887 S+97log(a) 95.46391492858552 var scaled x 0.009823752429124599
  crossing q1,q2 [0.06459167807097345, 0.06547076654736156] scaled [2.0425682059662713, 2.0703674244682073] phase decor scaled [7.060581192199359, 7.222322904099212] mu coordinate norms [0.08550676048215489, 0.08336170331859313] fixed-charge ratios 1,2,5 [0.9978842755207162, 0.9915646808764252, 0.9484644880515531]
mu 0.0001 free-active False a 0.20766078727981385 logZ 159.2111032261415 aEnull 87.17280581089605 active E 0.0 S 246.38390903703754 S+97log(a) 93.91452102801452 var scaled x 0.00948652077525727
  crossing q1,q2 [0.020802117166859497, 0.02108582074410053] scaled [2.0802117166859495, 2.108582074410053] phase decor scaled [7.6351103593507, 7.8214318957946265] mu coordinate norms [0.0828635447884723, 0.08078121935482738] fixed-charge ratios 1,2,5 [0.9997954778411438, 0.999182168943112, 0.9948998055488184]
mu 0.0001 free-active True a 0.20766078727981385 logZ 159.21110334425856 aEnull 87.17280581094454 active E 2.0961242914393033e-06 S 246.3839112513274 S+97log(a) 93.91452324230437 var scaled x 0.009486520774780691
  crossing q1,q2 [0.020802117166854654, 0.02108582074408191] scaled [2.0802117166854655, 2.108582074408191] phase decor scaled [7.6351103593475615, 7.821431895782221] mu coordinate norms [0.08286354478850975, 0.08078121935495668] fixed-charge ratios 1,2,5 [0.999795477841154, 0.9991821689431528, 0.9948998055490738]
mu 1e-06 free-active False a 0.02076614285858503 logZ 373.57613294172 aEnull 95.98594335380622 active E 0.0 S 469.56207629552625 S+97log(a) 93.74223382475196 var scaled x 0.009450128621201367
  crossing q1,q2 [0.0020845010995261446, 0.0021129361877241077] scaled [2.0845010995261446, 2.1129361877241077] phase decor scaled [8.009336855172974, 8.21556168719803] mu coordinate norms [0.08257065877402367, 0.08049531676728024] fixed-charge ratios 1,2,5 [0.999997962399941, 0.9999918496253287, 0.9999490612767472]
mu 1e-06 free-active True a 0.02076614285858503 logZ 373.576133059861 aEnull 95.9859433538067 active E 2.0965488110903415e-06 S 469.5620785102165 S+97log(a) 93.74223603944222 var scaled x 0.009450128621196634
  crossing q1,q2 [0.0020845010995261394, 0.002112936187724088] scaled [2.0845010995261393, 2.112936187724088] phase decor scaled [8.009336855172938, 8.21556168719789] mu coordinate norms [0.08257065877402406, 0.08049531676728149] fixed-charge ratios 1,2,5 [0.999997962399941, 0.9999918496253286, 0.9999490612767472]
mu 1e-08 free-active False a 0.0020766143499896467 logZ 596.0128218309474 aEnull 96.89828074064036 active E 0.0 S 692.9111025715877 S+97log(a) 93.74050907599815 var scaled x 0.00944976539162033
  crossing q1,q2 [0.00020845441479313753, 0.00021129798854252737] scaled [2.0845441479313753, 2.1129798854252737] phase decor scaled [8.180093777199222, 8.395793623825238] mu coordinate norms [0.08256772775814473, 0.08049245566844575] fixed-charge ratios 1,2,5 [0.9999999796247603, 0.9999999184990432, 0.9999994906191335]
mu 1e-08 free-active True a 0.0020766143499896467 logZ 596.0128219490886 aEnull 96.89828074064036 active E 2.0965530403095053e-06 S 692.9111047862821 S+97log(a) 93.74051129069255 var scaled x 0.009449765391620284
  crossing q1,q2 [0.00020845441479313756, 0.0002112979885425274] scaled [2.0845441479313753, 2.1129798854252737] phase decor scaled [8.180093777199222, 8.395793623825238] mu coordinate norms [0.08256772775814475, 0.08049245566844578] fixed-charge ratios 1,2,5 [0.9999999796247603, 0.9999999184990433, 0.9999994906191337]
mu 1e-10 free-active False a 0.00020766143506309584 logZ 819.2720143762589 aEnull 96.98982493810327 active E 0.0 S 916.2618393143622 S+97log(a) 93.7404918283064 var scaled x 0.009449761759393627
  crossing q1,q2 [2.0845445784309468e-05, 2.1129803224180043e-05] scaled [2.0845445784309464, 2.112980322418004] phase decor scaled [8.282287537495854, 8.5036632801353] mu coordinate norms [0.08256769844777015, 0.08049242705724989] fixed-charge ratios 1,2,5 [0.9999999997962474, 0.9999999991849905, 0.999999994906192]
mu 1e-10 free-active True a 0.00020766143506309584 logZ 819.2720144944001 aEnull 96.98982493810327 active E 2.096553082600102e-06 S 916.2618415290565 S+97log(a) 93.7404940430007 var scaled x 0.009449761759393627
  crossing q1,q2 [2.0845445784309468e-05, 2.1129803224180043e-05] scaled [2.0845445784309464, 2.112980322418004] phase decor scaled [8.282287537495854, 8.5036632801353] mu coordinate norms [0.08256769844777015, 0.08049242705724989] fixed-charge ratios 1,2,5 [0.9999999997962474, 0.9999999991849905, 0.999999994906192]
Gaussian crossing replay r 0.0 sample 0.4996795654296875 exact 0.5 abs error 0.0003204345703125
Gaussian crossing replay r 0.3 sample 0.4772682189941406 exact 0.47696960070847283 abs error 0.00029861828566779547
Gaussian crossing replay r 0.8 sample 0.30042266845703125 exact 0.29999999999999993 abs error 0.0004226684570313166
Gaussian crossing replay r 0.95 sample 0.15641403198242188 exact 0.15612494995995999 abs error 0.0002890820224618895
Gaussian crossing replay r 0.999 sample 0.022037506103515625 exact 0.022355088906108007 abs error 0.0003175828025923817
NATIVE NULL RELATIONAL CLOCK AND ENTROPY CHECKS COMPLETE; no physical regulator or time identified

```

### Executed stdout: Initial wrong compensator phase (failed)

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
exact edge gauge rank 45 integer deleted-gradient metric determinants [16, 384, 384, 5184000, 5184000] det product 63403380965376000000
Traceback (most recent call last):
  File "/workspace/scratch/82f93566bafd/entropy_native_null_gauge.py", line 36, in <module>
    assert abs(S_edge(ag*ph,pg*ph,ang2)-base)<1e-8
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

```

### Executed stdout: Corrected additive gauge and active charge

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
exact edge gauge rank 45 integer deleted-gradient metric determinants [16, 384, 384, 5184000, 5184000] det product 63403380965376000000
nonuniform temporal/additive gauge actions 14939.192528832937 14939.192528832937 14939.192528832937 14939.192528832937 max temporal gauge residual 5.149388650541292e-15
total twist 0.0001 logFP -828.9306335153562 longitudinal log Z holonomy part 828.9306335153562 sum 0.0
total twist 0.05 logFP -269.6252798151795 longitudinal log Z holonomy part 269.6252798151795 sum 0.0
total twist 1.0504497488713973 logFP 0.2530086584571059 longitudinal log Z holonomy part -0.2530086584571059 sum 0.0
total twist 1.5707963267948966 logFP 31.191623125197612 longitudinal log Z holonomy part -31.191623125197612 sum 0.0
total twist 3.141592653589793 logFP 62.383246250395196 longitudinal log Z holonomy part -62.383246250395196 sum 0.0
residual null counts 47 2 mu 0.001 charge ratios Q0..5 [1.0, 0.9978842755196159, 0.9915646808720538, 0.9811233371172259, 0.9666950813610291, 0.9484644880254841] neutral null entropy 136.26064679083154 renorm 95.4639127180582 crossing q1/q2 if retained (np.float64(0.06459167807112945), np.float64(0.06547076654795775))
residual null counts 47 2 mu 1e-06 charge ratios Q0..5 [1.0, 0.999997962399941, 0.9999918496253287, 0.9999816617528574, 0.999967398910348, 0.9999490612767472] neutral null entropy 469.56207629552625 renorm 93.74223382475196 crossing q1/q2 if retained (np.float64(0.0020845010995261446), np.float64(0.0021129361877241072))
residual null counts 47 2 mu 1e-09 charge ratios Q0..5 [1.0, 0.9999999979624765, 0.9999999918499068, 0.9999999816622906, 0.9999999673996283, 0.9999999490619192] neutral null entropy 804.5864638748542 renorm 93.7404933962863 crossing q1/q2 if retained (np.float64(6.591908628237331e-05), np.float64(6.681830344331215e-05))
residual null counts 2 2 mu 0.001 charge ratios Q0..5 [1.0, 0.9520798207958481, 0.9138673904303595, 0.8094176981959535, 0.7268614785343027, 0.6122241874378374] neutral null entropy 7.726087400766688 renorm 4.781993189329436 crossing q1/q2 if retained (np.float64(0.06898291532711534), np.float64(0.07410486893173664))
residual null counts 2 2 mu 1e-06 charge ratios Q0..5 [1.0, 0.9999803674576611, 0.9999215881611337, 0.999823560705627, 0.999686420278095, 0.9995100823885141] neutral null entropy 31.836894630474507 renorm 4.715875070727908 crossing q1/q2 if retained (np.float64(0.0021613808479678887), np.float64(0.0023756487449861146))
residual null counts 2 2 mu 1e-09 charge ratios Q0..5 [1.0, 0.9999999803984819, 0.9999999215940458, 0.9999998235865901, 0.9999996863762506, 0.9999995099629424] neutral null entropy 56.01392697478977 renorm 4.71576415674879 crossing q1/q2 if retained (np.float64(6.834999179100798e-05), np.float64(7.512586893461465e-05))
residual null counts 0 2 mu 0.001 charge ratios Q0..5 [1.0, 0.0, 0.8173523495177638, 0.0, 0.5787994314703819, 0.0] neutral null entropy 2.90552875041852 renorm 1.6437740883739833 crossing q1/q2 if retained (None, np.float64(0.08220428375459442))
residual null counts 0 2 mu 1e-06 charge ratios Q0..5 [1.0, 0.0, 0.9997844223906026, 0.0, 0.9991553207194852, 0.0] neutral null entropy 13.236999773098209 renorm 1.613705676063951 crossing q1/q2 if retained (None, np.float64(0.0026421679884076456))
residual null counts 0 2 mu 1e-09 charge ratios Q0..5 [1.0, 0.0, 0.9999997843836805, 0.0, 0.9999991381008103, 0.0] neutral null entropy 23.598632560897478 renorm 1.6137056388799138 crossing q1/q2 if retained (None, np.float64(8.353890970439733e-05))
residual null counts 0 0 mu 0.001 charge ratios Q0..5 [1.0, 0.0, 0.0, 0.0, 0.0, 0.0] neutral null entropy 0.0 renorm 0 crossing q1/q2 if retained (None, None)
residual null counts 0 0 mu 1e-06 charge ratios Q0..5 [1.0, 0.0, 0.0, 0.0, 0.0, 0.0] neutral null entropy 0.0 renorm 0 crossing q1/q2 if retained (None, None)
residual null counts 0 0 mu 1e-09 charge ratios Q0..5 [1.0, 0.0, 0.0, 0.0, 0.0, 0.0] neutral null entropy 0.0 renorm 0 crossing q1/q2 if retained (None, None)
free positive charge diagnostic N 4 tail upper 4.2533155705456626e-14 P0 0.4510814063593871 P_even 0.5633878744581018
  residual 47 2 active charge entropy/mutual information 1.4476400975476929 nonzero 0.5489185933601459 odd 0.43661212546763245
  residual 2 2 active charge entropy/mutual information 1.44764008972335 nonzero 0.5489185909424481 odd 0.43661212482744277
  residual 0 2 active charge entropy/mutual information 0.6634576693904707 nonzero 0.19934128394243025 odd 0.0
  residual 0 0 active charge entropy/mutual information -0.0 nonzero 0.0 odd 0.0
free positive charge diagnostic N 24 tail upper 1.0318353152905554e-84 P0 0.999999881858793 P_even 0.9999998818587976
  residual 47 2 active charge entropy/mutual information 2.084546397193037e-06 nonzero 1.1814120465516583e-07 odd 1.1814120000334703e-07
  residual 2 2 active charge entropy/mutual information 2.084546051908695e-06 nonzero 1.1814118390452089e-07 odd 1.1814117925270536e-07
  residual 0 2 active charge entropy/mutual information 1.6140411646875391e-13 nonzero 4.651809694468377e-15 odd 0.0
  residual 0 0 active charge entropy/mutual information -0.0 nonzero 0.0 odd 0.0
ADDITIVE GAUGE CONSTRUCTION AND CHARGE-SELECTION CHECKS COMPLETE; hypothesis not native derivation

```

### Executed stdout: Actual full joint trace

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.763932022500209
joint trace mu,h1,h2 0.001 47 2 steps 4800 samples 300 pcn acceptance [0.594375, 0.5866666666666667, 0.59625, 0.5985416666666666, 0.5983333333333334, 0.5747916666666667] psi acceptance [0.5391666666666667, 0.5241666666666667, 0.545, 0.5358333333333334, 0.5266666666666666, 0.5366666666666666]
  means p,p2,event,Y3,Y5,psi²,nullcross1/2,chi1/2,kinetic1/2,V [0.5471990740740741, 0.3096209490740741, 0.4950462962962964, 0.39824564787679795, 0.43406368808000045, 0.004384573108467722, 0.06460187383038557, 0.06550677905340416, 4.505915790246777, 4.484987533450619, 0.9572587393892741, 0.958349764699615, 21.61512553122072] SE [0.0022950759220961804, 0.0025732892892963814, 0.002483638912586015, 0.0008046258247849581, 0.0009806393355740984, 0.0002463629295383587, 1.734239451141354e-05, 6.557653134126546e-05, 0.0004010874029264954, 0.001516625667308248, 2.2059208836093607e-05, 7.365722214338809e-05, 0.21334725194576734] active discrete covariance susceptibility 0.24465893775720238 0.007941762940453631
  actual active joint [[0.20527777777777778, 0.24752314814814816], [0.24752314814814816, 0.2996759259259259]] pi [0.4528009259259259, 0.5471990740740741] stationary event entropy production 0
  null charge 1 switch 0.06460187383038557 mixing eigen 0.8707962523392289 discrete susceptibility 4.505915790246777 kinetic 0.9572587393892741 conditional map initial pure [(1, [0.9353981261696145, 0.06460187383038557], np.float64(0.4537008532911478), np.float64(0.23944632726879758)), (8, [0.665311251851108, 0.3346887481488924], np.float64(0.05569764110037814), np.float64(0.018220265218665842)), (64, [0.500071388669361, 0.4999286113306421], np.float64(1.0192687313541706e-08), np.float64(3.249055134473249e-09))]
  null charge 2 switch 0.06550677905340416 mixing eigen 0.8689864418931916 discrete susceptibility 4.484987533450619 kinetic 0.958349764699615 conditional map initial pure [(1, [0.9344932209465958, 0.06550677905340416], np.float64(0.45128903316729596), np.float64(0.2418581473926493)), (8, [0.6625825791380815, 0.3374174208619183], np.float64(0.05383959205725636), np.float64(0.017901872804094512)), (64, [0.5000624887790878, 0.4999375112209105], np.float64(7.809693323472208e-09), np.float64(2.5323892310054135e-09))]
joint trace mu,h1,h2 1e-06 47 2 steps 4800 samples 300 pcn acceptance [0.5895833333333333, 0.593125, 0.5925, 0.5952083333333333, 0.57, 0.5883333333333334] psi acceptance [0.5275, 0.5433333333333333, 0.5416666666666666, 0.5341666666666667, 0.5416666666666666, 0.5133333333333333]
  means p,p2,event,Y3,Y5,psi²,nullcross1/2,chi1/2,kinetic1/2,V [0.5486574074074074, 0.31119791666666674, 0.49504629629629615, 0.3973708747600855, 0.43601470094822753, 3.979277762451718e-06, 0.0020842795059751256, 0.0021121393808937977, 5.95128964374177, 5.950638548517399, 0.9587067933914835, 0.9597320341186492, 21.520883536931837] SE [0.0027728122458836866, 0.0031095277118131266, 0.0023799584280903238, 0.0009828738425579308, 0.0011575603238127093, 1.7844233738355342e-07, 4.246114608660004e-07, 1.6476765365113997e-06, 9.923321450327219e-06, 3.850678897034435e-05, 1.6515220203336926e-05, 5.88094310762241e-05, 0.17542064321911388] active discrete covariance susceptibility 0.24415118312757267 0.009049407651267322
  actual active joint [[0.20381944444444444, 0.24752314814814816], [0.24752314814814816, 0.30113425925925924]] pi [0.4513425925925926, 0.5486574074074074] stationary event entropy production 0
  null charge 1 switch 0.0020842795059751256 mixing eigen 0.9958314409880498 discrete susceptibility 5.95128964374177 kinetic 0.9587067933914835 conditional map initial pure [(1, [0.9979157204940249, 0.0020842795059751256], np.float64(0.6781981252120002), np.float64(0.014949055347945104)), (8, [0.9835670226409108, 0.016432977359089277], np.float64(0.609335655545045), np.float64(0.008415092326031182)), (64, [0.8827043317175115, 0.11729566828248929], np.float64(0.33164523654041017), np.float64(0.003245754818340556))]
  null charge 2 switch 0.0021121393808937977 mixing eigen 0.9957757212382125 discrete susceptibility 5.950638548517399 kinetic 0.9597320341186492 conditional map initial pure [(1, [0.9978878606191062, 0.0021121393808937977], np.float64(0.6780263808434422), np.float64(0.015120799716503024)), (8, [0.9833506088473629, 0.016649391152636944], np.float64(0.6084515555086006), np.float64(0.008496956731445796)), (64, [0.881336283407173, 0.11866371659282526], np.float64(0.3288931227132914), np.float64(0.0032562940073609485))]
joint trace mu,h1,h2 1e-06 2 2 steps 4800 samples 300 pcn acceptance [0.5858333333333333, 0.5958333333333333, 0.5925, 0.6033333333333334, 0.5820833333333333, 0.5835416666666666] psi acceptance [0.48333333333333334, 0.48083333333333333, 0.465, 0.49333333333333335, 0.4825, 0.4575]
  means p,p2,event,Y3,Y5,psi²,nullcross1/2,chi1/2,kinetic1/2,V [0.5444212962962962, 0.3067293595679013, 0.4956944444444445, 0.39978850262785515, 0.4340209228704183, 4.572487270793133e-05, 0.0021700345369576827, 0.002396381802905465, 5.9492855180483915, 5.943995701624644, 0.9612555473156833, 0.9659979046003779, 21.605265489299946] SE [0.0024777657867555794, 0.0027041813320306564, 0.002648343987053246, 0.0009925184437165452, 0.0012255107129765812, 8.048551782838001e-06, 1.204920885245386e-05, 3.140812064590716e-05, 0.00028159431311889103, 0.0007340189939390463, 0.00019122219122900058, 0.0003076038796210683, 0.20776060923324177] active discrete covariance susceptibility 0.2480354809670824 0.007566943547704934
  actual active joint [[0.2077314814814815, 0.24784722222222222], [0.24784722222222222, 0.2965740740740741]] pi [0.4555787037037037, 0.5444212962962963] stationary event entropy production 0
  null charge 1 switch 0.0021700345369576827 mixing eigen 0.9956599309260846 discrete susceptibility 5.9492855180483915 kinetic 0.9612555473156833 conditional map initial pure [(1, [0.9978299654630424, 0.0021700345369576827], np.float64(0.6776706539722149), np.float64(0.015476526587730521)), (8, [0.9829011538619278, 0.017098846138072634], np.float64(0.6066245274122912), np.float64(0.008665729164895504)), (64, [0.8785087422104926, 0.12149125778951049], np.float64(0.32326145444351717), np.float64(0.0032769671495102397))]
  null charge 2 switch 0.002396381802905465 mixing eigen 0.9952072363941891 discrete susceptibility 5.943995701624644 kinetic 0.9659979046003779 conditional map initial pure [(1, [0.9976036181970945, 0.002396381802905465], np.float64(0.6762943952096322), np.float64(0.01685278535031315)), (8, [0.981147469543447, 0.01885253045655298], np.float64(0.5996080494458084), np.float64(0.009308831645604866)), (64, [0.8676508872273666, 0.13234911277263342], np.float64(0.3023191797279341), np.float64(0.0033429478023252607))]
joint trace mu,h1,h2 1e-06 0 2 steps 4800 samples 300 pcn acceptance [0.589375, 0.5945833333333334, 0.5875, 0.59625, 0.5891666666666666, 0.58875] psi acceptance [0.4866666666666667, 0.4841666666666667, 0.4925, 0.4791666666666667, 0.49416666666666664, 0.48]
  means p,p2,event,Y3,Y5,psi²,nullcross1/2,chi1/2,kinetic1/2,V [0.5491203703703703, 0.3117129629629629, 0.4930092592592591, 0.3980925788286135, 0.43501578655009626, 5.297119701575322, 0.1087165441227152, 0.0025998818705781413, 3.459255546005288, 5.93923983238228, 0.9828173637452302, 0.9684973727638797, 21.600336267709256] SE [0.0023838366486099547, 0.002663975856634905, 0.002584983757901273, 0.0010461292677200478, 0.0009660509814088538, 0.2638831797453764, 0.005301177702178369, 3.696037044057614e-05, 0.12389041571489691, 0.0008637770541019109, 0.0009812989351529698, 0.0003483096272679534, 0.19965540953756955] active discrete covariance susceptibility 0.244314763374486 0.007456960491741338
  actual active joint [[0.204375, 0.24650462962962963], [0.24650462962962963, 0.30261574074074077]] pi [0.45087962962962963, 0.5491203703703704] stationary event entropy production 0
  null charge 2 switch 0.0025998818705781413 mixing eigen 0.9948002362588437 discrete susceptibility 5.93923983238228 kinetic 0.9684973727638797 conditional map initial pure [(1, [0.9974001181294219, 0.0025998818705781413], np.float64(0.6750754323550876), np.float64(0.01807174820485794)), (8, [0.9795755596293221, 0.020424440370677924], np.float64(0.593460785771653), np.float64(0.009865694024050135)), (64, [0.8581511151300796, 0.14184888486992078], np.float64(0.28484157728753534), np.float64(0.003384145220733878))]
joint trace mu,h1,h2 1e-06 0 0 steps 4800 samples 300 pcn acceptance [0.5791666666666667, 0.5883333333333334, 0.5860416666666667, 0.5977083333333333, 0.5891666666666666, 0.594375] psi acceptance [0.9525, 0.9391666666666667, 0.945, 0.95, 0.935, 0.9441666666666667]
  means p,p2,event,Y3,Y5,psi²,nullcross1/2,chi1/2,kinetic1/2,V [0.5475925925925927, 0.30971257716049366, 0.49296296296296294, 0.39870747212293667, 0.43534376102323163, 3.0794278754187094, 0.12280344339460819, 0.1272847920928275, 3.1300396802154005, 3.0253089610475334, 0.9995592464380815, 0.9996413422552141, 21.331008393985535] SE [0.0021976064481891455, 0.002406607209320426, 0.0027276825212735525, 0.0010087993078755856, 0.0010064147200422682, 0.07636618250548034, 0.001609162057305185, 0.0013824558378728307, 0.037606691839486325, 0.032308486544635355, 6.032158750078279e-05, 6.236275866329673e-05, 0.18848163350195082] active discrete covariance susceptibility 0.23651831275719326 0.007911841075374492
  actual active joint [[0.20592592592592593, 0.24648148148148147], [0.24648148148148147, 0.3011111111111111]] pi [0.45240740740740737, 0.5475925925925926] stationary event entropy production 0
CORRECTED FULL JOINT TRACE, NULL EVENT AND COVARIANCE CHECKS COMPLETE; conditional Euclidean model

```

### Executed stdout: Fractional BKM comparison

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
fractional covariance formula exact-integer time check passed
predicted (discrete-minus-integrated BKM)/sqrt(mu) [0.4415418862118739, 0.44756505893198034] discrete sum 224.16299419796408 continuous area integral 226.1946710584651
mu 0.01 disc chi1/2 [2.219431870433454, 2.169564679904197] integrated BKM1/2 [2.1813488669286145, 2.130979346504321] scaled diff [0.38083003504840623, 0.3858533339987642]
mu 0.0001 disc chi1/2 [5.514361646530494, 5.5077384102022116] integrated BKM1/2 [5.509954309367171, 5.503270964862911] scaled diff [0.4407337163323887, 0.44674453393000174]
mu 1e-06 disc chi1/2 [5.95128446502136, 5.950619926857268] integrated BKM1/2 [5.950842931244403, 5.950172370031489] scaled diff [0.44153377695731694, 0.4475568257784537]
mu 1e-08 disc chi1/2 [5.995128294172222, 5.995061838132803] integrated BKM1/2 [5.99508413999171, 5.995017081635143] scaled diff [0.4415418051165731, 0.44756497659765443]
mu 1e-10 disc chi1/2 [5.999512829264886, 5.999506183658721] integrated BKM1/2 [5.999508413846032, 5.99950170800814] scaled diff [0.44154188540093325, 0.44756505810864794]
NATIVE NULL BKM COMPARISON PASSED; static susceptibility is not event rate or area

```

### Executed stdout: Exact memory certificate

```text
native 190,364 links,180 oriented diamonds, cycle rank175, per solid [12, 24, 24, 60, 60] dual graph degree-four; all exact corner cancellation at flat
diamond dual per solid 0 size 12 spectral gap 2.0 max 6.000000000000003
diamond dual per solid 1 size 24 spectral gap 0.9999999999999991 max 7.000000000000003
diamond dual per solid 2 size 24 spectral gap 0.9999999999999989 max 7.000000000000002
diamond dual per solid 3 size 60 spectral gap 0.38196601125010343 max 6.618033988749903
diamond dual per solid 4 size 60 spectral gap 0.3819660112501013 max 6.618033988749899
Haar trace D^4 4896 flat 3456
actual null ranks geometry/history 47 2 edge ranks [3, 7, 5, 19, 11] traces 699.9999999999999 880.0 positive minimum 0.7639320225002102
exact conditional recross limit after previous crossing 0.30843592519187535
mu 0.01 q 1 unconditional switch 0.17625678650500218 next switch after switch 0.3227792829431295 C2-C1² 0.1033023374914998 CMI 0.01397419056505491 triple [[[0.3521892330759703, 0.05968237367152865], [0.028446019580972454, 0.05968237367152865]], [[0.05968237367152865, 0.028446019580972454], [0.05968237367152865, 0.3521892330759703]]]
mu 0.01 q 2 unconditional switch 0.1785816833071468 next switch after switch 0.3227792829431294 C2-C1² 0.10300420028737514 CMI 0.013665127399427324 triple [[[0.3502395505351822, 0.06046960781124447], [0.02882123384232893, 0.06046960781124447]], [[0.06046960781124447, 0.02882123384232893], [0.06046960781124447, 0.3502395505351822]]]
mu 0.0001 q 1 unconditional switch 0.020802117166859497 next switch after switch 0.30861662469581863 C2-C1² 0.023948604431757496 CMI 0.013309341099699248 triple [[[0.48240782242642205, 0.007191118990148182], [0.0032099395932815578, 0.007191118990148182]], [[0.007191118990148182, 0.0032099395932815578], [0.007191118990148182, 0.48240782242642205]]]
mu 0.0001 q 2 unconditional switch 0.021085820744100543 next switch after switch 0.30861662469581874 C2-C1² 0.024251291962132188 CMI 0.013405404033532242 triple [[[0.4821678966693922, 0.00728919295855758], [0.0032537174134926877, 0.00728919295855758]], [[0.00728919295855758, 0.0032537174134926877], [0.00728919295855758, 0.4821678966693922]]]
mu 1e-06 q 1 unconditional switch 0.0020845010995261446 next switch after switch 0.3084377372717301 C2-C1² 0.002554374630577407 CMI 0.002794271193036434 triple [[[0.49823696830171305, 0.0007207811485239329], [0.00032146940123913004, 0.0007207811485239329]], [[0.0007207811485239329, 0.00032146940123913004], [0.0007207811485239329, 0.49823696830171305]]]
mu 1e-06 q 2 unconditional switch 0.0021129361877241072 next switch after switch 0.30843773727172985 C2-C1² 0.0025889790296311386 CMI 0.00282358438678804 triple [[[0.49821291844064647, 0.0007306134654914698], [0.0003258546283705921, 0.0007306134654914698]], [[0.0007306134654914698, 0.0003258546283705921], [0.0007306134654914698, 0.49821291844064647]]]
mu 1e-08 q 1 unconditional switch 0.0002084544147931376 next switch after switch 0.30843594331318425 C2-C1² 0.0002570055232858897 CMI 0.000427304888220309 triple [[[0.49982369300223917, 7.207979036430445e-05], [3.214741703225221e-05, 7.207979036430445e-05]], [[7.207979036430445e-05, 3.214741703225221e-05], [7.207979036430445e-05, 0.49982369300223917]]]
mu 1e-08 q 2 unconditional switch 0.0002112979885425274 next switch after switch 0.30843594331318447 C2-C1² 0.0002605089903053231 CMI 0.0004322510941770969 triple [[[0.49982128795866565, 7.30630470631155e-05], [3.258594720814689e-05, 7.30630470631155e-05]], [[7.30630470631155e-05, 3.258594720814689e-05], [7.30630470631155e-05, 0.49982128795866565]]]
mu 1e-10 q 1 unconditional switch 2.0845445784309468e-05 next switch after switch 0.3084359253730883 C2-C1² 2.571619931075235e-05 CMI 5.753324337524447e-05 triple [[[0.49998236929639583, 7.20798071200679e-06], [3.214742180138175e-06, 7.20798071200679e-06]], [[7.20798071200679e-06, 3.214742180138175e-06], [7.20798071200679e-06, 0.49998236929639583]]]
mu 1e-10 q 2 unconditional switch 2.1129803224180043e-05 next switch after switch 0.3084359253730885 C2-C1² 2.6066975767267795e-05 CMI 5.82297683894076e-05 triple [[[0.499982128791981, 7.306306406884566e-06], [3.2585952051966682e-06, 7.306306406884566e-06]], [[7.306306406884566e-06, 3.2585952051966682e-06], [7.306306406884566e-06, 0.499982128791981]]]
NULL CLOCK MEMORY CERTIFICATE PASSED; exact conditional non-Markov asymptotic

```

### Executed stdout: Exact rational limiting constants

```text
residual 47 2 I/pi exact 1896283876076139133103491733384825887653264189985/24686518419059651077820055542921458129685201289216 var exact 3583886157505192028651979890333316815049542935/379256775215227826620698346676965177530652837997 scaled I 0.24132003521412324 var 0.009449761722704467 entropy constant 93.740491654104
residual 2 2 I/pi exact 11/54 var exact 1/11 scaled I 0.6399540590645875 var 0.09090909090909091 entropy constant 4.715764045674151
residual 0 2 I/pi exact 1/4 var exact 1/4 scaled I 0.7853981633974483 var 0.25 entropy constant 1.6137056388801094

```
