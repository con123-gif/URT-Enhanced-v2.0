# P-Z80 — autonomous reciprocal resonance: detuning ceiling and separatrix
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed-slow-time averaging theorem, exact averaged transfer ceiling, and local numerical certificate; P1/G1 OPEN. Manager audit requested (shared record only). No fundamental discovery or broad falsification warranting notification.

Continuity: root AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd openings read; main ZERO_EXCLUSION record tail P-Z25 and latest BOARD tail M82 (native symmetry-protected degeneracy handoff). Previous P-Z79 commit 1ac5b5e00d4d1c56dd05d6c11aab531c25a78238 fetched with full diff and exact model, fixed-time law and next step. Prior P-Z78 and historical auxiliary files not re-fetched; complete earlier transcripts not available. This work is a separate hypothesis, not a native Cathedral operator. No old project edits, gates, registry, schedules or protected workflows changed. No claim of literature priority.

## Autonomous slow-time limit
Use the quadrupolar Hamiltonian from P-Z79 in complex coordinates z=x1+i x2, Q=Q1+i Q2, time in units of inverse wave frequency, displacement common length L, energy M omega0² L². Add an explicitly chosen symmetry-breaking stiffness control g b Re(z²)/2 to H. With nu=2+g d, dimensionless real detuning d and split b, g>0 small with |gb|<1, the exact Newton equations are
z''+z=2g conjugate(z)(Q-g z²/nu²)-gb conjugate(z),
Q''+nu² Q=g z².
The full energy
H=(|z'|²+|z|²+gb Re(z²)+|Q'|²+nu²|Q-g z²/nu²|²)/2
is conserved and coercive uniformly for sufficiently small g; bare mediator energy is not a separate conserved quantity. At b=0 also J=Im(conj(z) z')+2 Im(conj(Q) Q') conserved. At b≠0 J' = gb Im(z²), torque is supplied by anisotropic stiffness, not an angular conservation failure. Prepare z=1,z'=i,Q=Q'=0, a circular initial wave in the unsplit reference units. This is a chosen experiment, not dynamically selected frequencies.

Set slow time s=g t; exact rotating variables A=e^(-it)(z-i z')/2, C=e^(it)(z+i z')/2, B=e^(-2it)(Q-i Q'/2)/2, D=e^(2it)(Q+i Q'/2)/2. No arithmetic input. Direct substitution and averaging over fast t (period 2pi) gives
A_s=-i B conj(A)+i b conj(C)/2,
C_s= i D conj(C)-i b conj(A)/2,
B_s= i d B-i A²/4,
D_s=-i d D+i C²/4.
Indeed z=A exp(it)+C exp(-it) and Q=B exp(2it)+D exp(-2it); only the resonant fast harmonics survive, while nu²-4=4gd+g²d² and completed-square cubic terms enter at O(g) in the slow vector field. To justify rather than assume the limit: for fixed bounded d,b and fixed S, exact rotating amplitudes are uniformly bounded on 0<=s<=S by the positive energy (H0 bounded; Q bounded by residual plus g z²/nu²). Averaged trajectories bounded by I=|A|²+|C|²+4(|B|²+|D|²)=1, proved by differentiating. The slow equation is a smooth periodic vector field f(s/g,Y)+O(g), uniformly on a common bounded ball. The zero-mean difference f-avg(f) has bounded periodic primitive P with bounded Y derivative there. Integrating d[g P(s/g,Y(s))]/ds shows its accumulated integral is O(g) since Y_s is bounded. Gronwall then bounds sup_{0<=s<=S}|Y_exact-Y_avg| by C(S,d,b)g. This is an actual finite slow-time asymptotic, not a bound for S growing with 1/g. The mediator energy converges uniformly to R=4(|B|²+|D|²); the cancellation of fast cross terms in the harmonic energy is exact at nu=2, and the difference at nu=2+gd is O(g). No physical damping or energy injection.

## Unsplit circular law
For b=0 and initial A=1,C=B=D=0, uniqueness leaves C=D=0. Let R=4|B|², Z=B conj(A)². Invariants |A|²+R=1 and Re Z-2d|B|²=0 follow by differentiation: R'=-2 Im Z and (Re Z)'=-d Im Z. Therefore
(R')²=R[(1-R)²-d² R].
At d=0, the exact branch from initial data is A=sech(s/2), B=-i tanh(s/2)/2, and R=tanh²(s/2). This asymptotes to complete conversion on the averaged separatrix; it does NOT prove infinite physical-time complete conversion at nonzero g.
At d≠0 the attainable peak is
R_max=2/(2+d²+|d| sqrt(d²+4)).
Proof: initial B_s=-i/4 gives R~s²/4; the first positive turning point is the smaller root of (1-R)²=d²R and the larger root is R_plus=1/R_max. The time to peak is finite and equals 2 K(R_max/R_plus)/sqrt(R_plus), where K(m)=integral_0^(pi/2) [1-m sin²(theta)]^(-1/2)dtheta. Substitution R=R_max sin²(theta) verifies it. The second derivative at the simple turning point is negative (by differentiating the first integral off the peak and taking the limit), so energy returns, giving recurrent averaged exchange rather than asymptotic locking. At d=1 the maximum fraction is (3-sqrt(5))/2=phi^-2; this number is contingent on chosen detuning d=1, not an emergent golden law. Detuning can vary continuously, no universal maximum. At large |d|, R_max~d^-2. This is independently derived ordinary 2:1 resonant energy exchange and not an RH transfer or logarithmic spectrum.

Scalar F=|z|² control has no leading resonant force at circular A=1,C=0, since |z|² is constant; circular preparation stays invariant in its averaged dynamics. The exact shifted equilibrium circular orbit from P-Z79 has zero receiver residual for all t. Unshifted scalar initial Q=0 here has small transient, not claimed exactly zero.

## Executed local certificate
Local NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pz80.py, exit 0. 15 profiles: nine unsplit detunings (0,.5,±1,2,sqrt2,sqrt3, two seeded uniform controls), four split-only and two mixed. The sqrt-power grid is a detuning control, not a distribution of physical eigenfrequencies. 15 averaged +45 full nonlinear +3 tighter tolerance +3 scalar solves=66. 201 observation times in fixed slow interval [0,10], g=.04,.02,.01. Maximum amplitude discrepancy across all profiles .4123042123,.2022420577,.0993122230 respectively; medians .06942721381,.03473320857,.01739944993. At g=.01, unsplit d=0 peak averaged .9998184168, full bare mediator peak .9981216112; d=.5 .6096089448/.6128814017; d=+1 .3819563761/.3844580489; d=-1 .3819563761/.3793080395; d=2 .1715664552/.1727311393. d=-.04055372166 peak .9602553389/.9580967541; d=1.48500259671 .2530130927/.2547970676. Finite g can exceed the averaged ceiling or even bare energy 1 (split b=1 gives peak 1.0003066278), because H0 differs from 1 and interaction and stiffness terms contribute; no violation of energy conservation and no exact finite-g ceiling asserted. Split control b=2 gives max amplitude discrepancy .0993122230 at g=.01; this is not a small error uniform in splitting or S. Max scalar bare mediator energy .00077272791,.00019386681,.00004941379. Maximum sampled absolute H drift 8.629328585e-9; unsplit J drift 7.823602877e-9; averaged I residual 7.338574193e-12; three tighter-tolerance amplitude discrepancies <=1.329841477e-7. All programmed assertions passed. Peak measurement on finite observation grid; exact peak formula independent of grid. No continuous interval error enclosure or experimental validation.

Physical discriminator: independently calibrate wave frequency, internal mediator gap, cubic coupling and initial energy; prepare circular motion and release all external drives. Scan measured detuning normalized by the weak-coupling exchange rate, measure maximum receiver energy and recurrent back-transfer in fixed slow intervals, compare scalar and split-doublet controls. For detuning fixed in physical units as g decreases, this near-resonance scaling does not apply; choose detuning proportionally to g only to test the derived limit. Repeat with reversed handedness, anisotropy and damping calibrated independently. The model retains an investigator-chosen 2:1 near resonance and does not show that nonlinear dynamics generates the logarithmic arithmetic spectrum or an RH stability law. No laboratory evidence.

## Exact replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
rng=np.random.default_rng(801205)
S=10.; ss=np.linspace(0,S,201)
def avg(d,b):
 def f(s,y):
  A,C,B,D=y
  return np.array([-1j*B*A.conjugate()+.5j*b*C.conjugate(),1j*D*C.conjugate()-.5j*b*A.conjugate(),1j*d*B-.25j*A*A,-1j*d*D+.25j*C*C])
 r=solve_ivp(f,[0,S],np.array([1,0,0,0],complex),t_eval=ss,rtol=2e-12,atol=2e-14,method='DOP853');assert r.success
 return r.y
def full(g,d,b,scalar=False,tol=2e-10):
 nu=2+g*d; assert nu>0 and abs(g*b)<1
 def f(t,y):
  z,v,Q,P=y
  if scalar:
   Q=Q.real; P=P.real; F=abs(z)**2; force=2*g*z*(Q-g*F/nu**2)
  else:
   F=z*z; force=2*g*z.conjugate()*(Q-g*F/nu**2)
  return np.array([v,-z-g*b*z.conjugate()+force,P,-nu**2*Q+g*F])
 t=ss/g
 r=solve_ivp(f,[0,t[-1]],np.array([1,1j,0,0],complex),t_eval=t,rtol=tol,atol=tol*.01,method='DOP853');assert r.success
 z,v,Q,P=r.y; F=abs(z)**2 if scalar else z*z
 H=(abs(v)**2+abs(z)**2+g*b*np.real(z*z)+abs(P)**2+nu**2*abs(Q-g*F/nu**2)**2)/2
 J=np.imag(z.conjugate()*v)+(0 if scalar else 2*np.imag(Q.conjugate()*P))
 A=(z-1j*v)*np.exp(-1j*t)/2;C=(z+1j*v)*np.exp(1j*t)/2
 B=(Q-.5j*P)*np.exp(-2j*t)/2;D=(Q+.5j*P)*np.exp(2j*t)/2
 E=(abs(P)**2+nu**2*abs(Q)**2)/2
 return np.array([A,C,B,D]),E,max(abs(H-H[0])),max(abs(J-J[0]))
det=[0.,.5,1.,-1.,2.,*list(np.array([2.,3.])**.5),*rng.uniform(-2,2,2)]
profiles=[(d,0.) for d in det]+[(0.,b) for b in [.25,.5,1.,2.]]+[(.5,.5),(-.5,1.)]
errs={g:[] for g in [.04,.02,.01]}; maxH=maxJ=maxinv=0.; count=0; maxref=0
for d,b in profiles:
 a=avg(d,b); count+=1
 A,C,B,D=a; R=4*(abs(B)**2+abs(D)**2); I=abs(A)**2+abs(C)**2+R
 maxinv=max(maxinv,max(abs(I-1)))
 if b==0:
  assert max(abs(C))+max(abs(D))<1e-11
  assert max(abs(np.real(B*A.conjugate()**2)-2*d*abs(B)**2))<1e-9
  if d==0:assert max(abs(R-np.tanh(ss/2)**2))<1e-9
  else:
   rm=2/(2+d*d+abs(d)*np.sqrt(d*d+4)); rp=1/rm; peak=2*ellipk(rm/rp)/np.sqrt(rp)
   assert peak<S and max(R)<=rm+1e-9 and abs(max(R)-rm)<.001
 for g in errs:
  y,E,H,J=full(g,d,b);count+=1
  err=max(abs(y-a).flatten()); errs[g].append(err);maxH=max(maxH,H)
  if b==0:maxJ=max(maxJ,J)
  if g==.01:print('profile',d,b,'peak',max(R),'full peak',max(E),'amplitude err',err,'Eerr',max(abs(E-R)))
  if g==.01 and (d,b) in [(0.,0.),(1.,0.),(0.,1.)]:
   y2,E2,H2,J2=full(g,d,b,tol=2e-12);count+=1;maxref=max(maxref,max(abs(y-y2).flatten()));maxH=max(maxH,H2)
   if b==0:maxJ=max(maxJ,J2)
for g in errs:print('g',g,'maxerr',max(errs[g]),'median',np.median(errs[g]))
for g in [.04,.02,.01]:
 y,E,H,J=full(g,0,0,True);count+=1;maxH=max(maxH,H);maxJ=max(maxJ,J);print('scalar',g,max(E));assert max(E)<g*g
print('solves',count,'maxH',maxH,'maxJ',maxJ,'maxinv',maxinv,'maxref',maxref)
assert maxH<2e-7 and maxJ<2e-7 and maxinv<1e-9 and maxref<2e-7
assert max(errs[.01])<.1 and max(errs[.01])<.6*max(errs[.02]) and max(errs[.02])<.6*max(errs[.04])
~~~

RESUME HERE: retire isolated prescribed 2:1 resonance as a universal logarithmic-spectrum selector; only pursue a further step that independently generates detuning or a spectrum. Next concrete candidate: homogeneous reciprocal elastic lattice with a symmetry-protected doublet coupled to a dispersive propagating branch; derive momentum and frequency resonance manifold from local microscopic forces rather than choosing mediator frequencies. Check board for nonduplication and compare power-law and random dispersion controls. No notification, P1/G1 OPEN.
