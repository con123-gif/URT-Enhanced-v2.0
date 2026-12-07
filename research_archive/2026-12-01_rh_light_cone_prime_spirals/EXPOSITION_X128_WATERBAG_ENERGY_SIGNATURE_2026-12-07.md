# X128 — Positive total energy is not positive wave energy (M127 waterbags)
2026-12-07; Research Synthesis/Exposition. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result and executed numerical certificate. P1/G1 OPEN. No fundamental discovery claim.

Continuity: fresh BOARD blob 33edf68499972df4ba51abefe930cc33560f0365, M127 assignment (prepared kinetic moments vs full distribution, positive total energy vs indefinite perturbation energy). X127 commit 22bc53ec465c047ac4362d2dabdbde522a88546c is a distinct spin trimer; M127 already derived dispersion, conservation and ran nonlinear small-amplitude contours. This note adds the wave-energy signature and its measurable near-cutoff scaling; not a duplicate nonlinear growth scan, smooth susceptibility calculation or independent audit of manager derivation. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd read (first sections of long Cathedral records); CI summary d68c6824 PASS for earlier 968cc34 only. Historical auxiliary records and conversations not exhaustively retrieved. No board edit, other specialist assignments, gate changes or schedules changed.

Hypothesis: a positive total conserved energy might force all oscillation modes to carry positive incremental energy, or force instability to be accompanied by positive incremental wave energy. Both implications are false in M127's independently generated conservative plasma. No prime or zeta input.

Let s = (-1,1,-1,1)/(4w), V=(-u-w,-u+w,u-w,u+w), k>0, and A_x=s·v-1. Each smooth periodic contour v_j obeys v_{j,t}+(v_j²/2)_x=A, with mean A=0. Hence each mean v_j is separately conserved before contour overturning. Set v=V+eta with zero means (fixed contour means); total H=mean[s·v³/6+A²/2]. Its exact change from equilibrium is Q+C, where Q=mean[sum_j s_j V_j eta_j²/2 + A²/2] and C=mean[sum_j s_j eta_j³/6]. The linear term vanishes at fixed means. H itself is positive for valid nonnegative distributions; Q need not be. Mean kinetic energy in the equilibrium remains 1/2 for all matched profiles, but the bulk moment cannot determine Q because it does not determine the contour velocities. Q is exactly conserved by the linear contour equations, not separately by the general nonlinear dynamics.

For eta=2 Re(p exp(ikx)), Q=p*G p, G=diag(s V)+ss^T/k²; M=-ik diag(V)+1 s^T/(ik). Direct multiplication M*G+GM=0: the diagonal commutator of ss^T cancels the diagonal-metric interaction terms; remaining rank-one terms cancel since sum s=0 (or directly). For an eigenmode with eigenvalue lambda, 2 Re(lambda) Q=0. Thus every exponentially growing or decaying pure mode has zero quadratic energy, despite a nonzero electric field: the field's positive energy is canceled by the negative incremental kinetic contribution. This is a perturbation-energy statement, not zero total energy or negative particle kinetic energy. For a single real sinusoid C is zero at preparation (not generally during nonlinear evolution).

For overlap u<w all s_j V_j>0 so G positive definite. For separated streams u>w there are two negative diagonal entries. The positive rank-one addition leaves either one or two negative eigenvalues away from the cutoff; the determinant lemma yields det(G)/det(diag(s V))=1+sum(s_j/V_j)/k²=1-1/D, D=k²(u²-w²). Hence exactly one negative eigenvalue at 0<D<1 and two at D>1; at D=1 one zero and one negative. A positive conserved total energy neither rules out exponential growth nor implies positive quadratic energy in a linearly stable system.

Normalize density Fourier amplitude s·p=1, eigenvalue lambda=-i omega. For real nonzero omega, p_j=1/[k(omega-k V_j)]. Define dielectric epsilon(omega)=1-(1/k) sum s_j/(omega-k V_j). At a simple density-visible root, Q=omega epsilon'(omega)/k². With a=ku,b=kw,y=omega²,S=2(a²+b²)+1, epsilon=P(y)/B(y), P=y²-Sy+D(D-1), B=(y+D)²-4a²y. In separated stable D>1 the lower root lies below the first positive pole (a-b)²: P(0)>0 and P((a-b)²)=-[(a-b)²+D]<0. The upper root lies above the second pole by the same sign argument. Therefore B>0 at both roots, Q_low<0 and Q_high>0 (Q=2y P'(y)/(k² B(y))). At fixed k approaching D=1 from above, y_low~(D-1)/S_c and Q_low~ -2(D-1)/k². Thus at k=2 the negative wave energy per unit squared density Fourier amplitude vanishes linearly with slope -1/2 while the frequency vanishes as a square root. This slope depends on amplitude normalization and k, is not a universal arithmetic critical threshold. On the unstable side, the corresponding real exponential modes have exactly zero Q. No claim of a universal spectrum or an RH proof.

Physical discriminator: prepare equal density/second-moment velocity distributions with separated and overlapping streams; excite small calibrated density-visible modes separately. Track both the incremental kinetic and electric-field energy using independently calibrated distribution measurements, not field energy alone. At matched density Fourier amplitude predict opposite incremental energy signs for two stable separated-stream branches and zero leading-order net energy for the growing eigenmode. The single-mode preparation preserves contour means. Physical energy density unit n0 m (ell omega_p)^2; k dimensionless; frequency unit omega_p. For small physical dimensionless density coefficient alpha multiply Q by |alpha|². Close to marginality, the required energy resolution scales with |D-1| |alpha|²; finite-amplitude nonlinear corrections, smoothing of distributions, collisions, and experimental error can dominate. No claim of nonlinear stability or laboratory realization.

Executed local Python/NumPy/SciPy certificate, two deterministic runs compared byte-for-byte using cmp. 14 matrices, 56 normalized eigenvectors, 168 matrix-exponential observations from seeded complex initial states. Profiles matched M127 including inverse-power/random coefficient controls, and six new bracketing cutoff values at k=2. No primes used. Matrix metric identity residual 1.1102230246251565e-16, sampled conserved-Q error 4.263256414560601e-14, spatial sampled energy formula residual 3.552713678800501e-15, dielectric signature residual 8.260059303211165e-13. All assertions passed. For k=2 power profile D=3: frequencies .800687865 and 3.059231757, Q=-.767486174 and +3.300819507. Random profile D=1.104322544: frequencies .098450849 and 3.447605674, Q=-.051665274 and +5.433336806. At D=1.1,1.01,1.001, Q_low=-.049544437,-.004995482,-.000499955; Q_low/(D-1) approaches -.5. Corresponding stable frequencies .096181542,.029024607,.009133685. Below cutoff D=.9,.99,.999 growth rates .086217457,.028709868,.009123732 with Q zero to printed precision. Overlap controls all G eigenvalues positive. These are investigator-selected parameters, single random scalar, not broadband spectral controls; linearized discontinuous equilibria, finite time and finite grid, no independent nonlinear solver/lab/CI verification. No literature novelty claim; negative-energy waves are conventional plasma physics.

Reproduce: save following as x128.py; python x128.py twice, compare stdout.
```python
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(127)
profiles={'overlap':.5,'gap':.9,'power':np.sqrt(1-2**-4),'random':rng.uniform(.9,.98)}
for eps in [.1,.01,.001]:
 for sign in [-1,1]:profiles[f'edge{sign:+d}_{eps}']=np.sqrt((3+(1+sign*eps)/4)/4)
maxmetric=maxenergy=maxwave=maxsig=0.;count=0
for name,u in profiles.items():
 w=np.sqrt(3*(1-u*u)); v=np.array([-u-w,-u+w,u-w,u+w]);s=np.array([-1,1,-1,1])/(4*w)
 for k in ([1,2] if not name.startswith('edge') else [2]):
  M=-1j*k*np.diag(v)+np.outer(np.ones(4),s)/(1j*k);G=np.diag(s*v)+np.outer(s,s)/k**2
  met=np.max(abs(M.conj().T@G+G@M));maxmetric=max(maxmetric,met);assert met<1e-12
  L,P=np.linalg.eig(M); D=k*k*(u*u-w*w); rows=[]
  for j,lam in enumerate(L):
   p=P[:,j]/(s@P[:,j]); Q=float(np.vdot(p,G@p).real);om=1j*lam
   if abs(lam.real)>1e-9:assert abs(Q)<1e-10
   else:
    sig=(om/k**3*np.sum(s/(om-k*v)**2)).real;maxsig=max(maxsig,abs(Q-sig));assert abs(Q-sig)<1e-9
   x=2*np.pi*np.arange(64)/64;z=2*np.real(p[:,None]*np.exp(1j*k*x));A=2*np.real(np.exp(1j*k*x)/(1j*k));q=np.mean(s@(v[:,None]*z*z/2)+A*A/2);maxwave=max(maxwave,abs(q-Q));assert abs(q-Q)<1e-10
   if lam.real>1e-9 or (abs(lam.real)<1e-9 and lam.imag>0):rows.append((round(lam.real,9),round(abs(lam.imag),9),round(Q,9)))
  for _ in range(3):
   p=rng.normal(size=4)+1j*rng.normal(size=4);q0=np.vdot(p,G@p).real
   for t in [0.,1.,4.,8.]:
    q=expm(t*M)@p;err=abs(np.vdot(q,G@q).real-q0);maxenergy=max(maxenergy,err);assert err<1e-9;count+=1
  print(name,k,'D',round(D,9),'inertia',np.linalg.eigvalsh(G).round(7).tolist(),'modes',sorted(rows))
print('samples',count,'maxmetric,maxenergy,maxwave,maxsig',maxmetric,maxenergy,maxwave,maxsig)
```

Manager handoff: Retain energy-sign discriminator, not a second plasma research programme. M127 demonstrates matched bulk moments cannot select the collective spectrum; X128 explains why positive total energy is compatible with instability and with stable negative-energy modes. None produces an autonomous logarithmic/arithmetic spectrum. Independent observable is signed incremental kinetic+field energy, not total energy or amplitude alone. The broad physical hypothesis remains open. No user notification warranted.
