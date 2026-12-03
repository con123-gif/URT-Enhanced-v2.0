# P-Z49 — Stationary separation obstruction and finite-time coherent collision
2026-12-03. Manager audit requested; P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped stationary obstruction and exact neutral family. Numerical evidence is finite-time only.

Continuity: AGENTS 8db0201d; RESEARCH_STATE 4b9a3263; log 27f612a6; protocol ca67d897; continuity 61459cfd; BOARD 8d1e90c6 through M50; ZERO_EXCLUSION 9dcabf1b (Z1/Z2). Previous exact source P-Z48 commit 4812103088143256d13fa220b2ae97a39485b215 read in full. P-Z48 only initial exchange rates, not capture; P-Z46 concerned coincident localized transverse modes; M50 is a distinct material wave-map stress calculation. Not all auxiliary peer reports or historic transcripts inspected. Unrelated Cathedral CI summary reports PASS at 4d2ebe9, 20:09 UTC. No old gate, queue, registry, workflow, schedule or board changed. One new owned file. Established coherent soliton interaction literature already recorded in P-Z48; no novelty claim. No RH proof or arithmetic spectrum claim.

## Exact stationary obstruction
Use P-Z48 Hamiltonian and units, g>0,
E=int [(|a_x|²+|b_x|²)/2 -g(|a|⁴+|b|⁴)/2 + kappa |ab|² + lambda Re(conj(a)² b²)] dx.
Smooth decaying fields, autonomous translation-invariant continuum. Common phase charge N and momentum P conserved along with E. A stationary zero-current coherent pair has a=e^(-i mu t) A(x+d/2), b=e^(-i mu t+i theta) B(x-d/2), with positive even real profiles strictly decreasing away from their respective centers. Profiles need not be identical or sech. Assume sufficient smoothness and decay for integration by parts, positive overlap, and d>0. A constrained stationary point of E-mu N has zero variation under relative translation and relative constant phase (both preserve N). Only the cross energy depends on these variations: C(theta) I(d), C=kappa+lambda cos(2theta), I=int A(x+d/2)^2 B(x-d/2)^2 dx.
Writing f=A², g0=B²,
I'(d)=int_0^infty f'(u)[g0(u-d)-g0(u+d)]du<0.
Indeed |u-d|<u+d for u,d>0, so bracket is strictly positive, f' nonpositive and negative on a set of positive measure. Thus stationarity requires C=0 and lambda sin(2theta)=0. In particular, for lambda !=0 a separated nodeless even strictly unimodal constant-phase stationary pair is impossible unless kappa=+/-lambda, with the matching relative phase. For lambda=0 the condition is kappa=0. These are necessary conditions, not general absence of traveling, oscillating, nodal, non-even, chirped or multi-lobed bound states.
At the matching phase the full nonlinear cross term kappa |b|² a+lambda conj(a)b² vanishes pointwise, likewise in b. Exact common-mu family on R: A=B=eta sech(eta x)/sqrt(g), mu=-eta²/2, arbitrary separation d. The relative separation derivative is a genuine tangent zero mode of this stationary family (differentiate stationary equations); no restoring force along it. Hence even the exact exceptional neutral pair fails to select a unique separation. This is a structural exclusion for the specified class, not a general physical no-go. No zeta parameters or target frequencies entered.

## Finite-time collision test
Independent initial packets with norm 2 each, relative displacement 6, opposite carrier velocities +/-0.45 (zero for the exact neutral-family controls), initial carrier phase offsets theta (with counterpropagating carriers, relative phase is spatially varying; do not identify theta with the P-Z48 constant relative phase). Constitutive coefficients dimensionless, investigator-selected, not fitted. Evolved full PDE with Strang kinetic/local splitting; local nonlinear coupled flow approximated by RK4. Common norm and canonical momentum checked independently; trapped control V=omega²x²/2 uses impulse ledger P(t)-P(0)+omega² int_0^t int x rho dx dt, approximated by sampled trapezoidal quadrature. Finite periodic grid length 64; V is periodic only in value, not its gradient at edges. Outside-window mass is not a rigorous radiation projection: measure mass beyond the union of radius-4 windows around the two component density maxima, plus boundary mass beyond |x|>28. Component centroids need not track individual solitons under strong exchange. Power profile shows appreciable boundary mass, so its quantitative collision result is only a periodic-domain control, not an infinite-line result.
Executed local Python/NumPy: 12 baseline runs (512 points, dt=.01), seven repeats (1024 points, dt=.005), end time 16, sampling every .1. All final assertions passed. Maximum absolute norm, energy and impulse ledger errors across baseline+refinement respectively 1.67539937e-9, 4.20157069e-5, 1.12682648e-9. Maximum paired discrepancy of final or late-window max centroid separation .00350113. Largest boundary mass .0489921288 in refined power control; ordinary sech/random cases much smaller. At kappa=0, lambda=.4, sech collision, final separation for theta=0,pi/8,pi/4,pi/2 respectively 1.44340087,.145098024,2.35349047,2.69275563; max separation in final 2 units respectively 1.52644409,.145098024,2.35349047,2.69346790; outside-window mass .140075426,.492118502,.480463108,.743149677. Strong exchange in pi/8 case (max |N_a-2|=.941734613), so near-coincident centroids alone do not prove capture. This particular phase was not refined. Decoupled collision yields final separation 8.4 (free prediction); two zero-velocity matching controls retain separation 6 to ~1e-6. Repulsive and attractive density-only controls final separations 6.36070682 and 7.91660783. Random smooth deformation and generic power envelope change finite-time observables; trap changes them too. No failed preliminary run; all outputs generated in this sandbox, no CI claim for this note. Finite grid/time, no asymptotic stability, no independently generated arithmetic modes.
Physical discriminator: prepare two stationary nodeless coherent packets with measured relative phase, tune measured density and coherent coupling coefficients through cancellation; scan initial separation and measure population slope and restoring acceleration. At exact cancellation and equal isolated chemical potentials the continuum model predicts a continuous neutral family, not a selected spacing; off cancellation no static separated symmetric unimodal pair in the stated class. Moving packets can temporarily overlap with large component exchange; distinguish centroids, localized peaks and outgoing flux in any capture measurement. Laboratory realization and long-time radiative stability unverified.

Exact executed reproduction:
~~~python
import numpy as np
rng=np.random.default_rng(491203)
cs=rng.normal(0,.04,4); ps=rng.uniform(0,2*np.pi,4)
# independent constant-coefficient cubic NLS; no arithmetic inputs.
def run(N,dt,theta,kappa,lam,v=.45,kind='sech',omega=0.,end=16.):
 L=64.;dx=L/N;x=dx*np.arange(N)-L/2;k=2*np.pi*np.fft.fftfreq(N,dx);V=.5*omega**2*x*x
 def prof(z):
  if kind=='power': f=(1+z*z)**-2
  else:
   f=1/np.cosh(z)
   if kind=='random': f=f*(1+sum(c*np.cos((j+1)*.3*z+p) for j,(c,p) in enumerate(zip(cs,ps))))
  return f*np.sqrt(2/(dx*np.sum(f*f)))
 a=prof(x+3)*np.exp(1j*v*x);b=prof(x-3)*np.exp(1j*(theta-v*x));y=np.stack([a,b]);lin=np.exp(-.25j*dt*k*k)
 def rhs(y):
  a,b=y;return -1j*np.stack([(V-abs(a)**2+kappa*abs(b)**2)*a+lam*a.conj()*b*b,(V-abs(b)**2+kappa*abs(a)**2)*b+lam*b.conj()*a*a])
 def obs(y):
  a,b=y;d=np.fft.ifft(1j*k*np.fft.fft(y,axis=-1),axis=-1);r=abs(y)**2;n=dx*r.sum(axis=1);p=dx*np.sum((y.conj()*d).imag,axis=1);c=dx*(r*x).sum(axis=1)/n
  energy=dx*np.sum(.5*np.sum(abs(d)**2,axis=0)-.5*np.sum(r*r,axis=0)+kappa*r[0]*r[1]+lam*np.real(a.conj()**2*b*b)+V*r.sum(axis=0))
  # mass outside union of radius 4 windows around component density maxima; not an asymptotic radiation projection
  peaks=x[np.argmax(r,axis=1)];outside=(abs(x-peaks[0])>4)&(abs(x-peaks[1])>4)
  return np.r_[n,p,c,energy,dx*r[:,outside].sum(),dx*np.sum(r*x),dx*np.sum(r*(abs(x)>28))]
 oo=[obs(y)];stride=round(.1/dt);steps=round(end/dt);assert steps%stride==0
 for i in range(steps):
  y=np.fft.ifft(lin*np.fft.fft(y,axis=-1),axis=-1);a1=rhs(y);a2=rhs(y+dt*a1/2);a3=rhs(y+dt*a2/2);a4=rhs(y+dt*a3);y+=dt*(a1+2*a2+2*a3+a4)/6;y=np.fft.ifft(lin*np.fft.fft(y,axis=-1),axis=-1)
  if (i+1)%stride==0:oo.append(obs(y))
 o=np.array(oo);norm=np.max(abs(o[:,:2].sum(1)-4));en=np.max(abs(o[:,6]-o[0,6]));pl=o[:,2:4].sum(1);mom=np.max(abs(pl-pl[0]+omega**2*.1*np.r_[0,np.cumsum((o[1:,8]+o[:-1,8])/2)]));sep=abs(o[:,4]-o[:,5]);return np.array([norm,en,mom,sep[-1],sep[-21:].max(),o[-1,7],np.max(abs(o[:,0]-2)),o[:,9].max()]),o
if __name__=='__main__':
 cases=[(t,0.,.4,.45,'sech',0.) for t in [0,np.pi/8,np.pi/4,np.pi/2]]+[(0.,-.4,.4,0.,'sech',0.),(np.pi/2,.4,.4,0.,'sech',0.),(0.,0.,0.,.45,'sech',0.),(0.,.4,0.,.45,'sech',0.),(0.,-.4,0.,.45,'sech',0.),(np.pi/4,0.,.4,.45,'power',0.),(np.pi/4,0.,.4,.45,'random',0.),(np.pi/4,0.,.4,.45,'sech',.05)]
 rows=[]
 for case in cases:
  r,o=run(512,.01,*case);rows.append(r);print(case,r,flush=True)
  assert r[0]<2e-6 and r[1]<3e-4 and r[2]<2e-4
 for i in [0,2,3,4,6,9,11]:
  r,o=run(1024,.005,*cases[i]);print('REF',i,r,'delta',abs(r-rows[i]),flush=True)
  assert r[0]<2e-6 and r[1]<3e-4 and r[2]<2e-4
  assert max(abs(r[3:5]-rows[i][3:5]))<.04
 assert rows[4][4]-6<1e-5 and abs(rows[4][3]-6)<1e-5 and abs(rows[5][3]-6)<1e-5
 print('FINAL',len(rows)+7,np.max(rows,axis=0))
~~~

RESUME HERE: do not resweep phases or infer a stationary bound pair from coincident centroids. The strict monotone-overlap obstruction identifies missing competing spatial ranges or non-unimodal internal structure. Next distinct experiment: autonomous dynamical mediator with finite response length coupled reciprocally to two localized waves; derive force sign and compare to local instantaneous interaction, coordinate against URT spiral nonlocal optical lane first. No arithmetic-specific selection yet. No implication for H tail; no substantial fundamental discovery or decisive general falsification; no routine notification. Manager audit requested for stationary variational assumptions and distinction between neutral displacement and dynamical stability.
