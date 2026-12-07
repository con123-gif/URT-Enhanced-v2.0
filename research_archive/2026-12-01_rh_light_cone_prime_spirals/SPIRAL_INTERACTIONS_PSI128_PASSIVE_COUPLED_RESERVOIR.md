# PSI128 — passive reciprocal reservoir coupling preserves the full leading aperture law

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and local numerical checks; P1/G1 OPEN. Manager handoff. Preflight root AGENTS a45bff80, state 91e1c96f and log 4fccb595 (head/tail reviewed, not exhaustively), protocol ca67d897, continuity 61459cfd, CI e90c6585 (prior unrelated Cathedral run, all gates open), BOARD e7e2607e (M142 tail), full PSI127 commit 730f30dd6574e10fb3fed0a8ee56938341a8acac. Retrieved conversation summaries: PSI21–24 passive reservoir and escape, PSI124–127 coupling/aperture laws, 1 Dec density-only threshold and reciprocal-ring counterexamples, prior two-spiral interference; complete transcripts not recovered. M142 magnetic winding unrelated. Initial fetch used wrong repository argument, corrected; local directory AGENTS returned 404. No literature novelty claimed.

## Exact model and conclusion

Use PSI127 detector-length R, mass M and time 1/omega units, energy MR²omega². Let a>2, d>=1, e=sqrt(2E) and H=Hx+K, where
Hx=(p_x²-a²x²)/2,
K=(p_z²-z²)/2+B(z,Q,P),
B=(1/2) sum_j [P_j²+Omega_j(z)² Q_j²].
Each Omega_j is positive C¹ with bounded logarithmic derivative on [0,1], with smooth positive continuation for negative z. Coupling is reciprocal: z''=z-sum Omega_j Omega_j' Q_j², Q_j''=-Omega_j² Q_j. Linear instability rates at origin remain a,1. B is positive, unlike an interaction which makes the reservoir inverted and releases negative potential energy. x stays independent. Smooth confining extension outside the local domain can be used for a finite shell; assume the model is valid until first detector hit (use slow detector |z|=1 if needed, positive z branch below). Directional microcanonical flux at z=0, |x|<=L, p_z>0, integrates to dx dp_x dQ dP, identical to PSI127 with frequencies Omega_j(0). First arrival at z=1 versus |x|=1, or |z|=1, not final dissociation.

**The entire leading coefficient and exponent from PSI127 are unchanged for all such fixed passive couplings.** Yet finite fractional energy redistribution can be large. In particular any slow winner must have initial B/E <= 1+O(e^(a-2)); no fixed excess fraction survives at threshold. This does not assert B<E exactly at finite E, nor cover x-dependent bath coupling, singular frequencies, or an active/inverted reservoir.

Proof: let u=x+p_x/a; reflect x>=0. Set w²=2K=e²+a²u(2x-u), q=2B(0). Then p_z(0)²=w²-q>0. Along the motion |z'|<=sqrt(z²+w²) by B>=0 and conservation of K. Any first axial arrival time T satisfies T>=asinh(1/w), even with reversals (integrate derivative of asinh(z/w), or absolute coordinate). x(t)=x exp(-at)+u sinh(at). |x(t)| is convex (on nonzero intervals its second derivative is a²|x|; zeros have upward derivative jumps), so a slow winner requires |x(T)|<1 and therefore |u|<=(1+L)/sinh(aT)<=C w^a, C=(1+L)2^(2-a) for w<=1. Domain |u|<3L and w²<=e²+a²L²<=1 for e<=aL and sqrt(2)aL<=1. Choose L as in PSI127, C(4a²L)^(a/2)(3L)^(a/2-1)<1. If w²>=2e², then w²<=4a²L|u|, contradicting |u|<=C w^a and the aperture inequality (u=0 impossible). Hence w²<2e², |u|<=C 2^(a/2)e^a. Sharpen w²=e²+O(e^a), q<w². This establishes compact support in scaled variables y=u/e^a, b=q/e²; any winner has b<=1+O(e^(a-2)).

Now fix x, y, b in [0,1), and normalized reservoir phase (on the unit sphere in rescaled oscillator coordinates). Initial p_z²=e²(1-b)+O(e^a)=r0²>0. As long as z increases, dB/dz=sum Omega_j Omega_j' Q_j², so |dB/dz|<=C1 B; integration gives B(z)<=B(0)exp(C1 z), |B(z)-B(0)|<=C2 e² z on [0,1]. Energy implies z'^2=z²+r0²-2(B(z)-B(0)). For small e the correction is uniformly o(z²+r0²), since z/(z²+r0²)<=1/(2r0). Hence no turning before z=1, which is reached in finite time, and the continued z trajectory gives
|T-asinh(1/r0)|<=C3 e² integral_0^1 z/(z²+r0²)^(3/2) dz=O(e²/r0)=O(e).
All constants may depend on fixed b<1 and profile; no uniform claim at b=1 needed. Since a>2, asinh(1/r0)=log(2/[e sqrt(1-b)])+o(1). Consequently x(T) -> 2^(a-1) y/(1-b)^(a/2). By convexity of |x(t)|, membership in the slow-first event converges a.e. to |y|<2^(1-a)(1-b)^(a/2); ties and b=1 null sets. We may continue x beyond its detector for calculation without physically counting it as a winner. The compact support bound above and dominated convergence for the fixed finite phase sphere with weight b^(d-1) establish
N_d(e) ~ 2aL 2^(2-a) Beta(d,1+a/2) e^(a+2d).
The denominator is unchanged from PSI127 since the launch section and positive frequencies there are unchanged:
D_d(e) -> 2 a^(2d+1) L^(2d+2) Beta(1/2,d+1)/(d(2d+2)).
Thus
P_slow(E) ~ [d(2d+2)2^(2-a) Beta(d,1+a/2)/(a^(2d)L^(2d+1)Beta(1/2,d+1))] (2E)^(a/2+d).
No prime frequencies or zeta input. The result concerns an equilibrium section ensemble, not reservoir ergodicity. Physical interpretation: most logarithmically long flight time occurs near the saddle where the positive oscillator energy has changed only by O(e² z); finite fractional energy exchange later in the flight leaves the leading logarithmic clock unchanged.

Physical discriminator: measure launch energy, oscillator frequency profile independently, conditional first-hit aperture statistics and bath energy at exit. Compare decoupled, softening, hardening and randomized profiles at matched launch frequencies, aperture and instability rates. At small E the same probability coefficient and exponent are predicted even if B_exit/B_initial changes substantially; an order-one excess B_initial/E among slow winners would falsify this passive x-independent model. Dimensionless 2E above is 2E_phys/(MR²omega²). Rate and coupling are measured controls, not fitted arithmetic constants.

## Local executed certificate

Container /tmp/psi128.py, OPENBLAS_NUM_THREADS=1 python /tmp/psi128.py, exit 0; 3,293 coupled axial/bath integrations (x propagated analytically), 12 tighter tolerance comparisons. Three rates: 2.25, phi²=2.618033988749895, seeded random 2.827343440746854; Omega(z)=exp(c z), c=0,-1,1,-.07807449603840988. L=.025; e=.01,.003,.001; x=0,.8L; q/e²=.2,.65; phases .2,1.7. All programmed assertions passed. Maximum |K(t)-K(0)| 3.9611461897029465e-15; maximum fractional bath energy change 2.292691121013245. At e=.001 maximum relative boundary-width error from asymptotic limit over all samples .0020835270730126254 and maximum axial flight-time error .0007376016679447872. At e=.01 corresponding maxima .020907104040901126 and .007464253142109634. Strong softening can reduce bath energy by over 80%; hardening can increase it over 200%. At e=.001 the uncoupled boundary errors for the three rates respectively .0002892450523273027, .0000020842338890325607, .000000565490659631962. No arithmetic distinction. Numerical roots check sampled local boundary branches only; proof, not numerical monotonicity or Monte Carlo, establishes full asymptotic probability. No independent replay, native CI or laboratory validation.

Executed replay:
~~~python
import numpy as np
from math import sqrt,asinh,sinh,exp,log
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
L=.025; rng=np.random.default_rng(128)
rates=[2.25,((1+sqrt(5))/2)**2,float(rng.uniform(2.3,3.1))]
profiles=[('off',0.),('soft',-1.),('hard',1.),('random',float(rng.uniform(-1.4,1.4)))]
shots=0; drift=0.; max_t_err=0.; max_bath_change=0.; max_ratio_err=0.; rows=[]
def simulate(a,e,x,v,qfrac,phase,c,tol=2e-11):
 global shots,drift,max_bath_change
 u=v*e**a; K2=e*e+a*a*u*(2*x-u); q=e*e*qfrac; w2=K2-q; assert w2>0
 Q=sqrt(q)*np.cos(phase); P=sqrt(q)*np.sin(phase)
 def rhs(t,Y):
  z,w,Q,P=Y; O2=exp(2*c*z);return [w,z-c*O2*Q*Q,P,-O2*Q]
 def hit(t,Y):return Y[0]-1
 hit.terminal=True;hit.direction=1
 s=solve_ivp(rhs,[0,asinh(1/sqrt(w2))+2], [0,sqrt(w2),Q,P],events=hit,rtol=tol,atol=tol*e*.01,max_step=.10,method='DOP853'); assert s.success and len(s.t_events[0])==1
 z,w,Q,P=s.y; H_b=(P*P+np.exp(2*c*z)*Q*Q)/2; H_z=(w*w-z*z)/2
 err=max(abs(H_z+H_b-K2/2)); drift=max(drift,err);assert err<2e-10
 max_bath_change=max(max_bath_change,abs(H_b[-1]/(q/2)-1));t=s.t[-1];shots+=1
 return x*exp(-a*t)+u*sinh(a*t),t,H_b[-1]/(q/2)
for a in rates:
 for name,c in profiles:
  for e in [.01,.003,.001]:
   errors=[];terrs=[];changes=[]
   for x in [0.,L*.8]:
    for qfrac in [.2,.65]:
     for phase in [.2,1.7]:
      r=e*sqrt(1-qfrac);v0=2**(1-a)*(1-qfrac)**(a/2)
      F=lambda y:simulate(a,e,x,y*v0,qfrac,phase,c)[0]
      hi=brentq(lambda y:F(y)-1,.25,2.,xtol=2e-8);lo=brentq(lambda y:F(y)+1,-2.,-.25,xtol=2e-8)
      ratio=(hi-lo)/2;errors.append(abs(ratio-1));max_ratio_err=max(max_ratio_err,abs(ratio-1))
      _,t,ch=simulate(a,e,x,0.,qfrac,phase,c);terrs.append(abs(t-asinh(1/r)));changes.append(abs(ch-1))
   if e==.001: assert max(errors)<.12 and max(terrs)<.025
   rows.append((a,name,c,e,max(errors),max(terrs),max(changes)))
   max_t_err=max(max_t_err,max(terrs))
  x=L*.8;e=.003; qfrac=.65;v=.8*2**(1-a)*(1-qfrac)**(a/2)
  f=simulate(a,e,x,v,qfrac,.2,c); g=simulate(a,e,x,v,qfrac,.2,c,2e-13)
  assert abs(f[0]-g[0])<1e-7 and abs(f[1]-g[1])<1e-8
for row in rows: print('rate profile c e max_width_rel max_time_abs max_bath_fraction_change',*row)
print('shots',shots,'drift',drift,'max bath change',max_bath_change,'max time err',max_t_err,'max width err',max_ratio_err)
~~~

Limitations: selected local Hamiltonian, aperture, rates and profiles; x-independent passive reservoir, fixed finite d, no generic mixing/thermalization, numerical validation only d=1 at sampled phases, no interval certification, no independent audit, incomplete historical retrieval. This is a scoped stability theorem, not a new fundamental RH law or broad falsification. No notification.

Manager handoff: audit positivity support estimate, time integral bound, DCT at b=1, unchanged coefficient and distinction from PSI127. RESUME HERE: this completes passive axial reservoir case. Test an x-dependent positive frequency profile where Hx no longer separately conserved and the initial stable manifold can bend; determine whether an O(1) bath excess can then survive slow-first threshold or whether positivity still protects the same exponent. If not discriminating, pivot from saddle escape to an autonomous geometry with measured mixed spectral lines. Old project, gates, protected workflows and schedules untouched.