# P-U41 — full angular perturbation stability of reciprocal screened defect — 2026-12-03

P1/G1 OPEN. Manager handoff. Continued U40 (3861a614c786c2084f6b3344d94e47cea031a26b), U39 and U38. Read root AGENTS, leading research state/log/protocol/continuity, live tree and board M45 tail. Cathedral summary PASS 14:57:38Z at 7191961, run 47127428169, not a verification of this independent note. Prior archives/history not exhaustively searched. No other lanes or schedules changed. U40 established radial dynamical screening with local radiative relaxation, not nonradial stability; this note addresses exactly that missing step.

## Physical hypothesis and prediction

Can angular symmetry break spontaneously in the self-screened configuration, producing a rotating structure or native mode hierarchy? Same dimensionless relativistic action, triplet F=h(r)n and singlet s(r), fixed sphere radius R, wave speed 1; V=(h²-1)²/4+k(h²-1)s²/2+b s⁴/4+d s⁶/6, b>k², d>=0. Use regular perturbations with homogeneous Dirichlet wall. The kinetic Hessian is the identity, so a spatial Hessian eigenvalue lambda has physical squared frequency lambda*(c sqrt(lambda_material) v)^2 in U40 units; negative eigenvalues imply exponential growth, not a rotation frequency. No arithmetic data enter.

For J>=1 use orthonormal vector spherical harmonics nY, grad_S Y/sqrt(L), n×grad_S Y/sqrt(L), L=J(J+1), and scalar Y. Under simultaneous internal/spatial rotations these give complete vector+scalar decomposition on each shell. Multiply radial amplitudes by r for the flat dr norm. Componentwise angular Laplacian has polar matrix [[L+2,-2sqrt(L)],[-2sqrt(L),L]] (differentiate n and Y on unit sphere), axial value L. Its two polar eigenvalues are J(J-1) and (J+1)(J+2), as expected for orbital angular momenta J-1,J+1. Potential Hessian radial triplet = a+2h², tangent = a, scalar = S, cross radial/scalar = C, with a=h²-1+k s², S=k(h²-1)+3b s²+5d s⁴, C=2khs. Thus in order radial, tangent polar, scalar:
H_J=-I*d²/dr² + [[(L+2)/r²+a+2h²,-2sqrt(L)/r²,C],[-2sqrt(L)/r²,L/r²+a,0],[C,0,L/r²+S]].
Axial operator T_J=-d²/dr²+L/r²+a. J=0 retains only radial and scalar with L=0. Regularity at zero is the finite-energy regular solution; numerical transformed amplitudes vanish at r=0.

Three structural stability results, not just finite samples:
1. For a positive screened stationary solution h,s, H_0 is nonnegative. Subtract diagonal stationary operators (-d²+2/r²+a) and (-d²+k(h²-1)+b s²+d s⁴), which annihilate rh and rs respectively. Each has nonnegative quadratic form on compactly supported test functions by the scalar positive ground-state transform. Remaining multiplication matrix is 2[[h²,khs],[khs,b s²+2d s⁴]], PSD by b>k². Extend by form closure to regular Dirichlet domain. This is conditional on positive stationary solution, not a proof that all solutions have this property.
2. T_1 has positive solution rh at zero spectral parameter, hence is nonnegative; T_J >= T_1 for J>=1. For polar H_J-H_1, the angular matrix difference has lowest eigenvalue (sqrt(L)-sqrt(2))*(sqrt(L)+sqrt(2)-2)/r² >=0, with scalar diagonal (L-2)/r². Hence only J=1 polar remains to establish full angular stability. This comparison also holds exactly for the identical centered-difference radial discretization.
3. Differentiate the stationary field w.r.t. a Cartesian translation. The resulting J=1 polar zero solution is (r h',sqrt(2)h,r s'), in the interior, not satisfying the fixed wall. If h'>0,s'<0 and h,s>0, flip the scalar component sign so all off-diagonal entries are nonpositive and this zero solution z has positive components. Then for a compactly supported test vector f, writing f_i=z_i g_i, integration by parts gives Q=integral sum_i z_i² |g_i'|² + sum_{i<j} (-H_ij) z_i z_j |g_i-g_j|² dr >=0. Extension by form closure gives conditional nonnegative full Hessian. Monotonicity is an additional hypothesis, numerically checked on the samples, NOT proven for the continuum branch. Translation is not an allowed exact zero eigenvector with fixed wall. Unscreened controls s=0 require separate scalar check, not this positive-vector transform.

Physical observable: excite a small dipolar displacement of the defect core and measure its oscillation frequency; independently measure the sphere radius and material units. Compare to a quadrupole and to an uncoupled defect. A cavity soft mode should shift with R rather than select a universal log frequency. This prediction uses the stationary configuration only, not U40's full time-dependent background. Parametric growth around a time-dependent radial solution is not excluded.

## Executed receipt

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Fifteen stationary configurations, each solved and tested in five angular blocks (75 lowest eigenvalues); two executions, second includes floating block Schur positivity check on 45 low-J blocks. Final assertions all passed. First seven rows include cavity-size and refinement controls, next five include zero/below-threshold coupling and different positive nonlinear powers, final three are seeded random material controls. In each row base is lowest singlet eigenvalue on the unscreened background, J0,J1,ax1,J2,ax2 are lowest eigenvalues on the final stationary background, and pivot is the smallest block-Schur eigenvalue of the three deciding sectors. Report rounded receipts:

R dx k b d base J0 J1 ax1 J2 ax2 pivot
16 .2 .5 1 0 -.0081109112 .013571216 .0125408215 .0403543586 .101971734 .105639246 24.7942
32 .2 .5 1 0 -.0128654016 .00977069697 .00277398756 .00976913375 .0262742631 .0265035325 25.0002
64 .2 .5 1 0 -.0129853131 .00308144918 .000647859837 .002418505 .00661926731 .00663342585 25
128 .2 .5 1 0 -.0129854056 .000830779786 .000156188711 .000602981258 .00165798159 .00165886308 25
32 .1 .5 1 0 -.0128657519 .00977348217 .00277507372 .00976939101 .0262749682 .0265042766 100
64 .1 .5 1 0 -.0129856769 .00308186492 .000648156521 .0024185204 .00661931414 .00663347338 100
64 .05 .5 1 0 -.012985776 .00308196893 .000648219409 .00241852425 .00661932584 .00663348527 400
32 .1 0 1 0 .00963820813 .00963820813 .00276564476 .00975431033 .026300392 .0265101769 100.001
32 .1 .2 1 0 .00538672804 .00538672804 .00276564476 .00975431033 .026300392 .0265101769 100.001
32 .1 .5 2 0 -.0128657519 .00985211791 .00276975964 .00976087707 .0262893807 .0265076034 100.001
32 .1 .5 1 4 -.0128657519 .00974685127 .00277419861 .00976768267 .0262772722 .0265050277 100
32 .1 .7 1 0 -.0442201318 .0135440565 .00281692717 .00981889667 .0261817845 .0264852174 99.9997
32 .1 .68854 1.76793 0 -.041957486 .0136270079 .00278590968 .0097796213 .026255064 .0265003064 100
32 .1 .48149 1.82699 0 -.0108670879 .00922809937 .00276936564 .00976047304 .0262901209 .0265077636 100.001
32 .1 .66227 1.34978 0 -.0369751534 .0131907444 .00279038983 .00978611498 .0262436043 .0264977795 100

Maximum stationarity residual 5.31e-12, maximum eigenvector residual 1.02e-11. All screened samples have positive sampled h' and negative sampled s'; unscreened s'=0. At R=64, translation-mode interior relative residual (excluding two cells each end) decreases .0005475 -> .0001946 -> .0000653 as dx .2 -> .1 -> .05. Minimum polar frequency squared decreases with cavity size; at fixed dx=.2 doubling R=64->128 changes it by factor .2411 (frequency factor .4910), not a universal logarithmic ladder. Uncoupled control also has a soft dipole, so this is not a distinctive arithmetic effect. The comparison proves all higher angular blocks positive in each numerical model in the sense of floating-point evidence, not interval certification. Positive pivots are not eigenvalue bounds.

## Reproduction code

Save as u41.py, run OPENBLAS_NUM_THREADS=1 python u41.py. As executed:

~~~python
import numpy as np
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import spsolve,eigsh
from scipy.optimize import minimize

def run(R,dx,k,b,d=0):
 n=round(R/dx)-1;dx=R/(n+1);r=dx*np.arange(1,n+1);off=np.full(n-1,-1/dx**2)
 def D(u,right):return (2*u-np.r_[0,u[:-1]]-np.r_[u[1:],right])/dx**2
 def mat(a):return diags([off,2/dx**2+a,off],[-1,0,1],format='csc')
 def F(x):
  u,w=x;h,s=x/r;a=h*h-1
  return -np.array([D(u,R)+(2/r**2+a+k*s*s)*u,D(w,0)+(k*a+b*s*s+d*s**4)*w])
 def E(x):
  h,s=x/r;bond=np.diff(np.column_stack([np.zeros(2),x,[R,0]]),axis=1)
  return dx*(.5*np.sum(bond*bond)/dx**2+sum(h*h+r*r*((h*h-1)**2/4+k*(h*h-1)*s*s/2+b*s**4/4+d*s**6/6)))
 def H(x,J):
  h,s=x/r;L=J*(J+1);a=h*h-1+k*s*s;S=k*(h*h-1)+3*b*s*s+5*d*s**4;C=diags(2*k*h*s);A=mat((L+2)/r**2+a+2*h*h);B=mat(L/r**2+S)
  if J==0:return bmat([[A,C],[C,B]],format='csc')
  T=mat(L/r**2+a);Q=diags(-2*np.sqrt(L)/r**2)
  return bmat([[A,Q,C],[Q,T,None],[C,None,B]],format='csc'),T
 u=r*r/np.sqrt(r*r+2)
 for _ in range(15):u+=spsolve(mat(2/r**2+3*(u/r)**2-1),F(np.array([u,np.zeros(n)]))[0])
 x=np.array([u,np.zeros(n)]);lam,z=eigsh(mat(k*((u/r)**2-1)),k=1,which='SA');z=z[:,0];z*=np.sign(sum(z));z/=max(abs(z/r))
 if lam[0]<0:
  def fg(y):
   x=y.reshape(2,n);return E(x),-dx*F(x).ravel()
  x=minimize(fg,np.array([u,.35*z]).ravel(),jac=True,method='L-BFGS-B',options=dict(gtol=1e-9,ftol=1e-14,maxiter=16000,maxcor=30)).x.reshape(2,n)
  for _ in range(8):x+=spsolve(H(x,0),F(x).ravel()).reshape(2,n)
 res=np.max(abs(F(x)));assert res<1e-8
 h,s=x/r
 def low(A):
  a,v=eigsh(A,k=1,which='SA',tol=1e-10,maxiter=100000);return a[0],np.linalg.norm(A@v[:,0]-a[0]*v[:,0])
 e0=low(H(x,0));e1,t1=map(low,H(x,1));e2,t2=map(low,H(x,2))
 def piv(A,m):
  P=None;vmin=np.inf
  for j in range(n):
   ids=j+n*np.arange(m);B=A[ids,:][:,ids].toarray()
   P=B if P is None else B-np.linalg.inv(P)/dx**4
   vmin=min(vmin,np.linalg.eigvalsh(P)[0])
  return vmin
 pmin=min(piv(H(x,0),2),piv(H(x,1)[0],3),piv(H(x,1)[1],1));assert pmin>0
 assert min(e0[0],e1[0],t1[0],e2[0],t2[0])>0
 hp=np.gradient(np.r_[0,h,1],dx,edge_order=2)[1:-1];sp=np.gradient(np.r_[s[0],s,0],dx,edge_order=2)[1:-1]
 tr=np.r_[r*hp,np.sqrt(2)*h,r*sp];A,T=H(x,1);rr=A@tr
 interior=np.tile((r>2*dx)&(r<R-2*dx),3);terr=np.linalg.norm(rr[interior])/np.linalg.norm(tr[interior])
 print(f'{R=} {dx=} {k=:.5f} {b=:.5f} {d=} base={lam[0]:.9g} residual={res:.3g} J0={e0[0]:.9g} J1={e1[0]:.9g} ax1={t1[0]:.9g} J2={e2[0]:.9g} ax2={t2[0]:.9g} eigres={max(e0[1],e1[1],t1[1],e2[1],t2[1]):.3g} hprime={min(hp):.5g} sprime={max(sp):.5g} trerr={terr:.4g} minpivot={pmin:.6g}',flush=True)
 assert max(e0[1],e1[1],t1[1],e2[1],t2[1])<1e-7
 return e0[0],e1[0],t1[0],e2[0],t2[0]
if __name__=='__main__':
 for R,dx in [(16,.2),(32,.2),(64,.2),(128,.2),(32,.1),(64,.1),(64,.05)]:run(R,dx,.5,1)
 for k,b,d in [(0,1,0),(.2,1,0),(.5,2,0),(.5,1,4),(.7,1,0)]:run(32,.1,k,b,d)
 rng=np.random.default_rng(41)
 for _ in range(3):run(32,.1,rng.uniform(.45,.7),rng.uniform(1,2))
~~~

## Limitations and RESUME HERE — manager handoff

Scoped exact angular comparison and conditional continuum positivity; local numerical evidence for screened stationary branch, independent audit pending. Investigator chose action, boundary, radial branch, couplings, discretization and random seed; no time-dependent nonradial propagation executed. No unconditional monotonicity/continuum convergence proof, global nonlinear stability, physical measurement or novelty claim. No directly interacting RH/golden spirals (none emerged); no arithmetic spectrum or fundamental law. Symmetry modes and defect stability are established physical mechanisms in broad terms. Do not notify for this scoped result. Audit vector harmonic signs and translation solution including wall domain. Next: evolve a J=1 perturbation on the actual time-dependent U40 background, measure finite-time energy transfer against stationary and uncoupled controls; check whether radiative screening triggers parametric angular growth absent from the stationary Hessian. Avoid repeating static sweeps. No changes to shared board; this uniquely named note is the shared manager handoff and preserves concurrent writes.
