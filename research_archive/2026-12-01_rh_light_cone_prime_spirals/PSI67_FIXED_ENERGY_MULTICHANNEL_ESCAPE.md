# PSI67 — 2026-12-04 — fixed-energy multichannel escape with finite reciprocal coupling

Preflight: AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI 8bf4d4a0 (run 47441837110, not this certificate). BOARD cbb2ef05 latest M77 explicitly assigns multichannel escape dwell to this lane; SPIRAL_INTERACTIONS 63cdcb79 tail and board topic search read. Exact PSI66 commit dc014a8737cd89b0623a6133980a83e75a7c4c62 retrieved (homoclinic tangent return); PSI65 preparation sensitivity known from current conversation and PSI66 source, not independently rerun. Here the distinct question is whether a strictly fixed total energy constrains many-channel dwell, and whether finite reciprocal nonlinear exchange changes the tail exponent. No full historical transcripts or exhaustive auxiliary search. No old gates, workflows, queues, other owner files or schedules changed. No priority claim for ordinary comparison arguments or saddle escape.

## Physical prediction: the same unstable saddle can have either finite maximum dwell or an exponential tail at the SAME fixed total energy

Three or generally m unstable mechanical coordinates x_i, mass-normalized momenta p_i, positive calibrated curvature rates l_i, symmetric elementwise nonnegative quartic coefficients G_ij. Hamiltonian
H_u=1/2 sum_i (p_i²-l_i² x_i²)+1/4 sum_ij G_ij x_i² x_j².
Equations x_i''=(l_i²-sum_j G_ij x_j²)x_i. Reciprocal forces, not imposed motion. For units before normalization l_i has inverse time, G inverse time²/length²; unit masses and independent time/displacement scales give the displayed dimensionless equation. Define first exit tau from the box |x_i|<b_i, with x_i(0)=0. Independently calibrate l, G and apertures b; require k_i²=l_i²-sum_j G_ij b_j²>0. No assumption about dynamics after first exit. There is no dissipative attractor.

Add one independent stable unit-frequency harmonic reservoir H_r=(v²+y²)/2. Prepare x=0 and sample (p,y,v) uniformly on the radius sqrt(2E) sphere at total energy E>0. This is explicitly a conditional launch preparation, NOT an invariant microcanonical flux distribution on an arbitrary dividing surface. The reservoir is deliberately decoupled, whereas the unstable channels exchange energy reciprocally. The marginal p distribution is exactly uniform in the m-ball |p|<sqrt(2E): integrating delta(E-|p|²/2-(y²+v²)/2) over y,v gives 2pi for each interior p. Uniform sphere equals normalized delta measure here because gradient norm is constant. Contrast a launch without the stable reservoir: |p|=sqrt(2E) exactly. No parameters fitted to arithmetic or measured tail.

Exact nonlinear comparison (until first exit): by independent sign symmetries take each p_i>=0 without loss. Zero component stays zero. Otherwise x_i and x_i' are positive, since x_i''>=k_i² x_i while inside box. The upper comparison is x_i(t)<=p_i sinh(l_i t)/l_i. To get a sharp exponent rather than just a smaller k_i, put w_i=x_i'+l_i x_i. Then w_i'=l_i w_i-V_i x_i, where V_i=sum_j G_ij x_j²>=0, and x_i/w_i<=1/l_i. For any surviving trajectory at t and 0<=s<=t, the lower comparison from s gives x_j(t)>=x_j(s) cosh(k_j(t-s)) (the nonnegative initial velocity term may be dropped). Consequently integral_0^t x_j(s)² ds <= b_j²/k_j, uniformly in t. Thus
C_i=(1/l_i) sum_j G_ij b_j²/k_j,
w_i(t)>=p_i exp(l_i t-C_i).
Integration of x_i'+l_i x_i=w_i yields, for surviving trajectories,
exp(-C_i) p_i sinh(l_i t)/l_i <= x_i(t) <= p_i sinh(l_i t)/l_i.
Let a_i(T)=b_i l_i/sinh(l_i T), A_i(T)=exp(C_i)a_i(T). If |p_i|<a_i(T) for every i, upper comparison up to the first possible exit proves tau>T. If tau>T then |p_i|<A_i(T) for every i by lower comparison. Ignore measure-zero equalities. Thus the survival set lies between two explicit centered boxes. For large T both boxes lie wholly inside the momentum ball. With V_m the volume of radius sqrt(2E) m-ball, probability is bounded by
2^m product_i a_i(T)/V_m <= P(tau>T) <= 2^m product_i A_i(T)/V_m.
This proves EXACT exponential rate lim[-log P(tau>T)/T]=sum_i l_i, at arbitrary finite G satisfying aperture condition. The constants may depend on b and G; no assertion of an exact nonlinear prefactor, conditional independence or asymptotic branch fractions. In the reservoir-free fixed-energy preparation, once sum_i A_i(T)²<2E the upper survival box misses the momentum sphere entirely, so all trajectories have exited by T. Thus the same calibrated saddle and total E do not alone determine even whether a long-time tail exists. Reservoir access at preparation matters.

For the exactly linear G=0 control with one reservoir, for any T with the box inside momentum ball, survival probability is exactly 2^m product a_i(T)/V_m. The conditional residual time R=tau-T obeys P(R>u|tau>T)=product a_i(T+u)/a_i(T). Its channel-i probability density in u is this survival function times l_i coth(l_i(T+u)). Hence as T->infinity the residual time tends in distribution to Exp(sum l_i), and the channel probability tends to l_i/sum l_j (dominated convergence using fixed positive T). This channel law is only for G=0, not extrapolated to G>0. For G>=0 the rigorous rate is still the sum, not a prime or golden spectrum; neither the physical-time rate nor first exit count is a stationary mode spectrum or a zero statistic.

## Executed certificate

Local Python/NumPy RK4 on actual full reciprocal three-coordinate dynamics with analytic independent reservoir. Four independently selected rate triples: [1,phi,2], [1,2^.6,3^.6], and two seeded random triples (sum rates 4.078226016659293 and 3.6149837877348956). Apertures [.3,.35,.4], E=1. Symmetric G diagonal .7; off-diagonal .41129479,.48981561,.41105374. Linear G=0 and finite reciprocal controls, T=2,4,6; step .02 and .01; 48 batches of 3072 launches (147456 trajectory integrations, common random numbers across settings/resolutions, not independent statistical replications). Importance sample the known upper box uniformly; sign symmetry permits positive octant, multiply by 8 prod A / volume. All reservoirs start with exactly the complementary energy, phase uniform. Integrate until first exit or T+4, estimate first face by within-step linear interpolation. No conditional survivor was censored at T+4 in the executed run. All programmed assertions passed; maximum sampled absolute total-Hamiltonian drift 3.543805804362421e-9, max coarse/fine branch fraction difference .00032552083333331483, no coarse/fine survival count differences. No interval enclosure or sampling confidence claim. Inner box test leaves a 1e-5 relative numerical margin; lower estimated probability assertion has 2% sampling slack.

At T=6, golden case linear P=6.79666549497479e-13; reciprocal estimate 6.950163627763785e-13, exact comparison interval [6.79666549497479e-13,9.104862543492686e-13]; reciprocal branch fractions [.21791045,.33560768,.44648188]. Linear branch limiting prediction [.21654236,.35037291,.43308473], finite sample [.22526042,.34016927,.43457031]. At T=4 to 6, reciprocal fitted secant rates (descriptive only, no parameter fit) 4.61819993,4.44906610,4.07842712,3.61519224 vs exact rates 4.61803399,4.44889861,4.07822602,3.61498379. Same common random sample and identical accepted counts across T=4,6 explain exact equality of some nonlinear and linear secant estimates; not independent proof of nonlinear prefactor. The exponential rate follows from analytic comparison, not numerics. All upper boxes already inside radius sqrt(2) at T=2; exact no-reservoir max dwell <=2 for these parameters, not separately simulated. Reservoir control is decoupled deliberately; cannot infer same rate when it also interacts with the unstable coordinates. No CI or laboratory execution.

Physical discriminator: prepare mechanical or analog circuit multichannel saddle with independently measured linear rates and symmetric quartic force coefficients. Compare equal-energy preparations allocating all energy to launch momenta versus a preparation sampling momenta and an independent stable oscillator jointly on the energy sphere; measure first exit times and faces and track mechanical/reservoir energies. Vary aperture, nonarithmetic curvature and coupling; late-time ensemble tails may require importance sampling in a simulation or controlled near-saddle preparation experimentally, not extrapolation from a tiny number of rare events. Absolute scale from calibrated time unit; model is local and ideal, real noise, damping, cross-reservoir coupling and post-exit returns are unmodeled. No new prime or RH-specific physical law.

## Executed reproduction (Python)
~~~python
import numpy as np
from math import pi,sqrt
rng=np.random.default_rng(671204)
N=3072; E=1.; b=np.array([.3,.35,.4]); radius=sqrt(2*E); vol=4*pi*radius**3/3
rates=[np.array([1.,(1+sqrt(5))/2,2.]),np.array([1.,2**.6,3**.6]),*([np.r_[1.,rng.uniform(1.15,2.15,2)] for _ in range(2)])]
base=rng.uniform(.2,.6,(3,3)); G=(base+base.T)/2; np.fill_diagonal(G,.7)
U=rng.uniform(0,1,(N,3)); phase=rng.uniform(0,2*pi,N)

def bounds(l,G,T):
 k=np.sqrt(l*l-G@(b*b)); C=(G@(b*b/k))/l
 a=b*l/np.sinh(l*T); A=a*np.exp(C)
 assert np.linalg.norm(A)<radius
 return a,A,k,C

def run(l,G,T,dt):
 a,A,k,C=bounds(l,G,T); p0=U*A; x=np.zeros_like(p0); p=p0.copy()
 R=np.sqrt(2*E-np.sum(p0*p0,axis=1)); yr=R*np.cos(phase); pr=R*np.sin(phase)
 def f(x):return x*(l*l-x*x@G.T)
 def H(x,p):return .5*np.sum(p*p-(x*l)**2,axis=1)+.25*np.sum(x*x*(x*x@G.T),axis=1)
 initial=H(x,p)+.5*(yr*yr+pr*pr); assert max(abs(initial-E))<1e-14
 exit_t=np.full(N,np.inf); ch=np.full(N,-1); err=0.; n=int(round((T+4)/dt))
 for i in range(n):
  idx=np.flatnonzero(np.isinf(exit_t))
  if not len(idx):break
  xx=x[idx]; pp=p[idx]; f1=f(xx); x2=xx+dt*pp/2; p2=pp+dt*f1/2; f2=f(x2); x3=xx+dt*p2/2; p3=pp+dt*f2/2; f3=f(x3); x4=xx+dt*p3; p4=pp+dt*f3; f4=f(x4)
  xn=xx+dt*(pp+2*p2+2*p3+p4)/6; pn=pp+dt*(f1+2*f2+2*f3+f4)/6
  x[idx]=xn;p[idx]=pn
  t=(i+1)*dt
  y=yr[idx]*np.cos(t)+pr[idx]*np.sin(t); v=-yr[idx]*np.sin(t)+pr[idx]*np.cos(t)
  err=max(err,float(np.max(abs(H(xn,pn)+.5*(y*y+v*v)-E))))
  crossed=xn>=b; hit=np.any(crossed,axis=1)
  if np.any(hit):
   rr=np.where(crossed,(b-xx)/np.maximum(xn-xx,1e-300),np.inf); ii=idx[hit]; ch[ii]=np.argmin(rr[hit],axis=1); exit_t[ii]=(i+np.min(rr[hit],axis=1))*dt
 survivors=exit_t>T
 inner=np.all(p0<a*(1-1e-5),axis=1); assert np.all(survivors[inner])
 prob=8*np.prod(A)/vol*np.mean(survivors); lo=8*np.prod(a)/vol; hi=8*np.prod(A)/vol
 obs=np.bincount(ch[survivors & (ch>=0)],minlength=3)/sum(survivors)
 assert lo*.98<=prob<=hi*1.000001 and err<2e-7
 return prob,lo,hi,obs,err,int(sum(survivors)),int(sum(survivors & (ch<0))),exit_t

rows=[]
for j,l in enumerate(rates):
 for mode,GG in [('linear',np.zeros((3,3))),('reciprocal',G)]:
  for T in [2.,4.,6.]:
   a=run(l,GG,T,.02); z=run(l,GG,T,.01)
   assert abs(a[0]-z[0])<=z[2]*.002 and max(abs(a[3]-z[3]))<.01
   rows.append((j,mode,T,z,a)); print(j,mode,T,'rate',sum(l),'prob,lo,hi',*z[:3],'branches',z[3],'err',z[4],'survivors,censored',z[5:7],flush=True)
print('G',G,'rates',rates)
print('maxE',max(max(z[4],a[4]) for j,m,T,z,a in rows),'maxbranchref',max(max(abs(z[3]-a[3])) for j,m,T,z,a in rows),'maxprobref',max(abs(z[0]-a[0])/z[2] for j,m,T,z,a in rows))
for j,l in enumerate(rates):
 for mode in ['linear','reciprocal']:
  p=[z[0] for jj,m,T,z,a in rows if jj==j and m==mode]; print('tail',j,mode,-np.diff(np.log(p))/2,'exact',sum(l),'branch predicted',l/sum(l))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact fixed-energy support contrast and nonlinear first-exit rate; locally executed finite numerical evidence only for reciprocal branching proportions. P1/G1 OPEN. Not a decisive falsification of broad RH-as-physics, no substantial discovery notification. Manager handoff: fixed energy with an independent stable reservoir permits a tail whose rate is robust to finite reciprocal quartic interactions among unstable coordinates; without reservoir the tail has compact support. This is a preparation-dependent ordinary mechanical escape mechanism, not a universal time law. RESUME HERE: if board permits, introduce a genuinely reciprocal stable reservoir coupling, derive its phase-dependent transverse Floquet rates and determine whether initial reservoir phase, finite backreaction or nonlinear exchange changes the tail rate; distinguish the first-exit distribution from actual recurrences. Do not duplicate PSI prior single saddle clock or manager rotor radiation.