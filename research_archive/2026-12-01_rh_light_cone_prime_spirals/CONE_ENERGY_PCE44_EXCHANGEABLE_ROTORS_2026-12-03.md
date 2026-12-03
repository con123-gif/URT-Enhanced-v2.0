# PCE44 — exchangeable angular momentum: exact collective mode selection and full gyroscopic spectral product
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified mechanical model. P1/G1 OPEN. Manager handoff, no BOARD edits. Preflight root AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity 61459cfd, BOARD a088d721 (M45), CONE_ENERGY 66f5f61a, PCE43 commit ac666a3683f7fb96fe5106276e0446b5d33a79ef read in full; SCATTERING 9a87e999, LOG_TIME 0e476ebd, PRIME_GEOMETRY 48eb3546 reviewed for overlap. M45 assigns native inertia-independent observable/exclusion; this is not M45 sign defects or scattering's wave-action trapping. Latest separate Cathedral summary eee51632 reports FAIL at 15:28:27 UTC, run 47131723862, ac666a3, many named native gates. Cause not diagnosed; no gate/CI/workflow modification under the explicit separate-project directive. No CI acceptance claimed. General method already known: Simo, Lewis & Marsden, Stability of Relative Equilibria I, Arch Rational Mech Anal 115 (1991) 15–59, https://www.cds.caltech.edu/~marsden/bib/1991/03-SiLeMa1991/SiLeMa1991.pdf (bibliographic search and contents checked; no full-paper analysis or novelty claim). Auxiliary historical records not exhaustive.

## Native model, actual exchange, and global minima

Extend PCE43's signed radial sliders q_i and axial rotors theta_i by torsional springs. Positive diagonal radial mass M; K=diag(a)+B^T diag(c)B, a,c>0, B open-chain incidence; D=diag(m_i)>0; I_i(q)=I0_i+m_i q_i^2>0; torsional link energies k_e(1-cos((B theta)_e)), k_e>0. The ideal constraint/transmission realizes independent radial kinetic energies and angular inertia as in PCE43. Hamiltonian

H=p^T M^-1 p/2+q^T K q/2+sum_i P_i^2/(2 I_i(q))+V(theta).

Equations q'=M^-1 p, p'=-Kq+Dq times componentwise (P_i/I_i)^2, theta_i'=P_i/I_i, P'=-B^T diag(k) sin(B theta). Thus individual momenta exchange under real reciprocal torque; total P=sum P_i exactly conserved because B1=0. Energy exactly conserved in the ideal autonomous system. Units: theta dimensionless, I mass*length^2, m mass, K energy/length^2, k energy, P angular momentum. lambda from K v=lambda D v has units time^-2. Numerical inputs nondimensionalized using independent energy, length, mass units; no prime or zeta data.

Write J0=sum I0_i, S=q^T D q, J=J0+S. Weighted Cauchy-Schwarz gives sum P_i^2/I_i=P^2/J+sum (P_i-P I_i/J)^2/I_i exactly. Let lambda0=min eig(K,D)>0; connected tridiagonal chain gives simple lowest eigenvalue, choose D-unit v0. At fixed S, minimum elastic energy lambda0 S/2 attained only q=+-sqrt(S)v0 for S>0. Since V>=0 and vanishes exactly when all angles equal mod 2pi (connected graph), the global minimization at fixed total P is precisely scalar minimization of lambda0 S/2+P^2/(2(J0+S)) for S>=0. This is strictly convex for P!=0; at P=0 linear increasing. Therefore

P_c=J0 sqrt(lambda0), S_star=max(0, |P|/sqrt(lambda0)-J0).
q_star=+-sqrt(S_star)v0, J_star=J0+S_star, Omega=P/J_star, P_i*=Omega I_i(q_star).

All these minima are actual relative equilibria of the equations: angles co-rotate at Omega, torques vanish, and (K-Omega^2 D) q_star=0. Above threshold the common physical angular speed is pinned exactly to sign(P) sqrt(lambda0) at every total momentum, while deformation grows linearly in excess |P| in squared D-norm. Unlike PCE43, the spatial direction is fixed by the lowest generalized eigenvector for ALL excess charges, not merely near onset. No independently prepared local charges enter. This is a native collective selection law, but lambda0 is ordinary independently variable material stiffness/mass, not an arithmetic frequency.

Exact energy identity at fixed P, with H_star its minimum:
H-H_star = p^T M^-1 p/2 + q^T(K-Omega^2 D)q/2
 + Omega^2 (J-J_star)^2/(2 J) + sum_i (P_i-P I_i/J)^2/(2 I_i) + V(theta).

Derive by completing the angular squares and using P=Omega J_star and q_star^T(K-Omega^2D)q_star=0. Every term nonnegative. Minima are isolated modulo common rotation and the two distinct signs when S_star>0; compact small boundary in reduced coordinates and strict energy minimum imply Lyapunov stability at fixed total P, including threshold, where quadratic curvature vanishes but higher-order energy is positive. No attraction, spontaneous relaxation or generic capture implied. Below threshold the zero-radial branch is stable; above threshold the zero-radial co-rotating branch has negative radial stiffness and exponentially growing radial mode (radial and angular linearizations decouple at q=0). The exact energy law applies with arbitrary positive radial masses and arbitrary positive connected torsional links. Disconnected/k=0 control retains extra conserved local P_i, so the total-charge minima remain mathematical minima but need not be accessible from a particular fixed-local-charge sector; do not infer dynamics from constrained minimization.

## Full gyroscopic response: a protected dimensionless relative product

Small perturbations about aligned co-rotation use x=delta q and alpha=delta theta in a frame rotating at Omega. Let I=diag(I_i(q_star)), C=diag(2 Omega m_i q_star,i), A=K-Omega^2D and L=B^T diag(k) B. The quadratic Lagrangian (up to constant and total derivative) is
  xdot^T M xdot/2 + alphadot^T I alphadot/2 + x^T C alphadot - x^T A x/2 - alpha^T L alpha/2.
First-order total-charge constraint 1^T I alphadot+1^T C x=0. Choose U any basis for 1^T I U=0, alpha=U y+1 z. Eliminate zdot=-1^T C x/J_star (cyclic Routh reduction at zero perturbation charge). Reduced system W u''+G u'+R u=0, u=(x,y), with
W=diag(M,U^T I U), G=[[0,-CU],[U^T C,0]], R=diag(A+C11^T C/J_star,U^T L U).
For |P|!=P_c on minimizing branch both W,R positive definite. For above threshold, in D-scaled coordinates radial R has eigenvalues lambda_j-lambda0 for j>0 and 4 lambda0 S_star/J_star for j=0: rank-one update exactly along v0's scaled direction. Hence even with gyroscopic coupling all 2n-1 reduced positive frequencies exist, by positive definite conserved quadratic energy (generator similar to skew-symmetric matrix). Polynomial det(W z^2+G z+R) has leading det W and constant det R, so product_j omega_j^2=det R/det W. Do NOT ignore gyroscopic coupling for individual frequencies.

Angular product det(U^T L U)/det(U^T I U)=J_star tau/prod I_i, with tau any principal cofactor of L (positive; connected). Proof: generalized L,I has one zero eigenvalue, remaining eigenvalues are the quotient by the I-orthogonal constant direction. Coefficient of t in det(L+t I) is tr(adj(L) I)=tau J_star since adj(L)=tau 11^T, while determinant also equals prod I_i * t * product_j>0(t+mu_j).

Compare squared products Q(P)=prod_j [omega_j(P)/omega_j(0)]^2 for the SAME material and radial masses; global cyclic mode excluded in both.
Below threshold: Q=prod_j(1-Omega^2/lambda_j), Omega=P/J0.
Above threshold:
Q = (4 S_star/J0) * prod_(j>0)(1-lambda0/lambda_j) * prod_i(I0_i/I_i(q_star)).
All radial masses and all torsional spring coefficients cancel exactly, despite their effect on individual frequencies. Both branch limits vanish at threshold. With r=|P|/P_c, C0=prod_(j>0)(1-lambda0/lambda_j)>0:
Q(r)=2 C0(1-r)+O((1-r)^2) below, 4 C0(r-1)+O((r-1)^2) above. Thus one-sided slope magnitudes have exact ratio 2:1, independent of all material parameters within this simple-minimum model. This is a generic centrifugal symmetry-breaking result, not the zeta spectrum or an RH law. Log product log(Q)/2 has generic coefficient 1/2 on both sides. No frequency is protected against arbitrary K,D scaling. Nonzero radial mode selection and universal slope ratio survive exchange but do not provide arithmetic hierarchy.

Physical test: independently calibrate K,D,I0,M,k and total angular momentum via each rotor's measured speed/inertia; prepare aligned co-rotating branches with radial deflection predicted independently, release with angular drives disengaged. Monitor individual torque and P transfer, total P, radial shape, common angular velocity, and all small-impulse radial and angular spectral modes (multiple ports to avoid dark modes). Vary total P across threshold, repeat same reference at P=0 after changing radial masses or torsional springs, measure Q and its two one-sided slopes. Compare pinned speed with independent static generalized eigenvalue. Controls: uniform, generic spatial power laws and randomized positive stiffness/inertia, no fitting. Ideal constraints, friction-free approximation, branch preparation not relaxation, finite size, small-signal spectroscopy away from exact soft point, connected positive torsional graph and simple lowest mode required. Finite energy does not imply arithmetic selection. Laboratory validation and independent audit outstanding.

## Executed certificate

Local Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1. Nine native chain profiles (n=2,5,9, each uniform, power, random), 189 full gyroscopic relative spectral-product comparisons (including near threshold, three radial/torsion variations per profile), 189 independent energy-completion checks with random phase/charge states, 18 nonlinear full canonical integrations with variable individual angular momenta, 301 sampled times per trajectory. All final assertions passed; no failed preliminary assertion. Maximum absolute log-squared-product error 4.20996571e-13, energy-identity absolute error 1.77635684e-14, sampled relative energy drift 3.07420756e-13, total angular momentum relative drift 5.95914103e-16. Maximum individual momentum exchange over each trajectory ranged 0.002076799874828561 to 0.0028407963631216226 (dimensionless); pinned-speed predictions ranged 0.9015609363267673 to 1.0672112952294037. Actual angular momenta integrated, not fixed by construction. Sampled stability not interval proof; exact Lyapunov result above. No laboratory or CI certificate. Investigator chose model, nondimensional units, parameter ranges, seed and perturbations without fit.

~~~python
import numpy as np
from scipy.linalg import eigh, null_space, eigvals, block_diag
from scipy.integrate import solve_ivp
rng=np.random.default_rng(441203)
errors=np.zeros(4); ns=ne=nd=0; exchanges=[]; thresholds=[]
for n in [2,5,9]:
 j=np.arange(1,n+1,dtype=float); B=np.diff(np.eye(n),axis=0)
 for kind in ['uniform','power','random']:
  if kind=='uniform': a,c,m,I0,k=np.ones(n),np.ones(n-1),np.ones(n),np.ones(n),np.ones(n-1)
  elif kind=='power': a,c,m,I0,k=j**.3,j[:-1]**.4,j**.2,j**(-.3),j[:-1]**(-.6)
  else: a,c,m,I0,k=[rng.uniform(.5,1.5,size) for size in [n,n-1,n,n,n-1]]
  K=np.diag(a)+B.T@np.diag(c)@B; D=np.diag(m); L=B.T@np.diag(k)@B
  lam,V=eigh(K,D); l=lam[0];v=V[:,0];v*=np.sign(v.sum()); J0=I0.sum();Pc=J0*np.sqrt(l);thresholds.append(np.sqrt(l))
  def ground(P):
   S=max(0.,abs(P)/np.sqrt(l)-J0); q=np.sqrt(S)*v; I=I0+m*q*q; Om=P/I.sum();return q,I,Om
  def H(q,p,th,P,M):return .5*np.sum(p*p/M)+.5*q@K@q+.5*np.sum(P*P/(I0+m*q*q))+np.dot(k,1-np.cos(B@th))
  def modes(P,M,k2):
   q,I,Om=ground(P); J=I.sum(); U=null_space(I[None,:]);C=np.diag(2*Om*m*q);cc=C@np.ones(n)
   R=K-Om**2*D+np.outer(cc,cc)/J; LL=B.T@np.diag(k2)@B
   A=block_diag(R,U.T@LL@U); W=block_diag(np.diag(M),U.T@np.diag(I)@U)
   G=np.block([[np.zeros((n,n)),-C@U],[U.T@C,np.zeros((n-1,n-1))]])
   d=2*n-1; Jmat=np.block([[np.zeros((d,d)),np.eye(d)],[-np.linalg.solve(W,A),-np.linalg.solve(W,G)]])
   e=eigvals(Jmat); w=np.sort(e.imag[e.imag>0]);assert len(w)==d and np.max(abs(e.real))<1e-9
   det=np.log(w).sum()*2; direct=np.linalg.slogdet(A)[1]-np.linalg.slogdet(W)[1];assert abs(det-direct)<1e-8
   return det
  for M,k2 in [(np.ones(n),k),(j**.6,k*j[:-1]**.3),(rng.uniform(.4,2,n),k*rng.uniform(.4,2,n-1))]:
   base=modes(0.,M,k2)
   for r in [.5,.99,.999,1.001,1.01,1.5,3.]:
    P=r*Pc;q,I,Om=ground(P);S=q@D@q
    observed=modes(P,M,k2)-base
    if r<1: pred=np.log1p(-Om**2/lam).sum()
    else: pred=np.log(4*S/J0)+np.log1p(-l/lam[1:]).sum()+np.log(I0/I).sum()
    err=abs(observed-pred);errors[0]=max(errors[0],err);assert err<1e-8;ns+=1
    qx=rng.normal(size=n);p=rng.normal(size=n);th=rng.normal(size=n);Px=rng.normal(size=n);Px+=(P-Px.sum())/n
    Ix=I0+m*qx*qx; J=Ix.sum(); Jstar=I.sum()
    predE=.5*np.sum(p*p/M)+.5*qx@(K-Om**2*D)@qx+.5*Om**2*(J-Jstar)**2/J+.5*np.sum((Px-P*Ix/J)**2/Ix)+np.dot(k,1-np.cos(B@th))
    diff=H(qx,p,th,Px,M)-H(q,np.zeros(n),np.zeros(n),Om*I,M)
    err=abs(diff-predE); errors[1]=max(errors[1],err);assert predE>=-1e-11 and err<1e-10;ne+=1
  for r in [.8,1.4]:
   P=r*Pc;q,I,Om=ground(P);M=j**.3;pert=rng.normal(size=n);pert-=pert.mean();pert*=.002/np.linalg.norm(pert)
   q0=q+1e-4*rng.normal(size=n);p0=np.zeros(n);th0=np.zeros(n);P0=Om*I+pert;y0=np.r_[q0,p0,th0,P0]
   def rhs(t,y):
    x,p,th,Px=y.reshape(4,n);speed=Px/(I0+m*x*x)
    return np.r_[p/M,-K@x+m*x*speed**2,speed,-B.T@(k*np.sin(B@th))]
   sol=solve_ivp(rhs,(0,30),y0,method='DOP853',rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,30,301));assert sol.success
   E0=H(q0,p0,th0,P0,M);drift=max(abs(H(*y.reshape(4,n),M)/E0-1) for y in sol.y.T);pd=np.max(abs(sol.y[3*n:].sum(axis=0)-P))/abs(P)
   errors[2]=max(errors[2],drift);errors[3]=max(errors[3],pd);assert drift<1e-9 and pd<1e-11
   ex=np.max(abs(sol.y[3*n:]-P0[:,None]));assert ex>1e-4;exchanges.append(ex);nd+=1
   assert np.max(np.linalg.norm(sol.y[:n]-q[:,None],axis=0))<.03
print('cases spectrum energy trajectories',ns,ne,nd,'errors',errors,'exchange range',min(exchanges),max(exchanges),'threshold range',min(thresholds),max(thresholds))
~~~

RESUME HERE: exact universal slope ratio, pinned angular speed and collective direction selection are generic mechanical effects, not independent arithmetic evidence. Manager audit requested (especially fixed-charge gyroscopic reduction and tree cofactor). Retire further centrifugal model parameter sweeps. Next investigate whether a physically native scale-invariant scattering observable retains any signed spectral invariant under changes of local dynamical inertia, with independently specified incoming/outgoing flux and generic controls, subject to nonoverlap with SCATTERING and manager lanes. No substantial fundamental discovery or broad decisive falsification this run. No routine notification. Prior evidence, protected workflows and schedules unchanged.
