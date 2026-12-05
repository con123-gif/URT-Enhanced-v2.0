# PS89 — autonomous pair amplification at a radiation band edge
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified classical three-wave lattice model and its linear asymptotics; P1/G1 OPEN. Manager audit requested; no user notification threshold met.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 83336a8b (19:15:02 UTC run 47556503608 at 14c4a8c, prior PASS not this result), SCATTERING.md 9a87e999, BOARD a3d5884a (M97). Project AGENTS absent (404). PS88 blob 832d1af6, commit e828a2af5da7900143fe7b3846ead23139038d3c explicitly requests localized deformation and propagating channels. Related recovered summaries: PS73 bound/continuum threshold time tail, PS76 negative-energy self-trapping, PS77-type Floquet/open-channel work with prescribed modulation, AS59/60/66 threshold conversion and boundary dependence, PCT48/55 reciprocal radiation, PSI31 and P-Z3 positive-energy binding near edge, PSI56 signed shared-field cancellation. These summaries are not independent replay certificates. This test instead uses an autonomous finite-action pump, an opposite-sign pair block, and measures the unstable complex eigenvalue's weak-coupling exponent with and without a contact node. PS86 already addressed board's adiabatic torque task; no duplicate rotor sweep. Full historical transcripts and exhaustive novelty search not recovered. Standard related physics: van Hove density of states, optomechanical parametric instability (https://arxiv.org/abs/1401.0958); no novelty claim. Separate lane-owned note only, no old project, gate, registry, board or protected workflow edit.

## Exact model and physical prediction
Use classical complex canonical amplitudes P (local pump/deformation), B (localized signal), A_j (radiating tight-binding chain on Z). Dimensional frequencies J>0, omega_c>2J, omega_b>0, omega_P=omega_b+omega_e, omega_e=omega_c+2J. The free chain dispersion omega(k)=omega_c+2J cos k, lattice spacing ell, group velocity -2J ell sin k. Localized real normalized spatial overlap f_j of finite support. Hamiltonian in laboratory variables:
H=omega_P |P|^2+omega_b |B|^2+omega_c sum |A_j|^2+2J Re sum conj(A_j) A_(j+1)+2g Re[conj(P) B sum f_j A_j].
Amplitudes have units sqrt(action), g units frequency/sqrt(action). Pump prepared with action A0; time units 1/J, amplitude units sqrt(A0); dimensionless g=g_lab sqrt(A0)/J. Frequencies and g can be measured independently by small-signal tests. This is an assumed rotating-wave Hamiltonian, not derived from Maxwell or fundamental geometry. No external periodic drive. Two exact conserved actions N1=|P|²+|B|², N2=|P|²+sum|A|², and H. Thus amplitudes remain bounded at finite initial actions despite linear exponential growth. Remove omega_b N1+omega_e N2, rotate amplitudes by their respective free reference frequencies (pump rotates at their sum). In dimensionless units J=1 the reduced Hamiltonian H_r=-sum_k w_k |A_k|²+2g Re[conj(P)B S], w_k=2(1-cos k), S=sum conj(F_k) A_k, F unitary Fourier transform of f. Equations i P'=g B S, i B'=g P conj(S), i A_k'=-w_k A_k+g P conj(B) F_k. The exact pump-only solution P=1, B=A=0 in this frame has no spontaneous classical excitation from mathematically exact zero seed.

Linearize about that solution, block (B,conj(A_k)). Seek exp(i d t) with nonreal d; one of the conjugate roots grows. Elimination gives
d+g² G(d)=0, G(d)=<f,(d+2-translation-translation*)^(-1)f>.
On the physical resolvent branch off [-4,0],
G(d)=sum_ij f_i f_j r^|i-j| / D, D=sqrt(d(d+4)), r=(2+d-D)/2=2/(2+d+D), with |r|<1 and D positive for d>0; the branch local to upper edge is D=sqrt(d)sqrt(4+d). This follows directly by solving the second-order lattice recurrence and the unit delta jump. Nonreal roots here are genuine square-summable eigenmodes of the indefinite linear block, not lower-sheet decay poles of a passive scatterer. Complex conjugate pair produces a growing mode at rate |Im d|; finite pump depletion ultimately limits growth. No resonance-gap claim and no relation to RH established.

For a contact with C=sum f_j nonzero, write z=sqrt(d) with Re z>0. G(z²)=C²/(2z)+O(1). Substitute z=g^(2/3)v into z³+g²[C²/2+O(z)]=0. At g=0 the root v=(C²/2)^(1/3) exp(i pi/3) is simple. Analytic implicit function in g^(2/3) yields a physical-branch root d=(C²/2)^(2/3) exp(2pi i/3) g^(4/3)+O(g²). Its conjugate grows; gamma ~ sqrt(3)/2 (C²/2)^(2/3) g^(4/3). This is not a fitted exponent.

For the normalized balanced neighboring contact f=(1,-1)/sqrt(2), G=(1-r)/D=1/2-z/4+O(z²). Substitute z=g u into u²+1/2-g u/4+O(g²)=0. Simple root u=i/sqrt(2)+g/8+O(g²), hence Re z>0 for small positive g and d=-g²/2+i g³/(4 sqrt(2))+O(g⁴). Growth gamma ~ g³/(4 sqrt(2)); exact bare-edge tuning, no retuning of reactive shift. The balanced node therefore suppresses but does not eliminate instability. The sign is essential: replacing the indefinite block by ordinary Hermitian positive-energy hopping produces no nonreal eigenvalue. Identical chain dispersion/threshold, identical overlap norm and pump action do not determine instability exponent. More generally for sum f=0, G(0)=-sum_ij f_i f_j |i-j|/2>0 for nonzero finite f (positive lattice inverse quadratic form), G(z²)=G(0)-(sum j f_j)^2 z/2+O(z²); the cubic exponent holds if the first moment is nonzero. No claim here for higher-order nodes, additional roots or all coupling values.

Physical discriminator: independently measure chain J, pump and signal frequencies, tune the bare sum to the upper band edge, use equal pump action and contact norm; compare point overlap to two neighboring equal-opposite overlaps, measuring the early small-signal growth and calibrated exterior action flux. Restore physical gamma=J gamma_dimensionless. Power-law and randomized profiles with nonzero C should recover the 4/3 exponent; balancing changes exponent even at identical bulk spectrum. Exact tuning and contact symmetry are conditions, not fundamental parameter predictions. An arbitrarily small nonzero C can ultimately restore the 4/3 asymptote at sufficiently weak g, so measure symmetry error. Zero seed control is classical only, not a quantum vacuum claim. This is conventional indefinite-mode band-edge physics, not an arithmetic generator.

## Local executed certificate
Python NumPy/SciPy; 20 continuum complex-root calculations, independently evaluated on 524288 momentum points (not an independent derivation); 8 finite-ring reciprocal trajectories with paired N=1024/2048 and tolerance refinements and one exact zero-seed trajectory. All final assertions passed. Dimensionless g=.02,.04,.08,.16,.32, J=1; seed for random overlap 891205. Normalized random f=[-.02783686,-.01152898,.44876391,-.16526632,.69938555,.53033012]. Power profile f_j proportional to (j+1)^(-2), j=0..5. Log-log slopes from first three g: point 1.33443191, power 1.31947134, random 1.31982482, balanced 3.00020258. At g=.02, rates .00296261, .00476953, .00494756, .00000141424008 respectively. Predicted leading-rate ratios at smallest g: 1.000285,.99552861,.99594970,1.00001875. Max independently summed grid relative pole residual 1.0297889414e-13.

At g=.32, refined finite-ring pole growth rates point .120780740, power .175524624, random .180277359, balanced .00581985378. Actual nonlinear fits .120780692,.175524561,.180277296,.00581984706; pump depletion deliberately very small (signal action ~1.628e-5 at t=6/gamma starting 1e-10). Max absolute H_r,N1,N2 error 3.23826573e-12. Each initial A prepared from the corresponding finite-ring growing eigenvector, not a localized packet with no initial tail; no claim of autonomous mode selection. The zero-seed trajectory remains exactly unchanged. Finite rings approximate the infinite-lattice complex poles (growth is localized with an evanescent/growing spatial tail); no asymptotic scattering/escape inference.

Real-space action flux measured across cuts just outside j=-12..12. For positive hopping J=1, bond flux J_(j->j+1)=-2 Im(conj(A_j) A_(j+1)); local continuity away from support gives exterior action derivative as signed sum at the two cuts. Refined exterior action increments point 1.38320971e-7, power 3.33484588e-8, random 1.11855240e-7, balanced 1.17705197e-5. Largest sampled flux-integral relative discrepancy 2.08370e-4 (trapezoid quadrature on 241 samples). The balanced profile has slower growth but a more extended eigenmode, so equal numbers of e-folds need not imply equal interior/exterior fraction; these are finite-time action fluxes, not energy flux or outgoing asymptotic scattering probabilities. An initial certificate without flux also passed; extended certificate passed, with harmless NumPy trapz deprecation warning. Both numerical integrator and grid size changed together in refinement, so independent separate error attribution unavailable.

Limitations: RWA model, chain geometry, bare-edge tuning, finite support, contact profiles and couplings investigator-selected. No native modular surface, logarithmic frequencies, hyperbolic spectral threshold, laboratory validation, nonlinear saturation, independent audit or CI for this note. The differing exponents decisively reject a *universal growth exponent from dispersion alone within this model*, not RH-as-physics generally. No user-facing notification. Manager: audit branch choice, expansion, canonical signs and flux continuity; compare AS66 and PS73 for nonduplication. Next concrete test: use independently calibrated nonzero contact imbalance and bare-edge detuning jointly to derive crossover of the two exponents and distinguish reactive shift from genuine symmetry protection; if generic, retire this mechanism as an arithmetic selector rather than repeatedly sweep parameters. No schedule changes.

## Reproduction (executed final)
~~~python
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
rng=np.random.default_rng(891205)
profiles={'point':np.array([1.]),'power':1/np.arange(1.,7.)**2,'random':rng.uniform(-.5,1,6),'balanced':np.array([1.,-1.])}
profiles={k:f/np.linalg.norm(f) for k,f in profiles.items()}

def green(d,f):
 D=np.sqrt(d*(4+d));r=2/(2+d+D)
 if len(f)==2 and abs(f.sum())<1e-12:return (d+D)/(2+d+D)/D
 j=np.arange(len(f));return np.sum(f[:,None]*f[None,:]*r**abs(j[:,None]-j[None,:]))/D

def pole(g,f):
 if abs(f.sum())<1e-12:
  guess=-g*g/2+1j*g**3/(4*np.sqrt(2))
 else:guess=(g*g*f.sum()**2/2)**(2/3)*np.exp(2j*np.pi/3)
 def fun(x):
  d=x[0]+1j*x[1];v=d+g*g*green(d,f);return [v.real,v.imag]
 s=root(fun,[guess.real,guess.imag],tol=1e-11);d=complex(*s.x)
 assert d.imag>0 and np.linalg.norm(fun(s.x))<1e-10
 return d

def grid(f,N):
 k=2*np.pi*np.arange(N)/N
 F=sum(v*np.exp(-1j*k*j) for j,v in enumerate(f))/np.sqrt(N)
 return 2*(1-np.cos(k)),F

gs=np.array([.02,.04,.08,.16,.32]);rows={};errs=[]
for name,f in profiles.items():
 ds=np.array([pole(g,f) for g in gs]);rows[name]=ds
 pred=gs**3/(4*np.sqrt(2)) if name=='balanced' else np.sqrt(3)/2*(gs*gs*f.sum()**2/2)**(2/3)
 slope=np.polyfit(np.log(gs[:3]),np.log(ds[:3].imag),1)[0]
 print(name,'f',f,'roots',ds,'rate ratios',ds.imag/pred,'slope',slope,flush=True)
 assert abs(slope-(3 if name=='balanced' else 4/3))<.07
 assert abs(ds[0].imag/pred[0]-1)<.05
 for g,d in zip(gs,ds):
  w,F=grid(f,2**19);e=abs(d+g*g*np.sum(abs(F)**2/(d+w)))/abs(d);errs.append(e);assert e<1e-5
print('max independent grid relative residual',max(errs),flush=True)

def trajectory(name,g,N,tol,seed=1e-5):
 f=profiles[name];w,F=grid(f,N);d=pole(g,f).conjugate()
 def fn(x):
  z=complex(*x);v=z+g*g*np.sum(abs(F)**2/(z+w));return [v.real,v.imag]
 s=root(fn,[d.real,d.imag],tol=1e-11);dN=complex(*s.x);assert np.linalg.norm(fn(s.x))<1e-10
 rate=-dN.imag;assert abs(rate/(-d.imag)-1)<.01
 b=complex(seed);a=np.conj(g*np.conj(F)*b/(dN+w));p=1+0j
 def rhs(t,y):
  P,B=y[:2];A=y[2:];S=np.vdot(F,A)
  return -1j*np.r_[g*B*S,g*P*S.conjugate(),-w*A+g*P*B.conjugate()*F]
 T=6/rate;ts=np.linspace(0,T,241)
 sol=solve_ivp(rhs,(0,T),np.r_[p,b,a],t_eval=ts,rtol=tol,atol=tol/1000,method='DOP853');assert sol.success
 P,B=sol.y[:2];A=sol.y[2:];S=F.conj()@A
 H=-w@abs(A)**2+2*g*np.real(P.conj()*B*S)
 n1=abs(P)**2+abs(B)**2;n2=abs(P)**2+np.sum(abs(A)**2,axis=0)
 error=max(np.max(abs(v-v[0])) for v in [H,n1,n2]);assert error<1e-8
 obs=0 if seed==0 else np.polyfit(ts,np.log(abs(B)),1)[0]
 assert (obs==0 if seed==0 else abs(obs/rate-1)<.002)
 site=np.fft.ifft(A,axis=0)*np.sqrt(N);R=12
 exterior=np.sum(abs(site[R+1:N-R])**2,axis=0)
 flux=-2*np.imag(site[R].conj()*site[R+1])+2*np.imag(site[N-R-1].conj()*site[N-R])
 transfer=np.trapz(flux,ts);change=exterior[-1]-exterior[0]
 fluxerr=abs(transfer-change)/max(abs(change),1e-30)
 if seed:assert change>0 and fluxerr<.001
 else:assert transfer==change==0
 out=np.array([rate,obs,abs(B[-1])**2,np.sum(abs(A[:,-1])**2),error,change,transfer,fluxerr]);print('trajectory',name,g,N,tol,seed,out,flush=True);return out
for name in profiles:
 a=trajectory(name,.32,1024,1e-9);b=trajectory(name,.32,2048,1e-11)
 assert max(abs(a[:4]-b[:4]))<1e-6
trajectory('balanced',.32,1024,1e-9,0)
~~~
