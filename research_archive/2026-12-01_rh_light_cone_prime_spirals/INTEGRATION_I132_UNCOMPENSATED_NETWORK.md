# I132 — uncompensated identical onsite oscillators: ground-state exchange ratio is not geometrically protected (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analysis, pending manager audit; P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 525ad66e (M133 accepts I131), manuscript 9e4e2981, obligations f61678e9, I131 bf422c1b. Native CI summary 33e43dd5 PASS for bdb986f unrelated to this experiment. Searched board/manuscript/obligations for uncompensated, degree compensation, trimer, DNLS/Bogoliubov and recovered Nov 30–Dec 1 geometry/energy discussions plus Dec 4–5 oscillator results. Prior I131 imposed degree compensation; prior confined triangle and geometry-selected sqrt(2) modes were not this identical-onsite nonlinear ground-state limit. Historical and auxiliary retrieval incomplete; no literature novelty claim. Manager M133 requested removing compensation. No arithmetic values in dynamics.

## Autonomous physical model and exact discrimination

Three conservative modes with identical bare onsite linear rate w, identical nonlinear coefficient c>=0, real reciprocal nearest-neighbor hoppings g,h>0. H=wN+c sum_i n_i^2+b^* A b, A=[[0,-g,0],[-g,0,-h],[0,-h,0]], n_i=|b_i|², N=sum n_i=1. Choose w>sqrt(g²+h²) for positive H. Canonical i b'=w b+A b+2c diag(n)b, dimensionless time tau=E0*t/S, physical action S and energy E0. H,N conserved by autonomous Hamiltonian and global phase symmetry. No onsite degree correction. This is a conventional conservative coupled-mode effective theory, not a fundamental field derivation.

At fixed N=1 a ground state can be chosen b=r positive real. Phases align to minimize each negative hopping term; positive occupation minimizes c sum n_i²-2g sqrt(n1 n2)-2h sqrt(n2 n3) on simplex. A minimizer cannot have a zero component: connected path has a zero adjacent to positive n; transferring O(epsilon) occupation into it lowers hopping by O(sqrt(epsilon)) while losses are O(epsilon) (scale all previously positive occupations by 1-epsilon). For c>0 the objective is strictly convex because the geometric mean is concave; unique occupation minimizer, unique relative phases. For c=0 the smallest eigenvalue of A is simple with strictly positive eigenvector. Compactness/uniqueness imply continuous dependence on c. Stationary equation A r+2c r³=mu r, norm r=1; common rotation b=e^(-i(w+mu)tau)r. No claim of autonomous relaxation to this minimizer: prepare and independently calibrate it.

Set B=A+diag(2c r²-mu), C=B+diag(4c r²). Then B r=0; for real z, z^T B z=g r1 r2 (z1/r1-z2/r2)^2+h r2 r3 (z2/r2-z3/r3)^2. Thus B is positive on r-perp, with kernel span(r). Linearized real perturbation u+i v in rotating frame satisfies u'=Bv, v'=-Cu, action constraint r^T u=0; global phase quotient. With u=B^(1/2)y, r^T y=0, y''=-B^(1/2) C B^(1/2)y. Positive frequencies are square roots of two positive eigenvalues of that symmetric operator, in physical units E0/S. This yields independently calibrated work channels rather than identifying carrier rates as exchange rates.

Fixed geometry g=h=1: c=0 gives eigenvalues of A (-sqrt(2),0,sqrt(2)), so two positive exchange frequencies sqrt(2),2sqrt(2), ratio 2. As c->infinity, comparing minimum with uniform occupation shows sum(n_i-1/3)^2=O(1/c) since hopping term is bounded, so r_i->1/sqrt(3). Off-diagonal B fixed; diagonal follows B r=0 and tends to path degrees. Consequently B tends to L with nonzero eigenvalues 1,3; C/c ->(4/3)I. Ordered small-signal then strong-nonlinearity limit gives omega_+/omega_->sqrt(3). The two endpoints differ despite identical physical topology, equal links and identical onsite laws within each sample. Even geometry plus equal onsite rates and ground-state coherence do not protect a universal nontrivial exchange ratio against changes of nonlinearity in this class. Does not rule out symmetry-protected degeneracies or other physical laws. No claim of monotonicity (indeed intermediate ratio exceeds 2). No arithmetic inference.

Bare onsite receiver energy F_i=w n_i+c n_i²; interaction energy b*Ab is separate. P_i=(w+2c n_i)n_i', units E0²/S. At linear order n_i'=2r_i u_i'. Divide P_i by independently calibrated 2r_i(w+2c r_i²), apply the pseudoinverse of B^(1/2), project onto eigenvectors of B^(1/2) C B^(1/2). This isolates the two y' channels at first order. Prepare small generic phase perturbation; measure phase/intensity and rates, not an imposed spectral fit. Compare linear, varying nonlinear, inverse-power and random link controls. Real implementation requires negligible pump/loss and calibration of hopping/nonlinear shifts; changing c while holding other quantities fixed is an experimental control, not a first-principles selection of c. Linearization valid for fixed finite windows in small-amplitude limit; no assertion of exact nonlinear spectral atoms or infinite-time phase locking.

## Executed local certificate

Python/NumPy/SciPy DOP853 in container, exit 0, 12 full complex-amplitude integrations, 6 profiles, 2 initial phase amplitudes. w=3, g=1, h=1 with c=0,.5,4,32; inverse h=2^(-1.5), random h=.4566823840001698 seed 132 at c=4. Predicted angular peaks: (1.41421356,2.82842712), (1.56353823,3.18672932), (2.60355335,4.99619726), (6.63420113,11.73791267), (1.65775799,4.19689973), (1.88180082,4.28353791). Measured finite-window peak ratios respectively 2,2.03875,1.91875,1.77,2.5325,2.27625; identical bins at both amplitudes. Equal-link ground-state central occupation changes from .5 to .34307249 at c=32. Both work channels nonzero RMS. Max sampled H error 1.7926993223227328e-11, N error 1.6140422332000526e-12, max relative frequency discrepancy .0002717765830211327. All programmed assertions passed. Selected material controls, prepared states, finite window length chosen from independently calculated linear frequency (100 slow periods), one random scalar, same solver tolerance, zero-padded Hann periodograms not independent extra resolution, no laboratory/CI replay. Root residual and positivity asserted; proof of minimizer from convexity separate. No physical power measurement, only simulated derivatives. Numerical runs do not independently prove the strong-c asymptotic limit.

Executed replay:
~~~python
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
rng=np.random.default_rng(132)
profiles=[('equal',1,1,c) for c in [0,.5,4,32]]+ [('inverse',1,2**-1.5,4),('random',1,float(rng.uniform(.2,2)),4)]
maxH=maxN=maxerr=maxref=0
for name,g,h,c in profiles:
 A=np.array([[0.,-g,0],[-g,0,-h],[0,-h,0]])
 w=3.; eig,U=np.linalg.eigh(A); r0=abs(U[:,0]); mu0=eig[0]+2*c/3
 def eq(z):
  r=z[:3];return np.r_[A@r+2*c*r**3-z[3]*r,r@r-1]
 guess=np.ones(3)/np.sqrt(3) if c>1 else r0
 z=root(eq,np.r_[guess,mu0],tol=1e-11).x;r=z[:3];mu=z[3];assert min(r)>0 and max(abs(eq(z)))<1e-10
 B=A+np.diag(2*c*r*r-mu); C=B+np.diag(4*c*r*r)
 b,V=np.linalg.eigh(B);assert abs(b[0])<1e-10 and b[1]>0
 Bs=(V[:,1:]*np.sqrt(b[1:]))@V[:,1:].T; Bi=(V[:,1:]/np.sqrt(b[1:]))@V[:,1:].T
 nu,Q=np.linalg.eigh(Bs@C@Bs);pred=np.sqrt(nu[1:]);Q=Q[:,1:];assert min(pred)>0
 T=100*2*np.pi/pred[0];t=np.linspace(0,T,8193);dt=t[1]-t[0];peaks0=None
 for eps in [2e-3,5e-4]:
  x0=r*np.exp(1j*eps*np.array([1.,-.3,-.7]))
  def rhs(t,x):return -1j*(A@x+(2*c*abs(x)**2-mu)*x)
  s=solve_ivp(rhs,(0,T),x0,t_eval=t,method='DOP853',rtol=2e-11,atol=2e-12);assert s.success
  x=s.y;n=abs(x)**2;H=w*n.sum(0)+c*(n*n).sum(0)+np.real(np.sum(x.conj()*(A@x),axis=0));N=n.sum(0)
  nd=2*np.real(x.conj()*(-1j*(A@x)));P=(w+2*c*n)*nd
  obs=Q.T@Bi@(P/((w+2*c*r*r)*2*r)[:,None]);freq=2*np.pi*np.fft.rfftfreq(8*len(t),dt);spec=abs(np.fft.rfft(obs*np.hanning(len(t)),n=8*len(t),axis=1))**2
  peaks=freq[np.argmax(spec[:,1:],axis=1)+1];err=max(abs(peaks/pred-1));he=max(abs(H-H[0]));ne=max(abs(N-1));maxH=max(maxH,he);maxN=max(maxN,ne);maxerr=max(maxerr,err)
  assert err<.004 and he<1e-7 and ne<1e-8 and min(np.sqrt(np.mean(obs**2,axis=1)))>1e-7
  if peaks0 is not None:maxref=max(maxref,max(abs(peaks/peaks0-1)))
  peaks0=peaks
  print(name,g,h,c,eps,'n',r*r,'pred',pred,'peaks',peaks,'ratio',peaks[1]/peaks[0], 'H',he,'N',ne,flush=True)
print('max',maxH,maxN,maxerr,maxref,'all assertions passed')
~~~

RESUME HERE: manager audit simplex interior/convexity, B weighted ground-state transform, action quotient, strong-c limit and physical work projections. Retire uncompensated trimer as universal-ratio generator. Next distinct investigation if assigned: symmetry-protected mode degeneracy versus nonzero reciprocal energy-exchange observables with independently derived boundary geometry; avoid repeat trimer sweeps and check Zero Exclusion/Cone Energy lanes first. I107 pending. No broad decisive falsification or new fundamental discovery; no notification. Previous research, protected workflows, physical gates and schedules untouched.
