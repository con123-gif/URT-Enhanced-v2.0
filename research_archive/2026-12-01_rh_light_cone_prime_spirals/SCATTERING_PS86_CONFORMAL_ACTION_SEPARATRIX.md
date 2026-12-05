# PS86 — reciprocal conformal wave torque: exact separatrix, failure under matched-frequency impedance controls
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mathematical model. Local numerical certificate executed. P1/G1 OPEN. Manager audit requested.

Preflight: root AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd (relevant excerpts), SCATTERING.md 9a87e999, BOARD 4f694501 and PS85 at 72b730b36fdb5f20324a6163e20634622742cd4e checked. M93/M94 explicitly request frozen metric wave-action torque/separatrix, distinct from M93 spin hybridization. Historical conversation retrieval recovered Dec 1 06:14/06:23 modular echo, Nov 30 18:10 prime delays, Dec 2 hyperbolic twist and source-position threshold dependence; no earlier exact conformal torque/separatrix identified in returned summaries. Full transcripts and archive-wide search incomplete. Previous PS85 self-generated soliton is not this model. Existing modular normalization and RH obstacles in SCATTERING.md unchanged. No native Cathedral operator or gate modified. No new CI verdict checked; this note is not a CI certificate.

## Model and exact result
A periodic spatial coordinate x of period 2pi with effective line element ds²=-c²dt²+ell² a(theta)² dx², a(theta)>0 smooth periodic, theta a freely evolving mechanical rotor coordinate of inertia M>0. In dimensionless units choose time ell/c, energy reference E0, inertia unit E0(ell/c)². Classical massless scalar field in 1+1 has mode Lagrangian L_wave= sum [a qdot²/2 - k² q²/(2a)] in normalized real Fourier basis, k=positive integer (cosine and sine modes separately); omit zero mode, choose it zero. This is a prescribed one-coordinate family of effective metrics but theta evolves from energy-conserving backreaction. No prescribed time drive. No assertion that this realizes literal rotating material without further constitutive mechanics or Einstein gravity. Conformal wave propagation itself is known (see https://qft.org/curved-spacetime/conformal-vacuum-expansion/ for related conformally invariant propagation); derivation below is independent.

For stronger controls allow positive dimensionless impedance factor b(theta), L_wave=sum [a b qdot²/2 - b k² q²/(2a)]. The frozen wave frequency omega_k=k/a is identical for all b, but canonical inertia a b differs. Total H=M v²/2 + sum(T_k+V_k), T_k=p_k²/(2ab), V_k=b k² q_k²/(2a), p_k=ab qdot_k. Hamilton equations:
 theta'=v, M v'=(a'/a)sum(T+V)-(b'/b)sum(V-T),
 q_k'=p_k/(ab), p_k'=-b k² q_k/a.
Primes on a,b denote theta derivatives. H conserved exactly by Hamilton's equations; this includes work transferred between waves and rotor. Action I_k=(p_k²/b+b k² q_k²)/(2k) equals (T_k+V_k)/omega_k. Direct differentiation cancels p,q terms and gives
 dI_k/dt = v (b'/b)(b k q_k² - p_k²/(b k))/2.
Thus constant impedance b=1 gives EXACT wave action conservation at arbitrary rotor speed, not an adiabatic approximation. More generally fixed b>0 works. For b=1, define z_k=sqrt(k)q_k+i p_k/sqrt(k), tau(t)=integral_0^t dt'/a(theta(t')). Then z_k(t)=z_k(0)exp(-ik tau(t)). The intrinsic frequencies are an integer ladder, and no initially absent mode is generated. In mechanical time this common phase modulation can produce sidebands; we do NOT claim its Fourier spectrum always equals a harmonic ladder, only the exact phase ratios and actions in the measured conformal clock. With arbitrary b the linear homogeneous mode equations still preserve exactly zero initial mode, but energy can transfer via the rotor between occupied modes. No prime log weights or zeta amplitudes in the model.

Let C=sum k I_k>0. At b=1 the effective potential is U=C/a, so torque is C a'/a², independent of individual wave phases and of rotor speed, and E=Mv²/2+C/a. From a global maximum a_max the exact rotation threshold is vcrit=sqrt[2C(1/a_min-1/a_max)/M]. Positive launch speed greater than vcrit implies perpetual positive rotation (v bounded below away from zero), below prevents a full rotation (forbidden neighborhood of a global minimum). At equality a smooth barrier stationary point cannot be crossed in finite time by uniqueness; a launch may encounter another barrier of equal height first. This is a global energy threshold, not necessarily a single saddle for multi-well profiles. For C=0 or constant a no nontrivial barrier. An independent physical measurement of mode actions and frozen metric a determines the separatrix, not a fitted wave threshold. All branch ratios remain integer ratios, not prime-log ratios. Exact action is a consequence of the common factor 1/a multiplying fixed commuting oscillator Hamiltonians, not merely their eigenfrequencies.

With variable b the last torque term has a phase-dependent sign and I_k changes even though EVERY frozen frequency is unchanged. Same initial total energy and action distribution can then produce different mechanical trajectories. This falsifies the narrower claim that a frozen eigenfrequency branch alone determines reciprocal work and the rotation threshold, not RH or a general physics hypothesis. A phase-sensitive discriminating experiment must independently measure canonical impedance, mode quadratures, rotation and wave energy, not just frequencies. For example an effective wave circuit with tunable inductive/capacitive elements and rotor-dependent parameters might implement these equations; actual mechanical energy, losses, other modes, distributed propagation and transducer calibration need independent validation. Calibrate a, b, M before preparation. Compare matched constant impedance, power b=a² and smooth periodic b=exp(.3 sin(theta)+.2 cos(2theta)) while keeping the same a and frozen frequencies. Measure total energy and action variations and test launch velocities straddling vcrit. No assumed hyperbolic curvature, modular resonance or 1/4 edge in this model; not a substitute for native modular scattering.

## Local execution
36 main reciprocal trajectories (3 geometry families x 3 impedance laws x 2 speeds x 2 wave-phase preparations), six tighter tolerance replays. Four initially occupied modes k=1,2,3,4, I=(.23,.14,.09,.04), C=.94, M=2. Native a=1+.25 cos(theta), power a=(1+.25 cos(theta))^1.7, randomized positive cosine Fourier geometry with seed 861205, coefficients approximately [-.01964137,-.05776676,.07959049,.04300138]. Extrema for random profile found by grid plus local optimization, not certified global for arbitrary Fourier profiles; analytic threshold uses true global extrema. Two speeds .85 and 1.15 times estimated threshold; normalized run time 36, 1801 sampled points. No fit. The profiles, impedance laws, wave action distribution, time and speeds are investigator-selected model controls. All programmed assertions passed. Max relative energy drift 5.578667008009867e-10; matched max relative action discrepancy 2.8920643657670553e-9, conformal-clock complex trajectory residual 1.0910970768728006e-9; control max relative action excursions across cases range .06440189575392204 to 5.22786572153523. Max replay discrepancy in reported non-error readouts 3.706783346935083e-8. Matched threshold speeds .708048963, .943230271, .480732787 respectively. At 1.15 times threshold the native matched rotor advanced 22.115185 radians with strictly positive minimum speed .402094564 for both phases; native varying periodic impedance reversed within the run (min v=-.704264932 and -.75180848). Random geometry at 1.15 times threshold, power impedance, zero phase reverses (min v=-.49378134, displacement 5.62981114); random phase keeps positive sampled v (min .22071584, displacement 17.79112956). They share frozen frequencies and initial total energy, but not phase. No assertion that the latter rotates forever or that the former remains permanently trapped. All finite-time claims confined to sampled trajectories. Exact matched proof does not rely on discretization or adiabatic limit. Numerical phase readout uses independently integrated tau; no temporal Fourier analysis, continuum spatial convergence, lab, CI or independent audit performed. Fourier model retains only four modes; linear field equations justify invariant truncation for stated initial data, not generic physical nonlinear fields.

Result is conventional conformal oscillator physics with reciprocal mechanical feedback; no discovery priority, no arithmetic-specific mechanism. It rules out frozen frequencies alone as a diagnostic of reciprocal torque and gives a no-arithmetic countermodel to common metric dilation alone. No notification threshold met. Manager audit requested: check action derivative and separatrix, note that real-time sidebands are not excluded by clock-domain harmonic phases. Next: spatially varying impedance/metric introduces genuine intermode scattering (rather than common dilation); test whether a spatially local mechanically generated perturbation can populate previously empty modes while maintaining energy ledger and compare generic power/random geometries. Previous records, schedules and board untouched.

## Executed reproduction
Save as ps86.py; OPENBLAS_NUM_THREADS=1 python ps86.py.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(861205)
k=np.arange(1.,5.); I0=np.array([.23,.14,.09,.04]); C=k@I0; M=2.; eps=.25
coeff=rng.normal(size=4); coeff*=.20/np.abs(coeff).sum()
# positive periodic geometry, all maxima/minima known at 0/pi for native/power
# random Fourier geometry uses only cosines, locate global extrema on fine grid.
def profile(th,geom):
    if geom=='native':return 1+eps*np.cos(th),-eps*np.sin(th)
    if geom=='power':
        z=1+eps*np.cos(th);return z**1.7,-1.7*eps*np.sin(th)*z**.7
    n=np.arange(1.,5.);return 1+np.dot(coeff,np.cos(n*th)),-np.dot(coeff*n,np.sin(n*th))
def imp(th,a,ap,mode):
    if mode=='matched':return 1.,0.
    if mode=='power':return a**2,2*ap/a
    return np.exp(.3*np.sin(th)+.2*np.cos(2*th)),.3*np.cos(th)-.4*np.sin(2*th)
def extrem(geom):
    ts=np.linspace(0,2*np.pi,4097); aa=np.array([profile(t,geom)[0] for t in ts]);j=aa.argmin();l=aa.argmax()
    mn=minimize_scalar(lambda t:profile(t,geom)[0],bounds=(ts[j]-.01,ts[j]+.01),method='bounded');mx=minimize_scalar(lambda t:-profile(t,geom)[0],bounds=(ts[l]-.01,ts[l]+.01),method='bounded');return mx.x,-mx.fun,mn.fun

def run(geom,mode,ratio,phase,tol=2e-10,T=36.):
    th0,amax,amin=extrem(geom);a,ap=profile(th0,geom);b,bl=imp(th0,a,ap,mode)
    vcrit=np.sqrt(2*C*(1/amin-1/amax)/M);v0=ratio*vcrit
    q=np.sqrt(2*I0/(k*b))*np.cos(phase);p=np.sqrt(2*I0*k*b)*np.sin(phase)
    def rhs(t,y):
        th,v=y[:2];q=y[2:6];p=y[6:10];a,ap=profile(th,geom);b,bl=imp(th,a,ap,mode);ek=p*p/(2*a*b);ep=b*k*k*q*q/(2*a)
        return np.r_[v,(ap/a*sum(ek+ep)-bl*sum(ep-ek))/M,p/(a*b),-b*k*k*q/a,1/a]
    t=np.linspace(0,T,1801);sol=solve_ivp(rhs,(0,T),np.r_[th0,v0,q,p,0],t_eval=t,rtol=tol,atol=tol/100,max_step=.08,method='DOP853');assert sol.success
    th,v=sol.y[:2];q=sol.y[2:6];p=sol.y[6:10];tau=sol.y[10];aa=np.array([profile(x,geom) for x in th]);bb=np.array([imp(x,*z,mode) for x,z in zip(th,aa)])[:,0];a=aa[:,0];I=(p*p/bb+bb*k[:,None]**2*q*q)/(2*k[:,None]);H=.5*M*v*v+(k@I)/a
    err=max(abs(H-H[0]))/H[0];drift=np.max(abs(I-I0[:,None])/I0[:,None]);theta=th-th0
    phaseerr=0.
    if mode=='matched':
        Q=np.sqrt(k[:,None])*q;P=p/np.sqrt(k[:,None]);z=Q+1j*P;phaseerr=np.max(abs(z-z[:,0,None]*np.exp(-1j*k[:,None]*tau)))
        assert drift<1e-7 and phaseerr<1e-7
        if ratio>1:assert min(v)>0 and theta[-1]>2*np.pi
        else:assert max(theta)-min(theta)<2*np.pi and min(v)<0
    assert err<1e-7
    return np.array([err,drift,phaseerr,theta[-1],min(v),max(theta)-min(theta),vcrit,*(I[:,-1]/I0)])
rows=[]; cases=[]
for geom in ['native','power','random']:
 for mode in ['matched','power','random']:
  for ratio in [.85,1.15]:
   for j in range(2):
    phase=np.zeros(4) if j==0 else rng.uniform(-np.pi,np.pi,4)
    cases.append((geom,mode,ratio,phase));r=run(*cases[-1]);rows.append(r);print(geom,mode,ratio,j,np.round(r,9),flush=True)
R=np.array(rows);re=[]
for i in [0,3,5,10,20,31]:
 r=run(*cases[i],tol=2e-12);re.append(max(abs(r[3:]-R[i,3:])))
print('coeff',coeff,'C',C,'runs',len(R),'refinements',len(re),'max energy',R[:,0].max(),'matched max drift',max(r[1] for c,r in zip(cases,R) if c[1]=='matched'),'matched max phase',R[:,2].max(),'control drift range',min(r[1] for c,r in zip(cases,R) if c[1]!='matched'),max(r[1] for c,r in zip(cases,R) if c[1]!='matched'),'max refinement discrepancy',max(re));assert max(re)<1e-5
~~~
