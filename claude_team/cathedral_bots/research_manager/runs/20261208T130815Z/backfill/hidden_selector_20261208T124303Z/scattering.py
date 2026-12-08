"""Exact OCT28 native decay selection, no frozen rail or experimental inputs.
Python 3, SymPy. Geometry reconstructed from coordinates, no archive imports.
"""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt
from fractions import Fraction
import sympy as s
q=s.Rational; rt=s.sqrt(5); phi=(1+rt)/2
z=s.zeros
v=[]
for a,b in product((-1,1),repeat=2):
    p=(0,a,b*phi)
    v.extend(s.Matrix(t) for t in (p,p[1:]+p[:1],p[2:]+p[:2]))
E={ (i,j) for i,j in combinations(range(12),2) if s.expand((v[i]-v[j]).dot(v[i]-v[j]))==4 }
F=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]
assert (len(v),len(E),len(F))==(12,30,20)
C=s.Matrix(20,12,lambda i,j:int(j in F[i])); A=s.Matrix(12,12,lambda i,j:int(tuple(sorted((i,j))) in E)); L=5*s.eye(12)-A
D=3*s.eye(20)-s.Matrix(20,20,lambda i,j:int(len(set(F[i])&set(F[j]))==2))
Ph=s.eye(20)-C*(C.T*C).inv()*C.T
P={3:(5*Ph-D*Ph)/2,5:(D*Ph-3*Ph)/2}
assert Ph*Ph==Ph and Ph*C==z(20,12) and P[3]*P[5]==z(20)
for j,p in P.items():
    assert p*p==p and p.T==p and s.trace(p)==4 and D*p==j*p
assert P[3]+P[5]==Ph
# Native 64-history source and actual pair-flip kinetic.
remaining=set(range(12)); pairs=[]
while remaining:
    i=min(remaining);j=next(k for k in remaining-{i} if v[k]+v[i]==z(3,1));pairs.append((i,j));remaining-={i,j}
M=z(64,20); H=15*s.eye(64)
for w in range(64):
    chosen={p[(w>>i)&1] for i,p in enumerate(pairs)}
    for j,f in enumerate(F): M[w,j]=int(set(f)<=chosen)
    for i,j in combinations(range(6),2): H[w,w^(1<<i)^(1<<j)]=-1
assert Ph*M.T*M*Ph==2*Ph
for j,p in P.items(): assert H*M*p==(21-j)*M*p
print('Native graph 12/30/20; exact hidden projectors and 64-history intertwiner PASS')
# Exact spectral projectors using polynomial functional calculus.
lam=[s.S(0),5-rt,s.S(6),5+rt]
V=[]
for mu in lam:
    X=s.eye(12)
    for nu in lam:
        if mu!=nu:X=X*(L-nu*s.eye(12))/(mu-nu)
    X=X.applyfunc(s.expand).applyfunc(s.radsimp).applyfunc(s.simplify)
    assert (L*X-mu*X).applyfunc(s.simplify)==z(12)
    assert (X*X-X).applyfunc(s.simplify)==z(12)
    V.append(X)
assert sum(V,z(12)).applyfunc(s.simplify)==s.eye(12)
assert [s.trace(X) for X in V]==[1,3,5,3]
B=[(C*X*C.T).applyfunc(s.simplify) for X in V]
# Independent exact Frobenius contractions for the two tree diagrams.
import numpy as np
from math import lcm
from itertools import product

def pairmat(X):
    parts=[(s.expand(t).coeff(rt,0),s.expand(t).coeff(rt,1)) for t in X]
    assert all(a.is_Rational and b.is_Rational for a,b in parts)
    d=lcm(*(int(t.q) for pair in parts for t in pair))
    arr=np.array([[int(a*d) for a,b in parts],[int(b*d) for a,b in parts]],dtype=np.int64).reshape(2,*X.shape)
    return arr,d

def contract(eq, *matrices):
    data=[pairmat(X) for X in matrices]
    denom=s.prod(d for _,d in data)
    # conservative integer overflow bound for every summand and full sum
    bound=20**4*s.prod(int(np.abs(a).max()) for a,d in data)
    assert bound<2**63
    out=s.S(0)
    for bits in product((0,1), repeat=len(data)):
        arr=[a[b] for (a,d),b in zip(data,bits)]
        val=int(np.einsum(eq,*arr,optimize=True,dtype=np.int64))
        out+=val*rt**sum(bits)
    return s.expand(out/denom)

# incoming middle, outgoing low. i=2, j=1; internal high s, middle u.
# For incoming middle, outgoing high: internal low s, middle u.
# reverse or crossed channels follow by exchanging labels/vertex indices.
M3=s.sqrt(18); M5=s.S(4)
for i,j,k in [(2,1,3),(2,3,1)]:
    SS=16*contract('fh,gk,fh,gk,fg,hk->',P[3],P[5],B[i],B[j],B[k],B[k])
    UU=16*contract('fh,gk,gk,fh,fg,hk->',P[3],P[5],B[i],B[j],B[2],B[2])
    SU=16*contract('fh,gk,fk,gh,fg,hk->',P[3],P[5],B[i],B[j],B[k],B[2])
    det=s.simplify(SS*UU-SU**2)
    assert SS>0 and UU>0 and det==s.Rational(12032,25)
    assert s.simplify(SU**2/(SS*UU))==s.Rational(49,96)
    print('channel',i,j,'exact Gram',SS,UU,SU,'det',det)
    # Cross-check direct orthonormal tensor construction, including interference sign.
    def basis(X):
        eigen,vec=np.linalg.eigh(np.array(X,float));return vec[:,eigen>.5]
    vb=[basis(X) for X in V]; hb={j:basis(X) for j,X in P.items()}; CF=[np.array(C,float)@x for x in vb]
    def vertex(h,i,j):return 2*np.einsum('fa,fi,fj->aij',hb[h],CF[i],CF[j])
    Ts=np.einsum('aim,bjm->abij',vertex(3,i,k),vertex(5,j,k))
    Tu=np.einsum('ajm,bim->abij',vertex(3,j,2),vertex(5,i,2))
    assert np.allclose([np.sum(Ts*Ts),np.sum(Tu*Tu),np.sum(Ts*Tu)],list(map(float,[SS,UU,SU])),rtol=1e-12,atol=1e-12)
    # threshold for incoming and outgoing: choose first common energy above both thresholds.
    mi=s.sqrt(lam[i]);mj=s.sqrt(lam[j]); sin=(M3+mi)**2
    threshold=float(M3+mi-M5-mj)
    print('mass excess',threshold)
    if threshold<=0:continue
    Ef=(sin+mj**2-M5**2)/(2*s.sqrt(sin)); pf=s.sqrt(Ef**2-mj**2)
    u=M3**2+mj**2-2*M3*Ef
    ds=sin-lam[k];du=u-lam[2]
    total=(SS/ds**2+UU/du**2+2*SU/(ds*du))/(4*int(s.trace(V[i])))
    sigma_v=pf*total/(16*s.pi*s.sqrt(sin)*M3*mi)
    print('threshold p_f, denominators, average squared amp, sigma*v per g²*k^4:',*[float(t) for t in [pf,ds,du,total,sigma_v]])
    assert ds>0 and abs(float(du))>1e-3 and total>0
    assert np.isclose(np.mean(np.sum((Ts/float(ds)+Tu/float(du))**2,axis=(1,3))),float(total),rtol=1e-12)
print('EXACT CONTRACTIONS AND INDEPENDENT TENSOR CHECKS PASSED')
    
# Both channels have the same invariant normalized tensor overlap.
assert s.simplify(SU**2/(SS*UU))==s.Rational(49,96)
assert det==s.Rational(12032,25)
print('Maximum squared overlap 49/96; minimum squared residual to one fixed diagram 47/96.')
print('Lower bound relative to incoherent sum:',float(1-s.sqrt(s.Rational(49,96))))
print('No complete multiplet-averaged cancellation for any nonzero complex pair of propagator coefficients.')
