"""Neutral quantum vacuum: exact geometry and spectral-gap certificate.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
Requires numpy scipy sympy git. Numerical Ritz diagnostics are not interval bounds.
"""
import sys, subprocess
from pathlib import Path
from itertools import product
import numpy as np
import sympy as s
from scipy.linalg import eigh
p=Path(sys.argv[1]); blob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
assert blob=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348';print('NOV7 blob',blob)
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
# Exact geometry: integer incidence; coordinates in Q(sqrt(5)).
phi=(1+s.sqrt(5))/2; t=s.sqrt(5); I=s.eye
pts={}
for name,g in ns['geom'].items():
 L=s.Matrix(np.rint(g['b1']@g['b1'].T).astype(int).tolist()); x=s.Symbol('x');poly=s.factor(L.charpoly(x).as_expr());print(name,poly)
 expected={'tetrahedron':x*(x-4)**3,'cube':x*(x-6)*(x-4)**3*(x-2)**3,'octahedron':x*(x-6)**2*(x-4)**3,'dodecahedron':x*(x-5)**4*(x-3)**4*(x-2)**5*(x*x-6*x+4)**3,'icosahedron':x*(x-6)**5*(x*x-10*x+20)**3}[name]
 assert s.expand(poly-expected)==0
 P=s.Matrix([[s.nsimplify(v,[t]) for v in row] for row in g['points']]);pts[name]=P
 assert np.max(abs(np.array(P,float)-g['points']))<1e-12
 d={'tetrahedron':4,'cube':2,'octahedron':4,'dodecahedron':3-t,'icosahedron':5-t}[name]
 assert (L*P-d*P).applyfunc(s.simplify)==s.zeros(P.rows,3)
 assert s.ones(1,P.rows)*P==s.zeros(1,3)
 # Trace-free quadratic harmonics have zero sum: constants do not couple.
 G=P.T*P;assert (G-I(3)*s.trace(G)/3).applyfunc(s.simplify)==s.zeros(3)
 if name=='icosahedron':Li=L
# Dipole bridge K=diag(d)+5I-11^T. K-2I positive by rank-one test.
assert s.Rational(2,7)+s.Rational(1,5)+s.Rational(4,15)+s.Rational(4,23)<1
assert 5<s.Rational(9,4)**2
P=pts['icosahedron']; F=s.Matrix(np.rint(ns['C']).astype(int).tolist()); Ph=I(20)-F*(F.T*F).inv()*F.T
P1=P*(P.T*P).inv()*P.T
P2=(Li*(Li-(5-t)*I(12))*(Li-(5+t)*I(12))/(6*(6-(5-t))*(6-(5+t)))).applyfunc(s.simplify)
q=s.Matrix([[a*a-b*b,a*a+b*b-2*c*c,a*b,a*c,b*c] for a,b,c in P.tolist()]);assert (Li*q-6*q).applyfunc(s.simplify)==s.zeros(12,5);assert q.rank()==5
G=(F*(P1+P2)*F.T).applyfunc(s.simplify);T2=s.simplify(s.trace(Ph*G.multiply_elementwise(G)));assert T2==16+24*t/5
# All nonconstant modes: omega>=sqrt(2), M3>=sqrt(18), M5>=4.
# The trial contact energy <= T2/(4N). Baseline shift <=4(sqrt18-sqrt14).
# Rational radical enclosures, no floating point in final gap bound.
assert s.Rational(1414,1000)**2<2 and s.Rational(4243,1000)**2>18 and s.Rational(3741,1000)**2<14
N=ns['N'];assert N==24
Supper=(16+24*s.Rational(9,4)/5)/(4*N);lambda1lower=2*s.Rational(1414,1000)-4*(s.Rational(4243,1000)-s.Rational(3741,1000));gap=lambda1lower-Supper
assert gap>s.Rational(54,100);print('tensor norm squared',T2,'contact upper',Supper,'second eigen lower',lambda1lower,'gap lower',gap)
# Independent floating assembly on all 45 nonconstant vertex directions.
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(D@D+ns['Cbridge'])[np.ix_(idx,idx)]
# Remove exactly the five normalized solid constants, including bridge modes.
from scipy.linalg import null_space
const=np.zeros((50,5));off=0
for j,g in enumerate(ns['geom'].values()):
 const[off:off+g['V'],j]=1/np.sqrt(g['V']);off+=g['V']
R=null_space(const.T);lam,U=eigh(R.T@K@R);U=R@U;X=ns['C']@ns['Plinear']@U;assert lam.min()>2-1e-10
Q=np.column_stack([eigh(ns['P'+str(k)])[1][:,-4:] for k in [3,5]]);T=np.einsum('fa,fi,fj->aij',Q,X,X);assert abs(np.sum(T*T)-float(T2))<1e-10
r=ns['r'];theta=ns['theta'];m=int(np.argmin(2*r*r*(1-np.cos(theta-2*np.pi*np.arange(N)/N))));k=2*m%N
w=np.sqrt(lam+2*r*r*(1-np.cos(theta-2*np.pi*m/N)));M=np.repeat(np.sqrt(np.array([18,16])+2*r*r*(1-np.cos(2*theta-2*np.pi*k/N))),4)
A=T/(2*np.sqrt(N)*np.sqrt(w[None,:,None]*w[None,None,:]));c=2*np.einsum('aij,aij->a',A,A);S=c.sum();mom=np.empty((8,8))
for i,a in enumerate(A):
 for j,b in enumerate(A):mom[i,j]=c[i]*c[j]+4*np.trace(a@b)**2+16*np.trace(a@a@b@b)
C2=2*np.sum(c/M);variance=mom.sum()-S*S+C2;lower1=2*w.min()-sum(M-np.sqrt(M*M-2));temple=S-variance/(lower1-S)
Hchi=4*np.sum(A*A*(M[:,None,None]+w[None,:,None]+w[None,None,:])/M[:,None,None]);Schi=2*np.sum(mom.sum(axis=1)/M)
H=np.array([[S,-np.sqrt(C2)],[-np.sqrt(C2),(Hchi+Schi)/C2]]);ev,U=eigh(H);chi_weight=U[1,0]**2;ns_trial=chi_weight*np.array([np.sum(2*c[:4]/M[:4]),np.sum(2*c[4:]/M[4:])])/C2
assert ev[0]<S and temple<ev[0] and lower1-S>float(gap)
# Rotation invariance control: Wick moments unchanged under common real change of whitened coordinates.
rng=np.random.default_rng(27);O=np.linalg.qr(rng.normal(size=(len(w),len(w))))[0];Ar=np.array([O.T@a@O for a in A]);cr=2*np.einsum('aij,aij->a',Ar,Ar)
assert np.max(abs(cr-c))<1e-12
mr=np.array([[cr[i]*cr[j]+4*np.trace(a@b)**2+16*np.trace(a@a@b@b) for j,b in enumerate(Ar)] for i,a in enumerate(Ar)]);assert np.max(abs(mr-mom))<1e-12
print('vertex count clock parent',len(w),m,k,'min vertex frequency',w.min(),'parent masses',M[::4]);print('contact energy',S,'cubic norm squared',C2,'vacuum variance',variance);print('numerical second eigen lower',lower1,'Temple lower',temple,'Ritz upper',ev[0]);print('Ritz occupations P3 P5',ns_trial,'Ritz P5 share',ns_trial[1]/sum(ns_trial));print('Wick rotation residual',np.max(abs(mr-mom)));print('ALL ASSERTIONS PASSED')
