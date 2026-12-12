from itertools import product, combinations
import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
phi=(1+s.sqrt(5))/2
F=QQ.algebraic_field(s.sqrt(5)); cv=F.from_sympy
V=s.Matrix([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)])
A=s.zeros(12); anti=s.zeros(12)
for i,j in product(range(12),repeat=2):
    A[i,j]=int(s.expand(sum((V[i,k]-V[j,k])**2 for k in range(3)))==4)
    anti[i,j]=int(all(s.expand(V[i,k]+V[j,k])==0 for k in range(3)))
faces=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))]
C=s.zeros(20,12)
for i,f in enumerate(faces):
    for j in f:C[i,j]=1
P=s.eye(20)-C*(C.T*C).inv()*C.T
L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2))
P3=P*(5*s.eye(20)-L)/2; P5=P*(L-3*s.eye(20))/2
assert P3**2==P3 and P5**2==P5 and P3*P5==s.zeros(20)
Q=(3*s.eye(12)+anti)/4-s.ones(12)/12+s.sqrt(5)*(A-A*anti)/20
G=C*Q*C.T
# Fast exact matrix and vector operations over Q(sqrt(5)).
def dm(m):return DomainMatrix.from_Matrix(m).convert_to(F).to_dense()
def mat(x):return x.to_Matrix()
def had(a,b):return a.mul_elementwise(b)
p,p3,p5,g=map(dm,[P,P3,P5,G]);
odd=dm(C*V[:,0]); even=dm(C*s.Matrix([V[i,1]*V[i,2] for i in range(12)]))
q1=C*s.Matrix([V[i,0]**2-V[i,1]**2 for i in range(12)])
q2=C*s.Matrix([V[i,0]**2+V[i,1]**2-2*V[i,2]**2 for i in range(12)])
zero=dm(s.zeros(20,1))
# exact projector formula vs raw 8-dimensional span
raw=V.row_join(s.Matrix([[V[i,0]**2-V[i,1]**2,V[i,0]**2+V[i,1]**2-2*V[i,2]**2,V[i,0]*V[i,1],V[i,0]*V[i,2],V[i,1]*V[i,2]] for i in range(12)]))
r=dm(raw); assert dm(Q)==r*(r.transpose()*r).inv()*r.transpose()
def polys(u,v,ps):
    hdd=p*had(u,u); hdq=p*had(u,v)*F(2); hqq=p*had(v,v)
    a3=ps*(had(u,g*(had(u,hdq)+had(v,hdd)))+had(v,g*had(u,hdd)))
    a1=ps*(had(u,g*had(v,hqq))+had(v,g*(had(u,hqq)+had(v,hdq))))
    return ps*hdq,a3,a1
# Interpolate homogeneous cubic over exact rational points: u=a odd+b even.
for label,ps,c in [('P5',p5,(2+s.sqrt(5))/3),('P3',p3,s.sqrt(5)-s.Rational(8,3))]:
    v=dm(q1+c*q2)
    A0=polys(odd,v,ps); Ainf=polys(even,v,ps)
    Aplus=polys(odd+even,v,ps); Aminus=polys(odd-even,v,ps)
    assert A0[0]==Ainf[0]==zero
    assert A0[2]==Ainf[2]==zero
    # coefficients in a^3, a^2 b, a b^2, b^3
    aa=A0[1]; bb=Ainf[1]
    ab=(Aplus[1]-Aminus[1])*cv(s.Rational(1,2))-bb
    ba=(Aplus[1]+Aminus[1])*cv(s.Rational(1,2))-aa
    coeff=[aa,ab,ba,bb]
    for a,b in [(2,3),(-1,4),(5,-2)]:
        rr=polys(odd*F(a)+even*F(b),v,ps)
        assert rr[0]==rr[2]==zero
        assert rr[1]==sum((coef*F(a**(3-i)*b**i) for i,coef in enumerate(coeff)),zero)
    print(label,'null and DQ^3 zero; cubic coefficient ranks', [int(x!=zero) for x in coeff])
    for i,x in enumerate(coeff):
        print(' coefficient',i,'norm2',mat(x.transpose()*x)[0,0])
    for i,j in combinations(range(4),2):
        cross=mat(coeff[i].transpose()*coeff[j])[0,0]
        if cross:print(' cross',i,j,cross)
