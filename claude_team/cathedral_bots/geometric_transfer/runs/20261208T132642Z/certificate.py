"""Geometric transfer: exact source chirality, antiunitary controls. No rail input."""
import sys
from pathlib import Path
from itertools import product,combinations
import sympy as s
import numpy as np
# Exact icosahedral carrier, coordinates as in native_exchange.py and NOV7.
p=(1+s.sqrt(5))/2
v=[]
for a,b in product([-1,1],repeat=2):
    t=(0,a,b*p);v.extend([t,t[1:]+t[:1],t[2:]+t[:2]])
v=list(map(s.Matrix,v))
E={ij for ij in combinations(range(12),2) if s.simplify((v[ij[0]]-v[ij[1]]).dot(v[ij[0]]-v[ij[1]]))==4}
F=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]
C=s.Matrix(20,12,lambda i,j:int(j in F[i]));c=[sum((v[j] for j in f),s.zeros(3,1)) for f in F]
A=s.Matrix(20,20,lambda i,j:int(len(set(F[i])&set(F[j]))==2));L=3*s.eye(20)-A
W=s.zeros(20)
for i,j in combinations(range(20),2):
    common=set(F[i])&set(F[j])
    if len(common)==1:
        W[i,j]=s.sign(s.simplify(v[next(iter(common))].dot(c[i].cross(c[j]))));W[j,i]=-W[i,j]
Ph=-W*W/15;P3=(5*Ph-L*Ph)/2;P5=(L*Ph-3*Ph)/2;J=W/s.sqrt(15)
assert W.T==-W and Ph*Ph==Ph and s.trace(Ph)==8
assert Ph==s.eye(20)-C*(C.T*C).inv()*C.T
assert P3*P3==P3 and P5*P5==P5 and P3*P5==s.zeros(20)
d=s.Matrix([x[2] for x in v]);q=s.Matrix([x[0]*x[1] for x in v]);D=C*d;Q=C*q
u=s.simplify(2*P3*D.multiply_elementwise(Q));w=s.simplify(P5*Q.multiply_elementwise(Q))
assert s.simplify(Ph*D.multiply_elementwise(D))==s.zeros(20,1)
assert s.simplify(P5*D.multiply_elementwise(Q))==s.zeros(20,1)
assert s.simplify(P3*Q.multiply_elementwise(Q))==s.zeros(20,1)
U2=s.simplify(u.dot(u));V2=s.simplify(w.dot(w));Z=s.simplify(u.dot(W*w))
assert U2==288+128*s.sqrt(5) and V2==s.Rational(112,15)+16*s.sqrt(5)/5
assert Z==176+80*s.sqrt(5) and s.simplify(Z**2-15*U2*V2)==0
assert s.simplify(V2/U2)==s.Rational(1,10)-s.sqrt(5)/30
# Exact original history occupancy and signed pair-flip edge operator.
pairs=[];remaining=set(range(12))
while remaining:
    i=min(remaining);j=next(j for j in remaining-{i} if s.simplify(v[i]+v[j])==s.zeros(3,1));pairs.append((i,j));remaining-={i,j}
M=s.zeros(64,20);H=15*s.eye(64)
for x in range(64):
    chosen={p[(x>>i)&1] for i,p in enumerate(pairs)}
    for j,f in enumerate(F):M[x,j]=int(set(f)<=chosen)
    for i,j in combinations(range(6),2):H[x,x^(1<<i)^(1<<j)]=-1
U=M*Ph/s.sqrt(2);C2=(15*s.eye(64)-H).multiply_elementwise(U*J*U.T)
assert U.T*U==Ph and C2*U==U*J/2
assert H*U*P3==18*U*P3 and H*U*P5==16*U*P5
print('Exact source norms:',U2,V2,'cross W:',Z,'ratio:',s.simplify(V2/U2))
print('Exact maximal overlap, native history C2 compression and source support PASS')
# No frozen reference or target values read or executed. Optional source path
# is the exact original NOV7 blob specified in the report.
if len(sys.argv)==1:sys.exit(0)
src=Path(sys.argv[1]).read_text()
prefix=src.split('# All 4096 codewords')[0]
prefix='\n'.join(line for line in prefix.splitlines() if not line.startswith(('Delta=','eta=')))
ns={};exec(prefix,ns)
# Load only native source, clock, geometry and vertex extractor definitions.
for start,stop in [('def hidden_source(', 'def entropy_response('),('def clock_laplacian(', 'def history_source_solve('),('def geom_energy(', 'def full_action(')]:
    exec(src[src.index(start):src.index(stop)],ns)
I=ns['Iico'];G=ns['Eglobal'];P=ns['Plinear'];pts=ns['points'];p3=ns['P3'];p5=ns['P5'];Uh=ns['Uh'];Hbits=ns['Hbits'];r=ns['r'];theta=ns['theta'];N=ns['N']
dn=pts[:,2];qn=pts[:,0]*pts[:,1]
# Reindex the exact W to the original geometry order, and check original source.
vn=np.array([list(map(float,x)) for x in v]);perm=[np.argmin(np.linalg.norm(vn-x,axis=1)) for x in pts];assert np.max(np.abs(vn[perm]-pts))<1e-12
lookup={frozenset(f):i for i,f in enumerate(F)}
fperm=[lookup[frozenset(perm[i] for i in f)] for f in ns['faces']]
Jn=np.array(J,float)[np.ix_(fperm,fperm)];Cn=(15*np.eye(64)-Hbits)*(Uh@Jn@Uh.T)
assert np.linalg.norm(Uh.T@Cn@Uh-Jn/2)<1e-12
# a and b are preparation coordinates, not a fitted physical law. Choose equal
# source norms ONLY to test saturation of the proven current bound.
amp=np.sqrt(float(V2/U2));x=1j*amp*dn+qn
h3,h5=ns['hidden_source'](P.T@x);y=Uh@(h3+h5)
assert abs(np.vdot(h3,h3).real-float(V2))<1e-10 and abs(np.vdot(h5,h5).real-float(V2))<1e-10
jval=np.vdot(y,1j*Cn@y).real/np.vdot(y,y).real
assert abs(jval-.5)<1e-12
print('Original all-five source: normalized signed current at quadrature =',format(jval,'.12g'))
# Real effective upstream metric for each uniform clock Fourier mode. No target gain.
idx=[];L50=np.zeros((50,50))
for name in ns['names']:
    g=ns['geom'][name];o=g['offset'];v0=g['v_offset'];nv=g['V'];idx.extend(range(o,o+nv));L50[v0:v0+nv,v0:v0+nv]=g['b1']@g['b1'].T
L50+=ns['Cbridge'][np.ix_(idx,idx)];ud=I.T@dn;uq=I.T@qn
kappas=[]
for m in range(N):
    cm=2*r*r*(1-np.cos(2*np.pi*m/N-theta));assert cm>0
    K=np.linalg.inv(G.T@np.linalg.solve(L50+cm*np.eye(50),G))
    assert np.linalg.norm(K-K.T)<1e-10
    kappas.append(float(ud@K@uq))
print('24 native Fourier upstream phase cross coefficients: min/max',format(min(kappas),'.12g'),format(max(kappas),'.12g'))
assert min(abs(k) for k in kappas)>1e-8
# Combined reversal/conjugation at uniform phase: exact symmetry proved in report.
# Test numerical native action terms and J current, including nonuniform reflected links.
rng=np.random.default_rng(20261208);rev=(-np.arange(N))%N;edge_rev=(-np.arange(N)-1)%N
maxerr=0.;maxj=0.;maxbroken=0.
for mode in ('golden','vacuum','random'):
    for _ in range(4):
        z=(rng.normal(size=(N,190))+1j*rng.normal(size=(N,190)))/10
        y=(rng.normal(size=(N,64))+1j*rng.normal(size=(N,64)))/10
        th=np.full(N,theta) if mode=='golden' else np.zeros(N) if mode=='vacuum' else rng.uniform(-np.pi,np.pi,N)
        def obs(z,y,th):
            h=np.array([ns['hidden_source'](x) for x in ns['vertex_from_z'](z)])
            b=(h[:,0,:]+h[:,1,:])@Uh.T
            cov=y[(np.arange(N)+1)%N]-np.exp(2j*th)[:,None]*y
            terms=np.array([ns['geom_energy'](z,th),.5*np.einsum('ia,ab,ib->',y.conj(),Hbits,y).real,.5*r*r*np.vdot(cov,cov).real,.25*np.vdot(h,h).real,-np.vdot(y,b).real])
            j=np.einsum('ia,ab,ib->',y.conj(),1j*Cn,y).real
            return terms,j
        f,j=obs(z,y,th);g,k=obs(z[rev].conj(),y[rev].conj(),th[edge_rev])
        maxerr=max(maxerr,float(np.max(np.abs(f-g))));maxj=max(maxj,abs(j+k))
        if mode=='random':maxbroken=max(maxbroken,float(np.max(np.abs(f-obs(z[rev].conj(),y[rev].conj(),th)[0]))))
assert maxerr<1e-10 and maxj<1e-10 and maxbroken>1e-4
print('12 native action symmetry controls: max absolute term residual',format(maxerr,'.12g'),'current-odd residual',format(maxj,'.12g'))
print('Nonreflected random-link negative control: max residual',format(maxbroken,'.12g'))
print('ALL ASSERTIONS PASSED')
