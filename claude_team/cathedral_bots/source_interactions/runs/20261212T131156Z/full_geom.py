import sympy as s
from itertools import product,combinations
from math import sqrt
import numpy as np
f=(1+s.sqrt(5))/2
vs=[[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],list(product([-1,1],repeat=3)),[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],list(product([-1,1],repeat=3))+[(0,a/f,b*f) for a,b in product([-1,1],repeat=2)]+[(a/f,b*f,0) for a,b in product([-1,1],repeat=2)]+[(a*f,0,b/f) for a,b in product([-1,1],repeat=2)],[(0,a,b*f) for a,b in product([-1,1],repeat=2)]+[(a,b*f,0) for a,b in product([-1,1],repeat=2)]+[(a*f,0,b) for a,b in product([-1,1],repeat=2)]]
G=s.zeros(2); M=s.zeros(2); A=[]; fullE=[]; fullK=[]; dip=[]
for v in vs:
    n=len(v); v=s.Matrix(v); rad=s.simplify(v[0,:].dot(v[0,:])); p=v/s.sqrt(rad)
    assert all(s.simplify(v[i,:].dot(v[i,:])-rad)==0 for i in range(n))
    x,y,z=[p[:,i] for i in range(3)]
    E=s.Matrix.hstack(x,s.sqrt(2)*s.matrix_multiply_elementwise(y,z)); G+=E.T*E
    ds={(i,j):s.simplify((v[i,:]-v[j,:]).dot(v[i,:]-v[j,:])) for i,j in combinations(range(n),2)}
    mn=min(ds.values(),key=lambda a:float(a)); edge=[(i,j) for (i,j),d in ds.items() if s.simplify(d-mn)==0]
    L=s.zeros(n)
    for i,j in edge:L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
    M+=E.T*L*E
    a=s.simplify(s.sqrt(s.Rational(3,n))*x.T*E); A.append(a)
    assert all(s.simplify(t)==0 for t in s.ones(1,n)*E)
    print('solid',n,len(edge),'G',s.simplify(E.T*E),'M',s.simplify(E.T*L*E),'dip',a,flush=True)
    P=np.array(p.evalf(),float); X,Y,Z=P.T
    fullE.append(np.column_stack([X,Y,Z,(X*X-Y*Y)/sqrt(2),(X*X+Y*Y-2*Z*Z)/sqrt(6),sqrt(2)*X*Y,sqrt(2)*X*Z,sqrt(2)*Y*Z])); fullK.append(np.array(L,float)); dip.append(P*sqrt(3/n))
A=s.Matrix.vstack(*A); G=s.simplify(G); M=s.simplify(M+A.T*(5*s.eye(5)-s.ones(5))*A)
print('G=',G,'M=',M,flush=True)
u=s.sqrt(G.det()); R=G+u*s.eye(2); adj=R.adjugate(); num=s.expand((adj*M*adj)[0,1]); print('whitened cross numerator',s.simplify(num),'value',num.evalf(30),flush=True)
from fractions import Fraction
from math import isqrt
N=10**40
def interval(e):
    e=s.sympify(e)
    if e.is_Rational:return Fraction(int(e.p),int(e.q)),Fraction(int(e.p),int(e.q))
    if e.is_Add:
        a=[interval(k) for k in e.args];return sum(x[0] for x in a),sum(x[1] for x in a)
    if e.is_Mul:
        a,b=Fraction(1),Fraction(1)
        for k in e.args:
            c,d=interval(k); t=[a*c,a*d,b*c,b*d];a,b=min(t),max(t)
        return a,b
    if e.is_Pow:
        a,b=interval(e.base); k=e.exp
        if k==s.Rational(1,2):
            assert a>=0
            lo=isqrt((a*N*N).numerator//(a*N*N).denominator); hi=isqrt((b*N*N).numerator//(b*N*N).denominator)+1
            return Fraction(lo,N),Fraction(hi,N)
        if k.is_Integer:
            if k<0:
                assert a*b>0;a,b=1/b,1/a;k=-k
            k=int(k); t=[a**k,b**k];return (Fraction(0) if a<=0<=b and k%2==0 else min(t)),max(t)
    raise ValueError(e)
lo,hi=interval(num); assert hi<0 or lo>0; print('numerator rational bounds',lo,hi,flush=True)
from scipy.linalg import block_diag
E=np.vstack(fullE); U=block_diag(*dip); K=block_diag(*fullK)+U@np.kron(5*np.eye(5)-np.ones((5,5)),np.eye(3))@U.T
H=block_diag(*[np.ones((len(v),1))/sqrt(len(v)) for v in vs]);K+=H@(5*np.eye(5)-np.ones((5,5)))@H.T
w,V=np.linalg.eigh(E.T@E); W=E@((V/np.sqrt(w))@V.T); J=W.T@K@W
print('cross block',J[:3,3:]); print('cross singular values',np.linalg.svd(J[:3,3:],compute_uv=False)); print('pair x-yz',J[0,7],flush=True)
ex=(s.trace(G)+2*u)*num/R.det()**2; assert abs(float(ex)-J[0,7])<1e-12
print('exact pair cross',ex.evalf(30),flush=True)
t=s.symbols('t'); ds=[t+9,t+7,t+9,t+8-s.sqrt(5),t+10-s.sqrt(5)]; p=s.prod(ds); pe=[s.prod(ds[:i]+ds[i+1:]) for i in range(5)]; den=s.expand(p-sum(pe))
adjD=s.zeros(5)
for i in range(5):
    for j in range(5):
        if i!=j: adjD[i,j]=s.prod([ds[k] for k in range(5) if k not in (i,j)])
    adjD[i,i]=pe[i]-sum(adjD[i,j] for j in range(5) if j!=i)
assert s.simplify((s.diag(*ds)-s.ones(5))*adjD-den*s.eye(5))==s.zeros(5)
qden=(t+4)*(t+2)*(t+6); qnum=s.Rational(16,9)*(t+2)*(t+6)+s.Rational(8,3)*(t+4)*(t+6)+s.Rational(8,5)*(t+4)*(t+2)
Mnum=qden*A.T*adjD*A+s.diag(0,den*qnum)
cp=s.Poly(s.expand((adj*Mnum*adj)[0,1]),t); coeffs=cp.all_coeffs(); print('resolvent cross numerator degree',cp.degree(),flush=True)
for c in coeffs:
    c=s.simplify(c); lo,hi=interval(c); print('coefficient interval',float(lo),float(hi), 'exact zero',c==0,flush=True)
assert all(interval(s.simplify(c))[0]>0 for c in coeffs)
for z in [0,1,10,100]:
    val=(s.trace(G)+2*u)*cp.eval(z)/(R.det()**2*den.subs(t,z)*qden.subs(t,z)); val=float(val)
    if z==0: j=W.T@np.linalg.pinv(K)@W
    else:j=W.T@np.linalg.solve(K+z*np.eye(50),W)
    assert abs(j[0,7]-val)<1e-12
    reduced=np.linalg.inv(j); print('shift',z,'cross resolvent',val,'Schur cross',reduced[0,7], 'effective eig min',np.linalg.eigvalsh(reduced).min(),flush=True)
D=s.diag(4,2,4,3-s.sqrt(5),5-s.sqrt(5))+5*s.eye(5)-s.ones(5)
poly=s.factor(D.charpoly(t).as_expr(),extension=s.sqrt(5));print('dipole block charpoly',poly,flush=True)
print('dipole eigenvalues',np.linalg.eigvalsh(np.array(D,float)),flush=True)
assert all(s.simplify(poly.subs(t,k))!=0 for k in [2,4,6])
wit=s.Matrix.hstack(A[:,0],D*A[:,0],D**2*A[:,0],D**3*A[:,0],A[:,1]); det=s.simplify(wit.det()); lo,hi=interval(det); assert lo>0 or hi<0;print('dipole controllability witness',float(lo),float(hi),flush=True)
for v,E0,K0,U0 in zip(vs,fullE,fullK,dip):
    Q0=E0[:,3:]-U0@(U0.T@E0[:,3:]); r=np.linalg.matrix_rank(Q0,tol=1e-10)
    vals=[]
    for i in range(5):
        q=Q0[:,i];norm=np.linalg.norm(q)
        if norm>1e-10:
            e=float(q@K0@q/norm**2); assert np.linalg.norm(K0@q-e*q)<1e-10;vals.append(round(e,10))
        else: vals.append(None)
    print('quadrupole residual',len(v),r,vals,flush=True)
kw,ku=np.linalg.eigh(K); j=0; ranks=[]
while j<len(kw):
    k=j+1
    while k<len(kw) and abs(kw[k]-kw[j])<1e-9:k+=1
    ranks.append((round(float(kw[j]),10),k-j,int(np.linalg.matrix_rank(ku[:,j:k].T@W,tol=1e-9))))
    j=k
print('full vertex eigenvalue multiplicity active rank',ranks,'total active cyclic',sum(x[2] for x in ranks),flush=True)
assert sum(x[2] for x in ranks)==28
for v,ld,lq in zip(vs,[4,2,4,3-s.sqrt(5),5-s.sqrt(5)],[0,4,6,2,6]):
    V0=s.Matrix(v); n=len(v); ds0={(i,j):s.simplify((V0[i,:]-V0[j,:]).dot(V0[i,:]-V0[j,:])) for i,j in combinations(range(n),2)}; mn=min(ds0.values(),key=float)
    L0=s.zeros(n)
    for (i,j),d in ds0.items():
        if s.simplify(d-mn)==0:L0[i,i]+=1;L0[j,j]+=1;L0[i,j]-=1;L0[j,i]-=1
    x,y,z=[V0[:,i] for i in range(3)]; mul=s.matrix_multiply_elementwise
    Q0=s.Matrix.hstack(mul(x,x)-mul(y,y),mul(x,x)+mul(y,y)-2*mul(z,z),mul(x,y),mul(x,z),mul(y,z))
    Qr=s.simplify(Q0-V0*(V0.T*V0).inv()*V0.T*Q0)
    assert s.simplify(L0*V0-ld*V0)==s.zeros(n,3)
    assert s.simplify(L0*Qr-lq*Qr)==s.zeros(n,5)
    print('exact residual rank',n,Qr.rank(),flush=True)
