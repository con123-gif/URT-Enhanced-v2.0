# PCE98 — autonomous reciprocal stiffness: a directional gap-capture obstruction

2026-12-06. Scoped mathematical obstruction, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager audit requested. Preflight root AGENTS.md, continuity/protocol, state excerpt (91e1c96f), research log (4fccb595), CONE_ENERGY.md (66f5f61a), BOARD.md opening, unrelated latest CI summary 1fa944fd (run 47587574628, 4cbb769, 00:44:50 UTC). Exact PCE97 commit 7a3f1de39e0020f6fd0435594e237a8549c5b9be read including model and sum rule; preceding PCE96/PCE95 referenced therein. The prior gap tuning was external; this is its explicit RESUME step. Full historical records and latest board tail not reconciled. No old gates, queues, workflows, schedules or manager files changed. No novelty claim.

## Autonomous model and exact obstruction

Use the PCE97 two pinned semi-infinite lead operator D(a), unit wave masses, with diagonal impurity stiffness a and off-diagonal links -c_i; positive internal lead links J_i. Replace external tuning with a(y)=a0+lambda*tanh(y), lambda>0; y dimensionless internal mechanical coordinate, inertia M and restoring energy K*y^2/2. With physical displacement units understood, a and lambda have units time^-2, K has energy units and M has energy*time^2 units. Hamiltonian
H=(||p||^2+<q,D(a(y))q>)/2 + M*v^2/2+K*y^2/2.
q'=p, p'=-D(a(y))q, y'=v, M*v'=-K*y-lambda*sech(y)^2*q0^2/2.
The reciprocal term is required for exact energy conservation: the wave energy derivative is +lambda*sech(y)^2*v*q0^2/2, and the internal mechanical energy derivative is its negative. Neither has fixed sign. Assume a0-lambda>c1+c2, b_i>max(2J_i,J_i+c_i); then the wave quadratic form is strictly positive uniformly in y (diagonal dominance). Finite chain with same diagonals is also positive. For finite energy E, |y|<=Y=sqrt(2E/K), |v|<=sqrt(2E/M).

Frozen PCE97 gap exists for a_-<a<a_+, with a_- and a_+ from the exact surface resolvents at inner band edges. If a0<a_- and 0<(a_--a0)/lambda<1, every instantaneous gap configuration requires y>d=atanh((a_--a0)/lambda)>0. If the ratio >=1, gap unreachable at any finite y. If Y<=d, no trajectory can enter the gap, regardless of excitation history. More strongly, integrate the exact backreaction equation over any interval of length T:
K*mean(y) = -mean(lambda*sech(y)^2*q0^2/2)-M*(v(T)-v(0))/T.
Thus limsup mean(y)<=0 for any finite energy orbit, independently of masses and continuum aperture. If f_T denotes the fraction of time in the instantaneous gap, mean(y)>=d*f_T-Y*(1-f_T), hence
f_T <= [Y+2 sqrt(2ME)/(K*T)]/(Y+d).
For v(0)=0 the factor 2 becomes 1. In particular limsup f_T<=Y/(Y+d)<1. No eventually permanently gap-resident trajectory or periodic orbit entirely in the gap is possible from ANY finite-energy initial condition for this baseline ordering. This is an exact exclusion for a monotone stiffening coordinate with reciprocal quadratic wave coupling, not an exclusion of nonlinear localized modes outside the instantaneous linear gap or of other backreaction Hamiltonians. If a0>a_+, the sign allows negative displacement toward gap, but supplies no capture theorem. The result is a directional obstruction to energy-driven universal gap selection, without any prime or zeta inputs. A lab test can use a compliant stiffness actuator with symmetric restoring spring and independently calibrated monotone stiffness law, measure actuator displacement, wave amplitude, initial energy, and occupancy time relative to frozen gap boundaries; the force balance above and energy barrier are predictions, not fits.

## Executed finite-chain certificate

Local container NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce98.py. 16 primary velocity-Verlet trajectories (481 wave masses), 4 half-step refinements, 4 frozen controls. Time=100, dt=.02 (.01 refinement). Symmetric nominal J=1,c=.5,gap=.4, K=1, lambda=.8, M=1. Baselines at normalized gap tuning offsets -.8,0,+.8 relative to midpoint, energies .002,.5,2; additional five seeded random material and two generic power-law link controls. All final assertions passed. Max relative energy error .0008689255675120577; max integrated force balance residual 9.161508357502512e-18 (discrete trapezoid identity is intrinsic to Verlet, not independent high-accuracy verification). Half-step max energy error .00021682748064622004. All outside-baseline primary runs had zero sampled gap occupancy, all midpoint runs had occupancy 1. For symmetric below-gap baseline d=.2414590720, E=.002 implies Y=.0632455532 and no entry analytically. E=2 allows entry energetically but measured none; mean y=-.02541181257 (half-step -.02540586360). Midpoint E=2 mean y=-.05298662185; above-gap E=2 mean y=-.02667280123, no measured capture. Frozen y=0 controls have the same gap occupancy classification. Late central kinetic energy ratios are time averages, NOT trapped modal energies. No claim that above-gap capture is impossible in general. Finite time, aperture not refined; no outgoing scattering extraction, lab test, independent audit, or new CI. Choice of saturating tanh stiffness, material parameters and baseline preparation investigator-selected, not derived from arithmetic, no fitting. A frozen linear spectral gap is a diagnostic, not a theorem on the nonlinear time-dependent spectrum.

Exact replay (the local NumPy version warns that trapz is deprecated; no effect on result):
~~~python
import numpy as np
rng=np.random.default_rng(9806)
def surf(z,b,J):
 d=z-b;t=max(0,abs(d)-2*J)
 return np.sign(d)*2/(2*J+t+np.sqrt(t*(4*J+t)))
def run(J,c,g,offset,E,K,lam,M=1.,dt=.02,N=240,T=100.,frozen=False):
 b=np.array([8-2*J[0],8+g+2*J[1]])
 amin,amax=[z-sum(ci**2*surf(z,bi,ji) for ci,bi,ji in zip(c,b,J)) for z in (8.,8.+g)]
 a=(amin+amax)/2+offset*(amax-amin)
 diag=np.r_[np.full(N,b[0]),a,np.full(N,b[1])];off=np.r_[np.full(N-1,-J[0]),-c,np.full(N-1,-J[1])]
 assert a-lam>sum(c) and all(b>2*J) and all(b>J+c)
 q=np.zeros(2*N+1);p=q.copy();p[N]=np.sqrt(2*E);y=v=0.
 def force(q,y):
  f=-diag*q;f[:-1]-=off*q[1:];f[1:]-=off*q[:-1];th=np.tanh(y);f[N]-=lam*th*q[N]
  return f,0. if frozen else (-K*y-.5*lam*(1-th*th)*q[N]**2)/M
 def energy():return .5*(p@p+q@(diag*q)+2*np.dot(off*q[1:],q[:-1])+lam*np.tanh(y)*q[N]**2+M*v*v+K*y*y)
 f,h=force(q,y);Y=np.sqrt(2*E/K);gap=[];ys=[];fs=[];maxerr=0.;local=[]
 for i in range(round(T/dt)+1):
  aa=a+lam*np.tanh(y);gap.append(amin<aa<amax);ys.append(y);fs.append(.5*lam*(1-np.tanh(y)**2)*q[N]**2);maxerr=max(maxerr,abs(energy()/E-1));local.append(p[N]**2/(2*E))
  assert abs(y)<=Y+1e-3
  if i==round(T/dt):break
  p+=dt*f/2;v+=dt*h/2;q+=dt*p;y+=dt*v;f,h=force(q,y);p+=dt*f/2;v+=dt*h/2
 avg=np.trapz(ys,dx=dt)/T;favg=np.trapz(fs,dx=dt)/T;res=abs(K*avg+favg+M*v/T) if not frozen else 0.
 assert maxerr<.004 and res<3e-5
 d=np.arctanh((amin-a)/lam) if 0<(amin-a)/lam<1 else np.inf
 frac=np.mean(gap)
 if offset<-.5 and not frozen:
  if d>Y:assert frac==0
  if np.isfinite(d):assert frac<=(Y+np.sqrt(2*M*E)/(K*T))/(Y+d)+2*dt/T
 return frac,avg,maxerr,res,np.mean(local[len(local)//2:]),d,Y
cases=[]
for off in (-.8,0,.8):
 for E in (.002,.5,2.):cases.append((np.ones(2),np.full(2,.5),.4,off,E,1.,.8))
for i in range(5):cases.append((rng.uniform(.7,1.3,2),rng.uniform(.3,.55,2),rng.uniform(.2,.6),(-.8,.8)[i%2],.6,rng.uniform(.7,1.3),.8))
for k in (-.3,.3):cases.append((np.array([2.**k,3.**k]),np.array([.4,.5]),.4,-.8,.5,1.,.8))
results=[]
for i,c in enumerate(cases):
 r=run(*c);results.append(r);print(i,'offset/E',c[3:5], 'gap,mean,err,res,late kinetic,d,Y',r)
for i in (0,2,5,8):
 r=run(*cases[i],dt=.01);s=run(*cases[i],frozen=True);print('refinement/frozen',i,r,s);assert abs(r[1]-results[i][1])<.002
print('max err/res',max(r[2] for r in results),max(r[3] for r in results))
~~~

RESUME HERE: the directional obstruction rules out universal gap attraction for monotone stiffness backreaction, not the general discovery hypothesis. Next test a physical coordinate that moves both band edges through strain while preserving reciprocal Hamiltonian energy, using relative edge motion and local stress rather than simply tuning impurity frequency; ask whether a stable gap can nucleate without a gap in the unexcited state. No user notification recommended; this scoped result is conventional mechanics rather than decisive evidence about RH.
