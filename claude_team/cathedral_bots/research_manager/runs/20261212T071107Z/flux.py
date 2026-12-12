"""Local covariant edge-pair carrier, Gaussian vacuum and flux Hessian.
Explicit completion of the zero-field hidden stiffness, not native full action.
"""
from pathlib import Path
import numpy as np
import sympy as sp
src=Path('nov7.py').read_text().split('# The same 64 histories')[0]
exec('\n'.join(x for x in src.splitlines() if not x.startswith(('Delta=','eta='))))
ed=sorted(set(tuple(sorted((i,j))) for f in faces for i,j in combinations(f,2)))
lookup={e:i for i,e in enumerate(ed)}
E=np.array([[int(set(edge).issubset(f)) for edge in ed] for f in faces],int)
B=E.T@E-2*np.eye(30,dtype=int)
assert np.all(B.sum(1)==4)
# K0=15I+E^TE; its restriction is exactly native Hbits on hidden.
P3=np.asarray(P3); P5=np.asarray(P5)
for P,mu in [(P3,18),(P5,16)]:
 assert np.linalg.norm((17*np.eye(30)+B)@E.T@P-mu*E.T@P)<1e-12
print('full edge K0 characteristic',sp.factor(sp.Matrix(17*np.eye(30,dtype=int)+B).charpoly().as_expr()))
# Each medial adjacency hop exchanges one endpoint via original triangular edge.
M=np.zeros((30,30,30),int)
for a,b in combinations(range(30),2):
 if not B[a,b]:continue
 j,=set(ed[a])-set(ed[b]); k,=set(ed[b])-set(ed[a]); l=lookup[tuple(sorted((j,k)))];M[l,a,b]=1 if j<k else -1;M[l,b,a]=-M[l,a,b]
assert np.all(np.sum(abs(M),axis=0)==B)
assert set(np.sum(abs(M),axis=(1,2)))=={4}
G=np.array([[int(i==a)-int(i==b) for i in range(12)] for a,b in ed]);Q=np.array([[int(i in e) for i in range(12)] for e in ed])
assert np.array_equal(np.einsum('lab,li->abi',M,G),B[:,:,None]*(Q[:,None,:]-Q[None,:,:]))
F=np.array([[int((a,b) in list(zip(f,f[1:]+f[:1])))-int((b,a) in list(zip(f,f[1:]+f[:1]))) for a,b in ed] for f in faces],int)
assert np.all(F@G==0)
assert np.linalg.matrix_rank(F)==19

def K(A):
 return 17*np.eye(30)+B*np.exp(1j*np.einsum('lab,l->ab',M,A))
# Symmetry check, random numerical data deterministic, not fitted.
rng=np.random.default_rng(19);a=rng.normal(size=30);lam=rng.normal(size=12);u=np.exp(1j*Q@lam)
assert np.max(abs(K(a+G@lam)-u[:,None]*K(a)*u.conj()[None,:]))<1e-13
print('gauge covariance residual',np.max(abs(K(a+G@lam)-u[:,None]*K(a)*u.conj()[None,:])))
# Exact determinant comparison: 17I±B, both integer SPD.
Bp=sp.Matrix(B);Splus=17*sp.eye(30)+Bp;Sminus=17*sp.eye(30)-Bp
print('det flat',Splus.det(),'det pi',Sminus.det())
print('logdet flat minus pi',float(sp.log(Splus.det()/Sminus.det())))
# Exact rational link Hessians at flat and pi; exploit low rank sparse J.
# A_l'= i sign* M_l; A_l''=-sign*abs(M_l). logdet Hessian =
# -sign Tr(R abs M_l) delta_lm + Tr(R M_l R M_m).
for label,sgn,mat in [('flat',1,Splus),('pi',-1,Sminus)]:
 R=mat.inv(); Ms=[sp.Matrix(m) for m in M]; RM=[R*m for m in Ms]
 # compute trace via 4 nonzero columns in each RM instead of dense products
 nz=[[(i,j,int(m[i,j])) for i,j in zip(*np.nonzero(m))] for m in M]
 HH=sp.zeros(30)
 for l in range(30):
  for m in range(l,30):
   val=sum(R[j,k]*R[t,i]*a*b for i,j,a in nz[l] for k,t,b in nz[m])
   if l==m:val-=sgn*sum(R[j,i] for i,j,a in nz[l])
   HH[l,m]=HH[m,l]=val
 assert HH*sp.Matrix(G)==sp.zeros(30,12)
 h=np.array(HH,dtype=float);ew=np.linalg.eigvalsh(h)
 print(label,'Hessian inertia',sum(ew<-1e-11),sum(abs(ew)<=1e-11),sum(ew>1e-11),'extrema',ew[0],ew[-1])
 print(label,'Hessian characteristic',sp.factor(HH.charpoly().as_expr()))
 if label=='pi':
  # Every closed walk contributes nonnegative curvature at pi; triangle-only lower bound.
  low=2*sp.Matrix(F.T@F)/17**3; eig=np.linalg.eigvalsh(np.array(HH-low,dtype=float));print('pi triangle lower residual numerical min',eig[0]); assert eig[0]>-1e-12
 # independent finite difference along random normalized link perturbation
 d=rng.normal(size=30);d/=np.linalg.norm(d); a=np.zeros(30) if sgn==1 else np.ones(30)*np.pi
 ld=lambda A:np.linalg.slogdet(K(A))[1]
 eps=1e-3; n=(ld(a+eps*d)+ld(a-eps*d)-2*ld(a))/eps**2
 print(label,'direction exact, finite diff',d@h@d,n); assert abs(n-d@h@d)<1e-7
# All medial triangles correspond to the 20 original faces, exact count and phases.
tri=[t for t in combinations(range(30),3) if all(B[a,b] for a,b in combinations(t,2))];assert len(tri)==20
assert {tuple(abs(M[:,a,b]+M[:,b,c]+M[:,c,a])) for a,b,c in tri}=={tuple(abs(x)) for x in F}
print('medial triangles',len(tri),'face rank',np.linalg.matrix_rank(F),'exact sphere cycle dimension',30-12+1)
# Explicit local affine interpolation of source amplitude: minimal polynomial
# degree on the two native hidden eigenvalues, not uniquely derived elsewhere.
H=np.array(Ph); v3=E.T@P3@E/3;v5=E.T@P5@E
T=E.T@(P3/np.sqrt(3)+P5)
xx=rng.normal(size=12)+1j*rng.normal(size=12);w=np.array([xx[i]*xx[j] for i,j in ed]);f=lambda A:(1+np.sqrt(3))*np.eye(30)+(np.sqrt(3)-1)*(K(A)-17*np.eye(30))
source=T@H@(np.array(C)@xx)**2
assert np.linalg.norm((v3+v5)@f(np.zeros(30))@w-source)<1e-12
print('affine source projection residual',np.linalg.norm((v3+v5)@f(np.zeros(30))@w-source))
print('pi swaps hidden stiffness',np.linalg.norm(K(np.ones(30)*np.pi)@T-T@(16*P3+18*P5)))
# No concentration claim from minimum: uniformly bounded log density on Haar.
# n>=m+1: tr B^n <= 30*4^n. Terms n=0,1,2 independent of flux.
power=sp.eye(30);tot=sp.S(0);m=12
for n in range(1,m+1):
 power=power*Bp
 if n>=3:tot+=2*sp.trace(power)/(n*17**n)
tail=60*sp.Rational(4,17)**(m+1)/((m+1)*(1-sp.Rational(4,17)))
print('uniform logdet oscillation upper',float(tot+tail),'Haar density ratio upper',np.exp(float(tot+tail)))
print('vacuum-only Gaussian hidden coordinate weights flat/pi',np.sqrt(18)/(np.sqrt(18)+4),4/(np.sqrt(18)+4))
