# P-Z29 — 2026-12-02 23 UTC — native degenerate doublet and collective receiver: protected third harmonic versus symmetry-breaking fundamental

Manager: please audit this own-lane note. P-M29 requests native degeneracy under reciprocal energy exchange, not wall thresholds. AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_PROTOCOL ca67d897, opening RESEARCH_STATE e081d2bb, BOARD 84d09393 (P-M29), ZERO_EXCLUSION 9dcabf1b, P-Z26 and P-Z28 0c800c29 inspected. P-Z28 fixes the center-of-mass coordinate and studies transverse standing-mode stability; here the collective coordinate is an independently dynamical energy receiver, with identical native harmonic doublet, and a different observable (harmonic selection in its forcing). Prior full discussions and all separate peer notes not exhaustively retrieved. No claim of literature priority. No old files, queues, physical gates, protected workflows, or schedules changed. No CI or laboratory test.

## Independently defined mechanical system

Three identical parallel guided masses, each attached to ground by an onsite spring with potential u_i²/2+g_i u_i⁴/4, g_i>0, and pair springs of common linear stiffness k_b>0. Units mass m0, displacement ell, time sqrt(m0/k0), energy k0 ell². H=Σ(p_i²+u_i²)/2 + k_b Σ_{i<j}(u_i-u_j)²/2 + Σg_i u_i⁴/4 is positive and exactly conserved. Ground springs break translation, so total linear momentum of the masses alone is not conserved; the fixed support exchanges momentum but does no work. Native collective mode e=(1,1,1)/sqrt(3) has angular frequency 1 and native doublet B=((1,-1,0)/sqrt(2),(1,1,-2)/sqrt(6)) has frequency w=sqrt(1+3 k_b) by the three-site Laplacian. This degeneracy is independent of all onsite quartic coefficients; no primes, golden ratio, zeta or fitted material coefficients input. Realize g_i via measured local spring force derivatives rather than fitting the response. The physical frequencies equal dimensionless frequencies times sqrt(k0/m0).

Set u=e z+B q, with q=(x,y), r=|q|, theta=arg(x+iy). The exact equations are z''+z=-Σg_i u_i³/sqrt(3), q''+w²q=-B^T(g_i u_i³). The collective oscillator's bare energy E_z=(z'^2+z²)/2 obeys E_z'=-z'Σg_i u_i³/sqrt(3). This is a signed exchange with interaction and relative-mode energies, not irreversible dissipation. E_z<=H exactly. The mode energy is not the entire energy of the coupled nonlinear system.

For g_i=g, sum u_i^4=z^4/3+2 z²r²+4 z r³ sin(3theta)/sqrt(18)+r⁴/2, using orthonormality, Σ(Bq)_i³=r³ sin(3theta)/sqrt(6), and Σ(Bq)_i⁴=r⁴/2. Hence a circular doublet can force the collective receiver via a cubic term even when the bare harmonic sectors are independent. The standing state q along x with z=0 is an exact invariant dark subspace: u=(x,-x,0)/sqrt(2), maintained by permutation plus sign symmetry, so no collective energy is generated at any amplitude. This is not a general statement of transverse stability.

## Exact leading weak-amplitude discriminator

Prepare z=z'=0. At fixed finite time interval, circular q=A(cos wt,sin wt) to leading order, or standing q=sqrt(2) A cos(wt)(cos theta0,sin theta0), with zero initial momentum for the standing branch. These have identical leading harmonic energy w²A²; total quartic energies may differ at O(A⁴) (not silently treated as exactly matched). Exact matching can instead perturb standing amplitude by O(A³), leaving the leading prediction invariant. Scaling all coordinates and velocities by A makes the nonlinear term proportional to A², so smooth ODE dependence gives q=A q_1+O(A³), z=A³ z_3+O(A⁵) uniformly on every fixed finite time interval, and likewise for velocities. The cubic forcing for z_3 follows from the unperturbed q_1.

For uniform g, circular forcing is -g sin(3wt)/sqrt(18) (no w component); standing at theta0=pi/6 produces -sqrt(8)g cos³(wt)/sqrt(18), whose fundamental-to-third force amplitude ratio is 3. Standing at theta0=0 is exactly dark. The leading receiver solution with zero initial conditions for a forcing a cos(vt)+b sin(vt) is [a(cos(vt)-cos t)+b(sin(vt)-v sin t)]/(1-v²), and v=w or 3w is nonresonant since k_b>0. Thus the measured receiver includes its own frequency 1 from the initial transient; force harmonics and displacement spectrum must not be confused. On fixed finite intervals the nonzero response has amplitude O(A³), bare receiver energy O(A⁶), and fraction of total energy O(A⁴). These exponents are not a universal critical line; the uniform expansion is not asserted for arbitrarily long times.

**Protected third-harmonic coefficient under material controls.** For arbitrary positive g_i, the circular harmonic orbit has u_i/A=sqrt(2/3) cos(wt-phi_i) with phi_i=(pi/6,5pi/6,-pi/2). All 3phi_i are pi/2 modulo 2pi. Expanding cos³=(3 cos+cos 3)/4 shows that the leading third harmonic force magnitude is sqrt(2) Σg_i/18, and the fundamental magnitude is sqrt(2)|Σg_i exp(-i phi_i)|/6. Therefore, with matched mean g, the third harmonic magnitude is exactly invariant even when nonlinear site symmetry is broken, whereas the fundamental is a direct linear contrast diagnostic. Its ratio to third harmonic is 3|Σg_i exp(-i phi_i)|/Σg_i. With real g_i, the fundamental vanishes iff all three are equal, since the phases are separated by 2pi/3. This is a site-symmetry/ordinary trigonometric selection rule, not an arithmetic hierarchy. It requires the specified circular harmonic preparation, equal linear site and bond stiffness, positive g and weak finite-time excitation. The circular trajectory itself is not an exact nonlinear orbit. No universal attraction or phase locking is inferred.

## Executed local certificate

Container Python NumPy/SciPy, /tmp/pz29.py, exit 0. Three independent k_b=.25,1,2, seven positive mean-matched material profiles (uniform, two power laws, four seeded random), three preparations (circular, standing bright, standing dark at uniform g), three amplitudes .005,.01,.02: 189 full reciprocal trajectories, each compared to an independently derived finite harmonic forcing and exact receiver solution, plus six tighter-tolerance reruns (base trajectories were repeated for comparison). Eight bare doublet periods per trajectory. Maximum relative displacement discrepancy from leading nonzero response .0073678319558257745; maximum relative total-energy drift 1.487310274939091e-11; maximum relative numerical refinement discrepancy 2.2655101971167536e-9. These are finite numerical consistency checks, not rigorous long-time error bounds. Exact-dark tiny roundoff responses not included in relative leading-error maximum. All assertions passed.

At k_b=1 (w=2), uniform g=1, A=.005/.01/.02, peak circular receiver displacement 5.7447197115e-9 / 4.5963697548e-8 / 3.6789698276e-7. Bright standing 4.2857403022e-8 / 3.4286546622e-7 / 2.7431232408e-6. Dark standing maxima 2.94e-23 / 2.72e-22 / 1.95e-21. Leading circular Fourier coefficient magnitudes at w,3w are (0,.117851130); standing (.25,.083333333), using complex Fourier coefficient (half real amplitude). All six nonuniform circular profiles retain .11785113 at 3w; their w coefficient magnitudes are .05421517,.11588681,.05907750,.05484457,.10156714,.04011388. Values refer to the independently computed harmonic force, not a fitted nonlinear trajectory. No arithmetic modes emerged; no long-time spectrum asserted.

Reproduction (executed code; diagnostic formatting shortened):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,pi
B=np.array([[1/sqrt(2),1/sqrt(6)],[-1/sqrt(2),1/sqrt(6)],[0,-2/sqrt(6)]])
e=np.ones(3)/sqrt(3)
P=np.column_stack((e,B))
rng=np.random.default_rng(20261202)
maxerr=0;maxdrift=0;cases=[];ref=[]
def run(kb,g,A,kind,tol=2e-12):
 w=sqrt(1+3*kb); T=8*2*pi/w; ts=np.linspace(0,T,801)
 th=pi/6 if kind=='standing' else 0.
 q=A*np.array([np.cos(th),np.sin(th)])*(sqrt(2) if kind!='circle' else 1)
 p=np.array([0.,w*A]) if kind=='circle' else np.zeros(2)
 z0=np.r_[0.,q,0.,p]
 def rhs(t,y):
  Q=y[:3];V=y[3:];u=P@Q
  return np.r_[V,-np.array([1,w*w,w*w])*Q-P.T@(g*u**3)]
 sol=solve_ivp(rhs,(0,T),z0,t_eval=ts,rtol=tol,atol=tol*A*.01,method='DOP853');assert sol.success
 y=sol.y;u=P@y[:3]
 H=.5*np.sum(y[3:]**2,axis=0)+.5*np.array([1,w*w,w*w])@(y[:3]**2)+.25*g@(u**4)
 drift=np.max(abs(H/H[0]-1));assert drift<1e-8
 ang=2*pi*np.arange(16)/16
 lin=q[:,None]*np.cos(ang)+p[:,None]/w*np.sin(ang)
 f=-(e*g)@(B@lin)**3/A**3
 co=np.fft.rfft(f)/len(ang)
 assert np.max(abs(co[[0,2,4,5,6,7,8]]))<1e-12
 pred=np.zeros_like(ts)
 for n in (1,3):
  v=n*w; a=2*co[n].real; b=-2*co[n].imag
  pred+=(a*(np.cos(v*ts)-np.cos(ts))+b*(np.sin(v*ts)-v*np.sin(ts)))/(1-v*v)
 den=max(np.max(abs(pred)),1e-13)
 err=np.max(abs(y[0]/A**3-pred))/den
 if np.max(abs(co))<1e-13:assert np.max(abs(y[0]))<1e-13*A
 else:assert err<.08
 if np.all(g==g[0]):
  expect=np.zeros(9,dtype=complex)
  if kind=='circle':expect[3]=1j*g[0]/(2*sqrt(18))
  if kind=='standing':
   expect[1]=-g[0]*sqrt(8)*3/(8*sqrt(18));expect[3]=-g[0]*sqrt(8)/(8*sqrt(18))
  assert np.max(abs(co-expect))<1e-13
 return err,drift,np.max(abs(y[0])),co[[1,3]],y[0],H[0]
profiles=[('uniform',np.ones(3)),('power',np.array([1.,2.,3.])**.5),('power',np.array([1.,2.,3.])**-1)]+[('random',rng.uniform(.4,1.6,3)) for _ in range(4)]
profiles=[(name,g/g.mean()) for name,g in profiles]
for name,g in profiles:
 for kb in [.25,1.,2.]:
  for kind in ['circle','standing','dark']:
   rs=[]
   for A in [.005,.01,.02]:
    out=run(kb,g,A,kind);err,drift,peak,co,_,_=out
    rs.append((A,err,peak));maxdrift=max(maxdrift,drift)
    if peak>1e-12:maxerr=max(maxerr,err)
    cases.append(out)
   if name=='uniform' and kb==1.:print(name,kb,kind,g,co,rs)
   if name!='uniform' and kb==1. and kind=='circle':print(name,g,abs(co))
   if rs[0][2]>1e-12:
    ratio=rs[2][2]/rs[0][2]/64;assert abs(ratio-1)<.08
for kind in ['circle','standing','dark']:
 for g in [np.ones(3),profiles[-1][1]]:
  a=run(1,g,.02,kind);b=run(1,g,.02,kind,3e-14)
  delta=np.max(abs(a[4]-b[4]))/max(a[2],1e-12);ref.append(delta);assert delta<1e-4
print('cases',len(cases),'max error',maxerr,'energy drift',maxdrift,'refinement',max(ref))
~~~

Physical protocol: independently measure harmonic mode frequencies and individual cubic force slopes, then prepare the circular mode at a known amplitude, release all masses, infer collective force from measured collective acceleration plus linear restoring force, or use calibrated force sensors. Separate receiver free frequency from its drive. Compare matched mean onsite nonlinear coefficients with controlled site contrasts and confirm the invariant third harmonic and contrast-sensitive fundamental in the weak-amplitude limit. Independently monitor total energy and support forces; compare bright/dark standing preparations at matched energy (the simulations match only leading quadratic energy). Need measure losses, calibration of site linear equality, higher onsite nonlinearities, possible pair-spring nonlinearities and finite signal-to-noise. The invariant third harmonic comes from three-site phases; it does not distinguish a prime-based law from ordinary symmetry. No hardware evidence. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model and weak finite-time discriminator; P1 OPEN. No substantial fundamental physical discovery or general decisive falsification. No user notification requested.

RESUME HERE: native degeneracy plus reciprocal local exchange gives symmetry-controlled ordinary harmonics and a protected observable that survives matched nonlinear material disorder at leading order, not an arithmetic spectrum. Retire generic finite doublet harmonic-selection tests as an arithmetic selector; next distinct test only if manager specifies a native continuum or many-site interaction with a genuinely discriminating logarithmic-time observable. H/h tail and RH remain unresolved. No schedule change.
