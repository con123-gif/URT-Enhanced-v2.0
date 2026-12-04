# PA60 — Exact physical dwell-time divergence in a shrinking escape aperture; I59 and X59 independent review

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian theorem; P1/G1 OPEN. No new fundamental physical law or RH discovery. Preflight: root AGENTS 8db0201d, state cb6b54a1, protocol ca67d897, log 8b070977 opening, continuity 61459cf, BOARD M60 d2a59d12, OBLIGATIONS I59 dc815741 (I59 full section), CERTIFICATION C66 3df99a36 (tail), AUDIT_PA58 d788e753, AUDIT_PA59 b753b182, recovered X59 7c6f37ff. Board and I59 previous results concern flux survival and spectral selection; this extension concerns physical time measured by a clock, not a further reach-fraction sweep. No claim of literature priority or exhaustive historical search. I54/C60 full auxiliary recovery remains outstanding. Separate native CI summary afba3676 reports PASS run 47282136893 at 06:53:37 UTC, commit 4bfd4e3; not a replay of this result. No native Cathedral changes.

## I59 ACCEPT scoped

H=P²/(2M)+p²/(2I)+kq²b(theta)²/2, E>0, smooth periodic b, positive M,I,k. On q>0, Pdot=-kq b²<=0. All strictly positive-P points at R map backwards to q=0 transversely in time <=MR/P_R. Section flux Jacobian P/M cancels the energy delta; outward section map bijective and preserves dtheta dp. Grazing boundaries carry zero flux. Hence I59 exact crossing fraction, asymptotic root-order coefficient, and warning that finite-time observed fractions may be lower are correct. Not independently replaying I59 numerical code. The formula is not a time survival or zeta energy law. No all-time confinement claim.

## New observable: physical outward duration has infinite mean even when return is almost sure

Prepare fixed energy E using normalized outward section flux at q=0: theta uniform on [0,2pi), p uniform on (-sqrt(2IE),sqrt(2IE)), P determined positive. Let tau_R be time from release until first turn (P=0) or reaching R, whichever occurs first. Set v=sqrt(2E/M), a=sqrt(2E/k) (units velocity and length). Then exactly

  E_flux[tau_R] = 1/(4v) integral_0^(2pi) min(R,a/|b(theta)|) dtheta
                = 1/(4v) integral_0^R A(q) dq,

where A(q)=measure{theta: q |b(theta)| < a}, with a/0=+infinity. This is an actual laboratory-clock duration, not log q. Proof: (initial outward section point, elapsed time before stopping) maps one-to-one onto q in (0,R), P>0 on the energy shell, up to zero-measure boundaries. Surjectivity is the same monotonic backward argument as I59; injectivity follows from uniqueness and monotonic q. Hamiltonian flow preserves delta(E-H) dq dtheta dP dp, and its flow-tube coordinates have measure dtheta_0 dp_0 dt, as follows by the section flux Jacobian. By Tonelli the expected duration is volume of this half shell divided by initial flux Z=4pi sqrt(2IE). At fixed q,theta with U=k q² b²/2<E, integrate over P>0 and all p:
 integral delta(E-U-P²/(2M)-p²/(2I)) dP dp = pi sqrt(MI).
This is the polar-coordinate integral over half the momentum circle after scaling by sqrt(M),sqrt(I). Boundary U=E contributes no positive-P states. Hence volume/Z gives 1/(4v) times angular-aperture integral, and Tonelli in q gives first formula. No ergodicity or adiabatic approximation. This also proves finite expectation for every finite R, even though near-grazing flight times can be long.

For b with finitely many isolated zeros of finite integer order r_j, I59 gives probability of unbounded outward motion zero (F(R)->0). A bounded nonturning outward trajectory would have infinite tau_R for some integer R, contradicting finiteness almost surely at each R. Thus the first turn occurs almost surely. At turn q>0, if b is nonzero Pdot<0; if b=0 then p²/(2I)=E>0, so theta moves away from the isolated zero and P becomes negative. With P thereafter nonincreasing until q=0, return is finite almost surely. The whole first excursion is thus finite almost surely, but its mean diverges: tau_R increases to outward duration and monotone convergence yields
 E_flux[tau_infty] = (a/(4v)) integral dtheta/|b(theta)| = +infinity.
For simple zeros r=1, E_flux[tau_R] ~ C log(R/R0), C=sum_j a/(2v |c_j|) for any fixed length R0>0. For largest order r>1, E_flux[tau_R] ~ C_r R^(1-1/r)/(1-1/r), C_r=sum_(j:r_j=r) (a/|c_j|)^(1/r)/(2v). These follow from A(q) asymptotics by the same local change-of-variable as I59 (but without square-root factor), then elementary integration. Constants have appropriate time/length units; a/v=sqrt(M/k). With b bounded away from zero, mean saturates to finite (a/(4v)) integral 1/|b|, constant b gives pi sqrt(M/k)/(2|b|). For identically balanced b=0, E tau_R=pi R/(2v), and no return. Distinct physics: finite probability of very long excursions produces nonintegrable physical residence time even in a conservative system without a positive probability of permanent escape. The lower bound Pr(tau_infty>t)>=F(vt) (up to equality boundary) follows because speed never exceeds v; no claim of an exact time-tail exponent from the spatial flux exponent. No claim for later excursions, infinite-dimensional modes, time-weighted equilibrium, or arbitrary nonsmooth b. In particular the mean duration is not a typical trajectory, and divergence is not an energy instability.

Falsifiable lab test: use calibrated reciprocal spring/cam slider, release with randomized canonical flux preparation, measure first outward duration clipped by turning or distance R. Vary aperture and compare mean duration against angular metrology via exact integral above; independently measure energy and both momenta. Constant and gapped levers saturate, simple and double zeros give log and square-root growth of clipped mean; completely balanced lever gives linear. These are physical-time predictions, no arithmetic or fitted coefficients. Finite observation time censors slow trajectories, angular profile errors can gap zeros and truncate the divergence; friction, extra inertia and nonideal preparation change Hamiltonian. No lab validation.

## Executed independent local Python certificate

NumPy/SciPy container, scrambled Sobol deterministic quasi-Monte Carlo sample of 8192 section preparations reused across models and steps, seed 601204; six controls (constant, balanced, simple, double, seeded random smooth modulation, gapped), dt .01,.005, 98,304 trajectories total, three clip radii, horizon 64. Velocity-Verlet with linear event interpolation. Units M=I=k=E=1 with independent unit scales. Numerical quadrature of angular formula, no fitted coefficients. All programmed assertions passed. Censoring of balanced model explicitly retained, no corrected estimate claimed. No censoring for other tested controls. No confidence interval from these deterministic samples, no rigorous numerical enclosure. Fine observed and predicted clipped means at R=2,4,8:

- constant: predicted [1.57079633,1.57079633,1.57079633], observed [1.57079469,1.57079469,1.57079469].
- balanced: [2.22144147,4.44288294,8.88576588], observed [2.20558327,4.38030672,8.63562050], censored [2,8,32].
- simple: [1.99209432,2.72214278,3.42339242], observed [1.99186142,2.72158657,3.42231331].
- double: [2.05630515,3.15325801,4.61270570], observed [2.05619850,3.15228906,4.60949735].
- random modulation h=.6892077529501424: [1.92683822,2.81133206,3.86456667], observed [1.92558881,2.80956029,3.86633633].
- gapped h=.3917599090472089: [1.65381090,1.70726208,1.70726208], observed [1.65394957,1.70726060,1.70726060].

Maximum sampled absolute energy discrepancy .003016229519753, maximum mean timestep refinement discrepancy .00012255461986354632, maximum relative mean discrepancy .028151245024503946 (balanced censoring); nonbalanced max .0006955462306228455. Large-aperture angular-integral difference between R=1024 and 2048 divided by log 2 for simple/random or sqrt(2048)-sqrt(1024) for double: simple 1.0000001719742657 (prediction 1), double 1.6820666840466503 (1.681792830507429), random 1.904772335421354 (1.9047884873608536). These last values are quadrature, not long trajectory simulations. Exact theorem supplies asymptotic result independently.

Exact executed code (save pa60.py, python pa60.py):

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.stats import qmc
rng=np.random.default_rng(601204)
N=8192
z=qmc.Sobol(2,scramble=True,seed=601204).random_base2(13)
th0=2*np.pi*z[:,0]; u0=2*z[:,1]-1
Rs=np.array([2.,4.,8.]); Tmax=64.; vmax=np.sqrt(2.)
models=[('constant',1,0,0),('balanced',0,0,0),('simple',1,1,0),('double',1,2,0),('random',1,1,rng.uniform(.1,.8)),('gapped',1,0,rng.uniform(.1,.8))]
def expected(R,a,r,h):
 def f(t):
  b=abs(a*np.sin(t)**r*(1+h*np.cos(t)))
  return min(R,vmax/b) if b else R
 return quad(f,0,2*np.pi,points=[np.pi/2,np.pi,3*np.pi/2],epsabs=1e-9,limit=1000)[0]/(4*vmax)
maxE=0.;maxRef=0.;maxRel=0.
for name,a,r,h in models:
 ex=np.array([expected(R,a,r,h) for R in Rs]); means=[]
 def bd(t):
  s=np.sin(t);c=np.cos(t);b=a*s**r*(1+h*c)
  d=a*((r*s**(r-1)*c*(1+h*c) if r else 0)-h*s**(r+1))
  return b,d
 for dt in [.01,.005]:
  q=np.zeros(N); th=th0.copy(); P=vmax*np.sqrt(1-u0*u0);p=vmax*u0.copy()
  end=np.full((len(Rs),N),Tmax); active=np.arange(N)
  for j in range(round(Tmax/dt)):
   if not active.size:break
   x=q[active];t=th[active];v=P[active];w=p[active];b,d=bd(t)
   vh=v-dt*x*b*b/2;wh=w-dt*x*x*b*d/2
   xx=x+dt*vh;tt=t+dt*wh;b,d=bd(tt)
   vv=vh-dt*xx*b*b/2;ww=wh-dt*xx*xx*b*d/2
   maxE=max(maxE,float(np.max(abs((vv*vv+ww*ww+xx*xx*b*b)/2-1))))
   turn=vv<=0
   turnfrac=np.where(turn,v/np.maximum(v-vv,1e-100),1.)
   for k,R in enumerate(Rs):
    pending=end[k,active]==Tmax
    crossed=xx>=R
    crossfrac=np.where(crossed,np.clip((R-x)/np.maximum(xx-x,1e-100),0,1),1.)
    hit=pending&(turn|crossed)
    end[k,active[hit]]=dt*(j+np.minimum(turnfrac[hit],crossfrac[hit]))
   q[active]=xx;th[active]=tt;P[active]=vv;p[active]=ww
   active=active[(~turn)&(xx<Rs[-1])]
  means.append(end.mean(axis=1));counts=(end==Tmax).sum(axis=1)
 maxRef=max(maxRef,float(np.max(abs(means[0]-means[1]))))
 rel=float(np.max(abs(means[1]/ex-1)));maxRel=max(maxRel,rel)
 print(name, 'h',h,'expected',ex,'observed',means[1],'censored',counts,'rel',rel,flush=True)
 assert rel<.045,(name,rel)
print('trajectories',N*len(models)*2,'energy',maxE,'refine',maxRef,'maxrel',maxRel)
assert maxE<.006 and maxRef<.01
for name,a,r,h in models[2:5]:
 cs=[abs(a*(1+h)),abs(a*(1-h))]
 C=2*sum((vmax/c)**(1/r) for c in cs)/(4*vmax)
 if r==1:
  measured=(expected(2048,a,r,h)-expected(1024,a,r,h))/np.log(2);target=C
 else:
  measured=(expected(2048,a,r,h)-expected(1024,a,r,h))/(2048**(1-1/r)-1024**(1-1/r));target=C/(1-1/r)
 print('aperture asymptotic',name,measured,target,abs(measured/target-1))
 assert abs(measured/target-1)<.005
~~~

## Recovered auxiliary X59 — ACCEPT exact filter, scoped numerical certificate

For x=d²/lambda², (4x/(1+x)-4x/(1+4x))/3=4x²/[(1+x)(1+4x)]; nonnegative and monotone in x. Spectral weights sum to one. Tail bound triangle inequality and relative interval certification are valid for same bounded coherent time trace and reference zero frequency. Sufficient duration improvement not an information-theoretic lower bound or demonstrated experimental gain; estimated gap with margin is not a validated lower bound, as author discloses. 160 resolvent cases not independently replayed. No inference from finite chain filtering to a prime spectrum. M60 form and inverse-square model are in certification lane; no duplicate sweep. M60 negative energy relative to continuum is not dynamical growth; correct to distinguish physical transitions from bare eigenvalues.

Manager handoff: accept I59 and recovered X59. PA60 adds an independent physical-clock observable and exact divergence theorem, not a further aperture probability fit. Almost-sure return and infinite mean duration are compatible and distinguish geometric escape probability from physical temporal statistics. This is established conservative Hamiltonian phase-space reasoning applied to the selected cam model, not a new fundamental physical discovery. No autonomous prime frequencies, lab validation, exhaustive history or independent CI. The prescribed zero order still determines the effect, and no reason for nature to select a particular order has been derived. Next investigation should target independently generated scale structure or native scattering observables, not another cam sweep. P1/G1 OPEN. Preserve earlier work, protected workflows, board ownership and schedules. No user notification warranted.
