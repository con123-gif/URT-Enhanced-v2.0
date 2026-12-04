# PS48 — 2026-12-04: reciprocal two-coordinate turning geometry and angular momentum barrier
Status: scoped analytic model, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. Executed local numerical experiment, not CI or lab certification. P1/G1 OPEN.

Continuity: root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd (old project files read in excerpts), CI summary 9e3b6471 (PASS run 47230117831, not a PS48 test), SCATTERING 9a87e999, BOARD f64aab6b through M54, PS47 at 23026bac8e51f03648ea59cde14d8799219dfcfd. Dedicated AGENTS absent. Follow manager torque/work moving geometry lane: PS47 has a monotone one-coordinate crossing; here both geometry coordinates move freely and can turn. This is not M54's phase slips, nor another gap sweep. Full historical transcripts and auxiliary peer files not exhaustively retrieved. No old gates/workflows/queue/board/schedule changes.

## Model and exact invariant

Dimensionless units, oscillator mass 1, two real wave coordinates u and momentum p, two real geometry coordinates q=h Q, h>0 small. Geometry inertia I=h^(-3). Use scaled time tau=h t and scaled velocity V=dQ/dtau; physical qdot=h² V. Mechanical potential h U(q/h). Local elastic stiffness K(q)=w² Id+b(q1 Z+q2 X), Z=diag(1,-1), X=[[0,1],[1,0]], w,b positive. Valid only in positive-stiffness region b|q|<w²; no assertion that this local constitutive law is a native continuum hyperbolic cavity. This finite doublet is the simplest rotationally covariant two-parameter conical crossing. All parameters chosen as dimensionless test inputs, not fitted.

Exact H=h(|V|²/2+U(Q))+(|p|²+u^T K u)/2. Physical time equations Qdot=h V, Vdot=h[-grad U-b/2(u^T Z u,u^T X u)], udot=p, pdot=-K u. They follow from Hamilton's equations with I above. Energy is conserved. The physical geometry momentum is I qdot=h^(-1)V.

Let cross(x,y)=x1 y2-x2 y1. Under simultaneous spatial rotation by theta on Q,V and theta/2 on u,p, the wave stiffness transforms by conjugation: R(theta/2) Z R^T=cos(theta)Z+sin(theta)X. For radial U, Noether gives J=cross(Q,V)+cross(u,p)/2 exactly constant, including turning points and nonadiabatic polarization mixing. This can alternatively be checked by differentiating: geometric torque -h b/2[Q1 u^T X u-Q2 u^T Z u] cancels half the wave torque. For anisotropic U, Jdot=-h cross(Q,grad U). No Berry phase or arithmetic amplitude postulated.

Introduce exact complex carrier A=exp(iwt)(wu+ip)/sqrt(2w), N=|A|², M(Q)=b(Q1 Z+Q2 X). In scaled time,
i A'=M(Q)/(2w)[A+exp(2iw tau/h) conjugate(A)],
Q'=V,
V'=-grad U-(b/(2w))[(A* Z A,A* X A)+Re(exp(-2iw tau/h)(A^T Z A,A^T X A))].
Here * denotes conjugate transpose; primes d/dtau. Exact J=cross(Q,V)+Im(conj(A1)A2). The physical spin contribution can carry no more than N/2, by 2|A1 A2|<=N. Thus at every time for radial U,
|Q| |V| >= max(0, |J|-N/2).
For |J|>sup N/2 and bounded |V| the conical degeneracy cannot be reached, even with fully reciprocal motion. This is a joint angular momentum exclusion, not a spectral-gap theorem or RH. An anisotropic U obeys a torque-integrated version, not the same constant-J bound.

## Controlled reduction at a turn (no monotonic crossing needed)

Drop only the fast conjugate/oscillatory terms. Then
i a'=M(Q)a/(2w), Q'=V,
V'=-grad U-b/(2w)(a* Z a,a* X a).
Conserved N0=|a|² and Ered=|V|²/2+U+a* M(Q)a/(2w), and for radial U Jred=cross(Q,V)+Im(conj(a1)a2). All are obtained by differentiation. No prescribed geometry path or assumption that Q does not turn. If U>=k_min |Q|²/2 with k_min>0 (all tested radial profiles), the reduced conserved energy bounds Q,V, since |a* M a|<=b N0 |Q|. Completing the square gives Vmax²<=2 Ered+(b N0/(2w))²/k_min. Therefore
|Q| >= (|Jred|-N0/2)/sqrt(2 Ered+(b N0/(2w))²/k_min)
when numerator positive. This uses initial data and known constitutive constants alone. Zero J does not imply collision, but invariant radial preparation Q=(x,0),V=(v,0),u,p along second polarization can pass through origin without coupling.

Fixed-interval averaging theorem: for bounded initial Q,V,A and reduced solutions lying in a fixed compact set for 0<=tau<=T, full carrier Q,V,A differ from their matched reduced solutions by O_T(h), uniformly on that interval. Assume U C² on a neighborhood of the compact set. Proof: on a slightly enlarged compact set both exact and reduced nonoscillatory vector fields are Lipschitz and the oscillatory coefficients are smooth in Q,V,A. Exact derivatives in scaled time are bounded uniformly in h because exp(+-2iw tau/h) has modulus one and is only a multiplier. Integrate each oscillatory term by parts once, treating coefficient along the full trajectory as the differentiated factor; boundary and integral bounds O_T(h). The resulting integral equation differs from the reduced one by O_T(h), so Gronwall gives O_T(h) up to exit from enlarged compact set. For small h it cannot exit before T; K positive there since h is small. This proves convergence even at turning points and the exact degeneracy Q=0, where instantaneous eigenbasis derivatives would be singular. It is a finite scaled-time statement, not uniform in T or an asymptotic scattering result.

Physical prediction: tune two independent compliant geometric coordinates of a reciprocal degenerate elastic doublet. Prepare the same incoming radial speed and energy but vary tangential speed and polarization spin. Measure geometry momenta, wave quadratures, and closest approach to the degeneracy. Above the displayed joint momentum threshold, no passage through the degeneracy is possible in the isotropic model; a nonradial restoring potential contributes its separately measured torque. The threshold is continuous in material constants and initial action and requires no prime frequencies. N0 is an action in the chosen mass/time units; restore geometry angular momentum and wave angular momentum in common action units before comparison. This is standard rotational symmetry applied to a local conical model, no novelty claim. No scattering far-field flux or native continuum geometry identification.

## Executed local certificate

Python NumPy/SciPy, DOP853. Completed 15 matched full/reduced integrations at h=1/32,1/128,1/512; baseline radial harmonic, quartic power correction, one seeded randomized smooth radial profile, anisotropic torque control, and zero-tangential baseline. Initial Q=(1.5,0), V=(-1.6,vt), vt=.7 or 0, wave energy 1 in lower normal mode, phase 0. w=sqrt(2), b=.6, k=.3. T=5 scaled units, 1001 sampled times. Two extra planned phase/tolerance runs were not completed: shell hit time limit after printing 15 successful cases. No claim of final aggregate script completion or solver convergence in tolerance. Every completed row passed the individual assertions. Anisotropic torque-corrected J checked; uncorrected J not claimed conserved.

Rows below: profile, h, vt, sampled minimum radius full/reduced, full measured bound (uses measured maximum N and V; applies to sampled points only), maximum trajectory discrepancy norm(Q,V), carrier discrepancy norm(A), H drift, torque-corrected J drift. Values rounded from actual output.
base 1/32 .7 .566223006 .566218032 .379115671 .014376631 .010868140 2.40003e-9 2.46295e-10
base 1/128 .7 .566048087 .566047146 .382084870 .003615410 .002724933 6.54565e-9 5.10201e-10
base 1/512 .7 .566005296 .566005043 .382808479 .000904830 .000680629 2.28799e-8 1.73595e-9
power 1/32 .7 .546301745 .546298700 .366214009 .003797867 .008140776 2.42551e-9 2.32729e-10
power 1/128 .7 .546147984 .546146269 .368811325 .000948698 .002032114 6.50532e-9 5.16592e-10
power 1/512 .7 .546109820 .546109499 .369457991 .000236364 .000507842 2.33753e-8 1.87190e-9
random 1/32 .7 .564933562 .564928227 .378091001 .010801847 .010952802 2.40133e-9 2.47101e-10
random 1/128 .7 .564761565 .564760495 .381016017 .002725435 .002742660 6.53763e-9 5.09169e-10
random 1/512 .7 .564719457 .564719171 .381753611 .000682745 .000685821 2.28769e-8 1.73434e-9
anis 1/32 .7 .550647301 .550631458 (bound not applicable) .013481164 .009838625 2.41307e-9 2.23539e-10
anis 1/128 .7 .550474054 .550471955 (bound not applicable) .003386632 .002464096 6.54555e-9 4.31899e-10
anis 1/512 .7 .550433108 .550432668 (bound not applicable) .000847533 .000615345 2.29959e-8 1.48460e-9
base 1/32 0 .000736150 .000594893 0 .014229736 .009441993 3.43484e-9 0
base 1/128 0 .001268327 .001233947 0 .003567492 .002366698 9.13604e-9 0
base 1/512 0 .001400190 .001391603 0 .000894006 .000592151 3.32099e-8 0

Anisotropic control final absolute integrated torque .66416739,.66394967,.66388895. Reduced energy drift <=4.45e-15 in completed rows; reduced radial J drift <=2.89e-15. The observed radius minimum is sampled, not a continuous-time event certificate. In zero-J case the invariant radial subspace makes exact collision possible but the printed sample alone cannot establish collision time. Controls alter U rather than imposing time-dependent profiles. One random seed only. Error decreases by approximately 4 on each h/4 step, consistent with theorem, not proof of measured asymptotic rate. No arbitrary fits. This is a generic local mechanical mechanism, not arithmetic selection. No laboratory validation.

Reproduction code (completed portion of executed script; removed two runs not completed and aggregate print):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
w=np.sqrt(2); b=.6; k=.3
Z=np.diag([1.,-1.]); X=np.array([[0.,1.],[1.,0.]])
rng=np.random.default_rng(481204); c,phase=rng.uniform(.1,.3),rng.uniform(0,2*np.pi)
def cross(x,y):return x[0]*y[1]-x[1]*y[0]
def potential(Q,kind):
 r2=Q@Q
 if kind=='power':return k*r2/2+.025*r2*r2,(k+.1*r2)*Q
 if kind=='random':return k*r2/2+c*.05*(1-np.cos(r2+phase))-.05*c*(1-np.cos(phase)),(k+.1*c*np.sin(r2+phase))*Q
 if kind=='anis':return k*(Q[0]**2+2*Q[1]**2)/2,k*Q*np.array([1.,2.])
 return k*r2/2,k*Q
def mat(Q):return b*(Q[0]*Z+Q[1]*X)
def run(h,kind,vt,phase0=0.,tol=2e-10):
 Q=np.array([1.5,0.]);V=np.array([-1.6,vt]);K=w*w*np.eye(2)+h*mat(Q);lam,R=np.linalg.eigh(K);u=np.sqrt(2/lam[0])*R[:,0]*np.cos(phase0);p=np.sqrt(2)*R[:,0]*np.sin(phase0);y0=np.r_[Q,V,u,p,0.]; A0=(w*u+1j*p)/np.sqrt(2*w)
 def rhs(t,y):
  Q,V,u,p=y[:2],y[2:4],y[4:6],y[6:8];_,g=potential(Q,kind);F=-g-b/2*np.array([u@Z@u,u@X@u]);return np.r_[h*V,h*F,p,-(w*w*np.eye(2)+h*mat(Q))@u,-h*cross(Q,g)]
 def red(t,z):
  Q,V=z[:2].real,z[2:4].real;A=z[4:6];_,g=potential(Q,kind);F=-g-b/(2*w)*np.array([np.vdot(A,Z@A).real,np.vdot(A,X@A).real]);return np.r_[V,F,-1j*mat(Q)@A/(2*w)]
 T=5.;ts=np.linspace(0,T,1001)
 s=solve_ivp(rhs,(0,T/h),y0,t_eval=ts/h,rtol=tol,atol=tol*.01,method='DOP853',max_step=.4);r=solve_ivp(red,(0,T),np.r_[Q,V,A0],t_eval=ts,rtol=1e-12,atol=1e-14,method='DOP853',max_step=.025);assert s.success and r.success
 H=[];J=[];Jr=[];Hr=[];A=[];mins=[];rad=[]
 for t,y,z in zip(ts,s.y.T,r.y.T):
  Q,V,u,p=y[:2],y[2:4],y[4:6],y[6:8];K=w*w*np.eye(2)+h*mat(Q);assert np.linalg.eigvalsh(K)[0]>1
  U,_=potential(Q,kind);H.append(h*(V@V/2+U)+(p@p+u@K@u)/2);J.append(cross(Q,V)+cross(u,p)/2-y[8]);a=np.exp(1j*w*t/h)*(w*u+1j*p)/np.sqrt(2*w);A.append(a);rad.append(np.linalg.norm(Q))
  Q,V=z[:2].real,z[2:4].real;a=z[4:6];U,_=potential(Q,kind);Jr.append(cross(Q,V)+np.imag(np.conj(a[0])*a[1]));Hr.append(V@V/2+U+np.vdot(a,mat(Q)@a).real/(2*w))
 A=np.array(A);Herr=np.max(abs(np.array(H)-H[0]));Jerr=np.max(abs(np.array(J)-J[0]));errQ=np.max(np.linalg.norm(s.y[:4].T-r.y[:4].T.real,axis=1));errA=np.max(np.linalg.norm(A-r.y[4:6].T,axis=1));Jrerr=np.max(abs(np.array(Jr)-Jr[0]));Hrerr=np.max(abs(np.array(Hr)-Hr[0]));bound=max(0,abs(J[0])-np.max(np.sum(abs(A)**2,axis=1))/2)/np.max(np.linalg.norm(s.y[2:4].T,axis=1));actualJchange=abs(s.y[8,-1]);assert Herr<1e-6 and Jerr<1e-7 and Hrerr<1e-9
 if kind!='anis':assert Jrerr<1e-9 and min(rad)+1e-9>=bound
 print(kind,h,vt,phase0,'rmin',min(rad),'rmin_red',min(np.linalg.norm(r.y[:2].T.real,axis=1)),'bound',bound,'errQ,A',errQ,errA,'H,J',Herr,Jerr,'redH,J',Hrerr,Jrerr,'torque',actualJchange,flush=True)
 return np.array([min(rad),bound,errQ,errA,Herr,Jerr,Hrerr,Jrerr,actualJchange])
if __name__=='__main__':
 rows=[]
 for kind in ['base','power','random','anis']:
  for h in [1/32,1/128,1/512]:rows.append(run(h,kind,.7))
 for h in [1/32,1/128,1/512]:rows.append(run(h,'base',0.))
~~~

RESUME HERE: manager audit Noether coefficient 1/2, spin capacity bound, compact-time averaging including turn, and test receipts. PS47's monotone condition is not needed in this different scaling and finite time, but no infinite-time crossing law follows. Next: use actual native continuum cavity doublet (e.g. membrane domain perturbation) to independently derive stiffness and reciprocal traction, rather than continuing model-specific conical parameter scans. Need distinguish higher-mode leakage from geometric angular momentum. No substantial arithmetic-specific discovery or decisive broader falsification; no notification requested.
