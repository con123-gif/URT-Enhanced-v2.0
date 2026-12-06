# SC118 — 2026-12-06 — reciprocal broadband phase port: spatial phase blindness, internal phase sensitivity

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact finite model and local numerical certificate; P1/G1 OPEN. Spiral Computation manager handoff. No user notification warranted.

Preflight: root AGENTS read, project AGENTS absent (404); state, log, continuity, protocol inspected; board M118 tail retains autonomous multiple-branch broadband mixing. SC117 exact commit 437c6d89227d7fdd20aae7569fd08ddd8e04bc59 verified file path and diff opening; prior SC116 common-dispersion onsite flux was reported in conversation. Board headings consulted for M47 variable inertia, M59 delayed mediation, M90 competing parametric channels, M93 geometric detuning, M111 band contact, M114 signed interaction storage, M115 detector vs averaged power and M118 parity gate. Not exhaustive full-text or historical transcript recovery. Cathedral CI summary 16:54:05Z, f5c2808, run 47673254742 PASS predates this experiment and is unrelated. No old files, registry, gates, workflows or schedules changed.

## Model and exact discriminator

Autonomous spatially uniform dynamic geometry q with momentum p, and N independent spatial Fourier channels, each with two complex first-order wave amplitudes z_k (dimensionless classical coupled-mode description). H=p²/2+q²/2+sum_k z_k†[(2+(k/N)²)I + d_k sigma_z + g q sigma_x] z_k, d_k=.25+.5(k/N)², g=.3. These are assumed nondimensional material coefficients, not arithmetic or fitted values. Time unit inverse reference angular frequency; normalize Hamiltonian by reference action times that frequency, rescale mechanical coordinate/momentum to canonical dimensionless variables. The reciprocal equations are q'=p, p'=-q-g sum Sx, i z_k'=(omega_k I+d_k sigma_z+g q sigma_x)z_k, Sx=2Re(conj(z1)z2), Sy=2Im(conj(z1)z2), Sz=|z1|²-|z2|². Energy and each A_k=z_k†z_k are conserved (Hamilton equations and Hermitian mode blocks). Completing the mechanical square bounds q,p for finite A=sum A_k because |sum Sx|<=A and |sum d_k Sz|<=max|d| A. Smooth finite dynamics global.

1. Independent mode common phases z_k->exp(i theta_k)z_k form an exact U(1)^N symmetry, even with nonlinear feedback of q. Starting at same q,p with any phase-scrambled or golden common phases yields identical q,p and branch populations at all times by uniqueness. Initial zero spatial channels remain zero; a dynamical uniform internal anisotropy cannot populate new spatial wavevectors by itself. This does not exclude temporal combination frequencies, nor models with local nonuniform geometry.

2. At q=p=0, two conjugate internal preparations z_k and conj(z_k) have identical H, A_k, branch powers and q''=-g sum Sx. But Sx'=-2d_k Sy, so q'''=2g sum d_k Sy reverses. For the two preparations q_plus-q_minus=(2g sum d_k Sy)t³/3+O(t^5). The odd remainder follows from exact time reversal (real symmetric Hamiltonian, p changes sign), q_minus(t)=q_plus(-t). No violation of time reversal, no secular direction claim. A receiver can distinguish relative branch coherence at fixed initial energies, powers and force, not common spatial phases. Experimentally prepare two polarization/branch channels of an oscillator array with a uniform compliant coordinate, measure calibrated g,d_k and initial Stokes parameters, reverse internal phases while holding powers and initial force fixed; measure the cubic displacement difference and invariance to common mode phase scrambling. Material nonuniformity, loss, noise, finite bandwidth and branch phase calibration matter. No lab evidence.

## Executed certificate

Container Python/NumPy Strang splitting (exact z rotation about z, q drift, exact x rotation and mechanical kick at fixed q, reverse drift/rotation). Common omega phase omitted in integration by exact mode-wise rotating frame; energy still includes its constant term. N=16,32,64; normalized flat, inverse-index power, seeded random actions; golden, nongolden sqrt(2), random common phases and conjugate relative phase. 72 integrations to T=12 (dt=.01,.005) and 18 short integrations to .02 (dt=.00025). All assertions passed first execution. Maximum relative total energy error 7.711344682852742e-7; maximum individual action drift 9.481304630298837e-14; maximum trajectory refinement discrepancy 1.1626253078336757e-5; common-phase blindness discrepancy 4.551914400963142e-15; relative cubic prediction error 4.743712218346907e-5 (includes finite time and discretization). Across nine action preparations, maximum displacement contrast of conjugate pair ranged .7449147205935694 to .8207316965143063. Predicted/measured cubic jerk and maximal displacement contrast:
N16 flat .2196624029668484 .21967055023979615 .7772394380000498
N16 power .16870561007819476 .16871325378136698 .800262405702203
N16 random .20270968388900681 .20271780548823767 .785777743365405
N32 flat .21947643307020961 .21948465469994416 .7792437900498237
N32 power .161910207107452 .16191773128243858 .8118641004783874
N32 random .21811503934562354 .2181233233711737 .8205726579723122
N64 flat .21700041293892433 .21700865304681224 .7845497547662481
N64 power .15657298405245465 .15658041142422977 .8207316965143063
N64 random .22157862121008753 .22158681456761997 .7449147205935694

Reproduction (executed as sc118.py):
~~~python
import numpy as np
G=.3

def setup(N,kind):
 k=np.arange(1,N+1); delta=.25+.5*(k/N)**2
 a={'flat':np.ones(N),'power':1/k,'random':np.random.default_rng(118+N).uniform(.2,1.8,N)}[kind];a=a/a.sum()
 theta=2*np.pi*k/((1+np.sqrt(5))/2)**2
 return k,delta,a,theta

def run(N,kind,case,dt,T):
 k,d,a,theta=setup(N,kind); phase={'golden':theta,'nongolden':2*np.pi*k/np.sqrt(2),'random':np.random.default_rng(310+N).uniform(0,2*np.pi,N)}
 # Case common phases only, or conjugation of internal relative phase
 common=phase.get(case,theta); rel=np.pi/3+.2*np.cos(k)
 if case=='conjugate':rel=-rel
 z=np.stack([np.sqrt(a/2)*np.exp(1j*common),np.sqrt(a/2)*np.exp(1j*(common+rel))]); q=p=0.
 def spin(z):
  c=2*z[0].conj()*z[1];return c.real,c.imag,abs(z[0])**2-abs(z[1])**2
 def energy():
  x,y,zz=spin(z);return p*p/2+q*q/2+np.sum((2+k*k/N**2)*np.sum(abs(z)**2,axis=0)+d*zz+G*q*x)
 H=energy(); x,y,_=spin(z); force=-G*x.sum(); jerk=2*G*np.dot(d,y); err=action=0.; trace=[];r=np.exp(-1j*d*dt/2)
 for j in range(round(T/dt)):
  z[0]*=r;z[1]*=r.conj();q+=dt*p/2
  x,_,_=spin(z);p-=dt*(q+G*x.sum());c=np.cos(G*q*dt);s=-1j*np.sin(G*q*dt);z=np.stack([c*z[0]+s*z[1],s*z[0]+c*z[1]])
  q+=dt*p/2;z[0]*=r;z[1]*=r.conj()
  err=max(err,abs(energy()-H)/H);action=max(action,np.max(abs(np.sum(abs(z)**2,axis=0)-a)))
  if (j+1)%round(.02/dt)==0:trace.append([q,p,np.sum(abs(z[1])**2)])
 return np.array(trace),err,action,H,force,jerk

def cert():
 err=act=ref=blind=jerkerr=0.; contrasts=[]
 for N in [16,32,64]:
  for kind in ['flat','power','random']:
   out={}
   for case in ['golden','nongolden','random','conjugate']:
    a=run(N,kind,case,.01,12);b=run(N,kind,case,.005,12);out[case]=b
    err=max(err,a[1],b[1]);act=max(act,a[2],b[2]);ref=max(ref,np.max(abs(a[0]-b[0])))
   a=out['golden'];b=out['conjugate'];assert abs(a[3]-b[3])<1e-13 and abs(a[4]-b[4])<1e-13 and abs(a[5]+b[5])<1e-13
   for case in ['nongolden','random']:blind=max(blind,np.max(abs(a[0]-out[case][0])))
   # difference cancels common quadratic response; expected q_plus-q_minus=jerk_plus*t^3/3
   c=run(N,kind,'golden',.00025,.02);e=run(N,kind,'conjugate',.00025,.02);measured=(c[0][-1,0]-e[0][-1,0])*3/.02**3
   je=abs(measured/a[5]-1);jerkerr=max(jerkerr,je);contrasts.append(np.max(abs(a[0][:,0]-b[0][:,0])))
   print(N,kind,'jerk',a[5],measured,'max q contrast',contrasts[-1])
 print('MAX',err,act,ref,blind,jerkerr,'contrasts',min(contrasts),max(contrasts))
 assert err<1e-4 and act<1e-12 and ref<1e-4 and blind<1e-11 and jerkerr<.002 and min(contrasts)>.01
cert()
~~~

Limitations: assumed spatially uniform geometry and diagonal momentum channels; investigator-selected coefficients, phases, seeds, window, tolerances and initial conditions; no independent integrator or lab validation, no temporal FFT or prime-spectrum claim; incomplete prior transcript and full archive recovery. Random common-phase controls are exactly symmetry-related, not independent dynamical ensembles. No fundamental RH-specific discovery, only a scope-limited exclusion of spatial mode creation and physical phase discriminator. Manager audit pending.

RESUME HERE: ask whether *spatially local* dynamic anisotropy with reciprocal propagation breaks the per-k actions, and derive the first newly accessible wavevector and its energy cost without encoding logarithmic frequencies. Avoid duplicating prior SC110 nonlinear phase closure or SC114 static disorder. No universal arithmetic conclusion.
