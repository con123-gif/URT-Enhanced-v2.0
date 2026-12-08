import sys, subprocess
assert subprocess.check_output(["git","hash-object",sys.argv[1]],text=True).strip()=="7f21bb5e0dc44ab0ba6a7b84106e344f8c092348"
import sympy as s
from itertools import product,combinations
q=s.sqrt(5); p=(1+q)/2
v=[(0,a,b*p) for a,b in product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in product((-1,1),repeat=2)]
V=list(map(s.Matrix,v)); E={ij for ij in combinations(range(12),2) if s.simplify((V[ij[0]]-V[ij[1]]).dot(V[ij[0]]-V[ij[1]]))==4}; F=[f for f in combinations(range(12),3) if all(ij in E for ij in combinations(f,2))]; C=s.Matrix(20,12,lambda i,j:int(j in F[i])); L=s.Matrix(20,20,lambda i,j:3 if i==j else -int(len(set(F[i])&set(F[j]))==2)); H=s.eye(20)-C*(C.T*C).inv()*C.T; P3=H*(5*s.eye(20)-L)/2; P5=H*(L-3*s.eye(20))/2
x=s.Matrix([a for a,b,c in v]); d=s.Matrix([a*a-b*b for a,b,c in v]); X=C*x; Y=C*d
norm=lambda P,A,B:s.simplify((P*A.multiply_elementwise(B)).dot(P*A.multiply_elementwise(B)))
print(norm(P3,X,Y),norm(P5,Y,Y));print(s.simplify(x.dot(x)),s.simplify(d.dot(d)))
print(s.simplify(norm(P3,X,Y)/(x.dot(x)*d.dot(d))),s.simplify(norm(P5,Y,Y)/d.dot(d)**2))
# Native vertex coordinate ordering; exact moment matrix with unit rows.
solids=[[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],list(product((-1,1),repeat=3)),[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],list(product((-1,1),repeat=3))+[(0,a/p,b*p) for a,b in product((-1,1),repeat=2)]+[(a/p,b*p,0) for a,b in product((-1,1),repeat=2)]+[(a*p,0,b/p) for a,b in product((-1,1),repeat=2)],v]
G=s.zeros(8); lambdas=[4,2,4,3-q,5-q]
for i,pts in enumerate(solids):
 u=[tuple(s.simplify(t/s.sqrt(sum(z*z for z in row))) for t in row) for row in pts]
 M=s.Matrix([[a,b,c,(a*a-b*b)/s.sqrt(2),(a*a+b*b-2*c*c)/s.sqrt(6),s.sqrt(2)*a*b,s.sqrt(2)*a*c,s.sqrt(2)*b*c] for a,b,c in u]); gram=(M.T*M).applyfunc(s.simplify); G+=gram
 # Exact nearest-neighbour edge by algebraic distance: compare all distances using sign of radical.
 ds={(j,k):s.simplify(sum((pts[j][h]-pts[k][h])**2 for h in range(3))) for j,k in combinations(range(len(pts)),2)}
 mind=min(ds.values()); ed=[ij for ij,t in ds.items() if s.simplify(t-mind)==0]; B=s.zeros(len(pts))
 for j,k in ed:B[j,j]+=1; B[k,k]+=1; B[j,k]-=1; B[k,j]-=1
 assert (B*M[:,:3]-lambdas[i]*M[:,:3]).applyfunc(s.simplify)==s.zeros(len(pts),3)
 if i==3:
  assert (B*M[:,3:]-2*M[:,3:]).applyfunc(s.simplify)==s.zeros(20,5)
  assert gram[3,3]==s.Rational(8,3) and gram[:3,3:]==s.zeros(3,5)
 if i==0:assert gram[0,7]==4*s.sqrt(6)/9
 else: assert gram[:3,3:]==s.zeros(3,5)
print('global gram',G.applyfunc(s.simplify))
G=G.applyfunc(s.simplify); A=s.Rational(50,3); D=s.Rational(104,15); b=4*s.sqrt(6)/9
expected=s.diag(A,A,A,s.Rational(94,15),s.Rational(94,15),D,D,D)
for j,k in [(0,7),(1,6),(2,5)]:expected[j,k]=expected[k,j]=b
assert G==expected
assert s.simplify(norm(P3,X,Y)/(x.dot(x)*d.dot(d)))==s.Rational(5,16)+41*q/400
assert s.simplify(norm(P5,Y,Y)/d.dot(d)**2)==s.Rational(3,10)
# parity check (inversion native face ordering)
opp={i:next(j for j,w in enumerate(V) if V[i]+w==s.zeros(3,1)) for i in range(12)}
J=s.Matrix(20,20,lambda i,j:int(set(F[j])=={opp[k] for k in F[i]})); assert J*P3==-P3 and J*P5==P5
# 2x2 SPD inverse square root closed form. First row = (d+sqrt(det),-b)/[sqrt(det)*sqrt(tr+2sqrt(det))]
h=s.sqrt(A*D-b*b); a=(D+h)/(h*s.sqrt(A+D+2*h)); off=-b/(h*s.sqrt(A+D+2*h))
assert s.simplify(D-b*s.sqrt(s.Rational(2,3)))>0
assert s.simplify(sum(lambdas)/5)<3
c=s.Rational(20,47); B3=c*s.Rational(4,3)*(a+off*s.sqrt(s.Rational(2,3)))**2*(s.Rational(5,16)+41*q/400)/4; B5=c*c*s.Rational(3,10)/4
print('Gram lower bounds',s.N(B3,18),B5,s.N(B5,18)); print('ALL EXACT ASSERTIONS PASSED')
import numpy as np
raw=open(sys.argv[1]).read().split('# For any 50-component complex vertex scalar')[0]
raw='\n'.join(t for t in raw.splitlines() if not t.startswith(('Delta=','eta=')))
ns={}; exec(compile(raw,sys.argv[1],'exec'),ns)
for i,(name,g) in enumerate(ns['geom'].items()):
 pts=solids[i]; assert np.max(abs(np.asarray(pts,float)-g['points']))<1e-12
 ds={(j,k):s.simplify(sum((pts[j][h]-pts[k][h])**2 for h in range(3))) for j,k in combinations(range(len(pts)),2)}
 mind=min(ds.values()); ed={ij for ij,t in ds.items() if s.simplify(t-mind)==0}; assert ed==set(map(tuple,g['edges'])) if 'edges' in g else ed=={tuple(np.flatnonzero(g['b1'][:,j])) for j in range(g['E'])}
assert set(F)=={tuple(sorted(f)) for f in ns['ico']['faces']}
assert np.max(abs(np.array(G,float)-ns['Eraw'].T@ns['Eraw']))<1e-12
print('Native coordinate, incidence and Gram cross-check passed; rail assignments removed before execution.')
