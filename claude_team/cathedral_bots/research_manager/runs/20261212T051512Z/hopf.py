"""Exact 600-cell fibre spectra, five-coset relative bridge. Python numpy sympy."""
import itertools as it, numpy as np, sympy as sp
from functools import reduce
from sympy.polys.agca.extensions import MonogenicFiniteExtension
from sympy.polys.domains import QQ
Z=(0,0); ONE=(1,0); PHI=(0,1); INV=(-1,1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def sm(xs): return reduce(add,xs,Z)
def scale(a,s): return (a[0]*s,a[1]*s)
def dot(a,b): return sm(mul(x,y) for x,y in zip(a,b))
def conj(a): return (a[0],*map(neg,a[1:]))
def qm(a,b):
    w,x,y,z=a; t,u,v,s=b
    return tuple(sm(xs) for xs in [[mul(w,t),neg(mul(x,u)),neg(mul(y,v)),neg(mul(z,s))],[mul(w,u),mul(x,t),mul(y,s),neg(mul(z,v))],[mul(w,v),neg(mul(x,s)),mul(y,t),mul(z,u)],[mul(w,s),mul(x,v),neg(mul(y,u)),mul(z,t)]])
def half(a):
    assert all(t%2==0 for x in a for t in x)
    return tuple((x//2,y//2) for x,y in a)
def parity(p):return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
V=set()
for i in range(4):
    for s in [-1,1]: V.add(tuple(scale(ONE,2*s) if j==i else Z for j in range(4)))
for s in it.product([-1,1],repeat=4): V.add(tuple(scale(ONE,x) for x in s))
for p in it.permutations(range(4)):
    if parity(p): continue
    for s in it.product([-1,1],repeat=3):
        v=[Z,scale(ONE,s[0]),scale(PHI,s[1]),scale(INV,s[2])]
        V.add(tuple(v[j] for j in p))
V=sorted(V); assert len(V)==120 and all(dot(v,v)==(4,0) for v in V)
idx={v:i for i,v in enumerate(V)}
A=np.array([[dot(a,b)==scale(PHI,2) for b in V] for a in V],int); assert np.all(A.sum(1)==12)
g=next(v for v in V if v[0]==PHI)
R=np.array([idx[half(qm(v,g))] for v in V]); assert np.all(A[np.ix_(R,R)]==A)
fib=[];used=set()
for a in range(120):
    if a in used:continue
    seq=[a]
    while R[seq[-1]]!=a:seq.append(R[seq[-1]])
    assert len(seq)==10
    used.update(seq);fib.append(seq)
fib=np.array(fib); assert fib.shape==(12,10)
axis=(Z,*g[1:])
H=[qm(qm(V[i],axis),conj(V[i])) for i in range(120)]
assert len(set(H))==12 and all(len(set(H[i] for i in f))==1 for f in fib)
B=A[np.ix_(fib[:,0],fib.ravel())].reshape(12,12,10)
Q=B.sum(2);ico=Q//2-np.eye(12,dtype=int); assert np.all(Q==2*(ico+np.eye(12)))
assert all(min((b-a)%10,(a-b)%10)==1 for i,j in zip(*np.nonzero(ico)) for a,b in [np.flatnonzero(B[i,j])])
x,X=sp.symbols('x X'); cycl=sp.Poly(sp.cyclotomic_poly(10,x),x,domain=QQ)
K=MonogenicFiniteExtension(cycl); zz=K.generator; f=1+x**2-x**3
forms=[(X-12)*X**5*(X**2-4*X-16)**3,(X+2)**6*(X-3)**4*(X-6*f)**2,(X+3)**4*X**5*(X-4*f)**3,(X+2)**6*(X-3)**4*(X-6*(1-f))**2,(X+3)**4*X**5*(X-4*(1-f))**3,(X+2)**12]
phi=(1+np.sqrt(5))/2
base=np.array([[a+b*phi for a,b in H[seq[0]][1:]] for seq in fib]);base/=np.linalg.norm(base,axis=1)[:,None]
def character(k):
    z=np.exp(2j*np.pi*k/10);U=np.zeros((120,12),complex)
    for i,seq in enumerate(fib):U[seq,i]=z**np.arange(10)/np.sqrt(10)
    return U,B@(z**np.arange(10))
for k in range(10):
    U,C=character(k)
    assert np.linalg.norm(A@U-U@C)<1e-11
    mat=[[sum((zz**((k*j)%10) for j in np.flatnonzero(B[i,l]).tolist()),K.zero) for l in range(12)] for i in range(12)]
    P=mat;tr=[]
    for n in range(1,13):
        tr.append(sum((P[i][i] for i in range(12)),K.zero))
        if n<12:P=[[sum((P[i][t]*mat[t][j] for t in range(12)),K.zero) for j in range(12)] for i in range(12)]
    coeff=[K.one]
    for n in range(1,13):coeff.append(-sum((coeff[n-j]*tr[j-1] for j in range(1,n+1)),K.zero)/K.convert(n))
    cp=sum(K.to_sympy(c)*X**(12-j) for j,c in enumerate(coeff))
    assert sp.rem(sp.Poly(sp.expand(cp-forms[min(k,10-k)]),x),sp.Poly(sp.cyclotomic_poly(10,x),x)).is_zero
    ev=np.linalg.eigvalsh(C);counts=[]
    for v in ev:
        if counts and abs(v-counts[-1][0])<1e-8:counts[-1][1]+=1
        else:counts.append([float(v),1])
    mags=sorted({round(abs(C[i,j]),10) for i,j in zip(*np.nonzero(ico))})
    print(k,[(round(v,10),n) for v,n in counts],mags,'exact factor verified')
    if 1<=k<=4:
        phases=[]
        for i,j,l in it.combinations(range(12),3):
            if not(ico[i,j] and ico[j,l] and ico[l,i]):continue
            if np.linalg.det(base[[i,j,l]])<0:j,l=l,j
            phases.append(np.angle(C[i,j]*C[j,l]*C[l,i])/np.pi)
        assert len(phases)==20 and np.ptp(phases)<1e-10 and abs(abs(sum(phases))-2*k)<1e-10
        print('outward flux/pi',min(phases),max(phases),sum(phases))
# Five 24-cell cosets; exact integer count identity.
T=[i for i,v in enumerate(V) if all(b==0 for a,b in v)];assert len(T)==24
assert all(idx[half(qm(V[a],V[b]))] in T for a in T for b in T)
cosets=[];visited=set()
for i,v in enumerate(V):
    if i in visited:continue
    c=sorted(idx[half(qm(v,V[t]))] for t in T);assert len(set(c))==24
    cosets.append(c);visited.update(c)
assert len(cosets)==5
F=np.zeros((120,5),int)
for c,ids in enumerate(cosets):F[ids,c]=1
I5=np.eye(5,dtype=int);O5=np.ones((5,5),int)
assert np.array_equal(A@F,F@(3*(O5-I5)))
rp=np.arange(120)
for n in range(10):
    assert np.array_equal(F.T@F[rp],24*I5 if n%5==0 else 6*(O5-I5))
    rp=R[rp]
print('24-cell cosets quotient: five cells of 24, degree 3 to each other, relative adjacency -3')
print('relative C10 Fourier compression: P0=Podd=0; P2=P4=P6=P8 pullback = I_relative/4 (exact integer counts)')
_,_,vh=np.linalg.svd(np.ones((1,5)));E=F@vh[1:].T/np.sqrt(24)
j=next(v for v in V if v[0]==Z and dot(v,axis)==Z)
J=np.array([idx[half(qm(v,j))] for v in V]);assert np.all(A[np.ix_(J,J)]==A)
assert np.all(J[R]==np.argsort(R)[J]) and np.all(J[J]==R[R[R[R[R]]]])
for k in (2,4):
    U,C=character(k);W=2*U@(U.conj().T@E)
    assert np.linalg.norm(W.conj().T@W-np.eye(4))<1e-10 and np.linalg.norm(A@W+3*W)<1e-10
    print('coset->character',k,'isometry residual',np.linalg.norm(W.conj().T@W-np.eye(4)))
    for sign in (-1,1):
        Y=(W+sign*W[J])/np.sqrt(2)
        assert np.linalg.norm(Y[J]-sign*Y)<1e-10 and np.linalg.norm(Y.conj().T@Y-np.eye(4))<1e-10
        errors=[]
        for a in V:
            perm=np.array([idx[half(qm(a,v))] for v in V]);rotated=Y[perm];mat=Y.conj().T@rotated
            assert np.linalg.norm(rotated-Y@mat)<1e-10
            angle=abs(a[0][0]+a[0][1]*phi)/2
            expected=4 if abs(angle-1)<1e-9 else 0 if angle<1e-9 else 1 if abs(angle-.5)<1e-9 else -1
            errors.append(abs(np.trace(mat)-expected))
        assert max(errors)<1e-10
        print('k',k,'normalizer parity',sign,'A5 character error',max(errors))
