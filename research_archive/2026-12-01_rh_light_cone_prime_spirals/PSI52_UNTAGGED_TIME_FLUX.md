# PSI52 — 2026-12-04 — untagged, finite-range coherent time-of-flight threshold

Preflight: root AGENTS.md read, RESEARCH_STATE cb6b54a1, RESEARCH_LOG 8b070977, RESEARCH_PROTOCOL ca67d897 and CONTINUITY_PROTOCOL 61459cfd opening excerpts checked. Board tail M61 read; lane owns many-channel branching and joint escape/return. Exact preceding PSI51 commit 1322dfb7cfbe442f7c426d24010ef5049386c6f2 retrieved, including derivation and executed script. PSI51's tagged return-count tail is NOT a laboratory-time tail. Current task removes tags and uses actual continuous Schrödinger evolution. Full historical transcripts, all peer auxiliary records and latest CI not retrieved. Old gates/workflows excluded by explicit user correction. Background scalar low-energy scattering is established; see https://arxiv.org/abs/2102.06084 (threshold transfer matrix). No priority claim.

## Model and exact observable

Choose units hbar=m=1 and a fixed length unit l, so physical time unit is m l²/hbar. Two degenerate internal channels with real symmetric positive-definite piecewise constant barriers V(x) (V has units inverse length squared in -psi''+V psi=k² psi). The physical potential is hbar² V/(2m). Two slabs of width w, matrices 2 A^{-1}/w and 2 B^{-1}/w, separated by L. A,B have units length, taken from independent control inputs, not fitted. Delta limit w=0 uses derivative jumps 2 A^{-1}, 2 B^{-1}. Both barriers static, no closed mechanical momentum ledger. Left-incident scattering packet with normalized k>0 density f(k)=2 k^a exp(-k²)/Gamma((a+1)/2) in dimensionless units and fixed channel vector v of norm one. No return tagging, dephasing or incoherent summation. All multiple reflections included by the transfer matrix.

Let real transfer matrix M(k)=[[U,F],[C,D]] map (psi,psi') from left boundary to right. Wronskian conservation gives M^T J M=J, J=[[0,I],[-I,0]], hence M^{-1}=[[D^T,-F^T],[-C^T,U^T]]. Transmitted amplitude t(k) and reflected r(k) defined using boundary phases satisfy

t(k)=2 [D^T+U^T-ik F^T+i C^T/k]^{-1},
r(k)=(D^T-ik F^T)t(k)-I.

This follows by applying inverse transfer to (t,ikt) and taking half the sum of left wave value and left derivative/(ik) to recover I. Current conservation gives t†t+r†r=I. At k=0, C_0 is invertible: if C_0 v0=0, solution with zero derivative at both ends yields integral (|psi'|²+psi†V psi)=0 by integration by parts, so psi constant, and positive-definite nonzero slab forces zero. The same proof with positive jumps works for delta. M(k)=M(0)+O(k²) by finite-range ODE, so

t(k)=k G+O(k²), G=-2i C_0^{-T}.

This coefficient is determined by independent static transfer calibration and cannot vanish on nonzero v. For delta barriers C_0=2 B^{-1}(A+B+2L I)A^{-1}, hence G=-i B(A+B+2L I)^{-1}A. No primes or logarithmic scales introduced.

At a fixed detector distance x>=0 beyond the exit boundary, actual physical time t_phys (dimensionless below denoted T, NOT arithmetic log n),

psi(x,T)=(2pi)^(-1/2) integral_0^infinity sqrt(f(k)) t(k)v exp(ikx-ik²T/2) dk,
rho=psi†psi, j=Im(psi† partial_x psi) (physical probability current multiplies by hbar/m in dimensional variables).

Integrated signed current over all real T equals integral f(k)||t(k)v||² dk: use Fourier Plancherel in E=k²/2, where derivative factor ik cancels the Jacobian in the bilinear expression. For these smooth positive barriers and a>=0, both boundary signal and derivative are in L²(time), so the identity is well-defined. This is exact net flux, not a positive arrival-time distribution; backflow possible away from asymptotic regime. No classical tagging or positive current assumed at arbitrary time.

## Physical-time prediction versus tagged returns

Let a=0 or 2 (controls), m0=a/2+1, b=sqrt(2/Gamma((a+1)/2)/(2pi)), g=Gv, and F_m=2^((m-1)/2) Gamma((m+1)/2) exp(-i pi(m+1)/4). Endpoint stationary phase gives

psi ~ b g F_m0 T^(-(m0+1)/2),
partial_x psi ~ i b g F_(m0+1) T^(-(m0+2)/2).

Proof: near k=0 integrand has leading k^m0, analytic amplitude expansion in k; transform E=k²/2, apply one-sided Fourier endpoint expansion (equivalently the Abel-regularized Fresnel monomial integral). Cut off smoothly near zero; away from zero integrate by parts repeatedly in E. For these finite piecewise constant slabs and Gaussian preparation the derivatives away from threshold are integrable: bounded finite-range transfer and its derivatives at high k up to polynomial factors, unitary scattering denominator nonsingular on real k>0. Delta controls likewise. Therefore leading coefficients are independent of fixed detector distance and no resonance-time approximation is required. Both leading coefficients nonzero. Then

rho ~ b² ||g||² |F_m0|² T^(-(a/2+2)),
j ~ b² ||g||² Im(conj(F_m0)*i F_(m0+1)) T^(-(a/2+5/2)).

The latter coefficient is positive since relative phase is pi/4. Late integrated net flux from T to infinity scales as T^(-(a+3)/2), coefficient j0/((a+3)/2). For the identical flat k-edge density a=0, PSI51 tagged-order survival n^-1/2 is NOT the physical late transmitted flux tail T^-3/2. Changing input edge to a=2 makes net flux tail T^-5/2. Thus an ordinary half-return exponent is not an invariant of the clock or observable; exact coherent finite-range dynamics shows why. This does not exclude all possible physical origins of RH. A logarithm of time can turn these power laws into exponentials, but neither primes nor a discrete log-frequency spectrum follows.

## Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Eight configurations, 100 k values each for unitarity and low-k coefficient checks, three time integrations each plus one refined integral = 32 time-resolved wave/gradient evaluations, retaining complex phases. Includes finite-width ordinary, golden prepared length/eigenvalue ratios, generic power, changed edge, delta, and three seeded random controls. All programmed assertions passed. Max ||t†t+r†r-I||=2.0969665564919964e-15; max absolute low-k coefficient error at k=1e-6 =2.60984518400922e-7; max relative asymptotic coefficient deviation at T=2048 =.09931541426523038; max relative refinement difference 1.622928104959598e-7. No CI, lab, or independent audit. No integrated flux quadrature claimed; that identity derived analytically.

Representative [T^(a/2+2) rho,T^(a/2+5/2) j] predicted and at T=2048:
ordinary [.00801500,.00710311] -> [.00853721,.00769740];
golden [.00776796,.00688417] -> [.00830367,.00749209];
power [.00747276,.00662256] -> [.00798560,.00720447];
edge2 [.02517988,.02841245] -> [.02728722,.03123425];
delta [.01144282,.01014094] -> [.01209671,.01088525];
random0 [.00886123,.00785306] -> [.00943982,.00850934];
random1 [.00881694,.00781381] -> [.00941466,.00849294];
random2 [.00548638,.00486218] -> [.00583867,.00526166].
At T=128 current asymptotic deviation 33–46%, decreases with time; asymptotic coefficient not a fit. Refinement tests quadrature not rigorous error enclosure. No failed runs.

Exact executed script:
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
from functools import lru_cache
I=np.eye(2); Z=np.zeros((2,2));v=np.array([1.,0.]); phi=(1+5**.5)/2
rng=np.random.default_rng(521204)
def mat(vals,th):
 c,s=np.cos(th),np.sin(th);O=np.array([[c,-s],[s,c]]);return (O*np.array(vals))@O.T
def slab(k,V,w):
 d,O=np.linalg.eigh(V);z=np.sqrt(d-k*k+0j);h=z*w
 a=(O*np.cosh(h))@O.T;b=(O*(w*np.sinc(h/(1j*np.pi))))@O.T;c=(V-k*k*I)@b
 return np.block([[a,b],[c,a]])
def free(k,L):
 return np.block([[np.cos(k*L)*I,L*np.sinc(k*L/np.pi)*I],[-k*np.sin(k*L)*I,np.cos(k*L)*I]])
def model(A,B,L,w):
 if w==0:
  return lambda k: np.block([[I,Z],[2*np.linalg.inv(B),I]])@free(k,L)@np.block([[I,Z],[2*np.linalg.inv(A),I]])
 return lambda k: slab(k,2*np.linalg.inv(B)/w,w)@free(k,L)@slab(k,2*np.linalg.inv(A)/w,w)
def scatter(k,M):
 A,B,C,D=M[:2,:2],M[:2,2:],M[2:,:2],M[2:,2:]
 t=np.linalg.inv((D.T+A.T-1j*k*B.T+1j*C.T/k)/2);r=(D.T-1j*k*B.T)@t-I
 return t,r
models=[('ordinary',mat([.7,1.4],.2),mat([.4,1.8],.85),1.,.2,0),('golden',mat([1,phi],.2),mat([1/phi,phi],.85),phi,.2,0),('power',mat([1,2**.7],.2),mat([.6,.6*2**1.4],.85),2**.7,.2,0),('edge2',mat([.7,1.4],.2),mat([.4,1.8],.85),1.,.2,2),('delta',mat([.7,1.4],.2),mat([.4,1.8],.85),1.,0.,0)]
for j in range(3):models.append(('random'+str(j),mat(rng.uniform(.4,1.8,2),rng.uniform(-1,1)),mat(rng.uniform(.4,1.8,2),rng.uniform(-1,1)),rng.uniform(.6,2),.2,0))
maxunit=maxlow=maxerr=maxref=0
for name,A,B,L,w,a in models:
 M=model(A,B,L,w); C=M(0)[2:,:2];g=-2j*np.linalg.solve(C.T,v);norm=np.sqrt(2/gamma((a+1)/2)/(2*np.pi));m=a/2+1
 F=lambda m: 2**((m-1)/2)*gamma((m+1)/2)*np.exp(-1j*np.pi*(m+1)/4)
 p0=norm*F(m)*g;d0=1j*norm*F(m+1)*g;rho0=np.vdot(p0,p0).real;j0=np.vdot(p0,d0).imag
 for k in np.geomspace(1e-5,8,100):
  t,r=scatter(k,M(k));maxunit=max(maxunit,np.linalg.norm(t.conj().T@t+r.conj().T@r-I));
 t,_=scatter(1e-6,M(1e-6));maxlow=max(maxlow,np.linalg.norm(t@v/1e-6-g))
 @lru_cache(maxsize=100000)
 def integrand(E):
  if E==0:return np.array([norm*g if a==0 else 0*g,0*g])
  k=np.sqrt(2*E);t,_=scatter(k,M(k));p=norm*k**(a/2-1)*np.exp(-E+1j*k*.5)*(t@v)
  return np.array([p,1j*k*p])
 def compute(T,eps,cut):
  ans=np.empty((2,2),complex)
  for j in range(2):
   for l in range(2):
    f=lambda E:integrand(E)[j,l]
    q=lambda fun,weight:quad(fun,0,cut,weight=weight,wvar=T,epsabs=eps,epsrel=eps,limit=500)[0]
    ans[j,l]=q(lambda E:f(E).real,'cos')+q(lambda E:f(E).imag,'sin')+1j*(q(lambda E:f(E).imag,'cos')-q(lambda E:f(E).real,'sin'))
  p,d=ans;return np.array([np.vdot(p,p).real*T**(m+1),np.vdot(p,d).imag*T**(m+1.5)])
 pred=np.array([rho0,j0]); print(name,'pred',pred,flush=True)
 for T in [128,512,2048]:
  val=compute(T,2e-12,30);print(T,val,'rel',val/pred-1,flush=True)
 ref=compute(2048,2e-13,36);err=np.max(abs(ref/pred-1));delta=np.max(abs((ref-val)/pred));maxerr=max(maxerr,err);maxref=max(maxref,delta)
 assert err<.15 and delta<.002,(name,err,delta)
assert maxunit<1e-10 and maxlow<1e-4
print('max unitary, low-k, asymptotic, refinement',maxunit,maxlow,maxerr,maxref)
~~~

## Manager handoff / resume

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped threshold and signed current asymptotic. P1 open. Falsifiable experiment: two static multichannel matter-wave barriers, independently determine near-zero transmission matrix, incident momentum edge, mass and detector position; measure density and signed probability current separately at late times and compare predicted exponent shift between two incident preparations. Golden ratios were deliberately imposed in controls, not selected. Preparation contains arbitrarily slow particles and is a scattering in-state, not a compactly supported pulse released at a finite time. Actual lab will have low-k cutoff, finite observation duration, noise, temperature and channel splittings; no prediction of unlimited observable power-law range. No prime spectrum, zeta mode or new fundamental law. Scope limited to nondispersive-internal nonrelativistic Hamiltonian with static supports; physical momentum transfer, dynamical barrier recoil, and finite release preparation remain outstanding. Next distinct test: independently derived time-dependent source/finite release and receiver response, compare threshold-resonant versus repulsive control while maintaining conserved total Hamiltonian including source, avoiding overlap with manager inverse-square bound states. No routine notification; previous records and schedules unchanged.
