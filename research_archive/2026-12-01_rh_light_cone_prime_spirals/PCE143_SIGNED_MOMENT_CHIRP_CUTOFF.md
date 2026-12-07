# PCE143 — signed angular moment cuts off a logarithmic vortex clock
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal equations and finite numerical checks. P1/G1 OPEN. Manager audit requested; no routine notification.

Preflight: root AGENTS a45bff80, native state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 576bb6a8 (23:41 PASS for unrelated 65e6b9f), BOARD 60453fca (latest manager gravitational instability, distinct dynamics), CONE_ENERGY 66f5f61a, PRIME_GEOMETRY c633efb8, LOG_TIME 59aeeff7, OBLIGATIONS 70330d65, URT_SPIRALS bf50a2e6; PCE142 16adc6fa4f82ded218688415cda5c939863a8b43, blob 991af149. Checked relevant excerpts, not exhaustive historic archive, full registry or complete old conversation. User's current instructions supply arithmetic definitions; no arithmetic amplitudes or prime labels inserted into dynamics. Continue PCE142's precise resume question. No native queue/gates/workflow edits.

## Exact two-sided cutoff and phase budget
Use PCE142 dimensionless point-vortex equations dz_i/dtau=i sum_(j!=i) q_j(z_i-z_j)/|z_i-z_j|² with q=(2,2,-1). Physical length unit ell, tau=kappa*t/(2pi ell²) where kappa is circulation unit. Define s=r12², x=r13², y=r23². Signed conserved L=4s-2(x+y) and H=log(xy/s²). Set m=-L/4, D=exp(H), u=m/s. Initial s=1, choose fixed 1/4<D<1, nonzero sufficiently small m of either sign. Thus x+y=2(s+m), xy=D s². On shrinking branch let z3 relative to midpoint and pair direction be sqrt(s)(a+ib), a,b>0. Then
a²=(1+u)²-D, b²=D-(u+1/2)².
The second follows from x+y=2s(a²+b²+1/4). Positivity of x,y forces 1+u>=sqrt(D). The first turning point must satisfy a=0 or b=0; geometry yields sharp bounds
s_min=m/(sqrt(D)-1/2) for m>0;
s_min=|m|/(1-sqrt(D)) for m<0.
At positive m the endpoint is collinear (b=0); at negative m the endpoint is isosceles (a=0). Both endpoints have nonzero pair separations since s>0, xy=D s². Substitution in the actual velocity equations gives s'=-4ab/D and theta'=[4+(2a²-1-u)/D]/s. The roots of a² or b² at the appropriate endpoint are simple, the other factor positive. Thus on the initial shrinking branch the time integral to s_min converges as inverse square root. Smooth ODE at the endpoint and the positive limiting second derivative (differentiate s'^2 as a function of s) give a genuine local minimum. No assumption of attraction or indefinite locking.

Measured phase excursion up to this first turn is exactly
Phi(m,D)=integral from s_min to 1 of F(m/s) ds/s,
F(u)=[4D+2((1+u)²-D)-1-u]/[4 sqrt(((1+u)²-D)(D-(u+1/2)²))].
Since F analytic near zero, F(u)-F(0)=O(u), and its endpoint singularity is integrable, substitution u=m/s yields
Phi=F(0) log(1/|m|)+C_sign(D)+O_D(|m|),
F(0)=(1+2D)/(4 sqrt((1-D)(D-1/4))).
The constant is finite and independent of m for fixed D and sign, not fitted. Explicitly C=F(0) log|u_end| + integral between 0 and |u_end| of [F(sign*magnitude)-F(0)]/magnitude d magnitude, where sign is sign(m). Thus each decade reduction of the conserved signed-moment error adds F(0) log(10) radians asymptotically; closest physical pair length is ell sqrt(s_min), linear in sqrt(|m|), not in |m|. At fixed D the ratio of positive to negative cutoff squared distances for equal |m| is (1-sqrt D)/(sqrt D-1/2), not universal. Compare PCE142 smooth-core cutoff proportional to core radius squared; the present ideal cutoff exists with zero core. The combination of both effects is not derived here. Inverse relation |m|=O_D(exp(-Phi/F(0))) gives preparation precision needed for long chirps, not a probability or arithmetic energy estimate. At m=0 the previously derived unlimited ideal collapse chirp is recovered. Critical time exponent and frequency do not select prime spectrum.

## Executed receipt
Local container Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. 48 logarithmic trajectories: two tolerances, D=.55,.8 and two random D from seed 143 (.6739960479264152,.8430376301525059), both signs, |m|=.01,.001,.0001. Four power-law kernel controls p=.5 at fine tolerance, D=.55,.8, both signs |m|=.01. 12001 sampled points per trajectory, event defined independently by native pair velocity, no prescribed cutoff in solver. All programmed assertions passed. Maximum log-model sampled invariant absolute error 3.76368091e-8, relative cutoff error 1.62048106e-8, absolute phase error vs quadrature 1.51150644e-7 radians. For random D=.84303763, fine slopes per natural log decade 2.20481414 (negative m) and 2.19722438 (positive m), predicted limit 2.20099617. For D=.67399605, slopes 1.57924286 and 1.57848933, limit 1.57886247. Slopes measured, not separately asserted. Power controls at D=.55: squared minima .0578551712 and .0213860544 vs log predictions .0387026633 and .0413873283; at D=.8: .126050301 and .0179360316 vs .0947213595 and .0253532217. Controls conserve their own power energy, not log H; comparison is at same geometry and circulation, not equal H between Hamiltonians. Their event occurrence was not separately asserted; all reached event in observed output but code only asserts events for log case, so treat power endpoints as measured endpoints, not certified minima. No independent solver, interval numerical errors, laboratory or fresh CI. One seed, deliberately prepared circulating triples, investigator-selected test D/m/p, no material core or compressibility, classical point-vortex mechanics, no claim literature novelty. This falsifies unlimited logarithmic phase under nonzero moment in this ideal family only, not a general physical-law hypothesis.

## Replay (executed)
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
q=np.array([2.,2.,-1.]);rng=np.random.default_rng(143)
def run(D,m,p,tol):
 a=np.sqrt((1+m)**2-D);b=np.sqrt(D-(m+.5)**2);z=np.array([-.5+0j,.5+0j,a+1j*b]);z-=np.dot(q,z)/sum(q)
 def ds(z):return np.array([abs(z[1]-z[0])**2,abs(z[2]-z[0])**2,abs(z[2]-z[1])**2])
 def rhs(t,z):
  d=z[:,None]-z[None,:];s=abs(d)**2;np.fill_diagonal(s,np.inf);return 1j*((d/s**(1+p/2))@q)
 def event(t,z):
  d=z[1]-z[0];v=rhs(t,z);return 2*np.real(np.conj(d)*(v[1]-v[0]))
 event.terminal=True;event.direction=1
 smin=m/(np.sqrt(D)-.5) if m>0 else -m/(1-np.sqrt(D));uend=m/smin
 def rate(u):
  A=(1+u)**2-D;B=D-(u+.5)**2;w=4+(2*A-1-u)/D;return w*D/(4*np.sqrt(A*B))
 def integrand(v):
  u=uend+(m-uend)*v*v;return rate(u)*2*(m-uend)*v/abs(u)*np.sign(m-uend)
 pred=quad(integrand,0,1,epsabs=1e-9)[0]
 sol=solve_ivp(rhs,[0,3],z,rtol=tol,atol=tol*.01,method='DOP853',max_step=.003,events=event,dense_output=True);assert sol.success
 zs=sol.sol(np.linspace(0,sol.t[-1],12001)).T;S=np.array([ds(zz) for zz in zs]);phase=np.unwrap(np.angle(zs[:,1]-zs[:,0]))[-1];L=4*S[:,0]-2*(S[:,1]+S[:,2]);h=np.log(S[:,1]*S[:,2]/S[:,0]**2) if p==0 else (4*S[:,0]**(-p/2)-2*S[:,1]**(-p/2)-2*S[:,2]**(-p/2))/p
 err=max(np.max(abs(L+4*m)),np.max(abs(h-h[0])),np.max(abs(zs@q)));assert err<3e-6
 if p==0:
  assert len(sol.t_events[0])==1;assert abs(S[-1,0]/smin-1)<2e-5;assert abs(phase-pred)<2e-5,(D,m,phase,pred)
 print(f'{D:.8f} {m:+.5g} {p} {tol:g} {S[-1,0]:.9g} {smin:.9g} {phase:.9g} {pred:.9g} {err:.3g}')
 return phase,err,abs(S[-1,0]/smin-1),abs(phase-pred)
results=[]
Ds=[.55,.8,*rng.uniform(.55,.85,2)]
for tol in [1e-9,1e-11]:
 for D in Ds:
  for sign in [-1,1]:
   phases=[]
   for mag in [.01,.001,.0001]:
    x=run(D,sign*mag,0,tol);results.append(x);phases.append(x[0])
   slope=(phases[-1]-phases[-2])/np.log(10);target=(1+2*D)/(4*np.sqrt((1-D)*(D-.25)))
   print('slope',D,sign,slope,target)
for D in [.55,.8]:
 for sign in [-1,1]:run(D,sign*.01,.5,1e-11)
print('log runs',len(results),'max invariant, relative cutoff, phase errors',np.max(np.array(results)[:,1:],axis=0))
~~~

Physical discriminator: at fixed circulation and measured H, prepare both signs of small signed moment, track pair distance and orientation; predict distinct collinear/isosceles turning geometries, cutoff slopes and additional rotations per decade. Compare independently calibrated finite-core media and alternate kernels. No zeta amplitudes, RH, or physical measurements. Manager audit requested for exact invariant algebra and endpoint phase asymptotics. RESUME HERE: P1/G1 remain open. Do not repeat this classical chirp cutoff with another grid. Next test whether a distinct autonomous interacting system can produce a stable logarithmic oscillator with a physical phase observable insensitive to initial geometry; first check manager's central configurations to avoid overlap. No changes to old projects, board, protected workflows, schedules or physical gates. No substantial new fundamental discovery; private checkpoint only.
