import sympy as s,itertools as it,math
from sympy.polys.domains import QQ
from functools import lru_cache
import numpy as np
r=s.sqrt(5);phi=(1+r)/2;F=QQ.algebraic_field(r)
pts=[s.Matrix(x) for x in [(0,a,b*phi) for a,b in it.product([-1,1],repeat=2)]+[(a,b*phi,0) for a,b in it.product([-1,1],repeat=2)]+[(a*phi,0,b) for a,b in it.product([-1,1],repeat=2)]]
E={(i,j) for i,j in it.combinations(range(12),2) if s.simplify((pts[i]-pts[j]).dot(pts[i]-pts[j])-4)==0}
faces=[f for f in it.combinations(range(12),3) if all(e in E for e in it.combinations(f,2))]
C=s.Matrix([[int(v in f) for v in range(12)] for f in faces]);L=3*s.eye(20)-s.Matrix([[int(len(set(f)&set(g))==2) for g in faces]for f in faces]);P=s.eye(20)-C*(C.T*C).inv()*C.T;P5=P*(L-3*s.eye(20))/2;P3=P-P5
atoms=[a for e in sorted(E) for a in [e,e[::-1]]];R=s.Matrix([[s.Rational(1,6)*int(a in f and b in f) for a,b in atoms]for f in faces]);V=s.Matrix([list(2*pts[a]+pts[b]) for a,b in atoms]);assert len(atoms)==60

def conv(M):return [[F.from_sympy(t) for t in row] for row in M.tolist()]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F.zero)
def mv(M,v):return [dot(row,v) for row in M]
def fmt(a):return str(F.to_sympy(a))+' = '+str(float(F.to_sympy(a)))
V=conv(V);n2=dot(V[0],V[0]);assert all(dot(v,v)==n2 for v in V)
T=[[dot(v,w)/n2 for w in V]for v in V]
@lru_cache(None)
def leg(l,t):
    if l==0:return F.one
    if l==1:return t
    return ((2*l-1)*t*leg(l-1,t)-(l-1)*leg(l-2,t))/l
for name,p,g,ells in [('P3',P3,s.Rational(1,6),(3,7)),('P5',P5,s.Rational(1,18),(4,6))]:
    assert p*R*R.T==g*p and p[0,0]==s.Rational(1,5)
    v=[F.from_sympy(a) for a in R.T*p[:,0]];norm=dot(v,v);assert norm==F.from_sympy(g/5)
    Ms=[[[leg(l,t) for t in row]for row in T]for l in ells]
    w,z=[mv(M,v) for M in Ms];A,B,D=dot(w,w),dot(w,z),dot(z,z);e,f=dot(v,w),dot(v,z);det=A*D-B*B;assert float(F.to_sympy(det))>0
    a=(D*e-B*f)/det;b=(A*f-B*e)/det
    assert all(x==a*y+b*t for x,y,t in zip(v,w,z))
    print(name,'degrees',ells,'dual a,b',fmt(a),fmt(b));print('normalized Gram determinant',fmt(det/norm**2));print('cosine',float(F.to_sympy(B))/math.sqrt(float(F.to_sympy(A*D))))
    for l,c,h in zip(ells,(a,b),(e,f)):
        m=h*5/(2*l+1);assert float(F.to_sympy(m))>0
        print('l',l,'unit face pattern norm^2',fmt(m),'dual noise weight',fmt(c*c*m))
        print('leading white noise variance factor times k^(-2l)',fmt(c*c*m*F.convert(int(s.factorial2(2*l+1)))**2/l**2))
    pn=np.array(p,float);Rn=np.array(R,float);K,Ln=[np.array([[float(F.to_sympy(t)) for t in row]for row in M])for M in Ms]
    rec=pn@Rn@(float(F.to_sympy(a))*K+float(F.to_sympy(b))*Ln);err=np.max(abs(rec-pn@Rn));print('all-column identity residual',err);assert err<2e-13
    rng=np.random.default_rng(0);u=rng.normal(size=60)+1j*rng.normal(size=60);err=np.max(abs(rec@u-pn@Rn@u));print('arbitrary complex radial displacement residual',err);assert err<2e-12
print('PASS exact one-column + covariance, independent numerical all-column')
