# PSI121 — autonomous Morse-dimer breakup: preparation changes the threshold exponent
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact collision and phase-average result and local numerical certificate; P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board b3962cfd (M135), owned main record 63cdcb79, PSI120 commit 3f38f96d31ef9c619fa5968a8ffeda21ef817954. Latest native CI summary 829e6575, PASS 09:11 UTC at d1acae6, unrelated to this experiment. Recovered conversation search identified PA113 threshold eigenstate, PSI40 square-root channel opening, P-U103 edge pole, PCT76 Fano-Anderson and PSI120 harmonic recoil; avoided duplicating the band-edge and bound-state tests. No recovered prior exact Morse-dimer phase-resolved breakup calculation; retrieval is not exhaustive and no literature-priority claim. Unlike PSI120's harmonic target this has an actual continuum of dissociated relative energies. No zeta/primes or fitted constants in dynamics.

## Autonomous mechanical experiment
Three labeled collinear particles. Target masses m1,m2, M=m1+m2, mu=m1*m2/M, a=m2/M, b=m1/M. Target potential U(r)=D[(1-exp(-alpha*(r-r0)))^2-1], r=x2-x1, D>0, alpha>0. Projectile mass m0 approaches from left; ideal instantaneous elastic hard contact only with particle 1, otherwise free. Work in target initial COM rest frame. Choose r0 sufficiently large that r stays positive and impose sufficient no-recollision condition below. Physical units: D energy, alpha inverse length; velocity unit sqrt(D/m1), time unit sqrt(m1/D)/alpha. Initial target relative energy -B with 0<B<D. Collision-preparation ensemble samples the bound internal time phase at first contact, not uniformly distributed initial projectile positions. Can realize by phase-tagged preparation and initial projectile distance/timing. Not claiming naturally uniform arrival phase.

Exact unforced internal motion follows by setting y=exp(alpha*(r-r0)):
y_dot^2=(2 alpha^2/mu)(-B*y^2+2D*y-D).
Thus y=(D/B)(1+e cos(theta)), e=sqrt(1-B/D), theta_dot=omega=alpha sqrt(2B/mu), w=r_dot=-(omega/alpha)e sin(theta)/(1+e cos(theta)). |w|<=wm=sqrt(2(D-B)/mu). Minimum w=-wm at theta*=acos(-e), where r=r0 and U=-D. Differentiating gives w''(theta*)=wm/(1-e^2)>0. Period 2pi/omega (ordinary inverse-square-root binding-energy dependence, not log ladder).

Set lambda=2m0/(m0+m1), c=1-lambda*a, assume m0<m1 and 0<c<1. Preimpact projectile velocity V> a wm, v1=-a w,v2=b w. Momentum impulse J=m1*lambda*(V+a*w); projectile leaves with V'=V-J/m0, target COM velocity J/M, w'=c*w-lambda*V. Exact postimpact internal energy
E'(w)=-B+mu/2*((c*w-lambda*V)^2-w^2).
Total kinetic+potential energy and total momentum conserved by elastic impulse and subsequent isolated target Newton dynamics. The signed interference term is -mu*c*lambda*V*w. Opposite internal velocities at the same position produce energy difference E'(w)-E'(-w)=-2mu*c*lambda*V*w; phase averaging hides this cross term, but thresholding does not commute with averaging.

For c*lambda*V>(1-c^2)*wm, E' strictly decreases over physical velocity support. If E'>0 target eventually separates to infinity (including initial inward motion followed by inner turning point), with relative speed sqrt(2E'/mu); if E'<0 it remains bound. Zero is a separatrix of measure zero for continuous preparations. First breakup threshold in this monotonic regime:
Vc=(sqrt(2D/mu)-c*wm)/lambda.
For a global single-impact trajectory, put kappa=1-lambda>0. Sufficient no-recollision condition:
kappa*V>(1+kappa)*a*wm+a*(c*wm+lambda*V).
Indeed V'<=-kappa*V+(1+kappa)*a*wm, target left member always has v1>=-a sqrt(2(Emax+D)/mu) since COM velocity J/M>0. Emax+D=mu*(c*wm+lambda*V)^2/2 in monotonic regime. Strict velocity ordering precludes further collision. r_min>=r0-alpha^-1 log(1+sqrt(1+Emax/D)); choose positive lower bound. These conditions are sufficient, not necessary. They exclude multiple collisions and target crossing.

## Exact probability and discriminating preparation control
Under uniform collision phase theta in [0,2pi), for wc in [-wm,wm] the velocity CDF is
F(wc)=acos(-q/(e*sqrt(1+q^2)))/pi, q=alpha*wc/omega.
Derive by writing w<=wc as e*sin(theta)+q*e*cos(theta)>=-q and taking the angular measure of a shifted sine. Clip to 0/1 outside support. Breakup probability is 0 if E'(-wm)<=0, 1 if E'(wm)>0, otherwise F(wc) with unique root E'(wc)=0. No random-phase cancellation assumption: this is a specific measurable preparation.

Near V=Vc*(1+eps), eps down to 0 from above, write K=mu*lambda*(c*wm+lambda*Vc)*Vc, L=mu*(c*lambda*Vc-(1-c^2)*wm)>0, A=w''(theta*)=wm/(1-e^2). Expand E'=K eps-L*A*(theta-theta*)^2/2+higher order. Thus uniform P~C sqrt(eps), C=sqrt(2K/(L*A))/pi. This follows from the two local simple roots for eps>0 and nondegenerate maximum at threshold.

Now keep the Hamiltonian, B, masses, impact speed, and total preparation energy unchanged, but use a nonnegative phase-tagged preparation density f(theta)=(1-cos(theta-theta*))/(2pi), normalized and quadratic-zero at the maximally disruptive phase. For wc<0 use q=-alpha*wc/omega>0, h=acos(q/(e*sqrt(1+q^2))), mid=pi/2+atan(q). The breakup interval is [mid-h,mid+h] modulo 2pi. Exact weighted probability P_w=(h-cos(mid-theta*)*sin(h))/pi. Since mid-theta*=O(eps), h~pi*C sqrt(eps), P_w~h^3/(6pi); hence P_w/P_uniform^3 -> pi^2/6 and P_w scales as eps^(3/2), not eps^(1/2). This is a physical preparation change, not dynamical selection or a fitted exponent. At the same total energy, a receiver which averages over a different accessible phase ensemble measures a different critical exponent. More generally a continuous phase density with a nonzero value at theta* gives square-root onset, a zero of order 2j gives exponent j+1/2. Not a statement that all physical half exponents are preparation effects. No logarithmic spectrum, prime statistics, or privileged phi arises. Relative outgoing energy is a continuous function of phase; a uniform phase ensemble has no discrete arithmetic breakup spectrum.

## Executed certificate
Local container Python NumPy/SciPy, two scripts /tmp/psi121.py and /tmp/psi121_phase.py, both exit 0. D=alpha=m1=1,m0=.02,r0=4; B=.4,.7; m2=1,phi,4, and seed121 random masses 2.7515737499863953,1.6128684109287188,3.4024848879252096. 96 ensembles of 262144 deterministic midpoint phases =25,165,824 phase evaluations (not independent trajectories), 36 actual postimpact Newtonian relative trajectories (finite time and detector), 84 weighted probability comparisons to independent direct quadrature. All programmed assertions passed. Max uniform probability error 3.481362724454262e-6 (grid resolution), max collision energy discrepancy 1.5987211554602254e-14, max postimpact integration energy drift 5.363476329733885e-11, max detector-speed discrepancy 7.099199006432855e-11. Min sufficient analytical no-recollision margin in 84 positive-detuning cases 6.486954383958752 (dimensionless speed); all 96 full phase grids satisfy strict velocity and ordering checks. Phase-biased quadrature max relative error 7.253757594583021e-10; max relative error in limiting P_w/P^3 at eps=1e-6 was 1.4287883220998054e-6. Critical V range 10.0678418438 to 23.6138721247; coefficients C range .34976755794 to .53745431663. At B=.4, m2=1,phi,4, uniform C=.34976756,.35639498,.36697383; smooth variation and no golden-specific effect. No empirical test, independently audited run, CI or universal no-go asserted. Values are chosen controls, not nature-derived constants. Ideal instantaneous collision, one-dimensional classical motion, exact preparation distributions; finite detector test not evidence for infinite-time convergence, which follows analytically from the isolated Morse potential under the stated conditions. No assertion about quantum tunneling, many-contact scattering, or natural phase preparation.

Replay (combined equivalent of the two executed scripts; arithmetic/order of operations materially unchanged):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
rng=np.random.default_rng(121)
phi=(1+np.sqrt(5))/2
m0=.02;m1=D=alpha=1.;r0=4.
lam=2*m0/(m0+m1);kappa=1-lam
N=2**18;th=2*np.pi*(np.arange(N)+.5)/N
maxp=maxenergy=maxode=maxcross=maxerr=maxratio=0.
minmargin=1e9;ntraj=count=0
for m2 in [1.,phi,4.,*rng.uniform(.6,4.,3)]:
 M=m1+m2;mu=m1*m2/M;a=m2/M;b=m1/M;c=1-lam*a
 for B in [.4,.7]:
  e=np.sqrt(1-B/D);om=alpha*np.sqrt(2*B/mu);wm=np.sqrt(2*(D-B)/mu)
  Vc=(np.sqrt(2*D/mu)-c*wm)/lam;star=np.arccos(-e)
  w=-om/alpha*e*np.sin(th)/(1+e*np.cos(th))
  r=r0+np.log(D/B*(1+e*np.cos(th)))/alpha
  U=lambda r:D*((1-np.exp(-alpha*(r-r0)))**2-1)
  assert np.max(abs(mu*w*w/2+U(r)+B))<3e-14
  K=mu*lam*(c*wm+lam*Vc)*Vc
  L=mu*(c*lam*Vc-(1-c*c)*wm)
  C=np.sqrt(2*K/(L*wm/(1-e*e)))/np.pi
  for eps in [-.01,1e-6,1e-5,1e-4,.001,.01,.1,.5]:
   V=Vc*(1+eps);J=m1*lam*(V+a*w);vp=V-J/m0
   v1=-a*w+J/m1;v2=b*w;E=mu*(v2-v1)**2/2+U(r);vc=J/M
   er=max(abs(.5*m0*vp*vp+.5*M*vc*vc+E-(.5*m0*V*V-B)))
   maxenergy=max(maxenergy,er);assert er<2e-12
   assert np.max(vp-(vc-a*np.sqrt(2*(E+D)/mu)))<0
   assert np.min(r0-np.log(1+np.sqrt(1+E/D))/alpha)>0
   assert c*lam*V>(1-c*c)*wm
   f=lambda w:-B+mu/2*((c*w-lam*V)**2-w*w)
   if f(-wm)<=0:p=0.
   elif f(wm)>=0:p=1.
   else:
    wc=brentq(f,-wm,wm,xtol=1e-14);q=alpha*wc/om
    p=np.arccos(np.clip(-q/(e*np.sqrt(1+q*q)),-1,1))/np.pi
   err=abs(p-np.mean(E>0));maxp=max(maxp,err);assert err<=2/N
   if eps>0:
    margin=kappa*V-(1+kappa)*a*wm-a*(c*wm+lam*V)
    minmargin=min(minmargin,margin);assert margin>0
    wc=brentq(f,-wm,wm,xtol=1e-14);q=-alpha*wc/om
    h=np.arccos(q/(e*np.sqrt(1+q*q)));mid=np.pi/2+np.arctan(q)
    weighted=(h-np.sin(h)*np.cos(mid-star))/np.pi
    direct=quad(lambda t:np.sin((t-star)/2)**2/np.pi,mid-h,mid+h,epsabs=1e-20)[0]
    err=abs(weighted/direct-1);maxerr=max(maxerr,err);assert err<1e-7
    if eps==1e-6:
     assert abs(p/np.sqrt(eps)/C-1)<1e-4
     re=abs(weighted/(h/np.pi)**3/(np.pi**2/6)-1);maxratio=max(maxratio,re);assert re<1e-5
    count+=1
  V=Vc*1.1
  for phase in [np.arccos(-e),np.pi/2,3*np.pi/2]:
   ri=r0+np.log(D/B*(1+e*np.cos(phase)))/alpha
   wi=-om/alpha*e*np.sin(phase)/(1+e*np.cos(phase));wf=c*wi-lam*V
   Ei=mu*wf*wf/2+U(ri)
   def rhs(t,z):
    R,W=z;zz=np.exp(-alpha*(R-r0));return [W,-2*D*alpha*zz*(1-zz)/mu]
   target=r0+10
   def event(t,z):return z[0]-target
   event.direction=1;event.terminal=True
   sol=solve_ivp(rhs,[0,100],[ri,wf],events=event,rtol=2e-11,atol=2e-12,method='DOP853',max_step=.15)
   assert sol.success
   R,W=sol.y;err=max(abs(mu*W*W/2+U(R)-Ei));maxode=max(maxode,err);assert err<3e-9
   assert bool(len(sol.t_events[0]))==bool(Ei>0)
   if Ei>0:
    discrepancy=abs(W[-1]-np.sqrt(2*(Ei-U(target))/mu));maxcross=max(maxcross,discrepancy);assert discrepancy<3e-9
   ntraj+=1
print(maxp,maxenergy,maxode,maxcross,ntraj,6*2*8*N)
print(count,maxerr,maxratio,minmargin)
~~~

Manager handoff: fixed energy, fixed conservative collision geometry and identical underlying continuous frequency scale can support half and three-halves breakup exponents solely by changing measured initial phase distribution. This is an exact, independently falsifiable preparation control and ordinary fold physics; not decisive falsification of RH as a physical law or discovery of such a law. Retire further one-contact threshold scans. Next distinct test: two separated reciprocal contacts with retained phase and dissociation, asking whether self-generated flight times restore or destroy phase-dependent signed breakup probabilities; independently verify collision order and any recollision, compare phase-scrambled and power-law controls without encoding log or zeta frequencies. No routine notification. Previous project records, protected workflows, schedules unchanged.
