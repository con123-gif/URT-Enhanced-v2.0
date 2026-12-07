# PSI119 — reciprocal free scatterers: exact collision/shape-motion budget
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped hard-disk derivation and local certificate; P1/G1 OPEN. Manager handoff. Preflight root AGENTS, state, continuity, protocol and queue heads inspected, BOARD 89d05835b23a648f9c0602987493ed821c0b6d35 (M132), owned SPIRAL_INTERACTIONS.md 63cdcb79adaff0e73b99febd50ea8b2024083f55 tail, PSI118 commit 31fe272f984800353b0904a2729cef6fbb1c1311 read. Unrelated native CI summary ee8fa416 PASS for edd299e, run 47764784380, 06:55 UTC. Prior M76 smooth repulsive shape-path bound is related and not new here; M129/M130 hard rods and M131 piston event sampling differ (confinement or circular topology). PSI118 fixed disks permit recurrence; this is the finite-radius, finite-mass hard-contact version with an exact *impulse-resolved angular budget*, rather than another smooth repulsive-power sweep. Full historical transcripts, all auxiliary files and literature priority not checked. Ordinary elastic mechanics; no claim of literature novelty.

## Autonomous model and theorem
N >= 2 disks on an unbounded plane, positive masses m_i and radii r_i; no external support, no drive, no attraction. All disks including the probe have finite inertia. Generic locally finite binary elastic collisions (exclude simultaneous and degenerate grazing contacts). Remove center-of-mass motion. Let E = sum m_i |v_i|^2/2 > 0, I = sum m_i |x_i|^2, D = sum m_i x_i dot v_i, Q = 2 E I - D^2 >= 0 by Cauchy-Schwarz. E has units energy, I mass length^2, D action. Momentum and angular momentum conserved; E conserved under the collision rule. In free flight I'=2D, D'=2E, Q'=0. For contact ij at separation d=r_i+r_j, n=(x_i-x_j)/d, relative inward normal speed g=(v_i-v_j) dot n < 0, elastic impulse j=-2g/(1/m_i+1/m_j)>0. Momentum updates +j n and -j n give D_+ - D_- = d j, with I unchanged. Thus for t>=0
I(t)= I0+2 D0 t+2 E t^2+2 sum_{t_c<=t} d_c j_c (t-t_c).
In particular unbounded expansion in COM frame is unavoidable, independent of mass ratios. The full finite geometry cannot remain within a fixed diameter for all time or return infinitely often to such a region: I=(1/M)sum_{i<j}m_i m_j |x_i-x_j|^2 <= M diameter^2/2 with M=sum m. This does not prohibit transient recollisions, clustering of a subset, or recurrence in externally supported geometry.

More precise signed angular budget: mass-weighted vector X=(sqrt(m_i)x_i)_i and normalized shape S=X/sqrt(I), including overall orientation, with |S|=1. Between contacts
|S'| = sqrt(Q)/I.
Set u=D/sqrt(2 E I) and A=arcsin(u) in [-pi/2,pi/2]. During a free segment, u'=sqrt(2E/I)(1-u^2), hence A'=sqrt(Q)/I=|S'|. For Q=0 the shape is constant and A constant on the flight (I>0 because positive disk radii forbid coincident COM configuration). S is continuous at contact but A jumps up by
Delta A_c = arcsin((D_-+d j)/sqrt(2 E I))-arcsin(D_-/sqrt(2 E I)) >= d j/sqrt(2 E I),
using derivative of arcsin >=1 (endpoint cases by continuity). Thus the **exact** finite-time budget is
 integral_0^t |S'| du + sum_{t_c<=t} Delta A_c = A(t)-A(0) <= pi/2-A(0) <= pi.
In particular the normalized impulse sum plus geometric path length is <= pi. No small-coupling approximation, no assumed statistical phase cancellation, no time-independent scattering centers. For every collision-free outgoing tail, A tends to pi/2, and the angular budget is saturated by the sum of actual spherical path and collision angle costs. Each free flight is a great-circle arc, since X is affine in time and does not pass through zero; angle between normalized endpoints gives its length independently of the virial variables. For a finite observation duration the result holds without proving that all collisions eventually stop. If infinitely many contacts with locally finite event times are allowed, total path is still bounded; fixed positive-amplitude repeated excursions in normalized shape are impossible. The weighted impulse bound cannot be used to bound number of grazing or late small-normalized-impulse collisions. No prime frequencies, golden selection, zeta amplitudes or universal exponent. Finite mass recoil qualitatively changes the stationary geometry assumption in PSI118.

Physical discriminator: release four free hard disks on a low-friction plane with known masses/radii and known COM-relative kinetic energy. Track positions and velocities continuously and measure impact impulses separately. Compute normalized path from optical data; predict one global dimensionless budget from initial D and I, and compare with sum of independently measured collision angle costs. Increasing radius at matched initial configuration and energy shifts angular budget from continuous shape travel to collision cost in the tested preparations (not a theorem of monotonicity for each trajectory). This is not a fitted spectral phase. Practical limits: friction, finite compliance, spin or tangential impulses, simultaneous contacts, external support, 3D motions and detector time resolution invalidate exact hard-disk assumptions. Positive radius/finite masses are essential to the specified model. Laboratory validation absent.

## Executed local numerical certificate
Python/NumPy container /tmp/psi119.py, 128 common jittered inward preparations, four mass profiles normalized to total mass 4, three equal-disk radii, COM energy 1 for each trajectory. Unit scales chosen for simulation, not predictions of material constants. Event solver uses exact quadratic free-contact equation, not a prescribed itinerary. 1536 trajectories, 3074 binary collisions, max 5 per trajectory; outgoing free tail evaluated analytically once no closing contact root remains. First run passed conservation/budget assertions; second run added independently computed geometric angles (rather than relying on telescoping A) and passed. Max absolute errors energy 1.33226763e-15, momentum 5.55111512e-16, angular momentum 1.55431223e-15, virial jump 3.25434124e-15, contact distance 6.93889390e-15, independent path angle 3.99680289e-15. Min lower-bound margin -8.88178420e-15 (roundoff). No interval-certified event search near grazing; finite samples and investigator-selected geometry/mass profiles. No physical experiment or independent audit.

Mean actual continuous angular travel / collision angle cost / weighted impulse sum / initial angular budget, for r=.12,.24,.36 respectively:
- equal: 2.519429/.189544/.168358/2.708972; 2.101949/.607023/.529386/2.708972; 1.711561/.997411/.853304/2.708972.
- golden: 2.524151/.191473/.168632/2.715624; 2.102649/.612974/.535855/2.715624; 1.719713/.995911/.848333/2.715624.
- power: 2.519026/.192396/.168107/2.711421; 2.105506/.605916/.532343/2.711421; 1.722713/.988709/.848714/2.711421.
- random: 2.503847/.209127/.182711/2.712974; 2.116975/.595999/.519748/2.712974; 1.735620/.977354/.835399/2.712974.
No distinguished golden behavior. Controls match total mass and energy, but not initial mass-weighted geometry across mass profiles; within each profile the three radii share identical initial geometry and velocities. No universality inferred from those averages. Last collision time can increase or decrease with radius; no fixed waiting-time lattice.

Replay (Python 3, NumPy):
~~~python
import numpy as np
from itertools import combinations
rng=np.random.default_rng(119)
phi=(1+5**.5)/2
pairs=list(combinations(range(4),2))

def run(m,r,x,v):
 x=x.copy();v=v.copy();x-=np.average(x,axis=0,weights=m);v-=np.average(v,axis=0,weights=m)
 v/=np.sqrt(np.sum(m[:,None]*v*v)/2)
 E=1.; p0=(m[:,None]*v).sum(0); J0=np.sum(m*(x[:,0]*v[:,1]-x[:,1]*v[:,0]));t=0.
 def obs():
  I=np.sum(m[:,None]*x*x);D=np.sum(m[:,None]*x*v);e=np.sum(m[:,None]*v*v)/2
  Q=2*E*I-D*D
  assert Q>=-1e-9*I
  return I,D,np.arctan2(D,np.sqrt(max(Q,0))),e
 I0,D0,a0,_=obs();a=a0;arc=jump=weighted=geom=0.;n=0;errs=np.zeros(6);minmargin=0.
 while True:
  candidates=[]
  for i,j in pairs:
   y=x[i]-x[j];z=v[i]-v[j];d=r[i]+r[j];A=z@z;B=y@z;C=y@y-d*d;disc=B*B-A*C
   assert C>=-1e-9
   if A>0 and B<0 and disc>0:
    dt=max(C,0)/(-B+np.sqrt(disc))
    candidates.append((dt,i,j))
  if not candidates:break
  dt,i,j=min(candidates);old=x.copy();x+=dt*v;t+=dt
  z0=(np.sqrt(m)[:,None]*old).ravel();z1=(np.sqrt(m)[:,None]*x).ravel()
  z0/=np.linalg.norm(z0);z1/=np.linalg.norm(z1);geom+=2*np.arctan2(np.linalg.norm(z1-z0),np.linalg.norm(z1+z0))
  I,D,b,e=obs();arc+=b-a
  y=x[i]-x[j];dist=np.linalg.norm(y);normal=y/dist;g=(v[i]-v[j])@normal;assert g<0
  impulse=-2*g/(1/m[i]+1/m[j]);v[i]+=impulse*normal/m[i];v[j]-=impulse*normal/m[j]
  I2,D2,a,e2=obs();n+=1
  jump+=a-b;weighted+=dist*impulse/np.sqrt(2*E*I)
  errs=np.maximum(errs,[abs(e2-E),np.linalg.norm((m[:,None]*v).sum(0)-p0),abs(np.sum(m*(x[:,0]*v[:,1]-x[:,1]*v[:,0]))-J0),abs(D2-D-dist*impulse),abs(dist-r[i]-r[j]),0.])
  minmargin=min(minmargin,I2-(I0+2*D0*t+2*E*t*t));assert n<500
  assert a>=b-1e-12
 arc+=np.pi/2-a
 z0=(np.sqrt(m)[:,None]*x).ravel();z1=(np.sqrt(m)[:,None]*v).ravel();z0/=np.linalg.norm(z0);z1/=np.linalg.norm(z1);geom+=2*np.arctan2(np.linalg.norm(z1-z0),np.linalg.norm(z1+z0));errs[5]=abs(arc-geom)
 budget=np.pi/2-a0
 assert abs(arc+jump-budget)<1e-11 and weighted<=jump+1e-11 and arc>=-1e-11
 assert minmargin>=-1e-8 and max(errs)<1e-8
 return n,arc,jump,weighted,budget,t,errs,minmargin
base=np.array([[-1.,-1.],[1.,-1.],[1.,1.],[-1.,1.]])
profiles={'equal':np.ones(4),'golden':phi**np.arange(4),'power':(1+np.arange(4))**.5,'random':np.exp(rng.uniform(-.7,.7,4))}
preps=[]
for k in range(128):
 x=base+rng.uniform(-.12,.12,(4,2));v=-x+rng.normal(0,.65,(4,2));preps.append((x,v))
allrows=[]
for key,m in profiles.items():
 m=m*4/m.sum()
 for rad in [.12,.24,.36]:
  rows=[run(m,np.full(4,rad),x,v) for x,v in preps];allrows+=rows
  a=np.array([row[:6] for row in rows]);print(key,rad,'collisions',int(a[:,0].sum()),'max',int(a[:,0].max()),'mean arc/jump/weighted/budget',a[:,1:5].mean(0),'last collision max',a[:,5].max())
print('trajectories',len(allrows),'collisions',sum(r[0] for r in allrows),'max errors E P J virial jump contact geometric arc',np.max([r[6] for r in allrows],axis=0),'min lower margin',min(r[7] for r in allrows))
~~~

Manager handoff: retire globally unconfined finite-mass purely repulsive hard scatterers as a direct indefinite shape-clock/recurrence generator. The exact angular budget extends the smooth repulsive shape obstruction to impulses and offers a measurable signed loss of angular travel, but it is not a new fundamental physical law or broad falsification of RH-as-physics. Next distinct direction: a bound scattering cluster with reciprocal *attractive* support and a finite-energy escaping probe; derive whether successive recurrence channels remain distinguishable when support recoil and shape deformations are measured independently, compare fixed-scatterer limit and random/generic support. Check board and prior attraction/support experiments before selecting implementation, avoid M76 and M131 repetitions. No notification warranted. Prior evidence, native gate/registry/workflows, manager board, and schedules unchanged.
