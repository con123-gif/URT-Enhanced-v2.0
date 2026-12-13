from itertools import combinations,product
import sympy as s
import numpy as np
p=(1+s.sqrt(5))/2
v=[(0,a,b*p) for a,b in product((-1,1),repeat=2)]+[(a,b*p,0) for a,b in product((-1,1),repeat=2)]+[(a*p,0,b) for a,b in product((-1,1),repeat=2)]
E=[(i,j) for i,j in combinations(range(12),2) if s.expand(sum((x-y)**2 for x,y in zip(v[i],v[j])))==4]
F=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]; C=s.Matrix(20,12,lambda i,j:int(j in F[i])); P=s.eye(20)-C*(C.T*C).inv()*C.T; L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2)); P3=P*(5*s.eye(20)-L)/2;P5=P*(L-3*s.eye(20))/2; B=s.Matrix(20,30,lambda i,j:int(set(E[j])<=set(F[i])));A=s.Rational(2,3)*B
assert B*B.T==6*s.eye(20)-L
for Pi,e in [(P3,s.Rational(4,3)),(P5,s.Rational(4,9))]:assert Pi*A*A.T*Pi==e*Pi
assert P3*A*A.T*P5==s.zeros(20)
anti=[v.index(tuple(-x for x in r)) for r in v];iE=[E.index(tuple(sorted(anti[i] for i in e))) for e in E];J=s.Matrix(30,30,lambda i,j:int(iE[i]==j));assert P3*A*J==-P3*A and P5*A*J==P5*A
print('bond area gains squared',s.Rational(4,3),s.Rational(4,9),'rank symmetrized bond response', (P3*A*(s.eye(30)+J)).rank(),(P5*A*(s.eye(30)+J)).rank())
v=np.array(v,dtype=float);P3=np.array(P3,dtype=float);P5=np.array(P5,dtype=float);x,y,z=v.T;d=x/np.linalg.norm(x);rng=np.random.default_rng(13);Q=rng.normal(size=(200,3));Q*=3
for c in [(2+np.sqrt(5))/3,np.sqrt(5)-8/3]:
 q=x*x-y*y+c*(x*x+y*y-2*z*z);q/=np.linalg.norm(q)
 def data(sign,a,b):
  r=v*(1+sign*a*d+b*q)[:,None];amp=np.exp(1j*Q@r.T).sum(axis=1);areas=np.array([np.linalg.norm(np.cross(r[j]-r[i],r[k]-r[i]))/(2*np.sqrt(3))-1 for i,j,k in F]);return amp,areas
 for a,b in [(.02,.02),(.02,.01),(.005,.005)]:
  fp,ap=data(1,a,b);fm,am=data(-1,a,b);diff=(ap-am)/2
  print('c',c,'a,b',a,b,'intensity halfdiff',np.max(abs(abs(fp)**2-abs(fm)**2))/2,'complex amp conj residual',np.max(abs(fp-fm.conj())),'area mixed normalized',np.linalg.norm(P3@diff)/(a*b),np.linalg.norm(P5@diff)/(a*b))
