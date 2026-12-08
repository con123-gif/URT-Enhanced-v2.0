"""
Hidden selector — native pair annihilation of the otherwise tree-stable history sector
2026-12-08T134351Z. Scoped exact certificate; no physical gate closure.

PROVENANCE AND REPRODUCTION
Original OCT28 docs/CATHEDRAL_MULTIPLATONIC_INTERACTING_FIELD_ACTION_2026-10-28.md
blob 05b1a061552207185794f1603b7dab247694d765. STATE.md blob
dd68baf057d534da9f1b36a4f01bb2ca747f2c00; relevant RESEARCH_STATE.md blob
91e1c96fdf5cc470174397d83fde377bc05685fd; AGENTS.md blob
a45bff80c17a9ffcfe344ffd61366806e726226d. Prior hidden selector 124303Z
and manager 130815Z (public report blob a4635d77167cb03166332770515e7486fd5426cc),
energy exchange 125549Z, control law 132514Z, source interactions 131933Z.
All seven requested Dec 8 packages materialized and relevant reports inspected.
Private backup includes actual script, raw stdout and source archive hashes.
Original action package SHA256 b39ef93c836ffe4c6ea34e6f18d64648c02bc806d87f17a6df5921c3dee74dac.
Prior hidden selector package SHA256 5c03c8f71574c4c7001d1fd9469f9eddf874d0bc563abcc1d30ffb85c131958b.
Run OPENBLAS_NUM_THREADS=1 python selector_pair_annihilation.py (Python 3, numpy, sympy).
The executable below reproduces the locally executed certificate; this header
adds the research notes and captured output. Independent review/CI pending.

PROOF
Conditional canonical real-time OCT28 continuation with free mass m_y=4 for
the y16 quartet. The independent face field is not a history particle.
Original P5 cubic vertex T(a,u,v)=2 sum_f a_f(Cu)_f(Cv)_f, after
stripping common cubic strength k and independent relative gain g.
No desired rail inserted. P5 couples low-high and middle-middle only.
Shell stiffnesses lambda_i=(5-sqrt5,6,5+sqrt5).
At incoming threshold sqrt(s)=8, E_out=4, p=sqrt(16-lambda_i).
Two exchange diagrams have t=u=lambda_i-16 and internal j opposite
triplet or middle. There is no y^2 x^2 contact in OCT28.
With B_j=C V_j C^T and * entrywise product, stripped pairing is
 A(a,b;u,v)=4[(a*Cu)^T B_j(b*Cv)+(a*Cv)^T B_j(b*Cu)]/
             (lambda_i-16-lambda_j).
Both diagrams add; all three final channels are exothermic.

Select independent rational columns of P5 and V_middle. For symmetrized
tensors (a tensor b + b tensor a)/2, form their actual Euclidean Gram
matrices D and R, then K=D^-1 A^T R^-1 A. Exact rational charpoly:
 (x-1/5)(x-1/36)^5(x-1/90)^4.
Trace 23/60. Thus the middle channel alone has minimum squared amplitude
1/90 for every normalized symmetric incoming polarization (times k^4 g^4).
Modular rank and orthonormal numeric checks independently confirm full
rank 10. Antisymmetric polarization with odd orbital partial wave is
outside this threshold proof. The isolated y16 remains tree-stable.

The threshold sigma*v formula with identical final-particle factor 1/2
is p * avg|M|^2/(32 pi sqrt(s) E1 E2), with 1/16 initial average for
independent polarization of distinct incoming momentum labels before
the threshold limit. In dilute nondegenerate cold gas with escaping
products, reaction count per volume/time n5^2 <sigma v>/2, so
dn5/dt=-<sigma v>n5^2. This density-dependent loss is not a closed CPTP
transfer on the one-history 8-space: vacuum/loss and inverse creation
terms are necessary. Escape and molecular chaos are extra premises.
No stationary odds, upward amplitude, or absolute interaction strength
derived. In a closed finite system the outgoing products may re-enter.
Combined with y18 single decay and collisional conversion in prior runs,
a microscopic bath must include number-changing processes. Next derive
energy-conserving self-consistent reservoir with inverse reactions,
and independently selected nonthermal replenishment. No fitted data.
Scope: free masses, threshold, weak tree coupling, no physical real-time
derivation, renormalization, NOV7/charged extension, nonperturbative
claim or full historical/CI rerun. No RH work or source edits.

ACTUAL EXECUTED OUTPUT
Native graph 12/30/20; exact hidden projectors and 64-history intertwiner PASS
outgoing 1 exchange 3 p 3.63814073085413 avg amplitude2 0.0111347499052008 sigma*v per k^4*g^4 3.14811175282906e-06 singular values [0.22561408 0.15953325 0.15953325 0.15953325 0.15953325 0.15953325]
outgoing 2 exchange 2 p 3.16227766016838 avg amplitude2 0.0239583333333333 sigma*v per k^4*g^4 5.88771503907878e-06 singular values [0.4472136  0.16666667 0.16666667 0.16666667 0.16666667 0.16666667
 0.10540926 0.10540926 0.10540926 0.10540926]
outgoing 3 exchange 1 p 2.96039389651111 avg amplitude2 0.0351163273714439 sigma*v per k^4*g^4 8.07883556281149e-06 singular values [0.40066418 0.28331236 0.28331236 0.28331236 0.28331236 0.28331236]
combined singular values [0.64143082 0.36536903 0.36536903 0.36536903 0.36536903 0.36536903
 0.10540926 0.10540926 0.10540926 0.10540926]
exact modular channel rank 1 6
exact modular channel rank 2 10
exact modular channel rank 3 6
exact full rank minor row indices [0, 1, 2, 3, 4, 5, 7, 8, 9, 10] mod 101
minor determinant mod 101 87
PASS: no symmetric y16-pair polarization dark to all three tree-level annihilation channels
exact middle-middle squared singular spectrum: (5*x - 1)*(36*x - 1)**5*(90*x - 1)**4/19835929036800000
exact middle-middle unpolarized mean squared amplitude: 23/960
exact minimum squared amplitude per normalized symmetric pair: 1/90 (stripped k^4*g^4)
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
import numpy as np
from itertools import combinations_with_replacement as cwr
def basis(X):
    e,u=np.linalg.eigh(np.array(X,float)); return u[:,e>.5]
hb=basis(P[5]); vb=[basis(X) for X in V]; cf=[np.array(C,float)@b for b in vb]
def symbasis(d):
    a=np.zeros((d,d,d*(d+1)//2))
    for k,(i,j) in enumerate(cwr(range(d),2)):
        a[i,j,k]=a[j,i,k]=1 if i==j else 1/np.sqrt(2)
    return a
S=symbasis(4); maps=[]
for i,j in [(1,3),(2,2),(3,1)]:
    T=2*np.einsum('fa,fi,fm->aim',hb,cf[i],cf[j])
    G=np.einsum('aim,bjm->abij',T,T); Aij=(G+G.transpose(0,1,3,2))/float(lam[i]-16-lam[j])
    Ared=np.einsum('abk,abij,ijl->lk',S,Aij,symbasis(cf[i].shape[1]))
    maps.append(Ared)
    p=np.sqrt(16-float(lam[i])); avg=np.sum(Aij**2)/16
    rate=p*avg/(32*np.pi*8*16)
    print('outgoing',i,'exchange',j,'p',format(p,'.15g'),'avg amplitude2',format(avg,'.15g'),'sigma*v per k^4*g^4',format(rate,'.15g'),'singular values',np.linalg.svd(Ared,compute_uv=False))
    assert np.allclose(Aij,Aij.transpose(1,0,2,3),atol=1e-12)
    assert np.isclose(np.sum(Ared**2),np.sum(Aij**2),rtol=1e-12)
full=np.vstack(maps); print('combined singular values',np.linalg.svd(full,compute_uv=False));assert np.linalg.matrix_rank(full)==10
prime=101; root=45; assert root*root%prime==5
def red(x):
    x=s.expand(s.radsimp(x)); a=x.coeff(rt,0); b=x.coeff(rt,1)
    assert a.is_Rational and b.is_Rational
    return (int(a.p)*pow(int(a.q),-1,prime)+root*int(b.p)*pow(int(b.q),-1,prime))%prime
def mod(X): return np.array([[red(x) for x in row] for row in X.tolist()],dtype=np.int64)
def piv(A):
    A=A.copy()%prime; row=0; cols=[]
    for col in range(A.shape[1]):
        ix=next((k for k in range(row,A.shape[0]) if A[k,col]),None)
        if ix is None:continue
        A[[row,ix]]=A[[ix,row]]; A[row]=A[row]*pow(int(A[row,col]),-1,prime)%prime
        for k in range(A.shape[0]):
            if k!=row:A[k]=(A[k]-A[k,col]*A[row])%prime
        cols.append(col);row+=1
        if row==A.shape[0]:break
    return cols
H=mod(P[5]); H=H[:,piv(H)]; assert H.shape==(20,4)
rows=[]
for i,j in [(1,3),(2,2),(3,1)]:
    U=mod(C*V[i]); U=U[:,piv(U)]; Bj=mod(B[j]); d=red(lam[i]-16-lam[j]); assert d
    R=[]
    for u,vv in cwr(range(U.shape[1]),2):
        row=[]
        for a,b in cwr(range(4),2):
            au=H[:,a]*U[:,u]%prime; av=H[:,a]*U[:,vv]%prime
            bu=H[:,b]*U[:,u]%prime; bv=H[:,b]*U[:,vv]%prime
            val=4*(int(au@Bj@bv)+int(av@Bj@bu))*pow(d,-1,prime)%prime
            row.append(val)
        R.append(row)
    R=np.array(R); rows.extend(R.tolist()); print('exact modular channel rank',i,len(piv(R)))
R=np.array(rows); rr=piv(R.T); assert len(rr)==10; print('exact full rank minor row indices',rr,'mod',prime)
det=int(s.Matrix(R[rr].tolist()).det())%prime; print('minor determinant mod 101',det);assert det
print('PASS: no symmetric y16-pair polarization dark to all three tree-level annihilation channels')
H0=P[5][:,list(P[5].rref()[1])]; X0=V[2][:,list(V[2].rref()[1])]; U0=C*X0
assert all(t.is_Rational for t in H0) and all(t.is_Rational for t in X0)
def gram(W):
    G=W.T*W; pairs=list(cwr(range(W.cols),2))
    return s.Matrix(len(pairs),len(pairs),lambda i,j:(G[pairs[i][0],pairs[j][0]]*G[pairs[i][1],pairs[j][1]]+G[pairs[i][0],pairs[j][1]]*G[pairs[i][1],pairs[j][0]])/2)
D0=gram(H0); R0=gram(X0); A0=s.zeros(15,10)
def mul(a,u):return s.matrix_multiply_elementwise(H0[:,a],U0[:,u])
for r,(u,vv) in enumerate(cwr(range(5),2)):
    for c,(a,b) in enumerate(cwr(range(4),2)):
        A0[r,c]=-(mul(a,u).dot(B[2]*mul(b,vv))+mul(a,vv).dot(B[2]*mul(b,u)))/4
K=D0.inv()*A0.T*R0.inv()*A0
assert K.shape==(10,10)
x=s.Symbol('x'); target=(x-s.Rational(1,5))*(x-s.Rational(1,36))**5*(x-s.Rational(1,90))**4
assert s.expand(K.charpoly(x).as_expr()-target)==0
assert s.trace(K)==s.Rational(23,60)
print('exact middle-middle squared singular spectrum:',s.factor(target))
print('exact middle-middle unpolarized mean squared amplitude:',s.trace(K)/16)
print('exact minimum squared amplitude per normalized symmetric pair: 1/90 (stripped k^4*g^4)')
