# PCE139 — nonlinear threshold drift can have either sign
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact finite-time sensitivity and completed finite-grid controls). P1/G1 OPEN. Manager audit via lane-owned note. No routine notification.

Preflight: AGENTS.md, native RESEARCH_STATE/log/protocol and continuity openings, CI summary 6271a43b49410b29d8ddca3adeb1c5d1571083b5 (unrelated native PASS 349ad60), BOARD opening, CONE_ENERGY opening, MANUSCRIPT opening, integration OBLIGATIONS recent tail through I143. PCE138 full note resumed (commit 465236d391c21705f10a233970d6ab4262dbc433); its reciprocal real wave model is distinct from I143's discrete complex boundary contact. The shared conclusion is that a prescribed resonance need not be selected by feedback; no duplicate arithmetic result claimed. Full prior transcripts, board tail, complete historical archives and current independent CI reconciliation unavailable/not completed. No old gates, workflows, registry, board or schedules changed.

## Exact finite-time susceptibility
Use PCE138's H=(||u_t||²+<u,Lu>+p²+Omega²q²+g tanh(q)<u,fu>)/2 with L=-d²/dx²+1-2b² sech²(bx), e=sqrt(b/2) sech(bx), w²=1-b²>0. |f|<=1, |g|<w², Omega>0; H conserved, positive by the stiffness bound. All coordinates nondimensional in PCE138 units. Define a=<e,fe>, B>0, u(0)=Be, u_t(0)=0, q(0)=g(Q0+Q2), p(0)=0 with Q0=-a B²/(4 Omega²), Q2=-a B²/[4(Omega²-4w²)], Omega != 2w. These are prepared initial data; homogeneous mechanical oscillation removed at first order only.

At fixed finite time, by smooth dependence and g->-g, q->-q parity, q=g(Q0+Q2 cos(2wt))+O_T(g³), u=B e cos(wt)+g² U2+O_T(g⁴). Project on e, x=<e,U2>, obtaining
x''+w² x= -a B[(Q0+Q2/2)cos(wt)+(Q2/2)cos(3wt)], x(0)=x'(0)=0.
Thus x= -a B(Q0+Q2/2)t sin(wt)/(2w) - a B Q2[cos(3wt)-cos(wt)]/[2(w²-9w²)].
At any unperturbed downward zero t_j=(pi/2+2pi j)/w, cos(wt_j)=cos(3wt_j)=0, sin(wt_j)=1, so the implicit function theorem gives t_j(g)=t_j[1-g² C/w]+O_j(g⁴) with
C=a(Q0+Q2/2)/(2w)=a² B²/(16w) * (8w²-3Omega²)/(Omega²(Omega²-4w²)).
Consequently the frequency from any two downward crossings is w+g² C+O_(j,k)(g⁴), with the SAME leading coefficient for all fixed pairs. This is an exact finite-time derivative, not a proof of a periodic nonlinear solution or uniform-in-time expansion. A regression on any fixed finite set of these crossings has the same derivative. C<0 for 0<Omega²<8w²/3 or Omega²>4w², C>0 for 8w²/3<Omega²<4w², C=0 at Omega²=8w²/3 or a=0. Thus at nominal continuum third-harmonic threshold 3w=1, autonomous feedback shifts the inferred third-harmonic frequency to either side at order g², depending on independently changeable mechanical stiffness. Neither positive conserved energy nor geometry imposes a restoring sign. Frequency shift is a phase observable, not by itself a measurement of asymptotic radiation.

Exact controls: f constant leaves span(e) invariant and still has both nonzero shift signs; no continuum capture/radiation is required for the shift. f odd has a=0 by parity and q=0, u=Be cos(wt) exactly for the stated preparation. This falsifies a universal threshold-locking sign for this family, not RH or all nonlinear feedback mechanisms. The coefficient depends on B, Omega, and overlap a; no prime-specific normalization or logarithmic spectrum follows. Physical prediction: at fixed b and calibrated B, measure downward crossing times vs g² on opposite sides of Omega/w=sqrt(8/3), excluding the resonance 2. Compare to constant and odd profiles; independently measure flux through remote cross sections. No universal drift toward the edge. There may still be an amplitude-dependent, separately tuned or slow dissipative feedback mechanism, not established here.

## Executed finite-grid experiment
Actual Python/SciPy container /tmp/pce139.py. Dirichlet domain [-110,110], T=360, velocity Verlet, target w=1/3; b solved from discrete lowest eigenvalue to remove spatial cutoff frequency error, not fitted to measured response. Baseline g=0 subtracted from crossing frequency to remove common timestep dispersion. B=1, g=0,.008,.016,.032, Omega/w=1.5,1.8,3, profiles sech², inverse-square-squared, seeded random symmetric Gaussian sum, constant, odd. Coarse dx=.2 dt=.05 completed all 15 preparations. Fine dx=.1 dt=.025 completed first 10 preparations before command timeout; remaining five fine cases NOT completed. 100 completed full trajectories (25 groups x 4, including repeated baselines), two eigensystems plus root iterations; per-group assertions passed for all 25 emitted groups. Overall command timed out, not a completed whole-script PASS. Finite domain can reflect waves during this horizon; no absorbing boundary, so outgoing flux diagnostic is signed net crossing work, not irreversible escape. Sampled flux is continuum-centered spatial approximation, not an exact discrete flux ledger. Initial mechanical energy differs O(g²), profiles peak normalized not matched overlap. One seed. No laboratory/independent replay.

Table: r=Omega/w, profile; coarse predicted C / observed at .008; fine predicted / observed where completed.
1.5 sech -0.23887756/-0.23868830; -0.23828993/-0.23814311
1.5 power -0.15932902/-0.15923477; -0.15890679/-0.15883927
1.5 random -0.41036654/-0.40985537; -0.41009483/-0.40966318
1.5 constant -0.53571429/-0.53486980; -0.53571429/-0.53497496
1.5 odd 0/0; 0/0
1.8 sech 0.52560048/0.52487738; 0.52430752/0.52330428
1.8 power 0.35057044/0.35033135; 0.34964140/0.34920962
1.8 random 0.90292639/0.90042389; 0.90232853/0.89933989
1.8 constant 1.17872807/1.17427888; 1.17872807/1.17363826
1.8 odd 0/0; 0/0
3 sech -0.31770716/-0.31770497; not completed
3 power -0.21190760/-0.21190997; not completed
3 random -0.54578750/-0.54576614; not completed
3 constant -0.7125/-0.71246231; not completed
3 odd 0/0; not completed.
For nonzero coefficients at g=.008 maximum relative discrepancy among completed groups <0.0044. Fine sech r=1.5 vs 1.8 observed C arrays [-.23814311,-.23775068,-.23617646] vs [.52330428,.52004815,.50769564]. Fine signed net outward flux /g⁴ at x=±20: [.25169621,.24680580,.22824119] vs [1.50966333,1.56240634,1.78253746]. Corresponding continuum-projected energies /g⁴: [.56364434,.55324382,.51324601] vs [3.23308350,3.32895199,3.72299119]. These are finite-time threshold preparations, not proof of asymptotic above/below threshold emissions. Constant/odd controls had projected energy/g⁴ <6e-19; tiny signed flux reflects exponentially small bound-mode tail and discretization. Max sampled total H drift coarse 3.857e-6 fine 9.640e-7 exceeds some tiny modal energies; not an energy conservation precision certificate for those signals. No uniform-in-time detuning or depletion claim. No prime/zeta inputs, outputs or discovery; conventional perturbation mechanism, no literature novelty asserted.

## Reproduction (executed command timed out after 25 completed groups)
The following is the actual algorithm, with optional fine-grid truncation to the first 10 groups so the completed subset can be replayed. The original attempted all 15 at each grid; stop after the reported subset if replay time is limited.

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
rng=np.random.default_rng(139)
cs=rng.uniform(.2,1,4)
cases=[(r,f) for r in [1.5,1.8,3.] for f in ['sech','power','random','constant','odd']]
for dx,dt in [(.2,.05),(.1,.025)]:
 L=110.;T=360.;x=np.linspace(-L,L,round(2*L/dx)+1)[1:-1];n=len(x);w=1/3;off=-1/dx**2
 def eigen(b,vec=False):
  diag=2/dx**2+1-2*b*b/np.cosh(b*x)**2
  return eigh_tridiagonal(diag,np.full(n-1,off),select='i',select_range=(0,0),eigvals_only=not vec)
 b=brentq(lambda b:eigen(b)[0]-w*w,.92,.97,xtol=1e-13)
 lam,vec=eigen(b,True);e=vec[:,0]/np.sqrt(dx);e*=np.sign(e[n//2]);diag=2/dx**2+1-2*b*b/np.cosh(b*x)**2
 prof={'sech':1/np.cosh(b*x)**2,'power':(1+x*x)**-2,'random':sum(c*(np.exp(-(x-z)**2/2)+np.exp(-(x+z)**2/2)) for c,z in zip(cs,[0.,1.,2.,3.])), 'constant':np.ones_like(x),'odd':np.tanh(b*x)/np.cosh(b*x)}
 for r,fname in cases:
  f=prof[fname]/max(abs(prof[fname]));a=dx*np.dot(f,e*e);O=r*w
  g=np.array([0.,.008,.016,.032]); q0=-a/(4*O**2);q2=-a/(4*(O**2-4*w*w));pred=a*(q0+q2/2)/(2*w)
  u=np.tile(e[:,None],(1,len(g)));v=np.zeros_like(u);q=g*(q0+q2);p=np.zeros_like(q)
  def op(u):
   z=diag[:,None]*u;z[1:]+=off*u[:-1];z[:-1]+=off*u[1:];return z
  def acc(u,q):return -op(u)-f[:,None]*u*g*np.tanh(q),-O*O*q-.5*g*(1-np.tanh(q)**2)*dx*np.sum(f[:,None]*u*u,axis=0)
  def energy(u,v):return .5*dx*np.sum(v*v+u*op(u),axis=0)
  def H():return energy(u,v)+.5*(p*p+O*O*q*q)+.5*g*np.tanh(q)*dx*np.sum(f[:,None]*u*u,axis=0)
  h0=H();drift=0.;aa,aq=acc(u,q); prev=dx*(e@u); crossings=[[] for _ in g];flux=np.zeros(len(g));i=np.argmin(abs(x-20));j=np.argmin(abs(x+20))
  def J():return -(v[i]*(u[i+1]-u[i-1])-v[j]*(u[j+1]-u[j-1]))/(2*dx)
  oldJ=J()
  for k in range(round(T/dt)):
   v+=dt/2*aa;p+=dt/2*aq;u+=dt*v;q+=dt*p;aa,aq=acc(u,q);v+=dt/2*aa;p+=dt/2*aq
   cur=dx*(e@u)
   for l in np.flatnonzero((prev>0)&(cur<=0)):
    crossings[l].append((k+prev[l]/(prev[l]-cur[l]))*dt)
   prev=cur
   newJ=J();flux+=dt/2*(oldJ+newJ);oldJ=newJ
   if k%100==0 or k==round(T/dt)-1:drift=max(drift,max(abs(H()-h0)))
  freqs=np.array([2*np.pi/np.polyfit(np.arange(len(z)),z,1)[0] for z in crossings]); coeff=(freqs[1:]-freqs[0])/g[1:]**2
  pu=u-e[:,None]*(dx*(e@u));pv=v-e[:,None]*(dx*(e@v));Ec=energy(pu,pv)
  print(dx,dt,r,fname,'a',a,'pred',pred,'obs',coeff,'flux/g4',flux[1:]/g[1:]**4,'Ec/g4',Ec[1:]/g[1:]**4,'drift',drift,flush=True)
  if abs(pred)>1e-8:assert abs(coeff[0]/pred-1)<.06,(r,fname,coeff,pred)
  else:assert max(abs(coeff))<1e-6
  assert drift<2e-5
print('assertions passed')
~~~

RESUME HERE: conventional reciprocal wave threshold route does not independently select arithmetic frequencies; no additional routine drift sweeps. Seek a distinct geometry with internal scale symmetry and derive a dimensionless spectral ratio or an explicit obstruction without preset arithmetic lengths. If pursuing slow geometric motion, first derive its equation from a specified conservative energy and test whether an equilibrium exists independently of input stiffness; do not treat the present scalar q as a freely evolving b. Manager audit requested. No RH implication.
