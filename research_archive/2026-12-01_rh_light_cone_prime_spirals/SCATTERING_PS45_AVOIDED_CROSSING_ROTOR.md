# PS45 — 2026-12-03: reciprocal rotor near a wave-mode crossing
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite Hamiltonian, exact invariant subspace and numerical first-turn test. P1 OPEN. Manager audit requested. No routine notification.

Continuity: AGENTS read, CONTINUITY_PROTOCOL blob 61459cfd, BOARD through M51 blob e51ab7890dbf36954d3b71e03f9aacc68937eede, PS8 afee6e21 (lowest scalar cavity branch trapping), PS22 e6265b5e (opposite mode-resolved torque), PS24 3db7654c (heavy-inertia finite-time susceptibility), PS44 commit 7e17baf70c683cb83feeba1fc8dab229bdaef86e. This time honor M51 orientation-action/separatrix handoff with a specifically new assumption: almost crossing pair of real elastic modes, versus PS8's large isolated branch gap. This is a two-polarization elastic resonator surrogate, not a solved hyperbolic PDE. Earlier complete transcripts and unrelated Cathedral ledgers not exhaustively recovered. No other project, protected workflow, schedule or gate changes.

## Exact model and falsifiable prediction
Use mass-normalized real displacement u=(u1,u2), canonical velocity p, mechanical angle q and angular momentum P. In dimensionless units (time unit t0, energy E0, inertia E0 t0^2), H=P^2/(2I)+p^T p/2+u^T K(q)u/2, K=w2 Id+b f(q) diag(1,-1)+d h(q) [[0,1],[1,0]]. w2=2,b=.6; f=cos q,h=sin q in baseline; power-modulated and seeded random trigonometric control below. d>=0; all chosen values give K positive, e.g. |b f|+|d h|<2. qdot=P/I, Pdot=F=-u^T K' u/2, udot=p, pdot=-Ku. Exact H constant, rotor work integral F qdot equals change of rotor kinetic energy. No driving, no numerical dissipative term. Angle-relative anisotropy presumed realizable by a supported anisotropic elastic mount; constitutive law is a model, not measured.

Eigenvalues w2 +/- R, R=sqrt(b^2 f^2+d^2 h^2). At fixed q, a normalized isolated mode of energy E has cycle average force -E omega'/omega, by differentiating K eigenpair and averaging u^2. For a slow moving isolated branch the standard leading action model J=E/omega gives Hred=P^2/(2I)+J omega_-(q). This reduction is an approximation, not an exact conservation law. Prepare lower mode at q=0, E=1, J=1/sqrt(w2-b), positive P chosen so rotor kinetic energy r times lower-branch barrier B=J(max_[0,pi] omega_- -omega_-(0)). If r>1 the reduced rotor crosses q=pi; if r<1 it turns before the first maximum.

Crucial distinction: at d=0, the exact full equations preserve u1=p1=0 for that initial state, regardless of speed; this follows immediately from diagonal K. The prepared y-polarization's own frequency is sqrt(w2-b f), not the ordered minimum once f changes sign. Thus its appropriate *scalar* slow-action barrier on [0,pi] is at least J(sqrt(w2+b)-sqrt(w2-b)) ~.36277, whereas the ordered-branch crossing barrier is J(sqrt(w2)-sqrt(w2-b)) ~.19523. These are different physical predictions even at arbitrarily slow motion; following the lower eigenvalue through an exact crossing would require changing invariant polarization. For baseline, r=1.35 launches with rotor energy ~.26356 between those barriers. This is a falsification of applying the instantaneous ordered-branch action model indiscriminately at crossings, not of adiabatic theory with its gap hypothesis. No claim of an exact finite-speed energy barrier for the scalar full ODE: its action varies at finite speed.

At d>0 baseline eigenframe rotation rate magnitude at q=pi/2 is b|qdot|/(2d), whereas omega_+-omega_-=2d/(sqrt(w2+d)+sqrt(w2-d)). Their ratio therefore scales as b sqrt(w2)|qdot|/(2d^2) as d->0. Small rotor velocity alone does not guarantee following the ordered eigenbranch uniformly in d. This is an operational gap criterion, not a proved quantitative Landau-Zener transition probability. At d=0 the upper ordered-branch population can become exactly 1 with no physical polarization transfer; the label changes at the crossing. Measure physical polarization and ordered-mode energies separately. At fixed d>0, slower rotation may restore lower-branch behavior. Do not extrapolate the finite I tests to an infinite-time trap or to a uniform continuum bound.

## Executed certificate
Local Python/NumPy/SciPy, DOP853, 22 reciprocal trajectories; first event q=pi or P=0 with negative crossing direction. Both are transverse events in the reported cases; this is first-turn classification only. Max absolute sampled total Hamiltonian drift 5.6322724262258816e-11; max work ledger error 6.318279233141766e-13. Torque work is separately integrated as an auxiliary variable but uses the same RHS/integrator, so it checks implementation rather than independent physical measurement. Baseline, power-modulated trigonometric, and one random smooth profile; all 18 r=1.35 tests predict pass in the naive lower-branch action model. Actual first events (I=16,1024 in order):
- base d=0 turn q=1.98357,1.97376; final upper fraction 1,1. d=.025 turn q=1.92637,2.00715; upper .988401,.909085. d=.2 pass,pass; upper .200747,.00000359059.
- power d=0 turn q=1.91579,1.91018; upper 1,1. d=.025 turn q=1.85878,1.93946; upper .985939,.899265. d=.2 pass,pass; upper .148480,.000265913.
- random d=0 turn q=2.07821,2.07143; upper 1,1. d=.025 turn q=2.02709,2.16204; upper .985956,.864399. d=.2 pass,pass; upper .0753774,.0000552226.
Two below-barrier controls d=.2,r=.65 turn at 1.04591,1.04896. Two refined baseline near-crossing trajectories (d=.025,I=1024, r=1.35, tighter tolerance, phases 0 and pi/2) turn at 2.00714948,2.00679973. The first matches default tolerance to 4e-12 in turning angle; phase change not a tolerance comparison. Baseline d=.2,I=1024 maximum lower-action relative excursion .0105024, d=.025,I=1024 .912774 (includes loss of lower ordered occupation). No prime frequencies, zeta inputs or fitted constants. Changing the ordinary mode gap restores or destroys the mechanism in every control. The randomized control is one seeded smooth shape, not an ensemble; power-modulated control is a polynomial in trig coordinates, not a global axial power-law taper. For the d=0 random cusp the numerical scalar minimizer approximates the exact ordered barrier by about 7.2e-8; margins far larger. No spatial continuum refinement because this is an explicitly finite resonator. No physical experiment or literature novelty claim.

## Reproduction (local executed code, condensed formatting)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
b=.6;w2=2.;E0=1.;J=E0/np.sqrt(w2-b)
phase=np.random.default_rng(451203).uniform(0,2*np.pi)
def profile(q,kind):
 s,c=np.sin(q),np.cos(q)
 if kind=='base': return c,-s,s,c
 if kind=='power': return c*(1+.2*s*s),-s*(1+.2*s*s)+.4*c*c*s,s*(1+.15*s*s),c*(1+.45*s*s)
 h=np.cos(3*q+phase);hp=-3*np.sin(3*q+phase)
 return c+.12*s*s*h,-s+.12*(2*s*c*h+s*s*hp),s*(1+.1*s*s*h),c*(1+.1*s*s*h)+.1*s*(2*s*c*h+s*s*hp)
def mat(q,d,kind):
 f,fp,h,hp=profile(q,kind)
 return np.array([[w2+b*f,d*h],[d*h,w2-b*f]]),np.array([[b*fp,d*hp],[d*hp,-b*fp]])
def run(d,I,kind='base',r=1.35,phase0=0.,tol=2e-10):
 grid=np.linspace(0,np.pi,4001);f,_,h,_=profile(grid,kind)
 om=np.sqrt(w2-np.sqrt((b*f)**2+(d*h)**2));k=np.argmax(om)
 opt=minimize_scalar(lambda q:-np.sqrt(w2-np.hypot(b*profile(q,kind)[0],d*profile(q,kind)[2])),bounds=(grid[max(0,k-1)],grid[min(len(grid)-1,k+1)]),method='bounded')
 barrier=J*(-opt.fun-np.sqrt(w2-b));P=np.sqrt(2*I*r*barrier)
 H0=E0+P*P/(2*I);q0=0.;u0=np.array([0.,np.sqrt(2*E0/(w2-b))*np.cos(phase0)]);p0=np.array([0.,-np.sqrt(2*E0)*np.sin(phase0)])
 y0=np.r_[q0,P,u0,p0,0.]
 def rhs(t,y):
  q,P=y[:2];u=y[2:4];p=y[4:6];K,Kp=mat(q,d,kind);F=-.5*u@Kp@u
  return np.r_[P/I,F,p,-K@u,F*P/I]
 def hit(t,y):return y[0]-np.pi
 def turn(t,y):return y[1]
 hit.terminal=True;hit.direction=1;turn.terminal=True;turn.direction=-1
 sol=solve_ivp(rhs,(0,40*np.sqrt(I)),y0,method='DOP853',rtol=tol,atol=tol*.01,max_step=.16,events=(hit,turn),dense_output=True)
 assert sol.success and (len(sol.t_events[0])+len(sol.t_events[1])==1)
 ys=sol.sol(np.linspace(0,sol.t[-1],1001)).T; err=0;work=0;upper=[];act=[]
 for y in ys:
  q,P=y[:2];u=y[2:4];p=y[4:6];K,_=mat(q,d,kind);l,V=np.linalg.eigh(K);a=V.T@u;c=V.T@p;Em=.5*(c*c+l*a*a);H=P*P/(2*I)+sum(Em)
  err=max(err,abs(H-H0));work=max(work,abs(P*P/(2*I)-y0[1]**2/(2*I)-y[-1]));upper.append(Em[1]/sum(Em));act.append(Em[0]/np.sqrt(l[0]))
 out=('pass' if len(sol.t_events[0]) else 'turn',float(ys[-1,0]),float(sol.t[-1]/np.sqrt(I)),float(upper[-1]),float(max(abs(np.array(act)/J-1))),err,work,float(barrier))
 assert err<2e-7 and work<2e-8
 print(kind,d,I,r,phase0,out,flush=True)
 return out
if __name__=='__main__':
 rows=[]
 for kind in ['base','power','random']:
  for d in [0.,.025,.2]:
   for I in [16.,1024.]:rows.append(run(d,I,kind))
 for I in [16.,1024.]:rows.append(run(.2,I,r=.65))
 for ph in [0.,np.pi/2]:rows.append(run(.025,1024.,phase0=ph,tol=2e-12))
 print('MAX',len(rows),max(r[5] for r in rows),max(r[6] for r in rows))
~~~

Physical test: independently calibrate stiffness matrix versus angle, two mode polarizations and mechanical inertia. Prepare one normal mode of known action, release angle at a speed between the two predicted barriers, tune coupling through avoided crossing, measure angle at first turn or half-turn, both modal components and integrated torque work. The measured gap and speed, not primality, determine when the single-branch approximation is plausible. Real damping, other modes, changing inertia and noise require separate measurement. The finite toy result does not establish the RH-as-physics hypothesis or exclude all possible arithmetic physics.

RESUME HERE: manager audit exact invariant subspace, eigenframe rate and numerical first-turn comparison. Next derive and test the crossing boundary layer in a coupled-mode resonator with scaling I^(-1/2)/d^2 fixed, rather than additional fixed gap sweeps; distinguish ordered population from physical polarization. Consider native cavity mode pair only once the finite reduction has quantitative control. P1 OPEN.