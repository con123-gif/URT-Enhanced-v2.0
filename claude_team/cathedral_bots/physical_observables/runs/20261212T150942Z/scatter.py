"""Leading coherent scattering readout for the independently defined C60 radial modes."""
import sympy as s,itertools
from sympy.polys.domains import QQ
r=s.sqrt(5);phi=(1+r)/2;F=QQ.algebraic_field(r)
pts=[s.Matrix(x) for x in [(0,a,b*phi) for a,b in itertools.product([-1,1],repeat=2)]+[(a,b*phi,0) for a,b in itertools.product([-1,1],repeat=2)]+[(a*phi,0,b) for a,b in itertools.product([-1,1],repeat=2)]]
E={(i,j) for i,j in itertools.combinations(range(12),2) if s.simplify((pts[i]-pts[j]).dot(pts[i]-pts[j])-4)==0}
faces=[f for f in itertools.combinations(range(12),3) if all(e in E for e in itertools.combinations(f,2))]
C=s.Matrix([[int(v in f) for v in range(12)] for f in faces]);L=3*s.eye(20)-s.Matrix([[int(len(set(f)&set(g))==2) for g in faces]for f in faces]);P=s.eye(20)-C*(C.T*C).inv()*C.T;P5=P*(L-3*s.eye(20))/2;P3=P-P5
atoms=[a for e in sorted(E) for a in [e,e[::-1]]];assert len(atoms)==60
R=s.Matrix([[s.Rational(1,6)*int(a in f and b in f) for a,b in atoms]for f in faces]);V=s.Matrix([list(2*pts[a]+pts[b]) for a,b in atoms]);
assert len(set(atoms))==60
# R^T P is the measured hexagon residual mode; G_s= R R^T eigenvalue.
for P0,g in [(P3,s.Rational(1,6)),(P5,s.Rational(1,18))]:assert P0*R*R.T==g*P0

def conv(M):return [[F.from_sympy(t) for t in row] for row in M.tolist()]
def mul(A,B):return [[sum((u*v for u,v in zip(row,col)),F.zero) for col in zip(*B)]for row in A]
def tr(A):return sum((A[i][i] for i in range(len(A))),F.zero)
V=conv(V);n2=sum(t*t for t in V[0]);assert all(sum(t*t for t in v)==n2 for v in V)
T=[[sum(a*b for a,b in zip(v,w))/n2 for w in V] for v in V];rR=conv(R);rRT=list(map(list,zip(*rR)))
# Coefficients of angular integral of x^l y^l (normalized sphere measure).
# Pairing count: choose(l,k)^2 k! ((l-k-1)!!)^2 / (2l+1)!!.
import math
from functools import lru_cache
@lru_cache(None)
def G(l,t):
    return sum((F.convert(math.comb(l,k)**2*math.factorial(k)*int(s.factorial2(l-k-1))**2)/F.convert(int(s.factorial2(2*l+1)))*t**k for k in range(l%2,l+1,2)),F.zero)
for l in range(1,5):
    M=[[G(l,t) for t in row] for row in T]; RMRT=mul(mul(rR,M),rRT)
    for name,p,g in [('P3',P3,s.Rational(1,6)),('P5',P5,s.Rational(1,18))]:
        A=mul(mul(conv(p),RMRT),conv(p));val=tr(A)/F.convert(4*g)
        assert all(A[i][j]==val*F.convert(g)*F.convert(p[i,j]) for i in range(20)for j in range(20));print('l',l,name,'angular Gram per unit atomic radial mode',F.to_sympy(val),float(F.to_sympy(val)),flush=True)
        if not val:continue
        # M rank may exceed 4 overall. Isolate the l harmonic quartet by the fact that
        # only l=3,4 have one such irrep, lower l have none. Thus M acting on quartet
        # is scalar times an orthoprojector onto the scattering-sensitive copy.
        # For unit u in the hexagon quartet, <u,M^2u>/<u,Mu> gives the eigenvalue of M on that copy.
        X=mul(M,rRT);B=mul(mul(conv(p),mul(list(map(list,zip(*X))),X)),conv(p));v2=tr(B)/F.convert(4*g);eig=v2/val;fraction=val/eig
        print('quartet scattering eigenvalue',F.to_sympy(eig),'copy overlap squared',F.to_sympy(fraction),float(F.to_sympy(fraction)),flush=True)
        # normalized δF amplitude at dimensionless kR, including Taylor coefficient
        print('leading angular mean squared coefficient',F.to_sympy(val/F.convert(math.factorial(l-1)**2)),flush=True)
        assert 0<float(F.to_sympy(fraction))<=1+1e-10
print('PASS')
