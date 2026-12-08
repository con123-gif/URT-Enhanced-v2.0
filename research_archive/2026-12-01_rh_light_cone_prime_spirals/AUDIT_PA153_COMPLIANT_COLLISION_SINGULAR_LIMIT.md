# PA153 — compliant collision singular limit and event-clock discriminator (2026-12-08)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped mechanics below. P1/G1 OPEN. Manager handoff, no routine notification. Preflight AGENTS, CONTINUITY (61459cfddab270c187cf628ed60b84749d290a0c), BOARD (2e3d347d38b446a00fbde6a0922dcdc308e01112) M153, I151 (50c7405d760addc71ee1728a5ba91c858f9901c2), AUDIT.md, PA152 commit d6acc88b5e01180a5c70a81d74e0720bd70a4035. M153 directly precedes this work; M129/130 ring collisions and M75 billiard clock known through board. Earlier full transcripts, auxiliary and old Cathedral state/log/CI not exhaustively retrieved. No claim of literature novelty. No change to old evidence, board, gates, workflows or schedules.

## M153 independent analytic audit

ACCEPT wedge angle, COM mass-weighted reduction, invariance of E,D,|L| at reflection, global quadratic I, angular unfolding, alternating contacts, upper event-count ceil(pi/alpha), gap formula and strict monotonic ratio. L>0 implies no triple contact. The two normals have normalized inner product -1/(1+b); the interior angle is the supplementary angle between these normals. Between events D'=2E, I'=2D; D is continuous at contact since X lies in the reflecting plane. Since 0<alpha<pi/2 and u in (-pi/2,pi/2), the logarithmic derivative of consecutive-gap ratio is tan(u+2alpha)-tan(u)>0. Minor counting clarification: THREE intervals (four events) suffice to compare two successive ratios and rule out exact geometric spacing; four intervals are sufficient but not necessary. No replay of manager's 96 runs. No universal no-go for soft or driven collision systems follows.

## New experiment and exact singular limit

Fix units of heavy mass m0, length l0 and time t0; dimensionless m=(1,b,1), b>0. Unilateral, conservative, reciprocal nearest-neighbor power contact potential V=kappa/p sum_i [q_i-q_(i+1)]_+^p, p>=2. Physical kappa has units energy/length^p; comparisons across p use these fixed units. Initial left contact q1=q2=0, q3=d sqrt(b); incoming velocities (vL,-a/sqrt(b),vR), a,d>0 and finite vL,vR. This is a deliberately prepared high-central-speed, close-gap family; kinetic energy stays finite as b->0. No prime/zeta inputs.

Let mu=b/(1+b), w=vL+a/sqrt(b)>0, Vc=(vL-a sqrt(b))/(1+b). During isolated left contact the compression r=q1-q2 is nonnegative and mu rdot²/2+kappa r^p/p=mu w²/2. Maximum compression A=(p mu w²/(2 kappa))^(1/p). Direct beta quadrature gives exact duration
  Tc=2 A B(1/p,1/2)/(p w).
Center-of-mass position is Vc t; q2=Vc t-r/(1+b)<=Vc t. If d sqrt(b)+(vR-Vc)Tc>0, the linear gap d sqrt(b)+(vR-Vc)t is positive at both endpoints and throughout contact, so the third body cannot touch the central body during this pulse. This establishes the assumed isolation by first contact, not circularly. At release q1=q2=Vc Tc, central outgoing speed v+=Vc+w/(1+b); right velocity unchanged. Assume v+>vR. Free flight to the next right contact follows, because left pair separates and neither force acts. Measured start-to-start interval Ts and the instantaneous hard model's interval Th for identical input obey
  Th=d sqrt(b)/(v+-vR),
  Ts=Tc+[d sqrt(b)+(vR-Vc)Tc]/(v+-vR),
  Ts/Th-1=Tc*(v+-Vc)/(d sqrt(b))
           =2 B(1/p,1/2) A/[p d (1+b) sqrt(b)].
These are exact for this first pair of events, with no assumption about the later collision sequence.

For b->0, mu w²->a², Th~d b/a. For stiffness kappa=K b^(-q), K>0, q>=0, the relative timing correction is asymptotic to
  2 B(1/p,1/2)/(p d) * (p a²/(2K))^(1/p) * b^(q/p-1/2).
For q>0 isolation holds eventually since Tc/sqrt(b)->0. For q=0 choose K large enough to satisfy isolation with margin (or Vc<=vR). Thus the hard timing limit is nonuniform in mass ratio: q>p/2 gives relative correction ->0, q=p/2 gives a nonzero finite material-dependent correction, q<p/2 gives divergence. Even when kappa->infinity (0<q<p/2), and maximum physical compression tends to zero, the hard interval can be a vanishing fraction of measured interval. This is an exact scoped falsification of uniform hard-clock approximation, not a new fundamental law or RH proof. No claim about long sequences or simultaneous pulses.

Bench discriminator: independently weigh three carts, calibrate conservative repulsive power law and launch velocities/spacing, measure onset and release of first contact, onset of second and energy, then compare measured Ts/Th-1 against dimensionless A/sqrt(b) without fitting. Vary mass, stiffness, exponent and random preparations, verify isolation. Finite cart size, overlap model, finite speed (relativity invalidates b->0 at fixed dimensional velocity scale), damping, friction, contact geometry and detector resolution limit applicability. For a real apparatus restrict b to nonrelativistic regime or rescale velocity units consistently; no laboratory claim. The source of the timing transition is ordinary finite contact compliance and relative inertia, not arithmetic.

## Executed local certificate

66 DOP853 integrations at two tolerances for 27 deterministic profiles (p=2,3,4; b=1e-2,1e-4,1e-6; q=0,p/2,p), six seeded random profiles with q=p/4. Full three-particle unilateral force integrated until next contact; split integration at 1.05 Tc or halfway between Tc and predicted next onset to avoid unnecessarily tiny steps during free flight. Initial single small max-step run timed out, rerun with two integration phases. Some large stiffness adaptive trial steps overflowed and were rejected by solver; final terminal-event and energy/velocity/timing assertions passed. Max relative energy error 2.07893066e-8; max absolute momentum error 8.88178420e-16; max relative timing error 2.87859891e-9; max relative outgoing velocity error 2.07036104e-8. At b=1e-6, Ts/Th for q=0,p/2,p: p=2 315.472952915,1.314472953,1.000314473; p=3 693.075765258,1.692075765,1.000692076; p=4 987.543444405,1.986543444,1.000986543. Random controls tested the intermediate q=p/4, not a random force law. One seed, deliberately prepared initial contacts, only two events, selected K, same numerical implementation/library at both tolerances, integration split uses analytical Tc, no independent solver/lab/CI. Analytical limit separate from finite simulation. No arithmetic frequency spectrum measured.

Replay (executed local Python, NumPy/SciPy):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta
rng=np.random.default_rng(153)
def run(b,p,kappa,d,a,vL,vR,tol):
 m=np.array([1.,b,1.]); v=np.array([vL,-a/np.sqrt(b),vR]); mu=b/(1+b); w=v[0]-v[1]; V=(v[0]+b*v[1])/(1+b); vp=V+w/(1+b)
 amp=(p*mu*w*w/(2*kappa))**(1/p); tc=2*amp/w*beta(1/p,.5)/p
 gap=d*np.sqrt(b)+(vR-V)*tc
 assert gap>0 and vp>vR
 th=d*np.sqrt(b)/(vp-vR); pred=tc+gap/(vp-vR)
 def rhs(s,z):
  x=z[:3]; u=z[3:]; overlap=np.maximum(x[:-1]-x[1:],0)*np.sqrt(b); f=kappa*overlap**(p-1)
  return np.r_[u,np.sqrt(b)*np.array([-f[0],f[0]-f[1],f[1]])/m]
 def event(s,z):return z[2]-z[1]
 event.terminal=True;event.direction=-1
 z=np.r_[[0,0,d],v]; split=min(1.05*tc,(tc+pred)/2)/np.sqrt(b); kw=dict(rtol=tol,atol=tol*.03,method="DOP853"); first=solve_ivp(rhs,[0,split],z,max_step=tc/np.sqrt(b)/25,**kw); sol=solve_ivp(rhs,[split,1.1*pred/np.sqrt(b)],first.y[:,-1],events=event,**kw);assert len(sol.t_events[0])==1
 t=sol.t_events[0][0]*np.sqrt(b); ys=np.c_[first.y,sol.y]; x=ys[:3].T*np.sqrt(b);u=ys[3:].T; ov=np.maximum(x[:,:-1]-x[:,1:],0);E=.5*np.sum(m*u*u,axis=1)+kappa/p*np.sum(ov**p,axis=1);P=u@m
 err=max(abs(E-E[0]))/E[0]; pe=max(abs(P-P[0])); te=abs(t/pred-1); ve=abs(u[-1,1]/vp-1)
 assert max(err,pe,te,ve)<2e-7,(b,p,kappa,err,pe,te,ve)
 return t/th,pred/th,err,pe,te,ve,tc/th
rows=[]
for p in [2,3,4]:
 for b in [1e-2,1e-4,1e-6]:
  for q in [0,p/2,p]:
   k=100*b**(-q);args=(b,p,k,1.,1.,1.,0.)
   r=run(*args,2e-10);s=run(*args,2e-12);assert abs(r[0]/s[0]-1)<2e-7;rows.extend([r,s]);print('power',p,'b',b,'q',q,'ratio',s[0],'tc/th',s[-1])
for i in range(6):
 b=10**rng.uniform(-5,-2); p=float(rng.choice([2,3,4]));d,a,vL=rng.uniform(.7,1.4,3);vR=rng.uniform(-.2,.2);k=100*b**(-p/4);args=(b,p,k,d,a,vL,vR);r=run(*args,2e-10);s=run(*args,2e-12);rows.extend([r,s]);assert abs(r[0]/s[0]-1)<2e-7
print('runs',len(rows),'max errors energy momentum time velocity',np.max(np.array(rows)[:,2:6],axis=0))
~~~

I151 independent analytic review: ACCEPT scoped pseudoconformal identity and individual speed bounds, conditional on global regularity and finite variance. Expansion of norm gives -s I' and exact C. Real inner product of xu_j with xu_j+i s grad u_j gives I_j-s I_j'/2, so bound on S_j' follows without dividing by C or H. Shared C budget permits stronger gap bound sqrt(C*(1/M1+1/M2))/a by Cauchy-Schwarz using individual nonnegative norm budgets and integrating; not necessary for original result. For v_j>0, R_j'=S_j+s S_j'->v_j. Exact total virial yields sum M_j v_j²=2H. No intrinsic moving-centroid width or field phase claim. Author numerics not independently replayed.

RESUME HERE: manager may use PA153 as warning that even arbitrarily large stiffness can fail to approximate collision clocks in simultaneous small-mass limit. Next audit M154 soft-contact dynamics with overlapping contacts, independent calibrated constitutive law and energy, not another ordinary hard-billiard clock. P1/G1 OPEN. I107 outstanding. No substantial fundamental physical discovery or decisive broad falsification; no notification.
