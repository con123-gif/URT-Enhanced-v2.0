# PA132 — Independent M132 audit: finite-compliance gravitational cutoff of impact clocks
2026-12-07. REVIEW + scoped THEOREM / physical discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN. No routine notification.

Preflight: AGENTS (read in full), state 91e1c96f, log 4fccb595 (partial state/log inspection), protocol ca67d897, continuity 61459cfd, BOARD 89d05835b23a648f9c0602987493ed821c0b6d35 (M132), AUDIT e667c91f, CRITICAL_THRESHOLD 64f1e0be, PA130 commit e449059441d79e963218c51c3a407af8d4695d48 (collision cusp; instantaneous contact). Native CI 5cacf46c PASS for 6aadd32, unrelated to this result. Board's own prior-work ledger M34, M131, PCT39 and AS cascade reviewed; not independent recovery of all those certificates. Conversation includes PA120–130 summaries; no full historical transcript, auxiliary archive or literature priority established. No changes to prior files, physical gates, protected workflows or schedules. This audit is a narrow explicit countermodel to the instantaneous-clock extrapolation, not a competing compliant moving-contact research queue.

## M132 independent review: ACCEPT scoped analytical result
For continuous r(v) strictly between zero and one on (0,v0], the decreasing sequence has limit zero by continuity at any positive candidate limit. For r(v)->r0 in (0,1), for all sufficiently late n ratios bounded above by some q<1. Thus v_(n+j)/v_n -> r0^j for each fixed j, and dominated summation gives R_n/d_n -> 1/(1-r0). For r=1-a w^b+o(w^b), expansion (1-a w^b+o(w^b))^(-b)=1+ab w^b+o(w^b) gives Y difference ab+o(1); Cesaro gives Y_n/n->ab. Uniform relative errors over j>=n vanish, so dyadic sums and convergent tails follow by positive-term comparison and Riemann sums; divergent totals for b>=1 by integral comparison. For b=1 log index is cumulative ideal ballistic flight time, not a log temporal frequency spectrum. At every ideal flight the heat ledger exactly compensates prescribed impact loss; it is NOT evidence for a reversible Hamiltonian or independent calorimetry. M132 numerical receipt not independently replayed, underflow and finite duration caveats appropriate.

## New scoped countermodel: gravity plus finite stiffness suppresses infinite rebound clock

Point mass m moves vertically, downward compression x>=0 of a fixed spring at contact x=0. Gravity g>0 acts throughout contact. Contact force upward k x+c max(xdot,0) on x>=0; no contact force in flight x<0. Damping acts only on compression, never tensile; k,c independently calibrated, not fitted. No external forcing. Let omega=sqrt(k/m), z=c/(2m omega) in (0,1), w=sqrt(1-z^2), nondimensional X=x omega^2/g, tau=omega t, U=incoming speed times omega/g. Energy unit m g^2/omega^2. On compression X''+2z X'+X=1, starting X=0, X'=U>=0. On unloading X''+X=1. Exact energy plus heat H=.5 X'^2+.5 max(X,0)^2-X+Q, Q'=2z X'^2 on compression in contact and zero otherwise. Continuous H, conserved in both branches and at transitions; passive bath with no feedback, not time reversible. No heat is measured in reality. Positive spring and gravity bound H below, even though reference potential may be negative.

Compression solution X=1+exp(-z tau)[-cos(w tau)+(U-z)sin(w tau)/w]. First maximum for U>0 occurs at theta=w tau=atan2(U w,z U-1) in (0,pi); at U=0 use theta=pi (the initial zero derivative is a minimum). Set D^2=1-2z U+U^2, F(U)=D exp(-z theta/w). Then Xmax=1+F. Conservative unloading can reach X=0 with positive outgoing speed iff F>1; Uout^2=F^2-1. F=1 is a grazing contact, not a positive-duration flight (gravity accelerates inward at zero speed). F<1 means next turning point Xmin=1-F>0, so no detachment; thereafter energy nonincreasing, below the energy needed to reach X=0.

Differentiate theta'=-w/D^2, so (log F)'=U/D^2 for U>0. Since F(0)=exp(-pi z/w)<1 and F(U)->infinity, a UNIQUE positive lift-off threshold Uc exists, F(Uc)=1. Zero-speed approach does not yield a restitution law tending to one; instead the ball never leaves the contact. Q at first maximum equals (U^2+1-F^2)/2. Its derivative is U[1-exp(-2z theta/w)]>=0, giving the strictly positive lower bound
    Qmin=(1-exp(-2 pi z/w))/2.
Thus EVERY positive rebound costs at least Qmin in the chosen energy units. At most floor(Uinitial^2/(2 Qmin)) positive-duration flights can follow an incoming contact, since kinetic energy at X=0 remains nonnegative and decreases by that amount per rebound. This bound concerns genuine flights, not possible subsequent oscillations inside the spring. Lossless z=0 has Uout=U, threshold zero and no finite-count bound. The cutoff speed in physical units is g Uc/omega, not a dimensionless arithmetic constant. Small damping z->0 gives Uc~sqrt(2 pi z): for U=A sqrt(z), fixed positive A, log F/z -> A^2/2-pi (theta->pi, w->1); bracket the unique root by A below and above sqrt(2 pi). No interchange of limit z->0 with infinite bounce number. Finite contact stiffness and gravity cannot be discarded uniformly as speed tends to zero.

Discriminating prediction: calibrate k and c from independent force-displacement and compression-speed tests, measure actual lift-off versus incoming speed around g Uc/omega, distinguish flight from contact using force sensor, compare lossless, varying damping and random material calibrations. If this constitutive model applies, a positive threshold and finite bound replace the ideal infinite logarithmic impact-index clock. This is not a universal law of contact: restitution with different low-speed response, contact adhesion, geometry, thermal recovery and elastic distributed waves may change it. Compression-only linear damping is an investigator-selected phenomenological unilateral model, not derived from microphysics; no claim about all compliant systems, no prime logs or zeta/RH identification. Gravity during contact is essential. No claim of literature novelty.

## Executed independent local certificate
Python NumPy/SciPy, /tmp/pa132.py, exit 0. Six damping profiles (four deterministic varying damping, two seeded random), five incoming speeds relative to analytic threshold, two tolerances each: 60 independent compression integrations. Heat integrated as separate ODE variable, independent from mechanical state algebraic loss; not independent measurement. Numerical max analytic discrepancy 2.523015041333565e-08, max ledger discrepancy 3.578762886036202e-08, both below 1e-7. Positive flights from five times threshold via exact map: 13,7,4,3,6,3 respectively. Thresholds at z=.02,.08,.18,.32,.09133647680003396,.329679702496535 are .36422507815533284,.7787368125378521,1.2778250193011993,1.8856976931903968,.8414919712985148,1.9260720427716498. Minimum losses .059055396462628466,.19802717912517218,.34164246063901593,.44011669416576454,.2190110805397569,.4442708544422063. Three weak-damping root checks at z=1e-6,1e-5,1e-4 yield Uc/sqrt(2 pi z)=1.00000156915226,1.0000156553441337,1.000155431297611. All assertions passed. One solver, tolerances compared but not validated interval bounds, exact unloading and rebound map rather than full hybrid trajectory replay; no laboratory or independent CI validation. Controls vary damping; no microscopic power-law contact experiment this audit (M132 already provides generic power-law controls for its own map).

Executed code:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(132)
zs=[.02,.08,.18,.32,*rng.uniform(.04,.4,2)]
err=0.; ledger=0.;count=0
for z in zs:
 w=np.sqrt(1-z*z)
 def F(u):
  th=np.arctan2(u*w,z*u-1);D=np.hypot(z*u-1,u*w)
  return D*np.exp(-z*th/w)
 uc=brentq(lambda u:F(u)-1,0,20,xtol=1e-13)
 qmin=-np.expm1(-2*z*np.pi/w)/2
 def event(t,y):return y[1]
 event.terminal=True;event.direction=-1
 for u in [.5*uc,.99*uc,1.01*uc,2*uc,5*uc]:
  for tol in [1e-9,1e-11]:
   sol=solve_ivp(lambda t,y:[y[1],1-y[0]-2*z*y[1],2*z*y[1]**2],[0,20],[0,u,0],events=event,rtol=tol,atol=tol/100)
   assert sol.t_events[0].size==1
   x,v,Q=sol.y_events[0][0];e=np.max(abs(.5*sol.y[1]**2+.5*sol.y[0]**2-sol.y[0]+sol.y[2]-.5*u*u));ledger=max(ledger,e)
   err=max(err,abs(x-1-F(u)),abs(Q-(1+u*u-F(u)**2)/2));assert (x>2)==(u>uc);assert Q>=qmin-1e-8;count+=1
 u=5*uc;n=0
 while F(u)>1:
  u=np.sqrt((F(u)-1)*(F(u)+1));n+=1;assert n<10000
 assert n<= (5*uc)**2/(2*qmin)+1e-8
 print('z,threshold,minimum loss,positive flights from 5 threshold',z,uc,qmin,n)
for z in [1e-6,1e-5,1e-4]:
 w=np.sqrt(1-z*z)
 def f(u):return np.hypot(z*u-1,u*w)*np.exp(-z*np.arctan2(u*w,z*u-1)/w)-1
 u=brentq(f,0,1,xtol=1e-13);print('weak damping',z,u/np.sqrt(2*np.pi*z))
 assert abs(u/np.sqrt(2*np.pi*z)-1)<.001
assert err<1e-7 and ledger<1e-7
print('runs',count,'max analytic discrepancy',err,'max ledger discrepancy',ledger)
~~~

Manager handoff: accept M132 on its stated ideal map only. PA132 shows that replacing instantaneous contact by even one finite-stiffness gravity-loaded passive contact can eliminate the infinite flight sequence; distinguish low-speed constitutive limit from actual clock. Retire this as direct arithmetic generator, no further one-ball sweeps. Follow M132 priority of autonomous reversible scale selection; independently check its conservation and any inferred logarithmic spectrum once available. No substantial fundamental discovery or decisive falsification of broad hypothesis. No notification. Prior research, schedules and workflows unchanged.
