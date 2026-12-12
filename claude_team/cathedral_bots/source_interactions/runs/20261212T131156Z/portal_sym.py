import sympy as s
from sympy.polys.matrices import DomainMatrix
from itertools import product, combinations, combinations_with_replacement
f=(1+s.sqrt(5))/2
K=s.QQ.algebraic_field(s.sqrt(5))
def dm(A): return DomainMatrix.from_Matrix(A).convert_to(K)
def clean(A): return dm(A).to_Matrix()
V=s.Matrix([(0,a,b*f) for a,b in product([-1,1],repeat=2)]+[(a,b*f,0) for a,b in product([-1,1],repeat=2)]+[(a*f,0,b) for a,b in product([-1,1],repeat=2)])
edges=[(i,j) for i,j in combinations(range(12),2) if s.expand((V[i,:]-V[j,:]).dot(V[i,:]-V[j,:]))==4]
faces=[F for F in combinations(range(12),3) if all(e in edges for e in combinations(F,2))]
C=s.Matrix([[int(i in F) for i in range(12)] for F in faces]); assert len(faces)==20
L=3*s.eye(20)-s.Matrix([[int(len(set(a)&set(b))==2) for b in faces] for a in faces])
P=s.eye(20)-C*(C.T*C).inv()*C.T; P3=P*(5*s.eye(20)-L)/2; P5=P-P3
pairs=[(i,j) for i,j in combinations(range(12),2) if V[i,:]+V[j,:]==s.zeros(1,3)]; assert len(pairs)==6
R=s.Matrix([[int(i in pair) for pair in pairs] for i in range(12)])
D=V.row_join(R[:,:5]-R[:,5]*s.ones(1,5)); assert dm(D).rank()==8
B=s.Matrix.hstack(*P3.columnspace(),*P5.columnspace()); G=clean(D.T*D); H=B.T*B
F=clean(C*D); O=H.inv()*B.T*P
mon=list(combinations_with_replacement(range(8),2))
b={(i,j):clean(O*s.Matrix([F[k,i]*F[k,j] for k in range(20)])) for i,j in mon}
def get(i,j):return b[min(i,j),max(i,j)]
Q=s.Matrix.hstack(*[b[t] for t in mon]); assert dm(Q).rank()==8
print('geometry',len(edges),len(faces),'portal rank',dm(Q).rank(),'G,H determinants',s.factor(G.det()),H.det(),flush=True)
print('sector ranks for dd,dq,qq',[(dm(Q[:4,idx]).rank(),dm(Q[4:,idx]).rank()) for idx in [[k for k,(i,j) in enumerate(mon) if j<3],[k for k,(i,j) in enumerate(mon) if i<3<=j],[k for k,(i,j) in enumerate(mon) if i>=3]]],flush=True)
def xc(X):
    return s.Matrix.vstack(*[sum((get(k,j)*X[k,i]+get(i,k)*X[k,j] for k in range(8)),s.zeros(8,1)) for i,j in mon])
def yc(Y):return s.Matrix.vstack(*[Y*b[t] for t in mon])
def e(i,j):
    a=s.zeros(8); a[i,j]=1; return a
U=DomainMatrix.hstack(*[dm(xc(e(i,j))) for i in range(8) for j in range(8)])
T=DomainMatrix.hstack(*[dm(yc(e(i,j))) for i in range(8) for j in range(8)])
A=DomainMatrix.hstack(U,-T); print('GL portal stabilizer rank/nullity',A.rank(),128-A.rank(),flush=True)
assert A.rank()==126 and U.rank()==64
def skewbasis(metric): return [clean(metric.inv()*(e(i,j)-e(j,i))) for i,j in combinations(range(8),2)]
def cols(basis):return dm(s.Matrix.hstack(*[s.Matrix(64,1,list(a)) for a in basis]))
Xs=skewbasis(G); Ys=skewbasis(H); SX=cols(Xs); SY=cols(Ys)
US=U*SX; TS=T*SY; As=DomainMatrix.hstack(US,-TS)
print('orthogonal stabilizer rank/nullity',As.rank(),56-As.rank(), 'input fixed target rank/nullity',US.rank(),28-US.rank(),flush=True)
Yblock=[a for a in Ys if a[:4,4:]==s.zeros(4) and a[4:,:4]==s.zeros(4)]
AT=DomainMatrix.hstack(US,-T*cols(Yblock)); print('energy-preserving orthogonal nullity',28+len(Yblock)-AT.rank(),flush=True)
AL=DomainMatrix.hstack(U,-TS); print('GL input, orthogonal target nullity',92-AL.rank(),'GL input with fixed target nullity',64-U.rank(),flush=True)
ns=A.nullspace().to_Matrix(); print('full GL nullspace rows',ns.rows,flush=True)
for row in range(ns.rows):
    vv=ns[row,:]; pivot=next(x for x in vv if x!=0); xx=clean(s.Matrix(8,8,list(vv[:,:64]))/pivot); yy=clean(s.Matrix(8,8,list(vv[:,64:]))/pivot)
    print('GL basis',row,'X',xx,'Y',yy,flush=True)
def symbasis(metric):return [clean(metric.inv()*(e(i,j)+e(j,i))) for i,j in mon]
AX=cols(symbasis(G)); AY=cols(symbasis(H)); AI=DomainMatrix.hstack(U*AX,-T*AY)
print('imaginary Hermitian unitary stabilizer rank/nullity',AI.rank(),72-AI.rank(),flush=True)
for a,beta in [(1,0),(0,1)]:
    X=s.diag(*([a]*3+[beta]*5)); Y=s.diag(*([a+beta]*4+[2*beta]*4))
    assert dm(xc(X)-yc(Y)).is_zero_matrix
    assert clean(G*X-X.T*G)==s.zeros(8)
    assert H*Y-Y.T*H==s.zeros(8)
print('explicit compact basis: X=diag(a I3,b I5); Y=diag((a+b)I4,2b I4)',flush=True)
