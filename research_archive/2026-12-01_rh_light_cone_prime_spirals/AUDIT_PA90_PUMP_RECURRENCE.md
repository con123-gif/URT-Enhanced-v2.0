# PA90 — 2026-12-05 — independent M90 audit: recurrent pump action versus aligned separatrix

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped equal-gain resonant-envelope dynamics, P1/G1 OPEN. Sources: BOARD.md latest M90, M89, prior PA89 commit efe075fddf137cf436108bbe85c99a4f2710932b, integration I89 commit 9072b4a4566fc352589f388f270aa18a1e05b625; AGENTS.md, continuity protocol and historical AUDIT.md read. Recovered conversation summaries of 23 Nov–1 Dec include prime-delay scattering, coupled spirals and golden-tunnel phase tests, but no specific equal-gain autonomous pump recurrence; full transcripts and exhaustive auxiliary archive not retrieved. Dedicated project only. This is a local extension of standard resonant nonlinear wave mechanics, not a literature novelty claim.

## M90 audit
Accept its aligned positive real seed theorem: F(S*)=C has a unique turning point, normalized peak weights tend to the largest-gain set with ties proportional to squared seeds; the fixed positive minimum gain provides the integrable majorant for the delay correction, whose integral is ln(2)/G. The O(eps²) normalization error times log(1/eps) vanishes. The conserved carrier energy is conditional on exact resonance, not on H alone. The event delay is not logarithmic phase in physical time. No universal 1/2 gain-ratio law follows. The generic-phase control receipt is finite only, not a recurrence or generic asymptotic proof. I did not rerun M90's aligned sweep. The new discriminator below is an exact phase-sensitive recurrence, including a genuinely nondepleting phase control for arbitrary positive gains.

## PA90.1 — exact equal-gain reduction for arbitrary complex preparations
Use M90's equations a'=-g sum(b_j c_j), b_j'=g a conj(c_j), c_j'=g a conj(b_j), common g>0. Normalize initial pump a=1 by amplitude/phase, time units as in M90. Define u=|a|², B=sum|b|², C=sum|c|², P=sum b c. Conserved I=u+B, J=u+C. P'=g a(B+C), B'=C'=2g Re(conj(a)P). Hence D=BC-|P|²>=0 and h=Im(conj(a)P) are conserved (differentiate; (conj(a)P)'=-g|P|²+g u(B+C) is real). Therefore
u'^2=4g² [u((I-u)(J-u)-D)-h²].
Also u''=2g² f'(u), f(u)=u((I-u)(J-u)-D)-h², directly from the complex equations, including turning points. For seeds b(0)=eps Bvec,c(0)=eps Cvec fixed, define B0=||Bvec||², C0=||Cvec||², P0=Bvec dot Cvec (bilinear, not Hermitian). Then I=1+eps²B0,J=1+eps²C0,D=eps⁴(B0 C0-|P0|²),h=eps² Im P0. Let d=sqrt((B0+C0)²-4(Re P0)²)>0. For fixed nonzero preparation satisfying d>0, the cubic has distinct roots for all sufficiently small eps:
r1=eps⁴(Im P0)²+O(eps⁶), r2,3=1+eps²[(B0+C0 ∓ d)/2]+O(eps⁴).
Proof: small root simple at eps=0 by implicit function, and substituting u=1+eps²v gives f/eps⁴=(1+eps²v)[(B0-v)(C0-v)-(B0 C0-|P0|²)]-(Im P0)², whose limiting roots are simple by d>0. If h=0 then r1=0 exactly. Physical u initially 1 belongs to [r1,r2] since u<=min(I,J), f(1)>=0 and r3 lies at or above max(I,J) at leading order. More precisely f(1)=eps⁴(Re P0)²>=0, f(min(I,J))<=0, with continuity and r1 small; r2>=1 and r3>=min(I,J) (possible equality). For Re P0=0, u=1=r2 exactly, acceleration negative because f'(r2)<0. Both simple endpoints have nonzero acceleration. Thus pump ACTION is periodic between r1,r2 (not necessarily every complex phase or mode amplitude). Substitute u=r1+(r2-r1)sin²θ:
period = 2 K(k)/(g sqrt(r3-r1)), k²=(r2-r1)/(r3-r1), K complete elliptic integral with modulus k.
As eps→0, complementary parameter 1-k²=eps² d(1+O(eps²)), and standard K(k)=ln(4/sqrt(1-k²))+o(1). Thus
period = (2/g)[ln(1/eps)+ln(4/sqrt(d))]+o(1).
Minimum pump action scales as eps⁴(Im P0)², not generally exactly zero. This recurrence occurs for all sufficiently small seeds with d>0 and common gain; no phase averaging or prime frequencies assumed. The aligned pulse is a separatrix exception, not an attractor of the conservative system. d=0 requires equality of Cauchy and arithmetic-geometric inequalities and real P0, i.e. Bvec=±conj(Cvec) for nonzero seeds. The minus choice is an exact nondepleting control even for unequal positive gains: take a real positive, c_j=-conj(b_j). Then a'=sum g_j |b_j|²>=0, b_j'=-g_j a b_j, so daughters decay at least exp(-g_j a(0)t), and pump approaches sqrt(I). The plus aligned sector is M90's one excursion. This does not assert stability or recurrence for unequal gains, finite detuning, dissipative systems, or infinite mode count. No arithmetic law obtained.

Physical discriminator: calibrate equal small-signal gains, release pump with fixed complex daughter preparation, vary seed attenuation eps. Measure repeated pump intensity minima and spacing, rather than first depletion time alone. Compare generic fixed phases with aligned and opposite-phase controls, and deliberately unequal gains. Prediction: recurrence period slope 2/g against ln(1/eps) in normalized units, minimum intensity proportional to eps⁴ times squared calibrated Im P0, exact opposite-phase control no depletion. Equal gain and carrier resonance are imposed experimental conditions, not predictions. Noise floor, pump loss, gain mismatch and detuning may prevent long-time recurrence. No fundamental log clock: each fixed seed has an ordinary periodic action, whose period changes logarithmically with preparation.

## Local executed certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pa90.py, NumPy/SciPy DOP853; exit 0. 23 integrations = 15 generic fixed-preparation trajectories (three random mode counts, orthogonal and quadrature controls, three seed scales each), five step refinements, three exactly opposite-phase controls with uniform, power-law and random gains. Max invariant discrepancy 4.88498131e-15, period discrepancy 1.74629058e-8, minimum action discrepancy 7.48433018e-21. At eps=1e-4 period asymptotic discrepancies 1.30847812585e-7,1.32563631183e-7,1.32882163939e-7,1.32143725295e-7,1.25000866547e-7. All assertions passed. No independent CI replay, interval-certified errors or laboratory result. Code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipkm1
rng=np.random.default_rng(90120512)
profiles=[]
for n in [2,4,7]:
 b=rng.normal(size=n)+1j*rng.normal(size=n);c=rng.normal(size=n)+1j*rng.normal(size=n)
 profiles.append((b/np.linalg.norm(b),c/np.linalg.norm(c)))
profiles += [(np.array([1,0],complex),np.array([0,1],complex)),(np.array([1,0],complex),np.array([1j,0],complex))]
err=np.zeros(3);asym=[];count=0
for B,C in profiles:
 B0=np.vdot(B,B).real;C0=np.vdot(C,C).real;P0=B@C;d=np.sqrt((B0+C0)**2-4*P0.real**2)
 for eps in [1e-2,1e-3,1e-4]:
  n=len(B);g=.7;I=1+eps**2*B0;J=1+eps**2*C0;D=eps**4*(B0*C0-abs(P0)**2);h=eps**2*P0.imag
  from scipy.optimize import brentq
  v0=(B0+C0-d)/2;v1=(B0+C0+d)/2
  def f(v): return (1+eps**2*v)*((B0-v)*(C0-v)-(B0*C0-abs(P0)**2))-P0.imag**2
  v2=brentq(f,v0-d/4,v0+d/4,xtol=1e-14);v3=brentq(f,v1-d/4,v1+d/4,xtol=1e-14)
  r2=1+eps**2*v2;r3=1+eps**2*v3
  r1=0 if h==0 else brentq(lambda u:u*((I-u)*(J-u)-D)-h*h,0,2*h*h,xtol=1e-30)
  period=2*ellipkm1(eps**2*(v3-v2)/(r3-r1))/(g*np.sqrt(r3-r1));approx=(2*np.log(1/eps)+2*np.log(4/np.sqrt(d)))/g
  def rhs(t,z):
   a=z[0];b=z[1:1+n];c=z[1+n:];return g*np.r_[-b@c,a*c.conj(),a*b.conj()]
  def ev(t,z):return 2*np.real(z[0].conj()*rhs(t,z)[0])
  ev.direction=1
  for step in ([.09,.045] if eps==1e-3 else [.09]):
   s=solve_ivp(rhs,(0,2.2*period),np.r_[1+0j,eps*B,eps*C],events=ev,rtol=3e-12,atol=1e-14,max_step=step,method='DOP853');count+=1
   u=abs(s.y[0])**2;bb=np.sum(abs(s.y[1:1+n])**2,axis=0);cc=np.sum(abs(s.y[1+n:])**2,axis=0);p=np.sum(s.y[1:1+n]*s.y[1+n:],axis=0)
   e=max(np.max(abs(u+bb-I)),np.max(abs(u+cc-J)),np.max(abs((s.y[0].conj()*p).imag-h)))
   tt=s.t_events[0];zz=s.y_events[0];mask=(abs(zz[:,0])**2<.1);tt=tt[mask];zz=zz[mask];assert len(tt)>=2
   err=np.maximum(err,[e,abs((tt[1]-tt[0])-period),max(abs(abs(zz[:,0])**2-r1))]);assert e<1e-9
  if eps==1e-4:asym.append(abs(period-approx))
for g in [np.ones(4),1/np.arange(1,5.)**.5,rng.uniform(.3,1,4)]:
 b0=rng.uniform(.01,.03,4);n=len(g);a0=1.
 def rhs(t,z):
  a=z[0];b=z[1:];return np.r_[np.dot(g,b*b),-g*a*b]
 s=solve_ivp(rhs,(0,30),np.r_[a0,b0],rtol=1e-12,atol=1e-14,method='DOP853');count+=1
 assert min(s.y[0])>=1 and max(abs(s.y[1:,-1]))<max(b0)*np.exp(-min(g)*30)*1.0001
 assert max(abs(np.sum(s.y*s.y,axis=0)-(1+b0@b0)))<1e-9
print('integrations',count,'errors conservation, period, minima',err,'asymptotic discrepancies',asym)
assert max(err)<2e-5 and max(asym)<1e-5
~~~
Manager handoff: accept M90 scoped; distinguish aligned separatrix, generic equal-gain recurrence and invariant decaying sector. No claim that generic unequal-gain phase dynamics are integrable. Resume: audit independently generated resonant geometry and physical mode weights next, rather than another gain sweep; no evidence for prime or zeta spectrum. No new fundamental discovery or broad falsification; no user notification. Prior notes, gates, workflows and schedules preserved.
