# I134 — reciprocal loading, dark-port leakage and symmetry-restored work (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model; pending manager audit. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD b3962cfd (M135 accepts I133), manuscript 8ca5d42e, obligations 4ee74c2e, I133 29851de4. M135 assigns integration loaded reciprocal back-action; Zero Exclusion native degeneracy/stability. Historical/auxiliary retrieval incomplete; current native CI not checked. No claim of literature priority; no primes, zeta, URT inputs.

## Exact physical discriminator

Extend I133 with two independently coupled conservative resonator loads outside source and receiver, initially empty. Five identical triangles with R=wI-J(ones-I), each restricted by preparation to zero-sum polarization, internal e=w+J. Copy chain C has links (l,g,g,r), l,r>=0 and g>0. H=I_5 tensor R+C tensor I_3, i b'=H b, dimensionless tau=E0*t/S. Choose w>2J+||C|| so H positive. N=1, E0 b*H b conserved. Initial copy fields (0,a,0,-a,0) with ||a||²=1/2. Remove common e rotation; write v=(0,a,0,-a,0), field exp(-iC tau)v. This models a reciprocal coherent load, not dissipative absorption or an external meter.

C v=(l a,0,0,0,-r a), C²v=(0,l²a,0,-r²a,0); (C³v)_middle=g(l²-r²)a. Bipartite parity implies the next middle term is order tau^5. Thus n_middle=g²(l²-r²)² tau^6/72+O(tau^8). Right-load action n_R=r² tau²/2+O(tau^4). Bare receiver power at early times is -e r² tau+O(tau³) in E0²/S units. For l=r, reflection commutes with C and initial state is odd; middle stays exactly dark forever, yet receiver and right load exchange energy: in rotating frame their fields are -a cos(r tau), i a sin(r tau). Right-load bare energy E0 e sin²(r tau)/2 and power (E0²/S)e r sin(2r tau)/2. Thus zero middle-port power does not imply no receiver back-action or no energy exchange. Unilateral load destroys exact dark-port cancellation, with sixth-order onset of middle occupation even though load occupation rises quadratically. For asymmetric couplings the coefficient is nonzero, so darkness cannot hold for all times. No all-time leakage bound or dissipative-load assertion.

For unilateral l=0, r>0, the active four-copy chain has characteristic polynomial x^4-(2g²+r²)x²+g²r², roots ±omega_+, ±omega_-. Their positive-frequency ratio q satisfies q+1/q=(2g²+r²)/(gr)>=2sqrt(2), with equality at r=sqrt(2)g. Hence q>=1+sqrt(2) and it varies continuously, diverging at r/g->0 or infinity. These are rotating-frame field eigenfrequencies, not necessarily all observed work lines; bare work is bilinear in amplitudes and can contain differences of eigenfrequencies. This is a scoped geometry bound, not an arithmetic frequency generator. Equal links happen to give q=(3+sqrt(5))/2; selecting equal links is a preparation/design choice, not autonomous selection of phi or RH.

Bench prediction: calibrate isolated triangular doublet, reciprocal links and action scale; prepare opposite-phase endpoint signals with empty outer loads. Independently measure middle modal population, receiver and load energies and calibrated phase-sensitive current, change one load link while holding interior links fixed, then match both. Test early quadratic vs sixth-order powers over a short-time interval resolved above detector noise, and the mirrored dark-port condition despite nonzero right-load work. Uniform, inverse-square weaker load, random loading, unloaded and matched controls; no calibration to arithmetic. Finite dissipation, symmetry errors, unprepared polarizations, sensor loading, unequal onsite frequencies, nonlinearities and instrumental dynamic range may limit test. Real absorption or continuum loading requires separate model.

## Executed local certificate

Python NumPy/SciPy /tmp/i134.py exit 0. 12 full 15-complex-amplitude DOP853 integrations, six profiles at two tolerances, independent Hermitian eigendecomposition solution comparator. w=3,J=.4,g=.3; seeded random right link .43833481907372407. At tighter tolerance, unloaded/matched middle peak 2.51e-29/1.55e-29; matched load peak .4999999998655, receiver bare-energy range 1.699999999543. Uniform unilateral middle peak .4863725423, inverse-square .01925697984, random .8788125903, unequal bilateral .4020532778. At tau=.05 leading middle coefficient ratios .99993250,.99995359,.99990697,.99993110 respectively. Right-load early coefficient assertions passed. Unilateral field eigenfrequency ratios 2.61803398875,8.12695264840,2.41603068961, all above bound. Max sampled H drift 9.36310762256e-9, norm drift 2.75385525494e-9, amplitude discrepancy vs eigensolution 3.41862669921e-9, tolerance refinement 3.38452292214e-9. All programmed assertions passed. Selected links/initial states, single random sample, finite window, shared Hamiltonian comparator rather than independent physics, no CI or laboratory replay. No actual work-frequency FFT here, no broad decisive falsification.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(134)
w,J,g=3.,.4,.3; e=w+J
R=w*np.eye(3)-J*(np.ones((3,3))-np.eye(3)); a=np.array([1,-1,0])/2
z=np.zeros(3); y0=np.r_[z,a,z,-a,z].astype(complex)
profiles=[('unloaded',0.,0.),('uniform',0.,g),('inverse_square',0.,g/4),('random',0.,float(rng.uniform(.08,.45))),('matched',g,g),('unequal',g/4,g)]
t=np.r_[0.,.05,.1,.2,np.linspace(.25,80,3200)]; mxH=mxN=mxA=mxRef=0.
for name,l,r in profiles:
 C=np.diag([l,g,g,r],1)+np.diag([l,g,g,r],-1)
 H=np.kron(np.eye(5),R)+np.kron(C,np.eye(3)); assert np.linalg.eigvalsh(H)[0]>0
 ev,U=np.linalg.eigh(H); exact=U@((U.T@y0)[:,None]*np.exp(-1j*ev[:,None]*t))
 last=None
 for tol in [2e-10,2e-12]:
  s=solve_ivp(lambda t,y:-1j*H@y,(0,t[-1]),y0,t_eval=t,rtol=tol,atol=tol/100,method='DOP853');assert s.success
  Y=s.y.reshape(5,3,-1); N=np.sum(abs(Y)**2,axis=(0,1)); energy=np.real(np.sum(s.y.conj()*(H@s.y),axis=0)); n=np.sum(abs(Y)**2,axis=1)
  Pmid=2*e*g*np.imag(np.sum(Y[2].conj()*(Y[1]+Y[3]),axis=0)); Pload=2*e*r*np.imag(np.sum(Y[4].conj()*Y[3],axis=0)); Prec=2*e*np.imag(np.sum(Y[3].conj()*(g*Y[2]+r*Y[4]),axis=0))
  errH=max(abs(energy-energy[0]));errN=max(abs(N-1));errA=np.max(abs(s.y-exact));mxH=max(mxH,errH);mxN=max(mxN,errN);mxA=max(mxA,errA)
  assert max(errH,errN,errA)<2e-7
  if last is not None:mxRef=max(mxRef,np.max(abs(last-s.y)))
  last=s.y
  if l==r:assert max(n[2])<1e-20
  else:
   coeff=g*g*(r*r-l*l)**2/72
   ratios=n[2,1:4]/(coeff*t[1:4]**6);assert abs(ratios[0]-1)<.003
  if tol==2e-12:
   print(name,l,r,'midpeak',max(n[2]),'rightloadpeak',max(n[4]),'receiver_span',e*np.ptp(n[3]),'loadpower_rms',np.sqrt(np.mean(Pload**2)),'midpower_rms',np.sqrt(np.mean(Pmid**2)),'early_ratios',ratios if l!=r else None)
   if r>0:assert abs(n[4,1]/(.5*r*r*t[1]**2)-1)<.003
   if l==r and r>0:assert max(n[4])>.1 and e*np.ptp(n[3])>.1
 if l==0 and r>0:
  freq=np.linalg.eigvalsh(C)[[3,4]]; ratio=freq[1]/freq[0]; formula=(2*g*g+r*r+np.sqrt(4*g**4+r**4))/(2*g*r)
  assert abs(ratio-formula)<1e-12 and ratio>=1+np.sqrt(2)-1e-12
  print('frequency ratio',ratio)
print('summary',mxH,mxN,mxA,mxRef,'all assertions passed')
~~~

RESUME HERE: manager audit parity, Taylor coefficients, characteristic polynomial, units and distinction of field vs work frequencies. I107 pending. Retire equal-link golden ratio coincidence as arithmetic evidence; if assigned, independently calibrated distributed reciprocal receiver with continuum load, test whether genuine spectral density rather than one discrete link creates any robust observable. No native degeneracy re-sweep. No fundamental discovery or broad decisive falsification. Old project, board and protected workflows unchanged.
