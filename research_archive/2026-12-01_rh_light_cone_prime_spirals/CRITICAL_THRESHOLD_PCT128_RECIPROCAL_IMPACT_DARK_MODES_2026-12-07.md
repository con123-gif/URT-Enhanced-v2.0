# PCT128 — reciprocal impact work lifts force-pulse dark frequencies at sixth order
2026-12-07. Critical Threshold lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped weak-contact asymptotic; executed finite numerical test. P1/G1 OPEN. No substantial new fundamental law.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 05e57ffc through M129 (Critical Threshold assigned moving-contact work; manager hard-rod event clocks distinct); PCT127 c655ce90 read. Root CI f2f22d18 PASS run 47738693739 at 4c0c22d, unrelated. Search found SC113 b8ba4eda finite contact pulse and density spectra; read exact file. It already derives harmonic force-pulse transform, so that is not new. This calculation asks what happens to its zeros when the receiver changes the contact force reciprocally. Earlier graded-waveguide, triad and piston searches yielded existing work, not repeated. Historical archive inspection incomplete. Established impact-induced internal vibration / restitution literature: https://eprints.whiterose.ac.uk/id/eprint/79702/1/JSV2007Post.pdf and https://doi.org/10.1299/jsme1958.23.409 ; no priority claim. Independent RH project, not a native Cathedral operator.

Hypothesis: a finite conservative moving contact can select dark internal modes via phase cancellation, but reciprocal work can lift exact zeros of the prescribed-force approximation. Use relative compression x, internal displacement q, reduced mass mu and receiver modal mass m. Physical Hamiltonian H=mu*x_dot²/2 + m*(q_dot²+omega_phys²*q²)/2 + k*[x-e*q]_+^(p+1)/(p+1). Here k has units force/length^p, e is dimensionless overlap. For tests select m=mu, length L0=(mu*u0²/k)^(1/(p+1)), time L0/u0, energy mu*u0², w=omega_phys*L0/u0. Initial x=q=qdot=0, xdot=1 dimensionless, energy .5. F=[x-e*q]_+^p, x''=-F, q''=-w²*q+e*F. Positive conservative Hamiltonian, optional free COM decouples; no damping. First separation T is the first downward zero of x-e*q. Internal energy at separation is exactly E_q=e²/2*|integral_0^T F(t) exp(i*w*t)dt|², by forced oscillator solution even though F depends on q. E_q=.5*(1-v_out²) exactly, energy stays internal rather than dissipated. No primes, zeta, golden ratio, imposed RH threshold or fitted parameters.

Harmonic contact p=1: at e=0, T0=pi, x0=sin t. J0=(1+exp(i*pi*w))/(1-w²), with removable limit i*pi/2 at w=1. Thus for fixed odd integer w>=3 the frozen pulse is dark. While engaged the dynamics are linear with analytic parameter dependence; initial and terminal contacts transverse, so first separation T(e)=pi+O(e²), x=x0+e²*x2+O(e⁴), q=e*q1+O(e³) by symmetry and implicit function theorem. q1=(sin t-sin(w*t)/w)/(w²-1), x2 solves x2''+x2=q1 with zero initial data, hence x2=[(sin t-t*cos t)/2 -(sin(w*t)/w-sin t)/(1-w²)]/(w²-1). F2=x2-q1. The shift of the integration endpoint contributes only O(e⁴) since F0(pi)=0 and T-pi=O(e²). For odd w>=3, integral sin t*exp(i*w*t)=0, integral sin(w*t)*exp(i*w*t)=i*pi/2, integral t*cos t*exp(i*w*t)=-i*pi*w/(w²-1). Therefore J(e)=i*e²*pi*w/(w²-1)²+O(e⁴), and
E_q = e^6*pi²*w²/[2*(w²-1)^4]+O(e^8).
For fixed bright w with J0 nonzero, E_q=e²*|J0|²/2+O(e⁴). This is a fixed-frequency weak-coupling expansion, not a statement that no shifted exact zeros exist. Odd integers include composites; they are ratios to the contact frequency, not prime logs. Contact law p=1.5 changes the pulse and dark condition; no universal physical threshold follows. No stationary spectrum claimed from a single contact. Physical test: calibrate contact stiffness, reduced mass, internal modal mass/frequency and overlap independently, measure outgoing translation and internal vibrational energy after first separation. At bare w=3 or 5, halving overlap should reduce residual excitation by factor about 64 instead of 4, until detuning/noise/damping dominates. Change contact exponent or tune the bare frequency away from cancellation as controls. Dark residual is best measured directly in modal coordinates, since subtracting two large kinetic energies is ill-conditioned. Finite duration and readout uncertainty matter. The model is a single effective vibration, not a full elastic body.

Executed local Python/SciPy solve_ivp RK45, 50 shots including ten uncoupled runs, plus four tighter refinement pairs (eight additional shots), and uncoupled power-pulse quadrature calls in pred(). At e=.02, w=1 bright E=.000493268582297 (frozen .000493480220054); w=2 generic 8.88493832423e-5; w=3 dark 6.93826581392e-13, w=5 dark 2.37970048439e-14. Sixth-order coefficient predictions .01084307124143118 and .000371847436263072; measured/predicted ratios .9998127000063352 and .9999482702425143. Last two coupling halvings (e=.04 to .02) yield measured log2 energy ratios bright 1.998144, generic 1.998074, dark3 5.999188, dark5 5.999762, power p=1.5 w=3 1.995301, power w=1 1.997832. Power w=3 E=6.42802720646e-6, despite same masses, incident energy, scaled bare frequency and overlap. Random w from seed128: 3.7958965,2.8605813,2.6678347,2.5196697; e=.02 energies 4.00776241563e-6,7.30051184251e-7,5.30429473352e-6,1.31067219324e-5. Max sampled total-energy drift 2.2951776590396378e-9. Refined dark3 energy 6.938264477645432e-13, dark5 2.379694699206435e-14, absolute differences 1.34e-19,5.79e-20. Power and bright refinement errors 3.94e-15,5.63e-15. All final assertions passed twice except sixth-order coefficient assertions added on second run; these passed. Analytic coefficient checks and direct q measurements are essential: global energy error exceeds the smallest modal energies. Investigator-selected parameters, one random frequency sample of four, no independent CI replay or lab validation, one contact only, refinement jointly changes tolerances/max step. Direct numeric work-identity guard is absolute and does not itself resolve the dark energies. Code prints every row. No broad RH falsification.

## Executed replay
```python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.special import beta
# x = relative compression, q = internal displacement. masses both 1.
# k=1, incident speed=1. Energy unit = incident energy .5.
def shot(p,w,e,tol=2e-11,step=.025):
 def rhs(t,y):
  x,v,q,u=y;f=max(0,x-e*q)**p
  return [v,-f,u,-w*w*q+e*f]
 def end(t,y):return y[0]-e*y[2]
 end.terminal=True;end.direction=-1
 s=solve_ivp(rhs,(0,12),[0,1,0,0],events=end,rtol=tol,atol=tol/100,max_step=step,dense_output=True)
 assert len(s.t_events[0])==1 and s.success
 T=s.t_events[0][0];t=np.linspace(0,T,4001);x,v,q,u=s.sol(t);f=np.maximum(x-e*q,0)**p
 E=(v*v+u*u+w*w*q*q)/2+np.maximum(x-e*q,0)**(p+1)/(p+1)
 return T,(u[-1]**2+w*w*q[-1]**2)/2,max(abs(E-.5)),simpson(f*np.exp(1j*w*t),x=t), v[-1]
def pred(p,w):
 if p==1:
  if abs(w-1)<1e-12:return np.pi/2
  return abs((1+np.exp(1j*np.pi*w))/(1-w*w))
 return abs(shot(p,w,0)[3])
rows=[]
for p,w,label in [(1,1,'bright'),(1,2,'generic'),(1,3,'dark3'),(1,5,'dark5'),(1.5,3,'power'),(1.5,1,'powerbright')]+[(1,float(w),'random') for w in np.random.default_rng(128).uniform(.5,5.5,4)]:
 for e in [.16,.08,.04,.02,0]:
  T,E,drift,J,v=shot(p,w,e);P=e*e*pred(p,w)**2/2
  assert drift<1e-8 and v<0 and E>=0 and abs(E-.5*e*e*abs(J)**2)<2e-9
  rows.append((label,p,w,e,T,E,P,drift,v))
for row in rows:print('%s p=%g w=%.8g e=%g T=%.10g E=%.12g P=%.12g drift=%.4g v=%.10g'%row)
for label in ['bright','generic','dark3','dark5','power','powerbright']:
 a=[r for r in rows if r[0]==label and r[3]>0];print('scaling',label,np.log2(a[-2][5]/a[-1][5]))
for p,w,e in [(1,3,.02),(1,5,.02),(1.5,3,.02),(1,1,.02)]:
 a=shot(p,w,e);b=shot(p,w,e,2e-13,.008);print('refine',p,w,e,a[1],b[1],abs(a[1]-b[1]),abs(a[0]-b[0]))
 assert abs(a[1]-b[1])<1e-9
print('maxdrift',max(r[7] for r in rows))
for w in [3,5]:
 C=np.pi**2*w*w/(2*(w*w-1)**4)
 r=next(r for r in rows if r[1]==1 and r[2]==w and r[3]==.02)
 ratio=r[5]/(.02**6*C);print('sixth order',w,C,ratio);assert abs(ratio-1)<.002
```

Manager handoff: audit the endpoint expansion and coefficient, distinguish modal excitation from dissipative restitution and SC113's frozen pulse. No board edits to avoid concurrent overwrite. Next: derive whether a reciprocal contact has shifted true dark frequencies from time-reversal symmetry, with detuning controls, or whether residual excitation cannot be removed by one scalar adjustment; then test repeated finite-energy impacts without reinitializing the receiver. Prior records, schedules, protected files and gates unchanged. No notification.
