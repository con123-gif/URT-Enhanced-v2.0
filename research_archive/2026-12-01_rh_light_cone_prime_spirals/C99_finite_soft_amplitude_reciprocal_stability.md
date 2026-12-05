# C99 — finite soft-mode amplitude and reciprocal hard-mode response
2026-12-05. Exact Certification lane; follow C98 and manager M94 permission to finish M91/M92 full-coordinate verification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact invariant subspace and static relaxed quartic coefficient; formal multiple-scale prediction and finite numerical validation only for averaged dynamics. P1/G1 OPEN. Prior ledger: C98_endogenous_hard_mode_soft_stability.md, commit 4be93ff7df9a74ae47007a2bff801bad200d8452 (linear Floquet shift, tiny seed); C97_M92_full_planar_transverse_sector_audit.md (primary resonances); C97_full_ion_soft_mode_amplitude_crossover.md (soft-mode crossover). BOARD blob 4f694501061a03864ba5fc0dfe5b6f0659567373, CERTIFICATION blob 70b7107490f1094f0acfd00bfa9d8d34527a69fb, root AGENTS, state/log/protocol/continuity excerpts and latest CI summary inspected. Latest prior CI PASS 47542431897 at 486434f; not a replay of this certificate. Full historical archives not exhaustively searched. No Cathedral operator or gate changes; separate physical discovery programme.

## Hypothesis
Does endogenous axial vibration stabilize a finite transverse displacement comparable to the axial displacement, when both exchange energy reciprocally? C98 used a negligible seed, so its Floquet statement alone cannot establish this. No prime or zeta data, imposed external periodic drive, or golden ratios.

Same three identical particles in static anisotropic harmonic trap, reciprocal repulsive pair potential r^(-p), p>0. Units mass and axial frequency 1, length (C/(m wx²))^(1/(p+2)). Reflection-invariant planar subspace positions (-a,Y/sqrt(6)), (0,-2Y/sqrt(6)), (a,Y/sqrt(6)), with corresponding velocities. Invariance follows from reflection and center-of-mass decoupling. Exact kinetic energy a_dot²+Y_dot²/2 and potential
 V=a²+lambda Y²/2+2(a²+3Y²/2)^(-p/2)+(2a)^(-p).
Conserved full mechanical energy; trap exerts external force, so no general momentum conservation. Define q=p+2, a0=[p(1+2^(-p-1))]^(1/q), lc=3/(1+2^(-p-1)), K=q lc(lc-1)/2. Exact equations:
 a''=-a+p a (a²+3Y²/2)^(-q/2)+p 2^(-p-1) a^(-p-1);
 Y''=-lambda Y+3p Y (a²+3Y²/2)^(-q/2).

At a=a0, static axial curvature V_aa=2q; mixed coefficient multiplying (a-a0)Y² is q lc/(2a0). Bare Y⁴ coefficient is 3q lc/(16a0²). Local relaxation a=a0-lc Y²/(4a0)+O(Y⁴) (implicit function theorem) yields exact relaxed quartic coefficient q lc(3-lc)/(16a0²)>0. No harmonic spring adjustment or empirical fit.

Formal multiscale prediction: take detuning lambda=lc+c K eps², soft displacement Y=a0 eps y, axial fast amplitude P eps a0, P=0 or 1, slow time tau=eps t. Fast phase theta=sqrt(q)t at leading order. Expand a/a0=1+eps P cos(theta)+eps² W. At order eps² the axial equation gives mean W=(p+1)P²/4-lc y²/4. The soft first-order micromotion factor is 1+eps P lc cos(theta). Average the soft acceleration at order eps³ (including the correlation between the modulated stiffness and this micromotion, not mean stiffness alone). From the constant and y² parts respectively one obtains K P² and B=q lc(3-lc)/4. The predicted dimensionless slow motion is
 y_tau_tau=-K(c+P²)y-B y³.
This uses an approximately constant leading fast amplitude and slow coordinate during one fast period. No rigorous uniform averaging error or invariant action theorem claimed. A slow modulation of fast phase/amplitude at next order may matter on longer times. For c=-1/2 with P=1, predicts a single well at y=0; same trap and P=0 predicts double well. For c=-3/2 with P=1 predicts double well. This is a finite-amplitude distinction, not universal critical energy, arbitrary-phase stability, global nonlinear stability, or RH evidence. y0=.6 and rest initial slow velocity chosen for testing. Actual Y initialization includes first-order micromotion and axial initial displacement includes leading static relaxation. The no-pump control is prepared at that relaxed displacement, not exact all-time zero hard action.

## Executed experiment
First attempt /tmp/c99.py used full six-coordinate forces for every case, p up to 3 and tau=6, exceeded runtime at 200 seconds before completing; output showed larger finite-e discrepancies at p=3. Not a successful certificate. Revised design uses exact invariant subspace for the main scan and three independent Cartesian replays, shorter tau=3, smaller e and narrower p range (explicit change, not hidden tolerance adjustment). No assertion in the revised code was relaxed after execution. Local container OPENBLAS_NUM_THREADS=1 python /tmp/c99b.py exit 0. 36 main exact nonlinear trajectories, 12 tightened replays, 3 full Cartesian replays; each also solves the averaged scalar model independently (51 total exact trajectories and 51 scalar references). Four p profiles .5, 1, 1.1256552220617988, 1.2019902633528208, last two seeded random. All final assertions passed.

Max absolute slow-coordinate errors for eps=.02,.01,.005: .0703967879,.0298286467,.0135722059. Max energy drift normalized by a0² eps² (not total background energy) respectively 3.87668164e-9,8.09952602e-9,1.06085330e-8. Max tightened trajectory discrepancy 3.59214980e-9; max Cartesian versus invariant trajectory discrepancy 5.06887574e-10. Symmetry residual on each Cartesian replay <1e-9 (asserted). Max variation of normalized harmonic hard-amplitude-square diagnostic at eps=.02,.01,.005: .0289115145,.0145962393,.00731810645. This is a leading harmonic proxy after subtracting the static shift, not exact fast action or independently separated pump energy; it has phase-dependent nonlinear corrections, so do not identify its variation with irreversible pump depletion.

At p=1, eps=.005, c=-.5, pump on: max |y|=.60004076, min y=-.60004076, while no pump at the same trap gives max |y|=2.07515687, min y=.6. Pump on with c=-1.5 gives max |y|=2.0836008, min=.6. Finite observed window only. The observed contrast persists for soft displacement of the same order as the axial amplitude; the soft mechanical energy in this scaling is nevertheless O(eps^4), versus O(eps²) hard energy. This is not the comparable-energy regime and therefore does not settle substantial pump depletion. Independent measurements: calibrate p/force law, axial frequency, static threshold, release finite axial and transverse displacements, track both coordinates; test collapse in eps*t and the independently predicted relaxed quartic stiffness, against no-pump and larger-detuning controls. Geometry, excitation, profiles, tolerances, time window and reduction chosen by investigator. No lab, interval certification, arbitrary symmetry-breaking perturbation test, rigorous slow-time averaging proof, or CI replay.

## Replay (executed revised code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(991205)
ps=[.5,1.,*rng.uniform(.6,1.8,2)]
def run(p,e,c,pump,tol,full=False):
 q=p+2;lc=3/(1+2**(-p-1));K=q*lc*(lc-1)/2;B=q*lc*(3-lc)/4; a0=(p*(1+2**(-p-1)))**(1/q); lam=lc+c*K*e*e
 y0=.6; Y0=a0*e*y0*(1+pump*lc*e);a=a0*(1+pump*e)-lc*Y0**2/(4*a0)
 soft=np.array([0,1,0,-2,0,1.])/np.sqrt(6);ax=np.array([-1,0,0,0,1,0.])/np.sqrt(2)
 def rhs(t,z):
  a,v,Y,w=z;d=(a*a+1.5*Y*Y)**(-q/2)
  return [v,-a+p*a*d+p*2**(-p-1)*a**(-p-1),w,-lam*Y+3*p*Y*d]
 tau=np.linspace(0,3,601);t=tau/e
 if not full:
  sol=solve_ivp(rhs,[0,t[-1]],[a,0,Y0,0],t_eval=t,method='DOP853',rtol=tol,atol=tol/100,max_step=.3);assert sol.success
  A,Ad,Y,Yd=sol.y;sym=0.
 else:
  def f(t,z):
   r=z[:6].reshape(3,2);g=-r*np.array([1.,lam])
   for i,j in [(0,1),(1,2),(0,2)]:
    d=r[i]-r[j];ff=p*d*(d@d)**(-q/2);g[i]+=ff;g[j]-=ff
   return np.r_[z[6:],g.ravel()]
  sol=solve_ivp(f,[0,t[-1]],np.r_[np.sqrt(2)*a*ax+Y0*soft,np.zeros(6)],t_eval=t,method='DOP853',rtol=tol,atol=tol/100,max_step=.3);assert sol.success
  z=sol.y[:6];v=sol.y[6:];Y=soft@z;Yd=soft@v;A=ax@z/np.sqrt(2);Ad=ax@v/np.sqrt(2);sym=max(np.linalg.norm(z-np.outer(ax,ax@z)-np.outer(soft,soft@z),axis=0))/a0
 u=(A-a0)/a0+lc*(Y/a0)**2/4
 I=(u*u+Ad**2/(a0*a0*q))/e**2
 y=Y/(a0*e)/(1+pump*lc*e*np.cos(np.sqrt(q)*t))
 k=K*(c+pump*pump)
 ref=solve_ivp(lambda t,z:[z[1],-k*z[0]-B*z[0]**3],[0,tau[-1]],[y0,0],t_eval=tau,method='DOP853',rtol=1e-12,atol=1e-14).y[0]
 E=Ad**2+Yd**2/2+A*A+lam*Y*Y/2+2*(A*A+1.5*Y*Y)**(-p/2)+(2*A)**(-p)
 drift=max(abs(E-E[0]))/(a0*a0*e*e)
 return np.array([max(abs(y-ref)),drift,sym,max(abs(I-I[0])),max(abs(y)),min(y)]),y
rows=[];refs=[];fulls=[]
for p in ps:
 for c,pump in [(-.5,1),(-1.5,1),(-.5,0)]:
  for e in [.02,.01,.005]:
   a,y=run(p,e,c,pump,2e-11);rows.append((p,c,pump,e,*a));print(p,c,pump,e,a,flush=True)
   if e==.005:
    b,yy=run(p,e,c,pump,2e-13);refs.append(max(abs(y-yy)))
   if p==1 and e==.02:
    b,yy=run(p,e,c,pump,2e-12,True);fulls.append(max(abs(y-yy)));assert b[2]<1e-9
R=np.array(rows);print('profiles',ps,'runs',len(rows)+len(refs)+len(fulls),'ref',max(refs),'full',max(fulls))
for e in [.02,.01,.005]:
 r=R[R[:,3]==e];print(e,np.max(r[:,4:8],axis=0))
print('smallest pump-on error and harmonic diagnostic drift',R[(R[:,2]==1)&(R[:,3]==.005),4].max(),R[(R[:,2]==1)&(R[:,3]==.005),7].max())
print('p1 smallest peak/min: ',R[(R[:,0]==1)&(R[:,3]==.005),[0] if False else slice(8,10)])
assert R[:,5].max()<2e-6 and max(refs)<2e-5 and max(fulls)<2e-5
assert R[R[:,3]==.005,4].max()<.16
assert R[R[:,3]==.005,4].max()<R[R[:,3]==.01,4].max()<R[R[:,3]==.02,4].max()
print('PASS')
~~~

Manager handoff: C98 linear dynamical stabilization survives selected finite soft displacements O(eps) in full reciprocal dynamics, with independently derived positive static relaxed quartic term and numerical support for formal slow equation. No comparable-energy pump-depletion test yet: next attempt scale Y=O(sqrt(eps)), compare axial action after static shift and finite soft energy, do not infer stability from harmonic proxy. No arithmetic spectrum, fundamental physical discovery, or broad falsification. No user notification warranted. Prior records, protected workflows, gates and schedules preserved.
