# P-U30 — two spatially separated rotating dipoles with reciprocal wave memory (2026-12-03 UTC)

P1 OPEN. Scoped exact continuum radiation matrix and finite Hamiltonian experiment; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. No discovery notification. Handoff to RH Light Cone Manager via this note. Preflight: root AGENTS, continuity, research-state and protocol excerpts; live M33 BOARD blob 096a9973ecb5b9393076a6e55e8b9039efe12fec, main URT_SPIRALS and U29 (3e1a4769d87b9d86dfacc238a5cd623d6f60f44c); directory listing showed U30 absent. U25/U27/U28 summarized in conversation, not independently rerun. Not a comprehensive audit of all peer notes or Cathedral CI. M33 asks reciprocal nonlocal response, relative radius and rotation, no prescribed pitch. Independent RH lane only; no Cathedral gate, workflow, or other owner's files changed.

## Hypothesis and physical model

Can two freely rotating dipoles in a common wave field autonomously converge to a stable phase and radial spiral pitch, and suppress radiation at an intrinsic separation? Extend U29 from a single rotor to two internal vector coordinates r1,r2 in the plane, with centers fixed at distance d along x. Internal radial coordinates and angles evolve independently, but centers are externally supported and are NOT free. This decision isolates interference and recoil within the internal coordinates, not translation of whole dipoles. The scalar wave has omega(k)=k (units c_wave=1), Gaussian core width w, and a leading dipole source proportional to i k dot r_a exp(-w²k²/2) exp(-ik dot R_a). Mass=1 and initial internal radii=1. Central binding -K_a/|r_a|^s with s=1 normally; K_a chosen to produce uncoupled circular frequency v_a, not prescribed motion. No zeta or golden values enter. Alternative bath powers 2 and 4 are phenomenological controls with reference inverse length 1, not the same 2D scalar field.

From the angular integral of the squared source at fixed k, the cross tensor is diagonal with f_x=J0(kd)-J2(kd), f_y=J0(kd)+J2(kd). Indeed 2 cos²a=1+cos(2a), 2 sin²a=1-cos(2a), and angular average cos(2a)cos(kd cos a)=-J2(kd); xy integral vanishes by reflection. The self coefficient is 1 in each axis. In parity channels z=(r1x+r2x,r1y+r2y,r1x-r2x,r1y-r2y)/sqrt(2), the four nonnegative spectral densities are g k³ exp(-w²k²)/pi times (1+fx,1+fy,1-fx,1-fy). These derive from the wave, not a fitted transfer. At kd>0, |fx|,|fy|<1 strictly because each is an average of cos(kd cos a) against an everywhere nonnegative weight positive on an open interval; that cosine is not constant ±1 on any such interval. Thus no nonzero harmonic two-dipole state at nonzero separation and positive frequency is perfectly dark in this full 2D scalar continuum, even with elliptical polarization. This does not exclude bound states below a massive threshold, extended sources, more complex materials or multipoles.

For circular prescribed amplitudes equal in magnitude, same or opposite phase, the total radiated power relative to two isolated dipoles is 1±J0(kd); derived by averaging x/y weights. For general equal-radius circular phase offset alpha it is 1+J0(kd)cos(alpha). At small kd the minus channel longitudinal and transverse powers relative to self are respectively 3(kd)²/8 and (kd)²/8, circular average (kd)²/4. The preferred radiative parity changes sign when J0 crosses zero; the scale is wavelength, not golden ratio. This is known-type collective interference/subradiance, not a new fundamental-law claim. Falsifiable prediction: sweep d or drive frequency independently and measure angle-integrated radiated power for calibrated equal circular sources with the two phases; collapse vs omega*d/c, with parity reversal and small-separation quadratic suppression. The far-field power statement is for prescribed harmonic amplitudes; it is not an autonomous attractor theorem.

Finite quadrature Hamiltonian:
H=sum_a (|p_a|²/2-K_a/|r_a|^s) + sum_(b,j) [P_bj²+k_j²(Q_bj-c_bj z_b/k_j²)²]/2 - sum_i Ccross_i r1_i r2_i.
c_bj²=density_b(k_j) dk; C_b=sum_j c_bj²/k_j²; Ccross_i=(Cplus_i-Cminus_i)/2. Last term retains physical static cross interaction while subtracting only self shifts, analogous to U29; omit it as control to subtract the static cross shift too. In original field coordinates completing the square gives exactly this distinction. Different counterterms are different physical models. Symmetric velocity Verlet evolves all coordinates; no ad hoc friction or imposed pitch. Elimination yields a matrix cosine memory kernel with cross spectrum f_i(kd), and corresponding homogeneous terms from the initial field. Set Q=c z/k² and P=0 initially. Explicit energy invariant H follows from time translation. Fixed center axis breaks global internal rotational invariance; do not claim conserved internal angular momentum; externally supported centers can exchange torque. The model is a projected dipole field; no strict finite-mode spatial light cone or causal support certificate is claimed. Gaussian core noncompact; UV dipole approximation may not reproduce an exact finite neutral pair.

## Executed results

Python NumPy SciPy Numba, OPENBLAS_NUM_THREADS=1 in local container. Eight angular-shell quadrature checks against independent SciPy Bessel values, max error 1.11e-16; at kd=.01 the two dark factors / (kd)² are .3749974 and .12499948. Nine circular shell comparisons: kd .5,1,2,3,4,5,6,8,10; plus factors 1.9384698,1.7651977,1.2238908,.7399480,.6028502,.8224032,1.1506453,1.1716508,.7540642; minus factors 2-minus plus. Thus no globally preferred relative phase.

23 successful trajectory cases: nine d/phase cases, two refinements, two uncoupled controls, two detunings, two bath-power controls, one static-counterterm control, five random controls. The first attempt with a 1s tool timeout was interrupted; second full attempt hit 120s tool timeout after 13 completed cases, all of whose per-row assertions executed (except potentially last row before interruption; independently checked from printed values). Saved partial stdout; remaining ten cases executed with explicit defaults and exit 0. No hidden failed physical assertion. All trajectories ended at t=120, below finite quadrature recurrence scale 2pi/dk=251.3 or 502.7; this alone does not rigorously bound truncation artifacts. Maximum normalized total energy error 2.101e-6. Field F below is shifted-coordinate bath energy, not a direct radiated flux measurement. F/(2v²) is a chosen energy normalization, not radiated fraction of initial total energy. Pitch fits use log radius vs unwrapped internal angle after t>=40; no fit-quality claim, finite interval only.

Baseline at d=4,8,16: in-phase pitches .0106752,.00882243,.00479091; anti-phase .000340000,.00226953,.00712612; uncoupled .00588495 for either phase. Field energy measure at d=4: .1402394 in-phase vs .00967557 anti-phase, ratio .0689946; d=8 .1099821 vs .0294081, ratio .26739; d=16 .0568060 vs .0829398, ratio 1.46005. The parity reverses as wavelength-scale separation changes, consistent qualitatively with the shell prediction. Not a quantitative equality between integrated transient field energy and harmonic flux. Refined d=8 pitches .00883016 and .00228705, absolute changes 7.73e-6 and 1.75e-5; F changes <8.3e-6 absolute. Perfect equal-phase solutions remain equal by symmetry; this is not spontaneous phase selection. At initially pi/2, d=4,8,16, mean cosine after t>=40 is -.3823,.4162,.5031, and max phase drift from initial offset is .823,1.085,1.365 rad respectively. With ±3% oscillator frequency detuning starting anti-phase at d=8, phase drifts .927 and .881 rad and two fitted pitches split. Changing bath power to 2 or 4 changes anti-phase pitch to .016523 or .000318435; removing static cross interaction changes it to .00237152. Five random materials/phases give individual fitted pitches .002387 to .015996, mean cosine -.649 to .993. No evidence of universal phase/radial-pitch selection, let alone golden quarter-turn pitch 2 log(phi)/pi=.30635. No arithmetic spectrum generated; interacting RH/golden spirals not explicitly tested, since neither independently emerges here. No empirical discovery, independent audit, or CI result. Do not generalize fixed-center obstruction to free spatial geometry.

## Reproduce (same executed source with explicit defaults to avoid repeated Numba specializations; runs both batches in one process; no claim of rerunning the combined command)

~~~python
import numpy as np
from scipy.special import jv
from numba import njit
from math import pi,cos,sin,atan2,sqrt,log
O=np.array([[1,0,1,0],[0,1,0,1],[1,0,-1,0],[0,1,0,-1]],dtype=float)/sqrt(2)
@njit(cache=True)
def run(d,phase,g=.006,v=.16,w=.45,dk=.025,dt=.025,det=0.,exponent=3.,unc=False,static=True,s=1.):
 n=int(np.ceil(7/(w*dk))); k=(np.arange(n)+.5)*dk; k2=k*k
 fx=np.zeros(n);fy=np.zeros(n)
 for j in range(256):
  a=2*pi*(j+.5)/256; ca=cos(a); sa=sin(a)
  z=np.cos(k*d*ca);fx+=2*ca*ca*z/256;fy+=2*sa*sa*z/256
 if unc:fx*=0;fy*=0
 f=np.vstack((fx,fy,-fx,-fy)); c=np.sqrt(np.maximum(0.,1+f)*g*dk*k**exponent*np.exp(-w*w*k2)/pi)
 D=c/k2; C=np.sum(c*D,axis=1); cross=np.array([(C[0]-C[2])/2,(C[1]-C[3])/2]);K=np.array([v*v/s,(v*(1+det))**2/s])
 r=np.array([1.,0.,cos(phase),sin(phase)]);p=np.array([0.,v,-v*(1+det)*sin(phase),v*(1+det)*cos(phase)])
 Q=D*(O@r).reshape((4,1));P=np.zeros_like(Q)
 def mechforce(r):
  f=np.empty(4)
  for a in range(2):
   i=2*a; R=sqrt(r[i]**2+r[i+1]**2);f[i:i+2]=-s*K[a]*r[i:i+2]/R**(s+2)
  if static:
   f[:2]+=cross*r[2:];f[2:]+=cross*r[:2]
  return f
 def energy(r,p,Q,P):
  z=O@r
  e=.5*np.dot(p,p)-K[0]/(r[0]**2+r[1]**2)**(s/2)-K[1]/(r[2]**2+r[3]**2)**(s/2)
  if static:e-=np.dot(cross*r[:2],r[2:])
  F=.5*np.sum(P*P+k2*(Q-D*z.reshape((4,1)))**2)
  return e+F,F
 E0,F0=energy(r,p,Q,P); scale=2*v*v+abs(E0);err=0.;theta=np.zeros(2);count=0;ss=np.zeros((2,5));coh=0.;drift=0.;t=0.;steps=0
 z=O@r; a=mechforce(r)+O.T@(np.sum(c*Q,axis=1)-C*z)
 while t<120 and min(np.linalg.norm(r[:2]),np.linalg.norm(r[2:]))>.60:
  p+=dt/2*a;P+=dt/2*(c*z.reshape((4,1))-k2*Q)
  old=r.copy();r+=dt*p;Q+=dt*P;z=O@r
  for i in range(2):
   x,y=old[2*i:2*i+2];X,Y=r[2*i:2*i+2];theta[i]+=atan2(x*Y-y*X,x*X+y*Y)
  a=mechforce(r)+O.T@(np.sum(c*Q,axis=1)-C*z)
  p+=dt/2*a;P+=dt/2*(c*z.reshape((4,1))-k2*Q);t+=dt;steps+=1
  if steps%20==0:
   E,F=energy(r,p,Q,P);err=max(err,abs(E-E0)/scale)
   if t>=40:
    count+=1;coh+=cos(phase+theta[1]-theta[0]);drift=max(drift,abs(theta[1]-theta[0]))
    for i in range(2):
     th=theta[i];l=log(np.linalg.norm(r[2*i:2*i+2]));ss[i]+=np.array([th,l,th*th,th*l,l*l])
 E,F=energy(r,p,Q,P);b=np.zeros(2)
 if count>2:
  for i in range(2):
   A,B,G,H,I=ss[i];b[i]=-(H-A*B/count)/(G-A*A/count)
 return np.array([d,phase,g,v,w,dk,dt,det,exponent,unc,static,s,t,theta[0],theta[1],b[0],b[1],coh/max(count,1),drift,F/(2*v*v),err,cross[0],cross[1],count])

if __name__=='__main__':
 a=np.arange(16384)*2*pi/16384; errs=[]
 for x in [.01,.1,.5,1,2,5,10,20]:
  f=np.array([np.mean(2*np.cos(a)**2*np.cos(x*np.cos(a))),np.mean(2*np.sin(a)**2*np.cos(x*np.cos(a)))])
  ref=np.array([jv(0,x)-jv(2,x),jv(0,x)+jv(2,x)]);errs.append(max(abs(f-ref)));assert np.all(abs(f)<1)
 print('angular maxerr',max(errs),'small x',(1-np.array([jv(0,.01)-jv(2,.01),jv(0,.01)+jv(2,.01)]))/.01**2)
 for x in [.5,1,2,3,4,5,6,8,10]:
  print('shell',x,1+jv(0,x),1-jv(0,x))
 cases=[(d,p) for d in [4.,8.,16.] for p in [0.,pi/2,pi]]
 cases += [(8.,p,.006,.16,.45,.0125,.0125) for p in [0.,pi]]
 cases += [(8.,p,.006,.16,.45,.025,.025,0.,3.,True) for p in [0.,pi]]
 cases += [(8.,pi,.006,.16,.45,.025,.025,z) for z in [.03,-.03]]
 cases += [(8.,pi,.006,.16,.45,.025,.025,0.,e) for e in [2.,4.]]
 cases += [(8.,pi,.006,.16,.45,.025,.025,0.,3.,False,False)]
 rng=np.random.default_rng(20261203)
 for _ in range(5):
  d,p,g,v,w=rng.uniform([5,0,.003,.13,.35],[15,2*pi,.01,.19,.65]);cases.append((d,p,g,v,w))
 for case in cases:
  defaults=(.006,.16,.45,.025,.025,0.,3.,False,True,1.)
  full=tuple(case)+defaults[len(case)-2:]
  z=run(*full);print(' '.join(f'{x:.10g}' for x in z),flush=True)
  assert z[-1]>20 and z[-4]<1e-4 and np.all(np.isfinite(z))
~~~

## Compact receipt (case order above; pitch 1, pitch 2, mean phase cosine, max phase drift, normalized shifted field energy, normalized energy error)

~~~
.01067522155 .01067522155 1 0 .140239443 5.928629385e-7
.003266299896 .005022918524 -.3822937109 .8226525634 .05251782818 2.082026298e-7
.0003400004711 .0003400004711 -1 9.237055565e-14 .009675572046 1.620473045e-7
.00882243115 .00882243115 1 0 .1099820529 4.299514108e-7
.008812714472 .005155063635 .4161682856 1.085205661 .07911684233 2.395390344e-7
.00226952953 .00226952953 -1 2.309263891e-13 .02940812604 1.447275716e-7
.004790914007 .004790914007 1 0 .05680597989 1.446586334e-7
.007478601538 .003097242344 .503079988 1.365167255 .06283577761 1.723925867e-7
.007126120946 .007126120946 -1 1.634248292e-13 .08293978538 2.732922548e-7
.008830163705 .008830163705 1 0 .1099738279 1.073218821e-7
.002287053109 .002287053109 -1 4.050093594e-13 .02940820829 3.949999831e-8
.005884947835 .005884947835 1 0 .06886435457 1.965752995e-7
.005884947835 .005884947835 -1 1.278976924e-13 .06886435457 1.965752997e-7
.001687326609 .003651760297 -.8513532899 .9269047289 .03541597568 1.477097013e-7
.00350992847 .001840883386 -.8591070226 .8810911613 .03038306419 1.41783185e-7
.01652295462 .01652295462 -1 1.179500941e-12 .2693982973 2.10081792e-6
.0003184351277 .0003184351277 -1 1.243449788e-13 .007503640807 3.476278554e-7
.002371518572 .002371518572 -1 1.776356839e-13 .02906861396 1.444274975e-7
.002387049147 .005530154878 -.6215715572 .6319452091 .04020750258 8.480454171e-8
.01599642438 .01553605456 .9927016993 .1052475868 .2387326091 1.814465122e-6
.008869976916 .004283941897 .2614586172 1.033422784 .06249602949 1.615522135e-7
.01150000056 .01075452206 .9919722209 .2220795537 .1145902423 3.672243199e-7
.004063965846 .003462415354 -.6494575311 .02444621597 .04972359796 1.931743559e-7
~~~

RESUME HERE: P1 OPEN. Retire perfect two-source radiative cancellation in this continuum, and fixed-center pitch universality, not all interference mechanisms. Next: make center separation a reciprocal coordinate; derive translation force from full spatial Fourier source rather than differentiating an instantaneous damping fit. Check static attraction/repulsion versus phase-dependent dynamical force, conserve total momentum as well as energy in finite translationally invariant field, compare several initial separations and coupling/scale controls. Do not repeat fixed-center sweeps. Independent audit pending.
