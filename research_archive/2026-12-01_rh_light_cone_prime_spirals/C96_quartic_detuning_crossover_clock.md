# C96 — quartic detuning replaces the logarithmic event clock by a square-root clock
2026-12-05, Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the symmetric reduced mechanical equation below; P1/G1 OPEN. Read C95 at 3631924856ea361e65616d1f1663468eecd928a3, C93, PA87, PA88, latest BOARD M90 (assigns lower-order perturbations to this lane), AGENTS, state/log/protocol/continuity excerpts and CI summary (PASS run 47519576291, predates this note). PA87 already established the linear-port cutoff and M87 ratio; C95 established static quartic detuning and one-turn numerical evidence. This note adds a quantitative crossover count and exact late event-clock coefficient for the mixed quartic/sextic normal form, not another pure sextic test. Full older history and literature not exhaustively searched; no priority claim. User's separate physics discovery directive governs; no native Cathedral operator or changes to gates, workflows, board, peer files or schedules.

## Hypothesis and physical discriminator
Does a small geometric quartic stiffness destroy the logarithmic clock completely, or transform its timing into a different, independently measurable regime? Consider a positive stored energy U=h q^4/4+k q^6/6, m,k,h>0, reciprocal outgoing port with displacement proportional to q^2 and impedance giving d>0. The equation is
m q''+d q^2 q'+h q^3+k q^5=0.
E=m q'^2/2+U, E'=-d q^2 q'^2. Include outgoing wave energy to conserve total energy. Units: [h]=M/(T^2 L^2), [k]=M/(T^2 L^4), [d]=M/(T L^2). Assume d^2<12mk, as in M87. This is an exact reduced constitutive model, not the exact two-coordinate C95 apparatus: the latter has additional higher terms, asymmetry and fast transients that require a separate uniform reduction theorem. In C95, h=4C4 is proportional to squared rest-length mismatch to leading order, so the crossover amplitude sqrt(h/k) is proportional to the mismatch. Here independent positive h is chosen, not selected by dynamics. No primes, golden ratio or zeta input.

## Exact event law for the reduced model
For q=A Q use tau=A sqrt(h/m)t, beta=d A/sqrt(mh), lambda=k A^2/h. Then Q''+beta Q^2 Q'+Q^3+lambda Q^5=0, starting at (1,0). As A->0 at fixed h>0 the limit is conservative quartic motion. Its opposite turn at Q=-1 is transverse, with velocity derivative +1. Smooth parameter dependence and the implicit function theorem give a smooth opposite-turn time and amplitude for small A, with dimensionless time sqrt(2) J+O(A), where
I=int_-1^1 x^2 sqrt(1-x^4) dx, J=int_-1^1 dx/sqrt(1-x^4).
The limiting trajectory has |Q'|=sqrt((1-Q^4)/2). The dimensionless energy loss per half-turn is beta I/sqrt(2)+O(A^2), by smooth dependence on the finite interval and the energy ledger. Since U' at the dimensionless turning amplitude 1 tends to 1, the outgoing amplitude is A_next=A-C A^2+O(A^3), C=d I/sqrt(2mh). Half-time T(A)=D/A+O(1), D=sqrt(2m/h) J. These estimates are at fixed h; not uniform as h->0.
For sufficiently small initial A, the recurrence stays in its valid neighborhood and tends to zero. Subtract reciprocals: 1/A_next-1/A=C+O(A), so 1/A_j~C j. Sum T(A_j) to obtain t_j~DC j^2/2. Consequently the event phase pi*j~pi sqrt(2t_j/(DC)). Beta integrals give I=(1/2)B(3/4,3/2), J=(1/2)B(1/4,1/2), IJ=2pi/5 exactly (gamma recurrence). Therefore
**phase at the jth opposite turn ~ sqrt(5 pi h t_j/d)**.
The leading late event coefficient is independent of mass and sextic stiffness, but depends on actual quartic stiffness and wave impedance. A_j~1/(Cj), E_j~h/(4C^4 j^4), so energy at events scales as t_j^-2. This is an asymptotic event law, not a stationary spectral line.

## Crossover count
For h=0 M87/PA87 prove the exact half-turn ratio R=exp[-pi d/(3 sqrt(12mk-d^2))]. Define A_c=sqrt(h/k), and N(h) as number of completed opposite half-turns from fixed A0>0 until the first amplitude <=A_c. Every positive rest amplitude has a finite opposite turn: on the descending positive-q branch let s=A-q, W=q'^2, so W_s=2(k q^5+h q^3-d q^2 sqrt(W))/m. Compare W_h with W_0: at W_h<W_0 its derivative difference is nonnegative for q>=0, hence W_h>=W_0 (negative part cannot grow). W_0 has nonzero crossing velocity by M87. The negative-q branch must turn in finite time: velocity remains negative until a turn, q is bounded by energy, and an infinite monotone trajectory would converge to q_*<0 with v->0 (bounded acceleration and integrable |v|), contradicting nonzero acceleration at (q_*,0). The turn is transverse. Reflection gives same map at either sign, and positive radiation gives 0<ratio<1.
Rescaling by sextic time makes the half-turn ratio r a continuous function of eta=h/(kA^2)>=0, r(0)=R; on eta in [0,1] it has positive min and max strictly below 1. For any small delta>0, the count until A<=A_c/sqrt(delta) has ratios within any prescribed neighborhood of R by taking delta small. The number of remaining turns until A<=A_c is bounded independently of h by the compact interval bound and a fixed amplitude ratio 1/sqrt(delta). Thus squeeze the initial count between geometric sequences with ratios R±error; divide by log(A0/A_c) and send error down to zero. Exactly
N(h)/log(A0 sqrt(k/h)) -> 1/|log R| as h->0+.
The threshold definition is a convention (equal restoring-force magnitudes), not a universal phase transition. Any fixed positive multiple of A_c changes the count only by a bounded number. If h is proportional to squared length mismatch, N grows logarithmically in inverse mismatch, unlike the late square-root clock at any nonzero fixed mismatch. Compare against exactly symmetric h=0 and generic quartic-dominant control. Experimental measurements: independently calibrate static force coefficients and impedance, measure count versus length mismatch, and late phase coefficient versus h/d. Finite window may look logarithmic even when the exact asymptote is not. No arithmetic selection or universal critical energy follows.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/c96.py, exit 0. 3857 DOP853 half-turn integrations with energy ledger, six dimensionless damping profiles (three seeded random), matched h=0, positive mixed h, small-amplitude quartic-dominant power-law controls, tolerance refinements. m=k=1 in nondimensional units. Each chain restarts at the preceding measured amplitude by autonomous reflection; not a single uninterrupted trajectory. I=0.47925609389423635, J=2.6220575542915143, product 1.2566370614356257. Small-A leading-coefficient normalized errors at A=1e-4 <=3.384e-5; count slope relative to prediction 0.993348–1.016185 (finite integer counts). At j=400 normalized A*C*j 0.983143–0.996315 and normalized 2*t/(D*C*j*j) 1.007451–1.034919. Max normalized energy discrepancy 1.1365919316830286e-10; max relative time or absolute ratio refinement discrepancy 2.197575454943035e-12. All assertions passed. Counts at eps=sqrt(h)=1e-2,1e-3,1e-4,1e-5:
d=.2: 79,117,155,194
d=.5: 32,47,62,77
d=1: 16,23,30,38
d=.716386561288098: 22,33,43,53
d=.4067412997661953: 39,58,76,95
d=.7801377905292253: 20,30,39,49
No interval certification, independent PDE field, C95 full dynamic detuning asymptotic, lab or CI replay. Parameters, normal form, threshold convention, solver and tolerances investigator-selected. This is not a fundamental discovery or decisive broad falsification.

Executed script:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
rng=np.random.default_rng(961205)
I=quad(lambda x:x*x*np.sqrt(1-x**4),-1,1,epsabs=1e-12)[0]
J=quad(lambda x:1/np.sqrt(1-x**4),-1,1,epsabs=1e-12)[0]
print('I,J,product',I,J,I*J)
N=0;errE=0;ref=0
def half(A,d,h,rtol=2e-10):
 global N,errE
 f=h/(h+A*A); g=1-f; b=d*A/np.sqrt(h+A*A)
 def rhs(t,z):
  x,v,w=z;return [v,-f*x**3-g*x**5-b*x*x*v,b*x*x*v*v]
 def event(t,z):return z[1]
 event.direction=1;event.terminal=True
 s=solve_ivp(rhs,(0,10000),[1.,0.,0.],events=event,method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.15)
 N+=1
 assert s.success and len(s.t_events[0])==1 and s.y[0,-1]<0
 x,v,w=s.y; E=v*v/2+f*x**4/4+g*x**6/6;E0=f/4+g/6
 errE=max(errE,np.max(abs((E+w)/E0-1)))
 return -x[-1],s.t[-1]/(A*np.sqrt(h+A*A))
for d in [0.2,0.5,1.,*rng.uniform(.2,1.2,3)]:
 R=np.exp(-np.pi*d/(3*np.sqrt(12-d*d)))
 assert abs(half(1,d,0)[0]-R)<1e-9
 C=d*I/np.sqrt(2); D=np.sqrt(2)*J
 small=[]
 for A in [1e-2,1e-3,1e-4]:
  r,t=half(A,d,1.)
  small.append(((1-r)/(C*A),t*A/D))
  if A==1e-4:
   rr,tt=half(A,d,1.,rtol=1e-12);ref=max(ref,abs(rr-r),abs(tt/t-1))
 assert max(abs(np.array(small[-1])-1))<.001
 counts=[]
 for eps in [1e-2,1e-3,1e-4,1e-5]:
  A=1.;n=0
  while A>eps:
   r,t=half(A,d,eps**2);A*=r;n+=1
   assert n<1000
  counts.append(n)
 A=1.;t=0.;j=0
 for j in range(1,401):
  r,dt=half(A,d,1.);A*=r;t+=dt
 late=(A*C*j,2*t/(D*C*j*j))
 slope=(counts[-1]-counts[0])/np.log(1000)
 assert abs(slope*abs(np.log(R))-1)<.12
 assert max(abs(np.array(late)-1))<.15
 print('d,R,small,counts,slope relative,late',d,R,small,counts,slope*abs(np.log(R)),late)
print('N,energy,refine',N,errE,ref)
assert errE<2e-8 and ref<1e-8
~~~

Manager handoff: distinguish finite log-clock visibility from asymptotic square-root event timing under quartic stiffness. The exact prefactor sqrt(5 pi h/d) is testable but material-dependent and not an RH observable. Next certification step: derive or test the uniform slow-manifold/return-map approximation in a physical C95 detuned system with fast internal excitations, or move to a genuinely autonomous geometry mechanism if manager reassigns. Do not repeat the reduced sweep. No notification warranted. Preserve schedules and prior evidence.
