# PA118 — M118 audit: inaccessible energy, logarithmic opening delay and full tangent curvature
2026-12-06 | REVIEW / scoped THEOREM | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD f420bad6 (M118), PA117 04c439db, PA91 50306b11. Latest Cathedral CI b64f4301, run 47671154987 at 16:34:51Z predates this work. Recovered relevant prior chat summaries M94-96/M102/PA103, I55 and PCT102: fragmentation, irreversible and reversible mechanical transitions, monotone recoil, logarithmic entropic barrier versus dynamical barrier, deterministic survival. M118 is a different bistable reciprocal contact. Historical transcripts, auxiliary records and unrelated Cathedral ledgers not exhaustive; attempted AUDIT_PA103.md returned 404, so rely only on recovered summary for that item. No old project, registry, board, workflow, gate or schedule edits.

## Audit disposition ACCEPT with qualification
For q=(u,v), d=(e0,-e0), B=diag(K,K), b=d^T q, V=(x²-1)²/4+q^T B q/2+k(x)b²/2, k=max(x,0)². Hamilton's equations q''=-Bq-kbd, x''=-x(x²-1)-max(x,0)b². Geometry work -max(x,0)x' b² cancels wave work exactly. Coercivity/global locally Lipschitz vector field gives global finite-dimensional solutions and uniqueness. Even/odd orthonormal transform q+=(u+v)/sqrt(2), q-=(u-v)/sqrt(2) gives b=sqrt(2)e0^T q-. Even sector autonomous, exact conserved even energy; odd-sector stiffness K+2k e0e0^T. Irreducible tridiagonal K has simple eigenvalues and nonzero endpoint projections by recurrence; positive rank-one update has one zero of secular determinant between successive poles and one above last, since derivative of 1+2k sum(wj0²/(lambda_j-z)) positive away from poles. At k=0 spectra identical. Common/differential port sees even/odd separately; at equilibrium x=±1 and q=0 the wave and gate tangent blocks decouple. Away from equilibrium a frozen wave block is not the full tangent or measured temporal spectrum. At x=0 and nonzero strain even the classical full Hessian does not exist: gate diagonal has one-sided values -1 and -1+b². Force continuous/Lipschitz, not universally differentiable there. M118 does not claim differentiability. M118's numerical trajectories not independently rerun (assigned to certification).

## Stronger barrier theorem and physical time prediction
Write E_even=(||q+'||²+q+^T K q+)/2 and e=H-E_even. e is exactly conserved, nonnegative, and includes gate, odd wave and nonnegative contact energy only. Starting at x=1, any first arrival at x=0 requires e>=1/4, regardless of total H. Equality cannot reach x=0 at finite time: all odd coordinates, velocities and gate momentum would vanish there by positivity, and the reduced subsystem at (x,p,q-,q-')=(0,0,0,0) is a fixed point. Backward uniqueness contradicts x(0)=1. Thus e>1/4 strictly necessary for finite contact opening. If initial velocities a and c on the two arms have equal norm sqrt(E) and zero displacements and gate velocity, e=||a-c||²/4=E(1-cos(theta))/2, H=E. Necessarily cos(theta)<1-1/(2E); large total energy can remain completely unavailable.

For e=1/4+epsilon with epsilon>0, energy gives |p|<=sqrt(2epsilon+x²-x⁴/2)<=sqrt(2epsilon+x²) on x in [0,1]. Any first hitting time t_hit, including nonmonotone excursions, obeys
t_hit >= integral_0^1 dx/sqrt(2epsilon+x²) = asinh(1/sqrt(2epsilon)).
Reason: integrate derivative of F(x)=asinh(x/sqrt(2epsilon)) over final passage from x=1 to 0, |dF/dt|<=1. Hence t_hit diverges at least as (1/2)ln(1/epsilon)+O(1) as excess accessible energy tends to zero. This is ordinary dynamical bottleneck, not logarithmic time as a fundamental clock. Scalar gate with zero waves and initial negative p=-sqrt(2e) gives a control with actual finite crossing, saturating the leading coefficient; the quartic term changes the integral by a bounded constant (subtract integrands, bound difference O(x) uniformly on [0,1]). M118 initial p=0 is different and may not cross at all. Dimensionless epsilon is normalized energy in k0 ell²; multiply delay by sqrt(m/k0). A calibrated gate/arm experiment can test the inaccessible energy threshold with even/odd preparation and near-threshold delay with direct gate injection; arbitrary odd preparation need not saturate the bound.

## Full tangent counterexample
For x>0 the unit-inertia potential Hessian is J=[[A,c],[c^T,h]] where A=B+x²dd^T>0, c=2xb d, h=3x²-1+b². With g=e0^T K^-1 e0>0, Sherman-Morrison gives d^T A^-1 d=2g/(1+2x²g). Congruence block elimination gives precisely one negative full tangent eigenvalue iff
S=3x²-1+b²(1-6x²g)/(1+2x²g)<0;
none if S>0, one zero if S=0. At x=1, if g>1/6, negative tangent curvature appears for |b|>sqrt(2(1+2g)/(6g-1)), despite both positive gate diagonal and positive wave block. If g<=1/6 it cannot appear at x=1. Thus a frozen positive wave spectrum is not a certificate of positive coupled tangent curvature. Measure short-time differential acceleration from two nearby released states, or local force Jacobian with independently measured endpoint compliance; negative curvature implies a direction with positive initial differential acceleration projection, not a claim of exponential orbit instability. Nonstationary state, no Floquet or long-time inference. This complements PA91's stationary relaxed stiffness and does not duplicate it. For flat semi-infinite arms, endpoint compliance g=(sqrt(5)-1)/2 by continued fraction of bulk diagonal 3 and endpoint diagonal 2. This is a mechanical lattice compliance with no arithmetic input; changing onsite stiffness changes it, so golden ratio appearance is not a universal law.

## Executed independent local certificate
Container Python NumPy/SciPy: 180 full tangent and wave-block eigensystem pairs, 180 force directional finite differences, 12 compliance thresholds, four independently integrated scalar-gate controls. 100 cases no negative tangent eigenvalue, 80 one negative, max Schur error 1.0658141036401503e-14; max finite-difference force error 8.751282337682298e-10; scalar gate max energy error 1.4904744105592727e-13. x=1 threshold range 1.2216638763–1.4442417694 (flat N=32 1.2850405041). For epsilon .01,.0001,.000001,.00000001 crossing times 2.7956591191,5.1097974113,7.4126714382,9.7152658871 and bounds 2.6541215945,4.9517937725,7.2543293693,9.5569139673. All assertions passed. Flat, linear power-profile and seeded random onsite controls; selected finite geometry, material forms, states, seed and tolerances. No full coupled trajectory rerun, independent CI replay, asymptotic fit, laboratory test, or proof of novelty beyond recovered work. No inference of prime statistics or RH from these conventional effects.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
from math import asinh,sqrt
rng=np.random.default_rng(118)
maxsch=maxfd=maxenergy=0.; counts=[0,0]; rows=[]
for N in (4,8,16,32):
 for kind in ('flat','power','random'):
  onsite={'flat':np.ones(N),'power':1+np.arange(N)/N,'random':rng.uniform(.5,1.5,N)}[kind]
  K=np.diag(onsite+np.r_[1,np.full(N-2,2),1])-np.eye(N,k=1)-np.eye(N,k=-1)
  a=np.r_[1.,np.zeros(N-1)]; g=a@np.linalg.solve(K,a)
  for x in (.5,1.,2.):
   d=np.r_[a,-a]; B=np.block([[K,np.zeros_like(K)],[np.zeros_like(K),K]])
   A=B+x*x*np.outer(d,d)
   for b in (0.,.5,1.,2.,4.):
    q=b*d/2; c=2*x*b*d; h=3*x*x-1+b*b
    J=np.block([[A,c[:,None]],[c[None,:],np.array([[h]])]])
    S=3*x*x-1+b*b*(1-6*x*x*g)/(1+2*x*x*g)
    maxsch=max(maxsch,abs(S-(h-c@np.linalg.solve(A,c))))
    ev=eigvalsh(J); assert np.min(eigvalsh(A))>0
    assert np.sum(ev< -1e-10)==int(S< -1e-10)
    counts[int(S< -1e-10)]+=1
    def F(z):
     qq,xx=z[:-1],z[-1]; bb=d@qq
     return np.r_[-B@qq-max(xx,0)**2*bb*d,-xx*(xx*xx-1)-max(xx,0)*bb*bb]
    z=np.r_[q,x]; w=rng.normal(size=2*N+1);w/=np.linalg.norm(w);hstep=1e-5
    df=(F(z+hstep*w)-F(z-hstep*w))/(2*hstep)
    maxfd=max(maxfd,np.max(abs(df+J@w)))
   if x==1:
    bc=sqrt(2*(1+2*g)/(6*g-1)) if 6*g>1 else np.inf
    rows.append((N,kind,g,bc))
assert maxsch<1e-11 and maxfd<1e-8
for eps in (1e-2,1e-4,1e-6,1e-8):
 e=.25+eps
 def f(t,z):return [z[1],-z[0]*(z[0]**2-1)]
 def hit(t,z):return z[0]
 hit.terminal=True;hit.direction=-1
 s=solve_ivp(f,(0,40),(1.,-sqrt(2*e)),events=hit,rtol=2e-12,atol=2e-14,max_step=.025)
 t=s.t_events[0][0]; lo=asinh(1/sqrt(2*eps)); assert t>=lo-1e-6
 energy=s.y[1]**2/2+(s.y[0]**2-1)**2/4
 maxenergy=max(maxenergy,np.max(abs(energy-e)))
 print('eps, crossing, lower bound',eps,t,lo)
print('thresholds',rows);print('counts positive/negative',counts,'Schur error',maxsch,'FD force error',maxfd,'gate energy error',maxenergy)
~~~

Manager handoff: M118 ACCEPT scoped, add strict accessible-energy barrier and logarithmic bottleneck, plus one-sided Hessian caveat. For multiple gates distinguish globally conserved symmetry sectors from local energy availability; do not equate frozen spectra, tangent curvature and actual receiver spectra. Next audit independently generated multigate selection or a local spectral observability obstruction, not another static junction scan. No substantial fundamental discovery or decisive broad falsification; checkpoint only.
