# P-G117 — Dispersion-free reciprocal exterior impedance and conditional tail bound
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-annulus continuum Riccati identity and executed model experiment; infinite native coefficient bounds and radiation lift OPEN. P1/G1 OPEN. Manager handoff M117+. No notification.

Preflight: read AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL (long records excerpts), live BOARD M117 and PRIME_GEOMETRY, PG97, PG102, PG108, PG115 and PG116 exact commit d1f7c2db9431f335b6ac3598278a9c71b9b39d12. CI summary 2026-12-06T15:17:40Z run 47664015349, 01370e0, PASS predates this note; physical gates remain open. PG102 established finite Schur elimination and flux congruence; PG116 local vs remote sensitivity and vacuum mesh dispersion. This run replaces the exterior mesh by continuum radial ODE, without altering the material model. Earlier full transcripts and exhaustive archive not recovered. Separate RH project only; no previous files, board, physical gates, registry, schedules or protected workflows changed.

## Derivation and conditional continuum truncation bound

Use PG108 regularized quadratic form in x=log(r/ell), q=(g,j,h), with dimensionless r thereafter, frequency w=sqrt(1+k²), N=m=3. Write the frequency form q_x^T A q_x+2 q_x^T B q+q^T C q (C includes -w²M). A is real positive diagonal, C real symmetric. Canonical traction p=A q_x+B q. The exact continuum equations are q_x=A^-1(p-Bq), p_x=Cq+B^T q_x. For a fundamental outgoing matrix P=D Q with Q invertible, D_x=C-(D-B^T)A^-1(D-B), symmetric D. This is a full reciprocal coupled equation, not PG115 prescribed one-way forcing.

In vacuum use A0=I, B0=0, C0=U diag(36-w²r²,-w²r²,9-k²r²) U^T. D0=U diag(z H_l'(z)/H_l(z)) U^T, l=6,0,3 and z=wr,wr,kr; third entry -3 at k=0. Define E=D-D0, I=A^-1, J=I(D0-B)-D0,
S=C-C0-D0(I-id)D0+B^T I D0+D0 I B-B^T I B.
Then exactly
r E_r = S-D0 E-E D0-J^T E-E J-E I E.
The vacuum terms cancel analytically, not via discretized vacuum propagation. Use E(R)=0 for a vacuum patch at R. This is the actual finite-cutoff continuum model using an approximate background BVP, no interior FE or fitted tail.

Let F(s,r)=U diag(H_l(k_i s)/H_l(k_i r)) U^T, with threshold scalar ratio (r/s)^3. For positive real arguments the standard Nicholson identity |H_l(z)|²=(8/pi²) integral_0^infty K0(2z sinh t) cosh(2lt) dt implies modulus decreasing in z, since K0 decreases. Thus spectral norm ||F(s,r)||<=1 for s>=r (also at threshold). Multiplying the Riccati difference by F^T and F gives the exact Volterra equation for vacuum patch:
E_R(r)=-integral_r^R F(s,r)^T [S-J^T E_R-E_R J-E_R I E_R](s) F(s,r) ds/s.
It uses transpose, not adjoint; norm bound still holds. This also suggests a sufficient theorem for the limit of patched impedances without assuming a uniform inverse of a large interior scattering matrix.

Assume uniformly for r>=r0 and k in [0,kmax]: ||S||<=s0/r², ||J||<=b0/r², ||I||<=a0. These are independent coefficient-envelope hypotheses, NOT certified for the full native background. Assume continuity in k on each finite interval. On the closed weighted sup ball ||E||_w=sup r²||E(r)||<=M, the integral to infinity maps the ball into itself if
s0/2+(2 b0 M+a0 M²)/(4 r0²)<=M.
Its weighted Lipschitz constant is (2 b0+2 a0 M)/(4 r0²). Its unweighted Lipschitz constant on the same ball is L=(b0+a0 M)/r0². If L<1, Banach gives unique small solution, and the same for each finite R extended by zero beyond R. The residual of the truncated fixed point in the full map comes only from S beyond R, because E_R is zero there. Hence
sup_(r>=r0)||E_infty(r)-E_R(r)|| <= s0/[2 R² (1-L)].
Dominated convergence on finite intervals and this uniform truncation bound imply continuous impedance at k=0 and commuting k->0 and R->infty limits for E at fixed r0. This is a theorem under explicit envelopes for the limit of patched traction, NOT yet an infinite-plane outgoing solution theorem for independently normalized massive amplitudes, which may amplify small local errors. No bound on remote threshold lift follows from this bound alone. A possible check for the native background is analytic tail asymptotics with validated BVP coefficient enclosures.

Illustrative conditional constants r0=24,s0=620,b0=26,a0=1.001,M=400 give ball bound 388.5417<400, weighted contraction .370139, unweighted L=.740278, and error <=.00810 at R384. (The actual values from these formulas can be recomputed; rounding is not a certificate.) The finite sampled coefficient extrema below motivate but do not prove those constants on an infinite domain. For example even r>1536 lies outside the BVP domain. No extrapolation claimed.

Physical discriminator: impose three calibrated complex displacements at r=24 and measure their conjugate tractions. Compare a vacuum exterior, a reciprocal texture, and scalar-only power/random pinning. At fixed independently determined scalar gap, the correction matrix can be measured even at threshold, where scalar flux is zero. The matrix's anti-Hermitian part remains positive semidefinite by the conserved Wronskian current. At R finite, normalize outgoing fundamental Q(R)=id, P(R)=D0(R); then Im_H D(24)=Q(24)^(-*) Im_H D0(R) Q(24)^(-1). This is reciprocal/passive for the exterior and does not imply global stability or arithmeticity. The complex cross traction is a better diagnostic than total flux alone. Units: x dimensionless, traction in quadratic-action units; physical w is w c/ell.

## Executed certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, one PG97 BVP per script with outer=1536, inner=-13, tolerance 1e-8. DOP853 integrations in r with analytic vacuum Hankel baseline; 30 patch runs at tol 1e-9, 3 refined R384 tol 1e-11, six direct fundamental integrations and six independent fine Riccati comparisons at R48/96, total 45 ODE integrations and 154794 RHS evaluations. Direct system uses q,p rather than Riccati. 1800 polarization tests against PG108 form over 45 cases; max relative discrepancy 6.20615e-14. Max direct vs Riccati absolute Frobenius discrepancy 5.54622e-11, independent flux congruence relative discrepancy 1.54151e-10. All symmetry, passivity, vacuum, direct agreement, refinement and polarization assertions passed. No fitted coefficients.

At R384, k=0,.005,.1, native ||E||_F = .06061793307,.06061993767,.05922908139. Native cross E_gh at k=0=.04226074066-.00495008935i; at k=.1=.04151342391-.00219263769i. Power control at k=0 .04226042338-.00495069131i; random pin .04226046540-.00495061596i. Vacuum identically zero (analytic baseline and zero material correction). Native R48/96/192 discrepancy from finer R384, absolute Frobenius:
k=0: .00067594909, 7.48891944e-6, 8.36689544e-8
k=.005: .00067965003, 7.69716415e-6, 9.48455262e-8
k=.1: .00243953080, .00013900377, 8.50381617e-6.
Max R384 tolerance refinement discrepancy 2.34745e-12. Power/random control R96 vs R384 discrepancies at k=.1 .00013898578/.00013898905. Thus a reciprocal cross traction persists without FE vacuum phase dispersion, whereas the finite-frequency correction is more tail sensitive than at exact threshold. Numerical radius differences do not certify a continuum infinite-radius remainder. Sampled envelope maxima (r²||S||,r²||J||,||I||), 301 geomspaced r=24..768 x 3 k x 4 pins =3612 points:
native (610.78611725,25.21147853,1.00000379)
power (610.36940612,25.21147853,1.00000379)
random (610.28321180,25.21147853,1.00000379)
vacuum (0,0,1).
These are samples, not interval bounds. No independent replay, no lab validation, no independent autonomous log spectrum or fundamental RH law. Investigator-selected N, coupling, pins, frequencies, tolerances, cutoff radii. This is a meaningful numerical/analytic method improvement but not a fundamental discovery or decisive general falsification.

## Replay

Use PG97_COMPACT_QUADRUPOLE_GROWTH.md background function verbatim, call sol=background(3,.7,-12,768). Use NumPy, scipy.integrate.solve_ivp, scipy.special.hankel1,h1vp, numpy.linalg.norm. The following is the executed algorithm (reformatted; combined archive package not independently rerun). Set OPENBLAS_NUM_THREADS=1. The PG108 form check can be reproduced independently by evaluating q^T(C+C0)q+2 qx^T B q+qx^T diag(A) qx against Q-w²M with seed117, 40 normal six-vectors per r,k,pin.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import hankel1,h1vp
from numpy.linalg import norm
N=m=3;lam=.7
U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
sol=background(N,lam,-12,768)
aa,bb=np.random.default_rng(961205).uniform(-.25,.25,2)
def coeff(r,k,pin):
 f,v,a,b=sol.sol(np.log(r));s=np.sin(f);c=np.cos(f);e=np.exp(-2*a);de=np.expm1(-2*a);p=lam/r**2
 if pin=='vac':return np.ones(3),np.zeros((3,3)),np.zeros((3,3))
 A=np.array([e+p*N*N*s*s,e,1.]);Vj=(e*N*N*c+2*p*N*N*s*v-p*N*N*c*v*v-2*b*p*N*N*s*v)*c/A[0]-v*v
 B=np.array([[2*p*c*N*N*v*s,2*p*N*s*m*v,-2*e*v],[p*N*v*m*s,0,0],[0,0,0]])
 C=np.array([[de*(m*m+N*N)-2*e*N*N*s*s+p*(1-2*s*s)*N*N*v*v,2*N*m*(de*c-2*np.sin(f/2)**2)+p*c*N*m*v*v,-2*e*N*N*s*c],[0,e*(Vj-N*N)+de*(m*m+N*N)+p*m*m*v*v,-2*e*N*s*m],[0,0,2*e*(v*v+N*N*s*s)]])
 C=C+C.T-np.diag(C.diagonal());C-=(1+k*k)*np.diag([r*r*de+lam*N*N*s*s,r*r*de+lam*v*v,0])
 if pin!='none':
  pp=.12*r*r*(1+(r/2)**2)**-2
  if pin=='random':pp*=np.exp(aa*np.sin(np.log(r))+bb*np.cos(2*np.log(r)))
  C[2,2]+=pp
 return A,B,C
def d0(r,k):
 w=np.sqrt(1+k*k);z=w*r;ds=[z*h1vp(l,z)/hankel1(l,z) for l in [6,0]]
 if k==0:ds.append(-3.)
 else:
  z=k*r;ds.append(z*h1vp(3,z)/hankel1(3,z))
 return U@np.diag(ds)@U.T
def pieces(r,k,pin):
 a,B,C=coeff(r,k,pin);I=np.diag(1/a);D=d0(r,k);J=I@(D-B)-D
 S=C-D@(I-np.eye(3))@D+B.T@I@D+D@I@B-B.T@I@B
 return D,I,J,S
def run(R,k,pin,tol):
 def rhs(r,y):
  E=y.reshape(3,3);D,I,J,S=pieces(r,k,pin)
  return ((S-D@E-E@D-J.T@E-E@J-E@I@E)/r).ravel()
 res=solve_ivp(rhs,[R,24],np.zeros(9,complex),rtol=tol,atol=tol*1e-4,method='DOP853');assert res.success
 E=res.y[:,-1].reshape(3,3);D=d0(24,k)+E
 assert norm(E-E.T)<1e-9
 assert np.linalg.eigvalsh((D-D.conj().T)/(2j)).min()>-1e-8
 return E,res.nfev
def direct(R,k,pin):
 def rhs(r,y):
  Y=y.reshape(6,3);q,p=Y[:3],Y[3:];a,B,C=coeff(r,k,pin);I=np.diag(1/a);w2=1+k*k
  C0=U@np.diag([36-w2*r*r,-w2*r*r,9-k*k*r*r])@U.T
  qx=I@(p-B@q);px=(C+C0)@q+B.T@qx
  return (np.vstack([qx,px])/r).ravel()
 D=d0(R,k);Y=np.vstack([np.eye(3),D]).astype(complex);s=solve_ivp(rhs,[R,24],Y.ravel(),rtol=1e-10,atol=1e-12,method='DOP853');assert s.success
 Y=s.y[:,-1].reshape(6,3);B=np.linalg.inv(Y[:3]);De=Y[3:]@B
 anti=lambda X:(X-X.conj().T)/(2j)
 err=norm(anti(De)-B.conj().T@anti(D)@B)/norm(anti(De));assert err<1e-8
 return De-d0(24,k),err,s.nfev
ks=[0,.005,.1];rows={};nf=0
for p in ['none','power','random','vac']:
 for k in ks:
  for R in ([48,96,192,384] if p=='none' else [96,384]):
   E,n=run(R,k,p,1e-9);nf+=n;rows[p,k,R]=E
  E=rows[p,k,384];print(p,k,norm(E),E[0,2],norm(E-rows[p,k,96]))
  if p=='vac':assert norm(E)<1e-12
for k in ks:
 E,n=run(384,k,'none',1e-11);nf+=n;assert norm(E-rows['none',k,384])<1e-8
 print('tol',k,norm(E-rows['none',k,384]),'cuts',[(R,norm(rows['none',k,R]-E)) for R in [48,96,192]])
for p in ['none','power','random','vac']:
 bounds=[]
 for k in ks:
  for r in np.geomspace(24,768,301):
   D,I,J,S=pieces(r,k,p);bounds.append((r*r*norm(S,2),r*r*norm(J,2),norm(I,2)))
 print('sample constants',p,np.max(bounds,axis=0))
for R in [48,96]:
 for k in ks:
  E,err,n=direct(R,k,'none');F,m=run(R,k,'none',1e-11);nf+=n+m
  print('direct',R,k,norm(E-F),err);assert norm(E-F)<1e-7
print('nfev',nf)
~~~

RESUME HERE: manager audit the conditional contraction constants, transposed propagator, and exact current identity. Next use analytic asymptotic background envelopes or independently verified interval bounds, then derive a *separate* weighted outgoing-amplitude transfer bound (local impedance convergence is insufficient by PG116). No additional radius sweep as primary task. If the envelope cannot be justified without assumptions, state that rather than certify the sampled numbers. Keep P1/G1 OPEN.
