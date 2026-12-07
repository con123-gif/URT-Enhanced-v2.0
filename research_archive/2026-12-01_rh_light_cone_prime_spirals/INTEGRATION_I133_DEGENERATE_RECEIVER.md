# I133 — receiver work in symmetry-degenerate coupled resonator copies (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analysis, pending manager audit; P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD ec422494 (M134 accepts I132), manuscript b20348f2, obligations a21089c9, I132 8b773833. Native CI summary fa618140 PASS for c9e81e9, unrelated to this experiment. Prior I131/I132 phase locking and variable trimer ratios; M134 distinguishes spatial and temporal spectra. M134 assigns integration receiver projection, Zero Exclusion native degeneracy/stability. Directory listing returned empty content; no complete historical or auxiliary retrieval, no direct specialist dispatch. No novelty priority claim. No prime, zeta or URT inputs.

## Receiver prediction, exact in conservative linear coupled-mode model

Three identical equilateral triangular resonator arrays with internal matrix R=wI-J(ones-I), J>0, inter-array matching-site reciprocal couplings g,h>0 along a three-array open chain C=[[0,g,0],[g,0,h],[0,h,0]]. Canonical equation i db/dtau=H b, H=I_3 tensor R+C tensor I_3; tau=E0*t/S, E0 energy and S action. N=||b||²=1 and energy E0 b*H b conserved. Choose w>2J+sqrt(g²+h²) for positive H. Matching links correspond to ideal symmetric geometry, not derived from a fundamental field theory. Restrict to the two-dimensional zero-sum polarization subspace of each triangle, where R acts as e=w+J. This restriction is an exactly invariant prepared subspace; no claim of autonomous polarization selection or robustness to disorder. The calculation concerns receiver readout, not a classification of native degeneracy.

Initial array vectors (a,0,b), both a,b in zero-sum subspace and ||a||²+||b||²=1. Let O=sqrt(g²+h²). Since C³=O² C, exp(-i C tau)=I-i sin(O tau) C/O+(cos(O tau)-1) C²/O². In receiver array 3, removing the common phase exp(-i e tau), the field is r=A a+B b, A=gh(cos(O tau)-1)/O², B=(g²+h² cos(O tau))/O². The physical bare receiver energy is E0 e [A²||a||²+B²||b||²+2AB Re(a*b)]. Its power is E0²/S times 2e Re(r* r'), equivalently direct inter-array power 2h Im(b3* R b2). This latter measurement can use calibrated coupling, amplitude and phase; it is not a load extracting energy and does not include interaction energy in the bare subsystem. Both the energy and signed power depend on preparation coherence, not simply the multiplicity of the spectral doublet.

For b=0 and ||a||=1, dimensionless power is e (gh/O²)² O [2 sin(O tau)-sin(2O tau)]. Both frequencies occur and Fourier amplitude ratio is exactly 2:1 for every g,h>0. Physical frequencies O E0/S and 2O E0/S move with links. This is an ordinary harmonic identity from a three-path transfer amplitude squared, not a nonharmonic universal ratio, not a prime-log hierarchy. For equal g=h, b=a with ||a||²=1/2 gives receiver energy e cos²(O tau)/2 and nonzero power, whereas b=-a gives constant e/2 and identically zero power. Orthogonal polarization and quadrature relative phase have the same total bare-energy trace for equal endpoint norms because Re(a*b)=0; a phase-sensitive spatial readout would distinguish them. The opposite state is dark because C(a,0,-a)=0, not because the triangle's twofold degeneracy forbids exchange. Doubling links doubles power RMS at fixed prepared occupation, leaving the dark condition unchanged. No arithmetic constant sets the exchange clock.

Falsifiable bench test: three identical coupled equilateral resonator arrays in a regime described by calibrated conservative complex envelopes; independently measure internal splitting, nearest-copy couplings and action normalization, prepare source-only and coherent equal endpoint inputs with relative sign reversal. Measure receiver modal energy and cross-link phase/amplitude, compare two power lines and calibrated frequency scale, repeat at equal links, inverse-square weaker second link, random second link, and doubled links. Orthogonal and quadrature preparations test the Re overlap observable. Coupling geometry, finite dissipation, readout loading, mode leakage, nonlinearities, and imperfect phase prep can invalidate ideal predictions. No universal laboratory observation, no autonomous equilibration.

## Executed local certificate

Python NumPy/SciPy, /tmp/i133.py, exit 0, DOP853 full 9 complex amplitudes, 20 integrations (four coupling profiles x five preparations), 4096 samples across 8 analytic slow periods (last endpoint omitted). Seed 133 gives random h=.4408059692298029. w=3,J=.4; g,h=(.3,.3),(.3,.075),(.3,.4408059692298029),(.6,.6). Source power line amplitude ratios 2.0000000008112515,2.000000000775226,2.0000000009902683,2.0000000005733773. Source peak energies 3.3999999997733252,.7529411764081293,2.942336768019604,3.3999999999202113. Equal .3 links parallel vs opposite RMS power .5099999997537132 vs 2.1924774229977552e-15; equal .6 links 1.0199999997453002 vs 5.587479560784215e-15. Maximum sampled H drift 9.274393253377866e-9; N drift 2.7277630154642907e-9; energy prediction error 1.0558967034057787e-8; cross-link power prediction error 7.567737519975637e-9; max line ratio error 9.902683117957167e-10. All assertions passed. Chosen parameters, prepared invariant subspace and phase, frequency-aligned window determined from analytic model, one random link, shared solver/tolerance, no independent numerical/lab replay, no sensor loading or material calibration. The cross-link power uses the same Hamiltonian as the state evolution and is not independent empirical validation.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(133)
w,J=3.,.4
R=w*np.eye(3)-J*(np.ones((3,3))-np.eye(3)); e=w+J
u=np.array([1,-1,0])/np.sqrt(2); v=np.array([1,1,-2])/np.sqrt(6)
mxH=mxN=mxP=mxE=mxratio=0.; count=0
for g,h in [(0.3,0.3),(.3,.3/4),(.3,float(rng.uniform(.08,.45))),(.6,.6)]:
 O=np.hypot(g,h); C=np.array([[0,g,0],[g,0,h],[0,h,0]])
 H=np.kron(np.eye(3),R)+np.kron(C,np.eye(3)); assert np.linalg.eigvalsh(H)[0]>0
 t=np.arange(4096)*2*np.pi*8/O/4096; theta=O*t; A=g*h/O**2*(np.cos(theta)-1); B=(g*g+h*h*np.cos(theta))/O**2
 Ap=-g*h/O*np.sin(theta); Bp=-h*h/O*np.sin(theta)
 for name,a,b in [('source',u,np.zeros(3)),('parallel',u/np.sqrt(2),u/np.sqrt(2)),('opposite',u/np.sqrt(2),-u/np.sqrt(2)),('orthogonal',u/np.sqrt(2),v/np.sqrt(2)),('quadrature',u/np.sqrt(2),1j*u/np.sqrt(2))]:
  y0=np.r_[a,np.zeros(3),b].astype(complex)
  s=solve_ivp(lambda t,y:-1j*H@y,(0,t[-1]),y0,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853'); assert s.success; count+=1
  y=s.y; rec=y[6:]; mid=y[3:6]; E=np.real(np.sum(rec.conj()*(R@rec),axis=0)); P=2*h*np.imag(np.sum(rec.conj()*(R@mid),axis=0))
  pred=A*a[:,None]+B*b[:,None]; dp=Ap*a[:,None]+Bp*b[:,None]; Ep=e*np.sum(abs(pred)**2,axis=0); Pp=2*e*np.real(np.sum(pred.conj()*dp,axis=0))
  de=max(abs(E-Ep)); dP=max(abs(P-Pp)); dn=max(abs(np.sum(abs(y)**2,axis=0)-1)); dH=max(abs(np.real(np.sum(y.conj()*(H@y),axis=0))-np.real(y0.conj()@H@y0))); mxE=max(mxE,de);mxP=max(mxP,dP);mxN=max(mxN,dn);mxH=max(mxH,dH)
  assert max(de,dP,dn,dH)<2e-7
  if name=='source':
   F=abs(np.fft.rfft(P))/len(t); ratio=F[8]/F[16];mxratio=max(mxratio,abs(ratio-2));assert abs(ratio-2)<1e-6
   print('source',g,h,'Omega',O,'power line ratio',ratio,'peak energy',max(E))
  if g==h and name in ('parallel','opposite'):
   print(name,g,'receiver range',np.ptp(E),'power rms',np.sqrt(np.mean(P**2)))
   if name=='opposite':assert np.ptp(E)<2e-7 and max(abs(P))<2e-7
  if name in ('orthogonal','quadrature'): assert max(abs(P-Pp))<2e-7
print('summary',count,mxH,mxN,mxE,mxP,mxratio,'all assertions passed')
~~~

RESUME HERE: manager audit receiver-power sign, coherence overlap, harmonic amplitude vs frequency, positive-H units, and no independent replay. I107 pending. Exact selection of bright/dark receiver trace by preparation, not an endogenous arithmetic spectrum. Next if assigned: assess whether a physical loaded receiver with separately modeled reciprocal back-action preserves the observed cancellation, without claiming intrinsic degeneracy/stability or duplicating Zero Exclusion. No broad decisive falsification or fundamental discovery. Previous project and gates untouched.
