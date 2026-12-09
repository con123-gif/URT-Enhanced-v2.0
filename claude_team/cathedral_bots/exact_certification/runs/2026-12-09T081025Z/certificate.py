#!/usr/bin/env python3
"""
Global uniqueness and attraction of the native neutral squeezed trial vacuum.
2026-12-09T081025Z. Constructive CONDITIONAL theorem; manager replay requested.
No physical gate closure; no measured values or fitted constants.

PROVENANCE
NOV7 source: research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py, Git blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, verified on branch and local copy.
Leading STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS
a45bff80c17a9ffcfe344ffd61366806e726226d read. All seven requested Dec8
packages' main reports inspected. Manager's 031600Z private squeeze.py and
report recovered, physical_observables 060143Z read. Manager requested
global-minimum certificate. Guessed sibling public paths returned 404;
private handoff used. Not a full historical or CI audit.

THEOREM
Use the manager's conditional canonical external quantum time, unit stripped
portal/contact gain, fixed holonomy, all active vertex modes and both hidden
quartets at 24 momenta. This is a trial family, not exact interacting vacuum.
For x_i,v_c>0, w_i,O_c free frequencies, r_i positive integer ranks,
E = sum_i (r_i/2)(x_i+w_i^2/x_i-2w_i)
  + sum_c 2(v_c+O_c^2/v_c-2O_c) + sum_ordered_pairs f M,
f=W_sab/(24*x_i*x_j), D=O_c^2+v_c*(x_i+x_j), M=1/2-1/D.
Here i=(a,k), j=(b,l), c=(s,k+l mod 24); W_sab=Tr[P_s(G_a Hadamard G_b)]
>=0 by Schur product positivity, G_a=F spectral_projector_a F^T, F=C Plinear.
This is manager's energy after uniquely optimizing quadratic displacement.
Variational widths are state coordinates, not Hamiltonian parameters.

Exact source bounds: vertex dipoles have graph eigenvalues
4,2,4,3-sqrt5,5-sqrt5; all nonconstant nondipoles >=2. In whitened dipole
frames native bridge is 5I-11^T, giving K-2=diag(lambda+3)-11^T.
Weighted Cauchy-Schwarz makes this positive because sum 1/(lambda+3)
=90sqrt5/1829+52163/64015<1. Source kills each solid's constants
(zero means of linear and traceless quadratic harmonics). Thus w_i>=sqrt2
and O_c^2>=16. Exact total pair weight T=16+24sqrt5/5<27:
sum G_a=FF^T=CPC^T, P projector onto icosahedral degree 1 and 2 harmonics.
P is sum of adjacency spectral projectors at sqrt5 and -1; checked against
exact harmonic coordinate span. T=Tr[Ph ((CPC^T) Hadamard (CPC^T))].
Exact rational/algebraic tests below.

All portal terms nonnegative, free terms coercive in log widths, so an interior
global minimum exists. Vertex portal log derivative f(-M+v_c*x_i/D^2)<0
when coupled; history derivative f*v_c*(x_i+x_j)/D^2>=0. Free derivative
rank*frequency*sinh(log(width/free frequency)). Hence every stationary point
has x>=w, v<=O. Region x>=w convex in logs; negative gradient points inward
on boundary (also v<=O invariant).

Let A,B,C be directional log perturbations of x_i,x_j,v_c, S=A+B,
t1=v_c*x_i,t2=v_c*x_j,T0=t1+t2.
D'=t1(A+C)+t2(B+C); D''=t1(A+C)^2+t2(B+C)^2.
Exact directional Hessian of fM:
 f [M S^2 - 2 S D'/D^2 + D''/D^2 - 2(D')^2/D^3].
Complete the square in S; drop positive D''/D^2; weighted Cauchy gives lower
bound -f(2/D^3+1/(M D^4))*T0*D''. Since MD>=7 and
D''<=T0[(A+C)^2+(B+C)^2], coefficient <= (15/7)*T0^2/(O_c^2+T0)^3.
Maximum over T0>=0 is (15/7)*4/(27*O_c^2)<=5/252<1/50.
Consequently Hessian >= -(f/25)*(A^2+B^2+2C^2).
Repeated i=j counted twice. On x>=w each f<=W/(2*24); aggregate incident
f for each fixed vertex mode, counting both ordered slots, <=T (sum
over the other 24 momenta cancels 24); twice-counted history coefficient
also <=T since exactly 24 ordered momentum pairs have fixed sum.
Total portal Hessian >= -(27/25) I. Free log Hessian diagonal >=sqrt2 I,
so total Hessian >= (8/25) I on x>=w. Thus unique global minimizer and
unique stationary point, for EVERY fixed holonomy. No assumption of a
symmetric minimizer. This is exact for the stated functional.

Negative log-gradient flow starting in x>=w stays there, has compact
coercive sublevel, exists globally and converges exponentially:
d||q-q*||^2/dt <= -2(8/25)||q-q*||^2. At any q in region, distance
<=||grad E||/(8/25), energy error <=||grad E||^2/(2*(8/25)).
Optimization flow time is NOT physical Hamiltonian time. Numerical
residuals yield estimates only, not rigorous interval bounds.

REPRODUCTION
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py
Requires Python, NumPy, SciPy, SymPy, mpmath and original source dependencies.
Exact native geometry assertions and independent numerical replay passed
locally. Executed stdout (from private checkpoint):
source blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348
tetrahedron dipole 4 remaining poly 1
cube dipole 2 remaining poly (t - 6)*(t - 4)**3
octahedron dipole 4 remaining poly (t - 6)**2
dodecahedron dipole 3 - sqrt(5) remaining poly (t - 5)**4*(t - 3)**4*(t - 2)**5*(t - 3 - sqrt(5))**3
icosahedron dipole 5 - sqrt(5) remaining poly (t - 6)**5*(t - 5 - sqrt(5))**3
dipole rank-one test sum 90*sqrt(5)/1829 + 52163/64015 = 0.924886575476440483
exact total W 24*sqrt(5)/5 + 16 = 26.7331262919989905
phase 1.0504497488713938 energy 49.48223593323 grad L2 1.9200871122116093e-07 distance estimate 6.000272225661279e-07 energy error estimate 5.760522685126745e-14 numbers [0.17745002 0.03698101] P5 fraction 0.17246110194420203
phase 1.5707963267948966 energy 49.48223593323 grad L2 1.919045772008643e-07 distance estimate 5.997018037527009e-07 energy error estimate 5.754276054787889e-14 numbers [0.17745002 0.03698101] P5 fraction 0.17246110194427988
exact geometric assumptions and independent numerical replay PASS; trial uniqueness theorem, not exact physical vacuum

LIMITATIONS/NEXT
Same displayed energy at two phases is not a proof of holonomy independence.
Double precision optimization only; no local Gauss projection, no exact
vacuum convergence, no identification with KMS population or reverse
amplitude, no physical charge/time. No independent CI/manager review.
Manager please independently certify exact T and Hessian lower bound.
Next use uniform inverse-Hessian bound for implicit differentiation of
optimized trial energy with respect to link phases, without freezing widths;
then extend to locally Gauss-projected state. No original-source or RH changes.
"""
import sys, hashlib
from pathlib import Path
import numpy as np
import sympy as S
from scipy.linalg import eigh
from scipy.optimize import minimize
raw=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={}; exec('\n'.join(l for l in raw.decode().split('def hidden_source')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
assert 'Delta' not in d and 'eta' not in d
print('source blob',sha)
# Exact verification of the nonconstant vertex stiffness bound.
phi=(1+S.sqrt(5))/2; t=S.symbols('t'); diag=[]
values=[(0,S.S.Zero),(1,S.S.One),(float(phi),phi),(float(1/phi),1/phi)]
def exact_coordinate(x):
 a,b=min(values,key=lambda y:abs(abs(x)-y[0])); assert abs(abs(x)-a)<1e-12
 return b if x>=0 else -b
for name in d['names']:
 g=d['geom'][name]; b=S.Matrix(g['b1'].astype(int)); L=b*b.T
 X=S.Matrix([[exact_coordinate(x) for x in row] for row in g['points']]); n=L.rows
 assert X.rank()==3 and X.T*S.ones(n,1)==S.zeros(3,1)
 lam=S.simplify((X.T*L*X)[0,0]/(X.T*X)[0,0]); diag.append(lam)
 assert all(S.simplify(x)==0 for x in L*X-lam*X)
 p=L.charpoly(t).as_expr(); quotient=S.cancel(p/(t*(t-lam)**3),extension=S.sqrt(5)); q=S.Poly(quotient,t,extension=S.sqrt(5))
 assert q.degree()==n-4
 shifted=S.Poly((-1)**q.degree()*q.as_expr().subs(t,2-t),t,extension=S.sqrt(5))
 assert all(c.is_nonnegative for c in shifted.all_coeffs())
 XX=[X[:,i] for i in range(3)]; assert all(S.simplify((a.T*b)[0])==0 for i,a in enumerate(XX) for b in XX[i+1:]); assert all(S.simplify((XX[0].T*XX[0]-a.T*a)[0])==0 for a in XX)
 print(name,'dipole',lam,'remaining poly',S.factor(q.as_expr(),extension=S.sqrt(5)))
sum_inv=S.simplify(sum(1/(l+3) for l in diag)); assert (1-sum_inv).is_positive
print('dipole rank-one test sum',sum_inv,'=',sum_inv.evalf(18))
C=S.Matrix(d['C'].astype(int)); A=(C.T*C-5*S.eye(12))/2
roots=[5,S.sqrt(5),-1,-S.sqrt(5)]
def proj(l):
 R=S.eye(12)
 for u in roots:
  if u!=l:R=R*(A-u*S.eye(12))/(l-u)
 return R.applyfunc(S.simplify)
P=proj(S.sqrt(5))+proj(-1); Ph=S.eye(20)-C*(C.T*C).inv()*C.T
assert (P*P-P).applyfunc(S.simplify)==S.zeros(12)
X=S.Matrix([[exact_coordinate(x) for x in row] for row in d['points']]); x,y,z=[X[:,i] for i in range(3)]
H=S.Matrix.hstack(x,y,z,x.multiply_elementwise(x)-y.multiply_elementwise(y),x.multiply_elementwise(x)+y.multiply_elementwise(y)-2*z.multiply_elementwise(z),x.multiply_elementwise(y),x.multiply_elementwise(z),y.multiply_elementwise(z))
assert H.rank()==8 and (P*H-H).applyfunc(S.simplify)==S.zeros(12,8)
B=(C*P*C.T).applyfunc(S.simplify); Wtot=S.simplify(S.trace(Ph*B.multiply_elementwise(B)))
assert (27-Wtot).is_positive
print('exact total W',Wtot,'=',Wtot.evalf(18))
K=np.zeros((50,50)); ids=[]
for name in d['names']:
 g=d['geom'][name]; i=g['v_offset']; n=g['V']; o=g['offset']; K[i:i+n,i:i+n]=g['b1']@g['b1'].T;ids.extend(range(o,o+n))
K+=d['Cbridge'][np.ix_(ids,ids)]
F=d['C']@d['Plinear']; lam,U=eigh(K); ls=[]; grams=[]; ranks=[]
for a in np.unique(np.round(lam,9)):
 ix=abs(lam-a)<1e-7; M=F@U[:,ix]; G=M@M.T
 if np.linalg.norm(G)>1e-10:ls.append(lam[ix].mean());grams.append(G);ranks.append(np.linalg.matrix_rank(G,tol=1e-8))
ls=np.array(ls); ranks=np.array(ranks); G=np.array(grams); W=np.einsum('sij,aij,bij->sab',np.array([d['P3'],d['P5']]),G,G)
assert np.min(W)>-1e-10 and abs(W.sum()-float(Wtot))<1e-10 and ls.min()>1.999999999
assert np.linalg.norm(G.sum(0)-F@F.T)<1e-10
W=np.maximum(W,0);N=d['N']; m=len(ls);k=2*np.pi*np.arange(N)/N
shape=(2,m,m,N,N); s,a,b,i,j=np.indices(shape); I=(a*N+i).ravel();J=(b*N+j).ravel();Cidx=(s*N+(i+j)%N).ravel(); weight=np.broadcast_to(W[:,:,:,None,None]/N,shape).ravel(); rr=np.repeat(ranks,N);hh=np.repeat(4,2*N)
mu=8/25
for phase in [N*d['theta']%(2*np.pi),np.pi/2]:
 w=np.sqrt(ls[:,None]+2*d['r']**2*(1-np.cos(k-phase/N))).ravel();O=np.sqrt(np.array([18.,16.])[:,None]+2*d['r']**2*(1-np.cos(k-2*phase/N))).ravel(); n=len(w); oc=O[Cidx]
 def fun(q,full=False):
  X=w*np.exp(q[:n]);V=O*np.exp(q[n:]);x=X[I];y=X[J];v=V[Cidx]; D=oc**2+v*(x+y);f=weight/(x*y);M=.5-1/D
  E=np.dot(rr*w,np.cosh(q[:n])-1)+np.dot(hh*O,np.cosh(q[n:])-1)+(f*M).sum()
  grad=np.r_[rr*w*np.sinh(q[:n]),hh*O*np.sinh(q[n:])]
  np.add.at(grad,I,f*(-M+v*x/D**2));np.add.at(grad,J,f*(-M+v*y/D**2));np.add.at(grad,n+Cidx,f*v*(x+y)/D**2)
  if full:
   disp=np.bincount(Cidx,weights=f*oc/D**2,minlength=2*N).reshape(2,N).sum(1);sq=(hh*(np.cosh(q[n:])-1)).reshape(2,N).sum(1)
   return E,grad,disp,sq
  return E,grad
 rng=np.random.default_rng(20261209); q0=np.zeros(n+len(O)); qcheck=rng.normal(0,.05,len(q0))
 for _ in range(5):
  u=rng.normal(size=len(q0));u/=np.linalg.norm(u);h=1e-5
  assert abs((fun(qcheck+h*u)[0]-fun(qcheck-h*u)[0])/(2*h)-fun(qcheck)[1]@u)<1e-6
 sol=minimize(fun,q0,jac=True,method='L-BFGS-B',bounds=[(0,1)]*n+[(-1,0)]*len(O),options={'ftol':1e-15,'gtol':1e-10,'maxiter':400}); assert sol.success
 E,g,disp,sq=fun(sol.x,True); assert min(sol.x[:n])>0 and max(sol.x[n:])<0 and np.max(abs(g))<1e-6
 print('phase',phase,'energy',format(E,'.14g'),'grad L2',np.linalg.norm(g),'distance estimate',np.linalg.norm(g)/mu,'energy error estimate',np.dot(g,g)/(2*mu),'numbers',disp+sq,'P5 fraction',(disp+sq)[1]/sum(disp+sq))
 assert abs(E-49.48223593323)<1e-8 # replay comparison only
print('exact geometric assumptions and independent numerical replay PASS; trial uniqueness theorem, not exact physical vacuum')
