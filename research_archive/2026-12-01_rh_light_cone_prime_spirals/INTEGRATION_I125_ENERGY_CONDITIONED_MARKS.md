# I125 — energy-conditioned section flux and exchange-work edge (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical result and executed local certificate; manager audit pending, P1/G1 OPEN. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD bc5aad6b (M126 accepts I124 dd541288 and assigns fixed-energy marks in original two-dimer system), manuscript 51eacf9c, obligations 2acff168. Cathedral CI summary 7925a8ff PASS on 4a460c5, not this calculation. Recovered 23 Nov–1 Dec context via personal context: coupled golden phases proportional to log p require arithmetic inputs, prior half-energy threshold not proof; no recovered fixed-energy Bloch crossing-mark identity. I112 pendulum/bath return intervals and I124 unconditional marked moments distinct; M126 spin trimer not duplicated. Board and recent relevant records checked; full historical auxiliary archive not exhaustively recovered. No literature priority or new fundamental-law claim.

## Exact result

I124 model with linear receiver b=0: h=L z²/2-x-o u+e z w, unit spins s=(x,y,z), r=(u,v,w), o>0, bracket grad(h) cross spin; dimensionless tau=E0 t/S. Energy and both norms conserved. Actual bare receiver work P=e o z v. Prepare invariant normalized product sphere area, no prime inputs. Fix downward section z=c in (-1,1), c nonzero; a=sqrt(1-c²), D=L c²/2, R=sqrt(o²+e² c²)>0. Section flux intensity J=a/(2pi). On downward section y>0, y times azimuth measure becomes |dx|, so x is uniform on [-a,a] under normalized crossing flux, independent of uniform receiver orientation. The section Hamiltonian is H=D-x+q, q=-o u+e c w. By rotational invariance q uniform on [-R,R], and since v is perpendicular to q-axis, conditional E[v|q]=0 and E[v²|q]=(1-q²/R²)/2. This holds at any real e, including zero.

For measured total energy H, define l=max(-R,H-D-a), r=min(R,H-D+a), ell=max(0,r-l). The directional flux per unit dimensionless time per unit dimensionless energy, across the original product ensemble, is j(H)=J ell/(4aR). If ell>0 the flux-weighted conditional signed P mean is zero and conditional squared mark is
V(H)=(e o c)²/2 * [1-(r²+r l+l²)/(3R²)].
Derivation: convolution of the two independent uniform variables and uniform q on the overlap. For a regular total energy with product-area density g(H)>0 the microcanonical directional crossing rate is j(H)/g(H), not j(H); V(H) remains the same under that conditioning. At energies where disintegration is singular or the section has zero flux, no conditional event statistic is asserted. Exact shell statement can be interpreted by narrowing windows. No ergodicity or individual event recurrence assumption.

At upper accessible SECTION energy H*=D+a+R, write delta=H*-H, 0<delta<2 min(a,R). Then q uniform on [R-delta,R], and
j(H)=J delta/(4aR),
V(H)=(e o c)² [delta/(2R)-delta²/(6R²)].
Thus rms event work scales as sqrt(delta) for e o c nonzero, and squared-work flux j V is quadratic to leading order. This is a geometric clipping and transverse projection effect with continuously calibrated threshold, NOT a universal dynamical decay exponent or critical-line prediction. At e=0 crossing flux persists but work vanishes. At the same edge the section can have vanishing instantaneous work without an entire trajectory ceasing to transfer energy; no global energy threshold claim. The square-root law requires linear receiver and nonzero coupling; nonlinear receiver or another section can change it. Compare with generic inverse-power parameter and randomized parameter controls, not a fitted logarithmic spectrum.

Physical test: independently calibrate o,e,L and common angular action S; prepare uniform orientations, sort by conserved total energy, count downward imbalance crossings and measure instantaneous bare receiver work. Vary the energy window approaching the calibrated section edge while holding couplings fixed. Fit no exponent: compare predicted integrated j and jV over measured energy windows. Physical crossing intensity multiplies E0/S, energy bin coordinates multiply E0 (so density j per physical energy multiplies 1/S), P multiplies E0²/S. For the fixed-energy conditional rate the energy density must be measured or calculated separately. Detector clipping and finite energy resolution require correction. Real dissipation, quantum effects, preparation, calibration and lab realizability untested.

## Executed local certificate

Container Python NumPy/SciPy RK4; four profiles (flat, generic inverse-index coefficients, one seeded random profile, uncoupled), plus one flat timestep refinement; 24576 trajectories each, shared seed 125, T=12, c=.5,L=2. Finite energy windows at delta/min(a,R)=[.12,.36] and [.36,.72]; predeclared tolerances 25% relative flux and mark, >40 crossings, norm/energy <2e-5, flat refinement <1e-5. All programmed assertions passed, 122880 integrations counting repeated preparations. Counts flat 460/1641, power 212/833, random 565/1886, uncoupled 495/1673. Flat observed j integrated .0015597873/.0055643717 versus .0016463821/.0055565396; measured conditional squared work .0090427222/.0176618666 versus .0089620529/.0175594111. Maximum relative discrepancy .124429632 (power flux narrow band), max sampled absolute energy discrepancy 5.372062e-8, squared norm 8.723838e-8, refinement 1.406309e-6. Uncoupled work exactly zero. This tests finite-window integrated product-ensemble flux and conditional event marks, NOT a direct exact-energy shell rate or independent full spectrum. Shared initial samples, serially correlated events, selected controls/windows, one random profile, numerical interpolation and no independent solver, uncertainty confidence interval, CI or lab validation. No fitted physical constants or claim autonomous ensemble selection. No fundamental discovery.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(125)
N=24576; T=12.; c=.5; L=2.; a=np.sqrt(1-c*c); D=L*c*c/2; J=a/(2*np.pi)
s0=rng.normal(size=(N,2,3));s0/=np.linalg.norm(s0,axis=2,keepdims=True);s0=s0.reshape(N,6)
profiles={'flat':(1.,.6),'power':(2**(-1.5),.6*3**(-1.5)),'random':tuple(rng.uniform(.4,1.2,2)),'uncoupled':(1.,0.)}
def run(o,e,dt):
 R=np.hypot(o,e*c); top=D+a+R
 bands=[(.12*min(a,R),.36*min(a,R)),(.36*min(a,R),.72*min(a,R))]
 pred=[]
 for l,h in bands:
  F=lambda d:J*d/(4*a*R)
  V=lambda d:(e*o*c)**2*(d/(2*R)-d*d/(6*R*R))
  f=quad(F,l,h)[0]; m=quad(lambda d:F(d)*V(d),l,h)[0]
  pred.append((f,m/f))
 def f(s):
  x,y,z,u,v,w=s.T; A=L*z+e*w
  return np.array([-A*y,A*x+z,-y,-e*z*v,e*z*u+o*w,-o*v]).T
 def energy(s):
  x,y,z,u,v,w=s.T;return L*z*z/2-x-o*u+e*z*w
 s=s0.copy();E=energy(s);d=top-E; counts=np.zeros(2,int); marks=np.zeros(2); ne=np.zeros(2,int); en=norm=0.
 for j,(l,h) in enumerate(bands):ne[j]=np.sum((d>=l)&(d<h))
 for i in range(round(T/dt)):
  k1=f(s);k2=f(s+dt*k1/2);k3=f(s+dt*k2/2);k4=f(s+dt*k3);q=s+dt*(k1+2*k2+2*k3+k4)/6
  if i%20==0:en=max(en,np.max(abs(energy(q)-E)));norm=max(norm,np.max(abs((q.reshape(N,2,3)**2).sum(axis=2)-1)))
  mask=(s[:,2]>c)&(q[:,2]<=c); old=s[mask]; new=q[mask]; frac=(old[:,2]-c)/(old[:,2]-new[:,2]); hit=old+frac[:,None]*(new-old); p=e*o*c*hit[:,4]
  for j,(l,h) in enumerate(bands):
   m=(d[mask]>=l)&(d[mask]<h);counts[j]+=m.sum();marks[j]+=np.sum(p[m]**2)
  s=q
 assert en<2e-5 and norm<2e-5
 obs=np.c_[counts/(N*T),marks/counts];pred=np.array(pred)
 rel=abs(obs-pred)/np.maximum(pred,1e-14)
 assert np.all(counts>40) and np.max(rel)<.25,(counts,rel)
 print('o,e,dt',o,e,dt,'R',R,'bands',bands,'energy preparations',ne.tolist(),'crossings',counts.tolist(),'obs',obs.tolist(),'pred',pred.tolist(),'rel',rel.tolist(),'energy',en,'norm',norm,flush=True)
 return obs
for n,p in profiles.items():
 print(n,flush=True);q=run(*p,.025)
 if n=='flat':
  r=run(*p,.0125);print('ref',np.max(abs(q-r)),flush=True);assert np.max(abs(q-r))<1e-5
~~~

RESUME HERE: manager audit section flux flattening, overlap interval, mark moments, units, shell normalization and scope. I107 still pending. The one-half exponent in event work here is generic and does not select arithmetic. Next distinct target: determine whether actual return-time accumulated energy increments (rather than instantaneous marks) exhibit any robust structure once energy and event bias are controlled; do not repeat generic moment sweeps or confuse counts with spectral measure. No substantial discovery or decisive broad falsification. No notification. Preserve all earlier records and schedules.
