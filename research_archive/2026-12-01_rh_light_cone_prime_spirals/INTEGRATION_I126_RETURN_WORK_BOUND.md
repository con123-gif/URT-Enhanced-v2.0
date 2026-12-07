# I126 — return-interval work is constrained by section geometry (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical bound and local certificate; pending manager audit. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 33edf684 (M127 accepts I125 80f8f057 and assigns accumulated return work), manuscript c40ef979, obligations 80ed023a. Cathedral CI summary d68c6824 PASS at 968cc34, not this calculation. Recovered prior conversations: golden phase uses log p as input, golden rotation not distinguished in controls, I112 pendulum/bath stationary intervals and M74 repeated energy crossings distinct from the present exact two-dimer energy-conditioned return increment bound. C130 concerns spin trimer detector cutoff, not this model. Historical archive and conversations incompletely recovered; no novelty/priority claim.

## Exact result

I125 autonomous pair of unit spins s=(x,y,z), r=(u,v,w), h=L z²/2-x-o u+e z w, o>0, dimensionless time tau=E0 t/S, spin equations grad h cross spin. Bare receiver F=-o u, P=dF/dtau=e o z v. On downward section z=c, y>0, c in (-1,1) nonzero, define a=sqrt(1-c²), D=L c²/2, R=hypot(o,e c), H*=D+a+R and delta=H*-H in (0,2 min(a,R)). For regular shells of positive section flux use I125 normalized conditional flux distribution: q=-o u+e c w uniform [R-delta,R], x=D+q-H, y=sqrt(a²-x²), and theta uniform [0,2pi), independent of q. Orthogonal decomposition yields
u=-o q/R²+(e c/R) sqrt(1-q²/R²) cos(theta),
v=sqrt(1-q²/R²) sin(theta),
w=e c q/R²+(o/R) sqrt(1-q²/R²) cos(theta).
Consequently
Var_section F = o^4 delta²/(12 R^4) + (o e c/R)^2 [delta/(2R)-delta²/(6R²)] = V_F.
No assumption of mixing or independence of successive events.

The regular section return map preserves the conditional flux measure: Hamiltonian flow preserves the microcanonical measure; flow boxes carry measure as flux times dt and transport flux to the next transverse hit. Poincare recurrence in the finite invariant shell measure, applied to a countable cover of local section flow boxes, gives finite first return almost everywhere in section flux measure (restrict to regular shells/section, exclude tangencies and exceptional singular sets). Equivalently these statements hold for almost every regular H by disintegration. Let F0,F1 be the bare receiver energies at successive downward hits and Q=integral P d tau=F1-F0. Then E Q=0 and
E Q² = 2(V_F-Cov(F0,F1)) <= 4 V_F.
This is an upper bound, not an asymptotic equality or a lower bound; no independent-return assumption. In addition for EVERY pair of such hits on the same energy, regardless of recurrence-time length, the exact pointwise bound is
|Q| <= o² delta/R² + 2 |o e c|/R sqrt(2 delta/R).
It follows by |q1-q0|<=delta and |sqrt(1-q²/R²) cos(theta)|<=sqrt(2 delta/R). At e=0 Q=0 identically (variance bound need not be sharp). For nonzero e, rms net work at most O(sqrt(delta)); after any number of returns, cumulative signed work is bounded by the same envelope, since it telescopes, not an unbounded random walk of independent marks. This does not constrain absolute work, excursion energy between hits, or full temporal spectrum. In particular a large return time cannot on its own create large signed transfer between these particular section endpoints. This is ordinary bounded Hamiltonian exchange, not a new universal critical exponent or RH law.

Physical measurement: independently calibrated reciprocal classical spin/Bloch pair with common angular action S; sample downward section using flux weight (not uniform azimuth of first spin); sort by conserved H; track source imbalance and receiver energy until next downward crossing; simultaneously integrate measured signed P. Compare energy increment variance to the explicit 4V_F bound and compare endpoint envelope at several delta. Use the same clock for all preparations: time unit S/E0, energies E0, work E0²/S. Account for detector resolution, missed returns, dissipative drift, and finite shell widths. Coupling changes V_F; no arithmetic parameters. No generic equilibration, experimental realization, or independent CI validation.

## Executed certificate

Python/NumPy container /tmp/i126.py, exit 0. 13 ensembles of 1024 initial section preparations each (12 flat/inverse-index/random/uncoupled controls over 3 deltas, plus flat refinement), seed 126, horizon 80, c=.5, L=2, dt=.02 and .01. Exact conditional flux preparation at single H per ensemble. Completed return counts flat 1024/1022/1015; power 1021/1024/1020; random 1021/1018/1003; uncoupled all 1024; refinement 1022. Completed-only RMS Q versus theoretical all-return upper RMS: flat .0333305/.0594339, .0962462/.124192, .218469/.287054; power .0089893/.013651, .0212947/.032149, .0432597/.093513; random .0160998/.084647, .0921323/.168669, .267849/.332292; uncoupled exactly zero. Median completed return time varied nonmonotonically (random 13.5971,5.3886,3.53985), not an independently generated logarithmic spectrum. All programmed assertions passed: pointwise bound, sampled energy/norm tolerances, exact initial energy and signed work/endpoint consistency. Max sampled absolute h error 2.63018e-8, squared norm error 2.33693e-7; max work consistency error 3.02536e-15. Work integral is augmented RK4 coordinate with same RHS as receiver energy derivative; agreement is a consistency check, not independent validation. Flat refinement matched 1022 completed returns, max |Q difference| .000114103, time difference .00136609 (reported, not predeclared assertion). Shared random initial coordinates, investigator-selected parameters/energy windows, one random draw, finite horizon, censored returns, linear crossing interpolation and possible missed grazing events; completed-only RMS is descriptive and not an unbiased all-return variance test. No independent solver, laboratory, CI or full-spectrum measurement. The pointwise result is exact even without the stationarity assertion.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(126); N=1024; c=.5; L=2.; a=np.sqrt(1-c*c); D=L*c*c/2
U=rng.random((N,2)); profiles={'flat':(1.,.6),'power':(2**(-1.5),.6*3**(-1.5)),'random':tuple(rng.uniform(.4,1.2,2)),'uncoupled':(1.,0.)}
def run(o,e,frac,dt):
 R=np.hypot(o,e*c); d=frac*min(a,R); H=D+a+R-d
 q=R-d*U[:,0]; x=D+q-H; y=np.sqrt(a*a-x*x); ang=2*np.pi*U[:,1]; r=np.sqrt(1-(q/R)**2); u=-o*q/R**2+e*c/R*r*np.cos(ang); v=r*np.sin(ang); w=e*c*q/R**2+o/R*r*np.cos(ang)
 s=np.c_[x,y,np.full(N,c),u,v,w,np.zeros(N)]; start=s.copy(); done=np.zeros(N,bool); F=np.full(N,np.nan); ret=F.copy(); integ=F.copy(); en=norm=0.
 def f(s):
  x,y,z,u,v,w,W=s.T; A=L*z+e*w
  return np.array([-A*y,A*x+z,-y,-e*z*v,e*z*u+o*w,-o*v,e*o*z*v]).T
 def energy(s):
  x,y,z,u,v,w,W=s.T;return L*z*z/2-x-o*u+e*z*w
 assert np.max(abs(energy(s)-H))<1e-12
 for i in range(round(80/dt)):
  k1=f(s);k2=f(s+dt*k1/2);k3=f(s+dt*k2/2);k4=f(s+dt*k3);z=s+dt*(k1+2*k2+2*k3+k4)/6
  if i%50==0:
   en=max(en,np.max(abs(energy(z)-H)));norm=max(norm,np.max(abs((z[:,:6].reshape(N,2,3)**2).sum(axis=2)-1)))
  hit=(s[:,2]>c)&(z[:,2]<=c)&~done
  wgt=(s[hit,2]-c)/(s[hit,2]-z[hit,2]); b=s[hit]+wgt[:,None]*(z[hit]-s[hit]); F[hit]=-o*(b[:,3]-start[hit,3]); integ[hit]=b[:,6];ret[hit]=(i+wgt)*dt;done|=hit
  s=z
  if done.all():break
 V=o**4*d*d/(12*R**4)+o**2*(e*c/R)**2*(d/(2*R)-d*d/(6*R**2)); bound=o**2*d/R**2+2*abs(o*e*c)/R*np.sqrt(2*d/R)
 assert np.max(abs(F[done]-integ[done]))<1e-10
 assert np.max(abs(F[done]))<=bound+1e-5 and en<1e-5 and norm<1e-5
 print('o,e,frac,dt',o,e,frac,dt,'completed',done.sum(),'rms',np.sqrt(np.nanmean(F**2)),'4Var rms',2*np.sqrt(V),'max',np.nanmax(abs(F)),'bound',bound,'median T',np.nanmedian(ret),'energy,norm',en,norm,'workerr',np.nanmax(abs(F-integ)),flush=True)
 return F,ret
for name,p in profiles.items():
 for frac in [.025,.1,.4]:
  print(name,flush=True); F,t=run(*p,frac,.02)
  if name=='flat' and frac==.1:
   G,u=run(*p,frac,.01); mask=np.isfinite(F)&np.isfinite(G); print('ref',mask.sum(),np.max(abs(F[mask]-G[mask])),np.max(abs(t[mask]-u[mask])),flush=True)
~~~

RESUME HERE: manager audit section conditional variance, pointwise endpoint inequality, return-map invariance/a.e. qualifications, units and distinction signed versus absolute work. Retire repetitive section-mark sweeps; next distinct question if assigned is whether physical frequency-resolved work between events can escape the bounded signed endpoint observable (using actual time-domain spectra, not another instant mark). I107 pending; no arithmetic spectrum, fundamental discovery or decisive broad falsification. No notification; preserve old projects and schedules.
