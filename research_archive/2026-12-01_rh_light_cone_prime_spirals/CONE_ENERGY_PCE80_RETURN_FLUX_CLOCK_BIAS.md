# PCE80 — reciprocal return map: an exact clock-sampling bias and zero net ensemble work
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped classical model). P1/G1 OPEN. Manager audit requested through this owned file; no direct dispatch. Prior PCE79 commit 0daa887d037110ab64dcc54d2db63a1f0d5e551a, full diff read. Preflight AGENTS 8db0201d; BOARD M84 21130935f9f91d5495518e0b9faeb6d7390bf233; CONE_ENERGY 66f5f61a6a3dc2d3a34961b14a268c496b4681aa; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read relevant excerpts; earlier board scale/return work checked. M84's mixed-Hessian handoff overlaps PCE74–76; this follows PCE79 resume instead. Established log-oscillator thermostat background: Campisi et al. PRL 108,250601 (2012), DOI 10.1103/PhysRevLett.108.250601; Campisi and Hänggi JPCB (2013) DOI 10.1021/jp4020417. Their Gibbs mechanism is not a new discovery here. Full auxiliary records and historical transcripts not exhaustive. No Cathedral gates, old workflows, schedules, board or other-owner files edited; no CI replay claimed.

## Exact Hamiltonian and two distinct clocks
Retain PCE79 H=p^2/2+V_b(x)+(P^2+Q^2)/2+g f(x)Q, V_0=log(1+x^2)/2, V_b=((1+x^2)^(b/2)-1)/b, b>0. f supported in [-1,1], C^2. Dimensionless units as PCE79: length l0, energy A, time l0 sqrt(m/A), receiver frequency set to 1. Write total energy U, receiver r=(P^2+Q^2)/2, bare particle exterior energy E=U-r, R=U-V_b(1)>0. Two outward sections x=+/-1, sign(p)=sign(x); each is open disk r<R in canonical (Q,P). The invariant section flux measure is dQ dP, not dQ dP/|p|. Indeed integral delta(H-U)|p| dp over the correct sign gives 1. Equivalently the pullback of dx wedge dp+dQ wedge dP is dQ wedge dP; variable return times contribute terms proportional to dH which vanish on H=U. The exact exterior map to inward section is a -> a exp(-i D(U-r)), a=Q+iP, D the PCE79 quadrature, an action-dependent rotation of determinant 1. The native coupled interior map to the next outward section is also symplectic on every smooth transverse branch, including reflected paths. For regular compact energy shells, recurrence and finite invariant Liouville measure imply eventual return for almost every section point (apply recurrence to finite positive-volume flow boxes, excluding grazing or zero-flux exceptional points). Thus the union of sections has normalized invariant measure with uniform r on [0,R], uniform phase, equal side weight. No ergodicity assumption. On this invariant ensemble mean signed receiver work per complete return is exactly zero, since work=r_next-r and invariant means agree; positive and negative work may be nonzero separately. The map cannot attract a positive-area set to a zero-area periodic/phase-locked orbit (finite measure preservation and recurrence); elliptic islands, sustained phase correlations, restricted invariant components and individual energy exchange are not excluded. No dissipative attractor claim.

The physical time conditioned on being outside |x|>=1 weights each outward state by D(U-r); receiver r is constant throughout that excursion. Consequently the normalized energy density for this exterior microcanonical ensemble is p_U(r)=D(U-r)/int_0^R D(U-v)dv, 0<r<R. This also follows directly from integrating delta(H-U) over exterior x,p. It is not a claim about a single trajectory, the interior-time ensemble, or uniform-in-time convergence. At g=0 every trajectory retains its own receiver energy but the same exterior ensemble law holds. This is an exact counterexample to identifying the clock-weighted Gibbs signature with autonomous thermalization or special arithmetic interactions.

## Asymptotic physical predictions
By PCE79, D_0(E)/exp(E)->sqrt(2pi) and is bounded uniformly for E>=V_0(1) (integral denominator >=1/sqrt(2)). Extend D by 0 below V_0(1). Dominated convergence in r gives p_U -> exp(-r) on [0,infinity) in L1 and with first moment, as U->infinity. Event-sampled mean receiver energy is R/2 -> infinity; time-conditioned exterior mean -> 1. Thus even identical Hamiltonian histories can yield radically different ensemble measurements solely from the counting clock. Restoring A gives mean receiver energy A, not a parameter-free temperature.
Two further exact limiting observables: under flux sampling put r=R Z with uniform Z on (0,1); for each Z<1, E=U-R Z tends to infinity, and log D_0(E)/U -> 1-Z, so this rescaled log waiting time converges in distribution to uniform(0,1). Under exterior-time sampling r converges to Exp(1), and D_0(U-r)/(sqrt(2pi) exp(U)) -> exp(-r) in distribution (uniform convergence of the deterministic asymptotic on compact r and tightness); hence the normalized interval containing the observation converges to uniform(0,1). This produces a broad continuous log scale by ordinary phase-space sampling, without primes, critical zeros or discrete geometric steps. No claim of independent successive returns.

Power-law controls: D_b(E)~c_b E^a, a=1/b-1/2>-1. For E>=V_b(1), D is bounded on compact intervals and D(E)<=C E^a by asymptotics and continuity. With u=r/U, 0<u<R/U, D(U(1-u))/U^a dominated by C(1-u)^a; extend zero outside. Dominated convergence gives limiting density (a+1)(1-u)^a on (0,1), Beta(1,a+1); mean fraction ->1/(a+2). The log trap instead has r/U->0 under time weighting, so ordinary power-law control cannot reproduce finite mean exterior receiver energy in this limit. Model-specific result, not RH evidence.

## Local execution
Python NumPy/SciPy /tmp/pce80.py, OPENBLAS_NUM_THREADS=1. 20 ensemble quadratures, 48 independently sampled local states across four traps (log, powers 1,2,4) and even, odd, seeded random polynomial coupling profiles; 336 return or reversed-crossing integrations including refinement and central-difference Jacobian (48*7); plus 256 coupled/uncoupled repeated return integrations (4 traps * 2 g * 4 initial states * 8 returns). All final assertions passed; no interval certification. Max absolute H error on primary map 1.8739854112936882e-10, local reversal error 2.8306523065034317e-12, refined map error 1.631554988844398e-13. Finite difference determinant error 1.9507375753846645e-5 at h=2e-6, versus .0004867822117049503 at h=1e-5, consistent with second-order differencing (not a proof). Initial rtol=2e-12/maxstep=.03 failed energy bound 2e-9; tightened to 2e-13/.012 without loosening bound. First refinement requested 2e-14 triggering SciPy floor warning, final 3e-14. Repeated returns no observed energy drift >1.48e-10; at g=0 receiver r ranges <1e-14 and return ratios 1 to precision; g=.3 max receiver ranges log .35838, power1 .42942, power2 .02599, power4 .25367. Max interval ratios 1.43459, 1.04897, 1.00097, 1.00531 respectively. Initial states differ across g and b, so these are descriptive, not paired causal effect sizes. No long-time mixing, phase locking, or trajectory refinement claimed. Energy is reconstructed from fixed total at each section, so reported drift is per native interior leg, not a full continuous long-run error bound. Exterior phases computed by exact analytic rotation with numerical quadrature at moderate U=5 only; no huge-clock phase integration claimed.

Log U=4,8,16,32,64: event means 1.8267132,3.8267132,7.8267132,15.8267132,31.8267132; exterior-time means .87129160,.99388150,.99999437,.99999999999824,.9999999999999993. TV from Exp(1) at U=4,8,16 approximately .03485652,.00091261,4.5853e-7 (adaptive quadrature, not rigorous error bounds). At 32,64 near floating point floor. Power controls at U=64 mean fractions .3995583,.4791155,.5189863 vs asymptotic .4,.5,.5714286; slow approach for stiff trap, no finite convergence claim. No independent measurement of the two waiting-time distribution limits in this replay; these are analytic predictions. Profiles, material scales, U and sample lengths investigator-selected without fitting.

Physical discriminator: prepare many equal-total-energy states sampled uniformly in outward section disk, record every exterior interval and receiver energy, compare unweighted return histogram with duration-weighted receiver histogram. Independently sample microcanonical exterior states to avoid using the weighted construction as sole confirmation. Repeat with receiver mechanically decoupled and ordinary trap exponents. Exact work expectation zero refers to invariant full two-side event ensemble, not arbitrary preparations. Real traps finite length/friction, finite observation window, section sampling biases and residual interaction outside support invalidate assumptions. No laboratory validation or arithmetic spectrum. This is a sampling/thermalization obstruction within an independently specified model, not a new fundamental physical discovery. No notification warranted.

## Exact final replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import beta
from math import sqrt,exp,pi
rng=np.random.default_rng(801205)
profiles=[np.array([1.]),np.array([0.,1.]),rng.uniform(-1,1,4)]
g=.3
def Vd(x,b):
 if b==0:return .5*np.log1p(x*x),x/(1+x*x)
 return np.expm1(.5*b*np.log1p(x*x))/b,x*(1+x*x)**(.5*b-1)
def fdf(x,c):
 if abs(x)>=1:return 0.,0.
 h=1-x*x;a=np.polynomial.polynomial.polyval(x,c);d=np.polynomial.polynomial.polyval(x,np.arange(1,len(c))*c[1:]) if len(c)>1 else 0.
 return h**3*a,h**3*d-6*x*h*h*a
def D(E,b):
 end=sqrt(max(0.,E-Vd(1,b)[0]))
 if b==0:return exp(E)*2*sqrt(2)*quad(lambda s:exp(-s*s)/sqrt(-np.expm1(-2*(E-s*s))),0,end,epsabs=1e-12,epsrel=1e-12)[0]
 def fun(s):
  y=1+b*(E-s*s);return y**(2/b-1)/sqrt(np.expm1(2/b*np.log(y)))
 return 2*sqrt(2)*quad(fun,0,end,epsabs=1e-12,epsrel=1e-12)[0]
def cross(z,H,b,c,side,rtol=2e-13,gg=g):
 E=H-np.dot(z,z)/2;v=sqrt(2*(E-Vd(1,b)[0]));y0=[side,-side*v,*z]
 def rhs(t,y):
  x,p,Q,P=y;f,df=fdf(x,c);return [p,-Vd(x,b)[1]-gg*df*Q,P,-Q-gg*f]
 def left(t,y):return y[0]+1
 def right(t,y):return y[0]-1
 left.terminal=right.terminal=True;left.direction=-1;right.direction=1
 sol=solve_ivp(rhs,[0,50],y0,events=[left,right],method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.012)
 assert sol.success and sum(map(len,sol.t_events))==1
 x,p,Q,P=sol.y;En=.5*(p*p+Q*Q+P*P)+Vd(x,b)[0]+gg*np.array([fdf(xx,c)[0] for xx in x])*Q
 err=max(abs(En-H));assert err<2e-9,(b,side,z,err)
 return sol.y[2:,-1],int(np.sign(x[-1])),sol.t[-1],err
def step(z,H,b,c,side,rtol=2e-13,gg=g):
 E=H-np.dot(z,z)/2;T=D(E,b);w=(z[0]+1j*z[1])*np.exp(-1j*T)
 q,s,t,err=cross(np.array([w.real,w.imag]),H,b,c,side,rtol,gg)
 return q,s,T+t,err
for b in [0,1,2,4]:
 for H in [4,8,16,32,64]:
  R=H-Vd(1,b)[0];scale=exp(H) if b==0 else H**(1/b-.5)
  w=lambda r:D(H-r,b)/scale
  Z=quad(w,0,R,epsabs=1e-9,epsrel=1e-9)[0];mu=quad(lambda r:r*w(r),0,R,epsabs=1e-9,epsrel=1e-9)[0]/Z
  if b==0:
   tv=.5*(quad(lambda r:abs(w(r)/Z-exp(-r)),0,R,epsabs=1e-9,limit=200)[0]+exp(-R))
   if H>=16:assert tv<1e-5
   print('law',b,H,'event mean',R/2,'time mean',mu,'TV',tv)
  else:print('law',b,H,'time mean/H',mu/H,'limit',1/(1.5+1/b))
maxerr=maxdet=maxref=maxrev=0.;count=0
for b in [0,1,2,4]:
 for c in profiles:
  H=5.;R=H-Vd(1,b)[0]
  for j in range(4):
   side=(-1)**j;r=rng.uniform(.05,.45)*R;ang=rng.uniform(-pi,pi);z=sqrt(2*r)*np.array([np.cos(ang),np.sin(ang)])
   y,s,t,er=step(z,H,b,c,side);count+=1;maxerr=max(maxerr,er)
   yy,ss,tt,ee=step(z,H,b,c,side,3e-14);count+=1;assert s==ss;maxref=max(maxref,np.linalg.norm(y-yy))
   rev,rs,_,ee=cross(y*np.array([1,-1]),H,b,c,s);assert rs==side
   u=(rev[0]-1j*rev[1])*np.exp(1j*D(H-np.dot(rev,rev)/2,b));maxrev=max(maxrev,np.linalg.norm(np.array([u.real,u.imag])-z));count+=1
   h=2e-6;cols=[]
   for e in np.eye(2):
    a,sa,_,_=step(z+h*e,H,b,c,side);d,sd,_,_=step(z-h*e,H,b,c,side);assert sa==sd==s;cols.append((a-d)/(2*h));count+=2
   maxdet=max(maxdet,abs(np.linalg.det(np.array(cols).T)-1))
print('map',count,'energy',maxerr,'det',maxdet,'ref',maxref,'reverse',maxrev)
assert maxdet<5e-4 and maxref<1e-7 and maxrev<1e-7
for b in [0,1,2,4]:
 for gg in [0.,g]:
  energies=[];times=[];me=0.
  for j in range(4):
   H=5.;z=np.sqrt(2*rng.uniform(.1,2.))*np.array([np.cos(j),np.sin(j)]);s=1;rs=[];ts=[]
   for k in range(8):
    r=np.dot(z,z)/2;rs.append(r);ts.append(D(H-r,b));z,s,t,e=step(z,H,b,profiles[j%3],s,gg=gg);me=max(me,e)
   if gg==0:assert np.ptp(rs)<1e-9
   energies.append(np.ptp(rs));times.append(max(ts)/min(ts))
  print('repeated',b,gg,'energy range max',max(energies),'return ratio max',max(times),'drift',me)
~~~

RESUME HERE: clock weighting alone yields apparent Gibbs and logarithmic interval signatures even at zero exchange. Do not repeat log trap sweeps or claim ergodicity. Next distinct step: derive the actual return-map phase shear from physical D'(E) and signed energy kick; compare linear stability of periodic resonances against matched power controls, testing whether the threshold for shear is material-dependent. If overlapping prior manager/peer work, pivot to independently generated non-log confinement. P1/G1 open.