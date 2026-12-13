"""Exact replay core for M1 20261213T125300Z. Python3 SymPy NumPy mpmath."""
import sympy as s
from itertools import product,combinations,permutations
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ
rt=s.sqrt(5); phi=(1+rt)/2; om=(-1+s.sqrt(3)*s.I)/2
v=[s.Matrix(t) for a,b in product((-1,1),repeat=2) for t in [(0,a,b*phi),(b*phi,0,a),(a,b*phi,0)]]
F=[f for f in combinations(range(12),3) if all(s.expand((v[i]-v[j]).dot(v[i]-v[j]))==4 for i,j in combinations(f,2))]
C=s.Matrix([[int(i in f) for i in range(12)] for f in F])
A=(C*C.T).applyfunc(lambda x:int(x==2)); P=s.eye(20)-C*(C.T*C).inv()*C.T
P3=P*(2*s.eye(20)+A)/2; P5=-P*A/2
D=s.Matrix.vstack(*(x.T for x in v)); Dc=D.subs(rt,-rt)
Q=s.Matrix([[x[1]*x[2],x[2]*x[0],x[0]*x[1]] for x in v])
pairs=[(i,v.index(-v[i])) for i in range(12) if i<v.index(-v[i])]
E=s.zeros(12,6)
for k,(i,j) in enumerate(pairs): E[i,k]=E[j,k]=1
simp=lambda X:X.applyfunc(s.expand)
def square(x):return x.applyfunc(lambda a:s.expand(a*a))
def independent_polys(h,syms,field=None):
    pp=[s.Poly(x,*syms) for x in h]; mons=sorted(set(m for p in pp for m in p.monoms()))
    M=s.Matrix([[p.coeff_monomial(m) for m in mons] for p in pp])
    piv=M.T.rref()[1] if field is None else DomainMatrix.from_Matrix(M.T).convert_to(field).rref()[1]
    return [pp[i].as_expr() for i in piv]
q=s.symbols('a b c d e'); z=s.Matrix([*q,-sum(q)])
eq=independent_polys(P5*square(C*E*z),q);assert len(eq)==4
G=s.groebner([p.subs(q[0],1) for p in eq],*q[1:],order='grevlex');assert G.is_zero_dimensional
lms=[p.LM(order=G.order).exponents for p in G.polys]
powers=[min(m[i] for m in lms if m[i] and sum(m)==m[i]) for i in range(4)]
standard=[m for m in product(*(range(n) for n in powers)) if not any(all(a>=b for a,b in zip(m,n)) for n in lms)]
assert len(standard)==16
for i in range(1,5):
    sub={q[j]:0 for j in range(i)};sub[q[i]]=1
    pp=[p.subs(sub) for p in eq]
    if i<4:assert list(s.groebner(pp,*q[i+1:]))==[1]
    else:assert any(pp)
K=QQ.algebraic_field(rt,s.sqrt(3)*s.I)
def dm(x):return DomainMatrix.from_Matrix(x).convert_to(K).to_dense()
P3d,P5d,CED,CD=map(dm,[P3,P5,C*E,C*D])
def lift(seq):return DomainMatrix([[x] for x in seq],(len(seq),1),K)
roots=[K.one,K.from_sympy(om),K.from_sympy(om)**2]
def sqcol(x):return DomainMatrix([[a[0]**2] for a in x.to_list()],(x.shape[0],1),K)
def dark(w):return (P5d*sqcol(CED*w)).is_zero_matrix
real=[lift([K(5) if j==i else K(-1) for j in range(6)]) for i in range(6)]
cyclic=[]
for seq in sorted(set(permutations([0,0,1,1,2,2]))):
    if seq[0]!=0:continue
    w=lift([roots[j] for j in seq])
    if dark(w):cyclic.append((seq,w))
assert len(cyclic)==10
print('quadrupole affine quotient dimension',len(standard),'complex exponents',[x[0] for x in cyclic])
for i,w in enumerate(real+[x[1] for x in cyclic]):
    assert dark(w)
    face=(CED*w).to_list()
    X=P3d*DomainMatrix([[a[0]*b for b in row] for a,row in zip(face,CD.to_list())],CD.shape,K)
    rank=X.rank();print('mixed rank',i,rank)
    if i<6:assert rank==2 and (X*dm(v[pairs[i][0]])).is_zero_matrix
    else:assert rank==3
print('PASS dark locus')
# Native generation source: use transpose U for polynomial identities.
Kg=C.T*P3.multiply_elementwise(P5)*C
for V in [D,Dc]:
    ev=s.simplify((Kg*V)[0,1]/V[0,1]);assert (Kg*V-ev*V).applyfunc(s.simplify)==s.zeros(12,3)
    print('K eigenvalue',ev)
assert simp(D.T*D)==s.eye(3)*(10+2*rt)
assert simp(Dc.T*Dc)==s.eye(3)*(10-2*rt)
assert simp(D.T*Dc)==s.zeros(3)
def gen(x):return simp(D.T*s.diag(*(C.T*square(C*x)))*Dc/(4*rt))
a,b,c=s.symbols('a b c',real=True); xyz=s.Matrix([a,b,c]); Fd=C*D*xyz; U=gen(D*xyz)
assert simp(P3*square(Fd))==s.zeros(20,1) and simp(P5*square(Fd))==s.zeros(20,1)
h=simp(P3*Fd.applyfunc(lambda x:s.expand(x**3))); det=s.expand(U.det())
assert s.expand(det-3*rt*h.dot(h)/40)==0
eq=independent_polys(h,(a,b,c),QQ.algebraic_field(rt));assert len(eq)==4
for i,z in enumerate([a,b,c]):
    sub={x:0 for x in [a,b,c][:i]};sub[z]=1;rem=[a,b,c][i+1:];pp=[s.expand(x.subs(sub)) for x in eq]
    if rem:print('dipole chart',z,[s.factor(p,extension=rt) for p in s.groebner(pp,*rem,extension=rt)])
    else:assert any(pp)
H=simp(U.T*U);T=s.expand(s.trace(H));E2=s.expand((T*T-s.trace(H*H))/2);L=18+42*rt/5
N=a*a+b*b+c*c
assert s.expand(T-L**2*N**2/4)==0 and s.expand(E2-L*N*det)==0
print('PASS reciprocal singular law on real full-rank dipoles')
Uc=U.subs({a:1,b:s.I/phi**2,c:0}).applyfunc(s.simplify)
assert s.simplify(Uc.det())==0 and Uc.rank()==2
print('complex rank2 squared singular polynomial',s.factor((Uc.conjugate().T*Uc).applyfunc(s.simplify).charpoly().as_expr(),extension=rt))
u,w=s.symbols('u w',real=True)
ax=E*s.Matrix([5,-1,-1,-1,-1,-1]);nd=D*v[pairs[0][0]]
Ua=gen(u*nd+w*ax);assert not any(w in x.free_symbols for x in Ua)
assert Ua.rank()==1
print('axial rank1 Frobenius square',s.factor(s.expand(s.trace(Ua.T*Ua)),extension=rt))
print('axial right residue',(Ua.T*Ua).applyfunc(lambda x:s.simplify(x/s.trace(Ua.T*Ua))))
print('axial left residue',(Ua*Ua.T).applyfunc(lambda x:s.simplify(x/s.trace(Ua.T*Ua))))
# Low triplet Gram
d=C*D*xyz;qv=C*Q*xyz
h3=simp(2*P3*simp(d.multiply_elementwise(qv)));h5=simp(P5*square(qv))
mon=[a*a,b*b,c*c,a*b,b*c,c*a]
for label,h,norm,A0,B0 in [('P3',h3,s.expand((D.T*D)[0,0]*(Q.T*Q)[0,0]),2+4*rt/5,18/s.Integer(5)+36*rt/25),('P5',h5,s.expand((Q.T*Q)[0,0]**2),s.Rational(2,15),s.Rational(2,3))]:
    Bm=s.Matrix([[s.Poly(y,a,b,c).coeff_monomial(m) for m in mon] for y in h]);G=(Bm.T*Bm/norm).applyfunc(s.simplify)
    assert G==s.diag(s.ones(3)*A0,s.eye(3)*B0)
    print(label,'Hermitian monomial Gram',G,'A-B/4',s.simplify(A0-B0/4))
# Exact Q161 source tensors
cent=[sum((v[k] for k in f),s.zeros(3,1)) for f in F]
W=s.Matrix(20,20,lambda i,j:s.sign(s.expand(sum(v[k].dot(cent[i].cross(cent[j])) for k in set(F[i])&set(F[j])))))
assert W*W==-15*P
O=[]
for i,j,k in F:
    if s.expand(s.det(s.Matrix.hstack(v[i],v[j],v[k])))<0:j,k=k,j
    X=s.zeros(12)
    for aa,bb in [(i,j),(j,k),(k,i)]:X[aa,bb]=1;X[bb,aa]=-1
    O.append(X)
def Tmap(h):return simp(Dc.T*sum((a*o for a,o in zip(h,O)),s.zeros(12))*D/(4*rt))
for name,x in [('axis',u*D[:,0]+w*Q[:,0]),('circle',u*(D[:,0]+s.I*D[:,1])+w*(Q[:,0]+s.I*Q[:,1]))]:
    f=square(C*x);S=gen(x).T;T3=Tmap(P3*f);T5=Tmap(W*P5*f)/s.sqrt(15)
    for lab,M in [('S',S),('T3',T3),('T5',T5)]:print(name,lab,M.applyfunc(s.simplify))
    if name=='axis':
        assert S==s.diag(*S.diagonal()) and T3==s.eye(3)*T3[0,0] and T5==s.eye(3)*T5[0,0]
    else:assert all(M[i,2]==M[2,i]==0 for M in [S,T3,T5] for i in [0,1])
# Interval evaluation of all-five static raw Schur block (prior exact dynamic formula).
from mpmath import iv
iv.dps=50
r=lambda a,b=1:iv.mpf(a)/b
sqrt=iv.sqrt
x=sqrt(5);lam=[4,2,4,3-x,5-x];v=[r(1)/(5+a) for a in lam]
d=[sqrt(r(n,3)) for n in [4,8,6,20,12]];a=sqrt(r(8,9));z=1-sum(v)
Di=iv.matrix([[v[i]*(i==j)+v[i]*v[j]/z for j in range(5)] for i in range(5)])
d=iv.matrix(d);e0=iv.matrix([1,0,0,0,0])
A00=(d.T*Di*d)[0];A01=a*(d.T*Di*e0)[0];A11=a*a*Di[0,0]+r(16,36)+r(8,6)+r(8,30)
A=iv.matrix([[A00,A01],[A01,A11]]);B=iv.matrix([[r(50,3),4*sqrt(6)/9],[4*sqrt(6)/9,r(104,15)]])
def inv2(A):
    det=A[0,0]*A[1,1]-A[0,1]*A[1,0];assert det>0
    return iv.matrix([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]])/det
sd=sqrt(B[0,0]*B[1,1]-B[0,1]*B[1,0]);R=(B+sd*iv.eye(2))/sqrt(B[0,0]+B[1,1]+2*sd)
M=R*inv2(A)*R;mq=r(94,15)/(r(18,30)+r(8,6))
assert M[0,1]<0 and M[1,1]>M[0,0] and mq>M[1,1]
assert mq-M[0,0]>0 and (mq-M[0,0])*(mq-M[1,1])-M[0,1]*M[1,0]>0
print('M',M,'diagonal Q',mq)
low=(M[0,0]+M[1,1]-sqrt((M[0,0]-M[1,1])**2+4*M[0,1]**2))/2
tan=-M[0,1]/(M[1,1]-low)
print('tan',tan,'critical c5/c3',(33+66*sqrt(5)/5)/tan**2)
print('PASS all exact core checks')
