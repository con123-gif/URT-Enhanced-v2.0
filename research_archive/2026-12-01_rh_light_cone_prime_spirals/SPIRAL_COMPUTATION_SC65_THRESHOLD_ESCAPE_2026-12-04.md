# SC65 — Impulse loading, band-edge escape and loss of trapped spectral weight

2026-12-04. Spiral Computation / manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear-model formulas, numerical checks local only. P1/G1 open. No routine notification.

Preflight: root AGENTS a45bff80, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cfd (relevant sections), BOARD e2cadbe7 (M62 tail), SC64 c54ccd4e / commit 6508f401005498f121308828e8d0d9ceca48f159, SCATTERING 9a87e999 and SPIRAL_INTERACTIONS 63cdcb79 tails. M62 concerns constitutive wave speed, not side-resonator spectral density. SC64 prepared localized above-band modes; here use initially localized side velocity, not an eigenstate. Full earlier conversation and all auxiliary reports not exhaustively recovered. No old gates, board, workflows, registry or schedules modified. No CI execution claimed. Known threshold decay and gap-controlled crossover in analogous discrete-continuum quantum models: Garmon et al., https://arxiv.org/abs/1204.6141 (abstract); no literature novelty claim.

## Derivation and physical discriminator

Same autonomous linear acoustic chain as SC64, unit chain masses/springs, positive side mass m, spring K, no nonlinear hardening in this calculation. Mass-normalized coordinate q_s=sqrt(m)v. Physical time unit sqrt(M_chain/k_chain); K and m ratios of spring constants and masses. Initial displacement zero, q_s'=1, other velocities zero. Total energy 1/2 in dimensionless units. Let D be the positive dynamical matrix; q''=-Dq. The side velocity autocorrelation is C(t)=<s|cos(sqrt(D)t)|s>. This observable is signed amplitude, NOT escaped energy or a zeta mode.

For z outside [0,4], the bare chain onsite resolvent g(z)=<0|(z-D_chain)^(-1)|0>=1/sqrt(z(z-4)), branch g~1/z at infinity. Rank-one spring attachment changes the chain onsite element to g/(1-Kg). Schur complement yields G_s(z)=(1-Kg)/(z-K/m-zKg). At lambda in (0,4), g(lambda+i0)=-i/d with d=sqrt(lambda(4-lambda)). Taking -Im G_s/pi and changing variable lambda=w² gives the positive frequency density
  rho(w)=2w K²/[pi m d ((w²-K/m)²+(w² K/d)²)], d=w sqrt(4-w²).
A single above-band eigenfrequency w_b is the unique SC64 root K=m w_b²/(1+m w_b/sqrt(w_b²-4)); no below-zero spectrum by positivity. No square-summable state inside or at the band endpoints: homogeneous tail is oscillatory or polynomial, so must vanish, then the side coupling forces zero. The explicit resolvent has only this pole and the absolutely continuous band (endpoint behavior integrable; no endpoint atoms by zG at endpoint). With r=-exp(-2 arcosh(w_b/2)), B=1+m w_b/sqrt(w_b²-4), the bound state relative site displacements are u_j=(1-B)v r^|j|. Hence
  Z=m/[m+(1-B)²(1+r²)/(1-r²)]
is the squared side projection, and also the EXACT fraction of initial impulse energy in the localized eigenmode. Continuum energy fraction is 1-Z; this does not quantify energy within a finite aperture at finite time. By the spectral theorem:
  C(t)=Z cos(w_b t)+int_0^2 rho(w)cos(wt)dw,
  Z+int rho=1, Z w_b²+int w²rho=K/m.
These sum rules are independent checks.

For fixed m,K>0, rho(0)=m/pi with a smooth even expansion near zero. At the upper edge x=2-w down to zero, rho(2-x)=sqrt(x)/(pi m)(1+O_{m,K}(x)). The even lower endpoint has no leading cosine boundary term (odd derivatives vanish); splitting with a smooth cutoff and endpoint Fourier asymptotics gives
  C(t)-Z cos(w_b t) ~ in the additive sense Gamma(3/2)/(pi m) t^(-3/2) cos(2t-3pi/4)+o(t^(-3/2)).
The complex baseband diagnostic formed by a smooth upper-edge window has asymptotic Gamma(3/2)/(pi m) exp(-3pi i/4)t^(-3/2), without oscillatory zeros. The receiver phase is ordinary physical time and its envelope a power law; writing t^-3/2 as exp(-3 log(t)/2) does not generate a discrete logarithmic spectrum. Do not infer an energy escape exponent by squaring a local velocity alone.

Nonuniform weak-spring limit: with fixed m and x>0 set w=2-K²x/16. Direct substitution gives rho(w)/K -> sqrt(x)/(4pi m(1+x)). This shape crosses from rising sqrt(x) to falling 1/sqrt(x), with scale K²/16; by SC64 this equals the leading bound-state gap w_b-2. In the weak-coupling edge scaling an intermediate near-zone amplitude exponent -1/2 is plausible, but not asserted as a uniform time-domain theorem or measured from the full signal here. The far-zone exponent -3/2 is exact for fixed K. The independent bound-mode weight asymptotic is Z~K³/(32m): since delta=w_b-2~K²/16, B~m/sqrt(delta) and (1+r²)/(1-r²)~1/(2sqrt(delta)), substitution gives Z~2 delta^(3/2)/m. Thus the mode becomes spatially longer and its capture fraction simultaneously vanishes, not an automatically efficient tunnel. A very weak spring also produces low-frequency response; upper-edge filtered diagnostic must not be confused with that response. Limits K->0 and long t do not commute.

Lab discriminator: measure chain dispersion, side mass and stiffness separately, kick only the side mass and record side velocity and remote energy flux. Subtract the independently measured bound mode, compare upper-edge tail and impulse projection with above no-fit predictions, vary K and m, compare golden/non-golden controls and uncorrelated receiver phases. Band-edge continuum physics gives smooth parameter-dependent weights, no arithmetic hierarchy or prime frequencies; no claim to exclude other mechanisms.

## Actual local execution

Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Six parameter preparations, 12 finite Hamiltonian modal evolutions (reflection-even sector, fixed wall at +/-N+1, N=640,1280, times 0..512) compared with independently integrated infinite resolvent. Modal energy computed from exact cosine/sine evolution, so its conservation check is largely algebraic, NOT independent time stepping. Max absolute velocity difference 5.671e-11; max relative energy discrepancy 1.333e-15; all mass and second-moment sum rules, bound frequency and weight checks succeeded. Separate long-time quadratures, not finite-chain trajectories, t=4096..32768. Golden/non-golden final octave amplitude exponents -1.4999673/-1.4999697; weak K=.08 exponent -1.4524751 (still crossing over), strong K=1 exponent -1.5000032. Golden Z=.002841548896, non-golden Z=.003707017516, weak Z=.00001024741300, strong Z=.02227601140; random masses 1.047391485,1.518222178 gave Z=.004988940057,.003074775246. No special golden advantage. The four weak-edge shape checks max relative discrepancies .1148862,.0418699,.0174039,.0078531 at K=.2,.1,.05,.025. Three generic power control slopes -.49999999,-1.49999653,-2.50008676. Initial execution failed the alpha=1.5 power-law control (slope -2.773655) because finite-time receiver window contamination was suspected; replaced original C2 quintic window with C5 degree-11 window, retaining same bandwidth, times and tolerance. Final run all assertions succeeded. Random-phase finite-grid receiver RMS (128 seeded independent phase realizations, not physical impulses) 2.243808e-5,2.293551e-5,2.316685e-5,2.263014e-5 vs exact ensemble RMS 2.307397e-5 at times 256,512,1024,2048; coherent magnitudes 3.916578e-5,1.465295e-5,5.280745e-6,1.876584e-6. This is a finite-bin control and changes with bin width, not a physical noise floor. No fitted parameters or arithmetic inputs. Investigator selected masses, springs, observation windows and random seed. Finite numerical comparisons not rigorous error bounds.

Exact final executed source:
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import gamma
from math import pi

def rho(w,m,K):
 if w<=0:return m/pi
 if w>=2:return 0.
 d=w*np.sqrt(4-w*w)
 return 2*w*K*K/(pi*m*d*((w*w-K/m)**2+(w*w*K/d)**2))
def bound(m,K):
 w=brentq(lambda w:m*w*w/(1+m*w/np.sqrt(w*w-4))-K,2+1e-14,20,xtol=1e-14)
 r=-np.exp(-2*np.arccosh(w/2)); B=1+m*w/np.sqrt(w*w-4)
 weight=m/(m+(1-B)**2*(1+r*r)/(1-r*r))
 return w,weight

def q(fun,t,typ):
 return quad(fun,0,2,weight=typ,wvar=t,epsabs=2e-11,limit=350)[0]
def finite(m,K,N,t):
 # mass-normalized reflection-even sector, fixed wall outside +/-N
 a=np.r_[K/m,2+K,np.full(N,2.)]; b=np.r_[-K/np.sqrt(m),-np.sqrt(2.),np.full(N-1,-1.)]
 l,V=eigh_tridiagonal(a,b); w=np.sqrt(l); W=V[0]**2
 C=np.cos(t[:,None]*w)@W
 # initial unit mass-normalized side velocity, exact modal motion
 z=V[0]; E=.5*np.sum(z*z*(np.cos(t[:,None]*w)**2+np.sin(t[:,None]*w)**2),axis=1)
 return C,w[-1],W[-1],max(abs(2*E-1))
def filt(x):
 # smooth edge window =1 on [0,.1], zero on [.2,2]
 if x<=.1:return 1.
 if x>=.2:return 0.
 y=(x-.1)/.1; return 1-462*y**6+1980*y**7-3465*y**8+3080*y**9-1386*y**10+252*y**11

def edge(m,K,t):
 f=lambda x:rho(2-x,m,K)*filt(x)
 # rotate upper endpoint to baseband; complex analytic diagnostic, not raw velocity
 return q(f,t,'cos')-1j*q(f,t,'sin')
phi=(1+np.sqrt(5))/2; rng=np.random.default_rng(65)
models=[('gold',phi,.5),('non',1.31,.5),('weak',phi,.08),('strong',phi,1.),('random0',rng.uniform(1,2),.5),('random1',rng.uniform(1,2),.5)]
maxerr=maxenergy=0
for name,m,K in models:
 w,Z=bound(m,K); integ=quad(lambda x:rho(x,m,K),0,2,epsabs=1e-10,limit=300)[0]
 mom=quad(lambda x:x*x*rho(x,m,K),0,2,epsabs=1e-10,limit=300)[0]+Z*w*w
 assert abs(integ+Z-1)<2e-8 and abs(mom-K/m)<2e-8
 t=np.array([0.,1.,4.,16.,64.,128.,256.,512.]); C=np.array([q(lambda x:rho(x,m,K),s,'cos')+Z*np.cos(w*s) for s in t]);
 a=finite(m,K,640,t); b=finite(m,K,1280,t); e=max(abs(a[0]-C).max(),abs(b[0]-C).max()); maxerr=max(maxerr,e); maxenergy=max(maxenergy,a[3],b[3]); assert e<1e-7 and abs(b[1]-w)<1e-9 and abs(b[2]-Z)<1e-8
 print(name,'m,K',m,K,'w,Z',w,Z,'mass',integ+Z,'moment',mom,'velocity err',e,'energy err',b[3],flush=True)
 # asymptotic edge: complex envelope eliminates zeros in real signal
 ts=np.array([4096.,8192.,16384.,32768.]); es=np.array([edge(m,K,s) for s in ts]); ratio=es*ts**1.5/(gamma(1.5)/(pi*m)*np.exp(-3j*pi/4)); print('edge ratios',ratio,'last exponent',np.log(abs(es[-1]/es[-2]))/np.log(2),flush=True)
 if K>=.5:assert abs(ratio[-1]-1)<.02
# weak stiffness edge scaling, pointwise shape with no fit
for K in [.2,.1,.05,.025]:
 x=np.array([.1,.5,1.,2.,10.]); obs=np.array([rho(2-K*K*y/16,phi,K) for y in x]); pred=K*np.sqrt(x)/(4*pi*phi*(1+x)); print('scale K',K,'max relative',max(abs(obs/pred-1)),flush=True)
 if K==.025:assert max(abs(obs/pred-1))<.02
# Generic power law controls, edge-only same smooth receiver
for alpha in [-.5,.5,1.5]:
 t=np.array([512.,1024.,2048.]); vals=[]
 # use x=y^2 to regularize alpha=-.5, ordinary quadrature with finite smooth cutoff
 for s in t:
  vals.append(quad(lambda y:2*y**(2*alpha+1)*filt(y*y)*np.cos(s*y*y),0,np.sqrt(.2),epsabs=1e-11,limit=1000)[0]-1j*quad(lambda y:2*y**(2*alpha+1)*filt(y*y)*np.sin(s*y*y),0,np.sqrt(.2),epsabs=1e-11,limit=1000)[0])
 slope=np.log(abs(vals[-1]/vals[-2]))/np.log(2);print('power',alpha,slope,flush=True);assert abs(slope+alpha+1)<.02
# finite random-phase receiver control: equal density weights, random phase for each frequency bin
N=8192; x=(np.arange(N)+.5)*.2/N; weight=np.array([rho(2-y,phi,.5)*filt(y) for y in x])*.2/N; ts=np.array([256.,512.,1024.,2048.]); mat=np.exp(-1j*ts[:,None]*x); seeds=128; rand=np.exp(2j*pi*rng.random((N,seeds))); amp=mat@(weight[:,None]*rand); control=np.sqrt(np.mean(abs(amp)**2,axis=1)); expected=np.sqrt(weight@weight); coh=abs(mat@weight);print('random phase RMS',control,'expected',expected,'coherent',coh,flush=True);assert max(abs(control/expected-1))<.2
print('max finite discrepancy',maxerr,'max energy discrepancy',maxenergy)
~~~

RESUME HERE: single linear resonance escape supplies generic power-law tail and an independently calibrated gap, but no arithmetic discriminator. Stop repeating one-resonator threshold sweeps. Next distinct physical candidate: test two spatially separated side resonators with cross-spectral radiation interference; derive the exact dark/bright impulse projection and separation-dependent suppression, compare coherent/phase-scrambled and different separations with no arithmetic-labelled geometry. Check SC62/63 for overlap (their compact-mode loading/harmonic obstruction is historical; avoid rediscovering it and focus on continuum spectral interference and actual transmitted wave). Independent audit requested. No fundamental discovery, no notification.
