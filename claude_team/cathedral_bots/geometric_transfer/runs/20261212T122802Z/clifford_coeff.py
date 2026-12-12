# Independent exact reproduction of manager's native pentagon/pentagram coefficient matrices.
import sympy as s
from itertools import product,combinations
q=s.sqrt(5);phi=(1+q)/2
v=[s.Matrix(x) for x in ([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])]
A=s.zeros(12)
for i,j in combinations(range(12),2):A[i,j]=A[j,i]=int(s.expand((v[i]-v[j]).dot(v[i]-v[j]))==4)
faces=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))]
C=s.Matrix([[int(i in f) for i in range(12)] for f in faces]);AF=s.Matrix([[int(len(set(f)&set(g))==2) for g in faces] for f in faces]);Ph=s.eye(20)-C*(C.T*C).inv()*C.T;P=Ph*(2*s.eye(20)+AF)/2;Q=Ph-P
fc=[sum((v[i] for i in f),s.zeros(3,1)) for f in faces];O=[[s.zeros(20) for _ in range(12)] for _ in range(2)]
for k in range(12):
    for i,j in combinations([i for i,f in enumerate(faces) if k in f],2):
        fam=0 if AF[i,j] else 1;sgn=s.sign(s.expand(v[k].dot(fc[i].cross(fc[j]))));assert sgn in (-1,1);O[fam][k][i,j]=sgn;O[fam][k][j,i]=-sgn
W=sum(O[1],s.zeros(20));assert W*W==-15*Ph and W*P==Q*W
U0=s.Matrix.hstack(*P.columnspace());assert U0.cols==4;L=(U0.T*U0).inv()*U0.T
As=[[L*P*o*P*U0 for o in arr] for arr in O];Bs=[[L*P*W.T*o*W*P*U0/15 for o in arr] for arr in O]
inv=s.Matrix([[int(all(s.expand(t)==0 for t in (a+b))) for b in v] for a in v]);V=(s.eye(12)-inv)/2
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def scale(x,a,b=0):return (a*x[0]+5*b*x[1],a*x[1]+b*x[0])
def mul(x,y):return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def eq(x,y):return x[0]==y[0] and x[1]==y[1]
def lin(m,u):return sum((m[i]*u[i] for i in range(12)),s.zeros(4))
trip=[]
for sign in [1,-1]:
    z0=V/2;z1=sign*A*V/10
    rows=[]
    for k in range(12):
        u=(z0[:,k],z1[:,k]);a=(lin(As[0],u[0]),lin(As[0],u[1]));b=(lin(Bs[0],u[0]),lin(Bs[0],u[1]));c=(lin(As[1],u[0]),lin(As[1],u[1]));d=(lin(Bs[1],u[0]),lin(Bs[1],u[1]))
        assert eq(b,scale(a,0,-s.Rational(sign,3)))
        assert eq(c,scale(a,s.Rational(3,4),s.Rational(sign,4)))
        assert eq(d,scale(a,s.Rational(5,12),s.Rational(7*sign,12)))
        rows.append(a)
    _,ids=(z0+q*z1).applyfunc(s.expand).rref(iszerofunc=lambda x:s.simplify(x)==0);assert len(ids)==3
    trip.append([rows[k] for k in ids]);print('triplet',sign,'exact all 12 columns coefficient identities PASS; independent columns',ids)
for arr in trip:
    for a in arr:
        for b in arr:
            c=add(mul(a,b),mul(b,a));assert c[0]==s.trace(c[0])*s.eye(4)/4 and c[1]==s.trace(c[1])*s.eye(4)/4
for a in trip[0]:
    for b in trip[1]:assert eq(mul(a,b),mul(b,a))
print('exact native quaternion anticommutators and 9 cross commutators PASS')
