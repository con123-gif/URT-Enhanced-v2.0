"""Exact angular dark variety on native icosahedral interface; no rail inputs."""
import sympy as s,itertools
from sympy.polys.domains import QQ
r=s.sqrt(5);phi=(1+r)/2
pts=[s.Matrix(x) for x in [(0,a,b*phi) for a,b in itertools.product([-1,1],repeat=2)]+[(a,b*phi,0) for a,b in itertools.product([-1,1],repeat=2)]+[(a*phi,0,b) for a,b in itertools.product([-1,1],repeat=2)]]
E={(i,j) for i,j in itertools.combinations(range(12),2) if s.simplify((pts[i]-pts[j]).dot(pts[i]-pts[j])-4)==0}
faces=[f for f in itertools.combinations(range(12),3) if all(e in E for e in itertools.combinations(f,2))];assert len(faces)==20
C=s.Matrix([[int(v in f) for v in range(12)] for f in faces]);L=3*s.eye(20)-s.Matrix([[int(len(set(f)&set(g))==2) for g in faces]for f in faces]);P=s.eye(20)-C*(C.T*C).inv()*C.T;P5=P*(L-3*s.eye(20))/2;P3=P-P5
assert P5*P5==P5 and P5.rank()==4
x=s.symbols('a b c d e');a,b,c,d,e=x
M=s.Matrix([[p[0]**2-p[1]**2,p[0]**2+p[1]**2-2*p[2]**2,p[0]*p[1],p[0]*p[2],p[1]*p[2]] for p in pts]).applyfunc(s.simplify)
z=C*M*s.Matrix(x);h=P5*z.multiply_elementwise(z)
# Four independent projector rows, remove nonzero scalar coefficients.
rows=P5.rref()[1]; h=[s.Poly(s.expand(h[i]),*x,extension=r).monic().as_expr() for i in rows];print('equations',h,flush=True)
for i in range(5):
    # disjoint projective chart: earlier coordinates zero, chosen coordinate one
    sub={x[j]:0 for j in range(i)}|{x[i]:1};ys=x[i+1:];polys=[s.expand(f.subs(sub)) for f in h]
    if ys:
        G=s.groebner(polys,*ys,extension=r,order='lex');print('chart',i,'basis',list(G),'zero_dim',G.is_zero_dimensional,flush=True)
    else:print('chart',i,'constants',polys,flush=True)
print('diagonal restriction', [s.factor(f.subs({c:0,d:0,e:0}),extension=r) for f in h])
# Enumerate A5/Ih permutations via exact graph; inversion acts trivially here.
import networkx as nx
G=nx.Graph();G.add_nodes_from(range(12));G.add_edges_from(E)
# Transform source by permuting vertex values. Distinct projective keys over Q(sqrt5,i sqrt3).
field=QQ.algebraic_field(r,s.sqrt(-3)); cols=list(M.T.rref()[1]); Minv=M[cols,:].inv();
def conv(M):return [[field.from_sympy(t) for t in row] for row in M.tolist()]
MM=conv(M); MI=conv(Minv); CM=conv(C*M); PP=conv(P5)
def mv(A,v):return [sum((a*b for a,b in zip(row,v)),field.zero) for row in A]
def key(w):
    a=next(t for t in w if t);return tuple(t/a for t in w)
seeds=[s.Matrix([1,-r/3,4,0,0]),s.Matrix([1,s.sqrt(-3)/3,0,0,0]),s.Matrix([1,-s.sqrt(-3)/3,0,0,0])]
orbits=[]
perms=list(nx.algorithms.isomorphism.GraphMatcher(G,G).isomorphisms_iter());assert len(perms)==120
for q in seeds:
    q0=mv(MM,[field.from_sympy(t) for t in q]); orbit=set()
    for p in perms:
        orbit.add(key(mv(MI,[q0[p[j]] for j in cols])))
    print('orbit size',len(orbit),flush=True);orbits.append(orbit)
assert not any(orbits[i]&orbits[j] for i,j in itertools.combinations(range(3),2))
assert sum(map(len,orbits))==16
for orb in orbits:
    for k in orb:
        zz=mv(CM,k);assert not any(mv(PP,[t*t for t in zz]))
print('all 16 distinct exact projective dark states certified')
Q=s.Matrix([[1-r/3,2,0],[2,-1-r/3,0],[0,0,2*r/3]])
print('real seed tensor eigenspectrum',Q.eigenvals())
for p in pts:
    u=3*p*p.T-p.dot(p)*s.eye(3)
    if all(s.simplify(t)==0 for t in (u*Q[0,1]-Q*u[0,1])):print('axis',list(p))
# Full Q161 source: dark P3/P5 leave only vertex-local S. Work on ambient 12-space.
import numpy as np
A=s.Matrix([[int(tuple(sorted((i,j))) in E) for j in range(12)] for i in range(12)])
J=s.Matrix([[int(all(s.simplify(t)==0 for t in pts[i]+pts[j])) for j in range(12)]for i in range(12)])
Pm=(s.eye(12)-J)*(s.eye(12)-A/r)/4; Pp=(s.eye(12)-J)*(s.eye(12)+A/r)/4
PM,PP2=conv(Pm),conv(Pp); CT=conv(C.T)
def mul(A,B):return [[sum((u*v for u,v in zip(row,col)),field.zero) for col in zip(*B)]for row in A]
def dag(A):return [[field.from_sympy(s.conjugate(field.to_sympy(t))) for t in col]for col in zip(*A)]
def tr(A):return sum((A[i][i] for i in range(len(A))),field.zero)
def gram_from_z(z):
    zn=sum((x*field.from_sympy(s.conjugate(field.to_sympy(x))) for x in z),field.zero)
    f=[t*t/zn for t in mv(conv(C),z)];w=mv(CT,f)
    Y=mul([[PM[i][j]*w[j] for j in range(12)] for i in range(12)],PP2)
    return mul(Y,dag(Y)),mul(dag(Y),Y)
for n,q in enumerate(seeds[:2]):
    B,D=gram_from_z(mv(MM,[field.from_sympy(t) for t in q]));t=tr(B);t2=tr(mul(B,B));print('orbit',n,'unit input raw Q161 trace',field.to_sympy(t),'trace square',field.to_sympy(t2),flush=True)
    if n==0:
        assert t*t==t2
        # real axis projection on either flavor space; calculate rank-one exact residues
        i=pts.index(s.Matrix([-1,phi,0]));
        for G,P0 in [(B,PM),(D,PP2)]:
            v=[row[i] for row in P0];norm=P0[i][i]
            assert all(G[j][k]==t*v[j]*v[k]/norm for j in range(12) for k in range(12))
        print('real axis source is zero' if not t else 'real axis rank-one residues',field.to_sympy(PM[i][i]),field.to_sympy(PP2[i][i]))
        z0=mv(CM,[field.from_sympy(t) for t in q]);print('real face square values',set(field.to_sympy(t*t) for t in z0))
    else:
        assert all(B[i][j]==t*PM[i][j]/3 for i in range(12) for j in range(12))
        assert all(D[i][j]==t*PP2[i][j]/3 for i in range(12) for j in range(12))
        print('complex orbit unsplit triplet, each squared singular',field.to_sympy(t/3))
print('conjugate orbit inherits exactly the same Gram spectrum')
# A distinct, prepared fivefold dipole produces a rank-one vertex source.
i=pts.index(s.Matrix([-1,phi,0]));z=[field.from_sympy(s.simplify(p.dot(pts[i]))) for p in pts]
zz=mv(conv(C),z);assert not any(mv(conv(P),[t*t for t in zz]))
B,D=gram_from_z(z);t=tr(B);print('fivefold dipole trace',field.to_sympy(t),'trace square',field.to_sympy(tr(mul(B,B))))
assert t and t*t==tr(mul(B,B))
for G,P0 in [(B,PM),(D,PP2)]:
    v=[row[i] for row in P0];norm=P0[i][i]
    assert all(G[j][k]==t*v[j]*v[k]/norm for j in range(12) for k in range(12))
    overlap={field.to_sympy(P0[i][j]**2/(P0[i][i]*P0[j][j])) for j in range(12) if J[i,j]==0 and j!=i};assert overlap=={s.Rational(1,5)};print('distinct axes squared residue overlap',overlap)
print('PASS exact Q161 residues')
# Full mixed-source dark set: P3[(Cd)(Cq)] must vanish in addition.
CD=conv(C*s.Matrix([list(p) for p in pts]));CP3=conv(P3)
def rank(A):
    A=[row[:] for row in A];j=0
    for c in range(len(A[0])):
        i=next((i for i in range(j,len(A)) if A[i][c]),None)
        if i is None:continue
        A[i],A[j]=A[j],A[i];v=A[j][c];A[j]=[a/v for a in A[j]]
        for i in range(j+1,len(A)):
            v=A[i][c];A[i]=[a-v*b for a,b in zip(A[i],A[j])]
        j+=1
    return j
for n,q in enumerate(seeds):
    u=mv(CM,[field.from_sympy(t) for t in q]);H=mul(CP3,[[a*t for a in row]for row,t in zip(CD,u)]);rk=rank(H);print('mixed kernel rank',n,rk)
    assert rk==(2 if n==0 else 3)
    if n==0:assert not any(mv(H,[field.from_sympy(t) for t in pts[pts.index(s.Matrix([-1,phi,0]))]]))
print('PASS full mixed dark classification')
