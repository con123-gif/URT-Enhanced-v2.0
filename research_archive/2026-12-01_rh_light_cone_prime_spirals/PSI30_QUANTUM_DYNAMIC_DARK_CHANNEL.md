# PSI30 — 2026-12-03 — quantized reciprocal detuning protects an embedded dark channel

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD 9ad1e10a (M37 retains many-channel escape/return lane), SPIRAL_INTERACTIONS and SCATTERING 9a87e999, ZERO_EXCLUSION 9dcabf1b, ARITHMETIC_SPECTRUM e3034a7c read/searched for backreaction and optomechanics. Actual PSI29 commit d9353b38 (fixed-delay gcd return and singular tail) inspected. This is single-photon, dynamical quantum detuning with a propagating bath, not the scattering lane's slow classical metric rotor, zero-exclusion's classical wall radiation or arithmetic spectrum's static cluster spectroscopy. No old Cathedral gates touched; full historic conversations and unrelated Cathedral files not exhaustively retrieved. Related prior art: two-mode optomechanics https://arxiv.org/abs/1202.0532 and symmetry-induced optomechanical BIC https://arxiv.org/abs/2202.06209 (abstracts inspected). BICs and selection rules are established phenomena, not claimed new physics.

## Model and exact result
Use the single optical excitation sector of two equally tuned cavities, with opposite displacement sensitivities and symmetric coupling to the end of a semi-infinite tight-binding optical lead. Bright and dark orbitals b,d are the symmetric/antisymmetric cavity combinations. One quantized mechanical coordinate, annihilator a, number N=a†a, and zero-point energy subtracted. Set lead hopping J=1 as energy unit and hbar/J as time unit (physical optical carrier energy is a common additive shift). Set cavity onsite energies zero relative to the lead band center. Dimensionless lead hopping +1, end coupling v=.7 (proof allows 0<v<=1), oscillator spacing O>2, displacement coupling g. All independently varied, not fits to zeta. Hamiltonian
H = H_opt + O N + g (a+a†)(|b><d|+|d><b|).
H_opt = sum_{j>=1} (|j><j+1|+h.c.) + v(|b><1|+h.c.), with d uncoupled.
A static cavity imbalance is delta (|b><d|+h.c.). This is an ideal number-conserving two-mode radiation-pressure Hamiltonian, no mechanical damping or external pump after preparation; oscillator backreaction is included as a Hamiltonian operator, not externally imposed detuning. Anharmonic controls replace O N with O N^p (p>=1) as effective number-dependent spectra, not claims about a particular mechanical material. Norm and total energy conserved, individual optical and mechanical energies need not be. No RH, prime or golden inputs.

Let optical reflection R be +1 on b and lead and -1 on d. At delta=0 the exact combined parity Pi=R(-1)^N commutes with H. Static displacement instead breaks R. In the odd sector, d has even phonon number and b/lead have odd phonon number. The odd-sector essential spectrum begins at O-2, whereas the full Hamiltonian has the even-sector propagating band [-2,2] (lead phonon zero). Justification: start with disconnected lead and two local cavity orbitals times the mechanical number space. The cavity oscillator has compact resolvent, including the g(a+a†) perturbation which is infinitesimally N-form/operator bounded. The local lead coupling times the uncoupled resolvent is compact: on the cavity side compact resolvent, on the lead side each phonon channel gives a rank-one endpoint functional and norms tend to zero with n. Resolvent identity and Weyl's theorem preserve essential spectrum in each parity sector. Same proof with N^p. The free optical bright+lead operator has norm <=2 by row sums; the dark orbital has energy zero.

Complete the oscillator square as a quadratic-form estimate, using S=|b><d|+h.c., S²<=I and [a,S]=0:
  (O/2) N + g(a+a†)S >= -2g²/O.
In odd parity, H_opt+(O/2)N >= min(0,O/2-2) I because b/lead carry at least one phonon, d is nonnegative. Thus
  L = min(0,O/2-2)-2g²/O <= inf spec H_odd <= <d,0|H|d,0>=0.
If L>-2 and O>2, the infimum is an isolated eigenvalue of the odd sector with -2<E<=0<O-2. It is therefore an embedded normalizable eigenstate of the full operator, inside the open even lead band. This is an exact infinite-lead, infinite-oscillator existence bound, independent of numerical truncation. It also holds for the O N^p control by monotonicity. The eigenstate may have an evanescent odd-phonon lead cloud, so it is NOT necessarily a purely local optical state. Within the same strict inequalities, variations of g,O cannot destroy the embedded eigenstate (assuming parity preserved). This is protection by combined parity and energetic closure of the allowed escape channel, not locking of an initially unequal pair of classical frequencies. A bright incoming packet with ground-state mechanics cannot populate the odd state by symmetric evolution, so direct dark preparation or deliberate transient parity-breaking is necessary.

Frozen displacement q: replace a+a† by fixed real q. At nonzero gq there is no embedded eigenvalue in the interior of the zero-phonon lead band: an l² eigenvector of the free lead recurrence there must vanish identically, endpoint equation then gives b=0 and bright equation gq d=0. Static Gaussian displacement with variance 1 matches the harmonic vacuum coordinate variance but fails to capture the symmetry and energetic selection. Thus treating autonomous quantum displacement as static random detuning can incorrectly predict loss of an exactly protected channel. This is a scoped discriminator, not a generic theorem about classical dynamical motion or thermal fluctuations. The finite-temperature odd phonon population can permit other processes; not simulated.

## Lead elimination and measured symmetry-breaking width
For dimensionless energy x relative to a phonon-shifted lead band, endpoint Green function s(x)=(x-i sqrt(4-x²))/2 for |x|<2 and 2/[x+sgn(x)sqrt(x²-4)] outside. In odd parity use one local cavity state per phonon number n (d even, b odd); effective Jacobi diagonal O n^p plus v²s(E-O n^p) on odd n, adjacent couplings g sqrt(n+1). Since E<O-2 all the eliminated odd lead channels are closed. For each odd n, reconstructed lead component at j>=1 is v u_n s(E-O n^p)^j, hence norm² tail = sum v²|u_n|² s²/(1-s²). Normalize local u including this cloud. This is an exact elimination for the truncated oscillator, not a finite lead approximation.

Static imbalance delta flips parity. In even sector exchange b,d in local Jacobi diagonal and use retarded boundary. Second-order outgoing resolvent gives linewidth coefficient C=-2 Im <u,(E-H_even_eff(E+i0))^-1 u>; delta couples only local cavity states, so use the full-state-normalized local u. For a simple isolated odd pole, regular even retarded resolvent at E away from band edges, the Schur complement gives pole E+delta²<u,G_even(E)u>+O(delta^4) by local analytic continuation (finite phonon truncation); imaginary part negative when C>0. Corresponding local spectral-peak FWHM tends to C delta² as delta->0 for nonzero residue and C>0. Numerically checked, not a proof of uniform analytic continuation for infinite phonon count. The odd bound state existence above needs neither perturbation theory nor this width formula.

## Executed certificate
Local container Python NumPy/SciPy OPENBLAS_NUM_THREADS=1. 13 parameter sets, each phonon cutoff 12 and 24, harmonic and p=1.5,2 power controls plus six seeded random harmonic parameter sets. Independent reconstructed finite lead (40 sites per phonon) residual and norm checks. Max eigen residual 6.06964052e-11, norm error 2.22044605e-16, cutoff energy difference 6.57252031e-14, linewidth coefficient difference 1.95399252e-14. These are convergence checks, not certified infinite-cutoff errors. First run failed integer dtype in diagonal addition; explicitly cast to float, reran all tests successfully without weakening assertions.
Representative O=3,g=.4,p=1: E=-.05672024752002847, |<d,0|psi>|²=.978593304257737, evanescent cloud fraction .0015539345288543283, C=4.147755873605234. Across g=.1,.4,.8 E=-.00355447516,-.05672024752,-.22519566795; varying O=2.2,3.8 at g=.4 yields E=-.08328178570,-.04366757674. Width coefficients differ continuously; no special arithmetic.
Exact semi-infinite lead resolvent at cutoff 16, actual bare d0 spectral peak widths for delta=.04,.02,.01,.005: .00667124075913,.00166127085213,.000414910986676,.000103702357234. Width divided by C delta²: 1.0052485251,1.0013070337,1.0003264399,1.0000815901.
Finite lead 180, phonon cutoff 12, evolved dressed state over t=0..60, 121 sample times with expm_multiply. Delta=0,.04,.1: final survival 0.9999999999994302,.6772607165913664,.08171615565128532; final odd parity population .9999999999994299,.6772607222698046,.081716211526612. Maximum sampled norm drift 6.20170582e-13 and absolute energy drift 3.90035226e-14. Lead fraction at t=60 .00155393453,.31906993399,.91463607307. Finite propagation is corroboration, not proof of irreversible decay; finite lead eventually reflects, and band tails can invalidate exponential late-time extrapolation.
Frozen static controls q=.1,.2,.4 and five seeded N(0,1) samples: bare dark initial survival at t=60 .6813751,.2105815,.00126633,.6711540,.0519358,1.6764e-11,.5525014,7.0275e-12; norm error <=6.22e-15. Frozen runs start bare d0, dynamic runs dressed, not a precisely matched initial spectral distribution. Exact existence vs nonexistence is the controlled discriminator; finite survival differences alone do not establish it. No CI, independent audit, laboratory run or experimentally calibrated inputs.

## Reproduction
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq,minimize_scalar
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(301203);v=.7
def surf(x):
 x=np.asarray(x,dtype=float);out=np.empty(x.shape,complex);m=abs(x)<2
 out[m]=(x[m]-1j*np.sqrt(4-x[m]**2))/2
 y=x[~m];out[~m]=2/(y+np.sign(y)*np.sqrt(y*y-4))
 return out
def solve(O,g,p=1,N=18):
 n=np.arange(N+1);en=float(O)*n**p;bo=n%2==1;off=g*np.sqrt(n[1:]);lo=min(0,O/2-2)-2*g*g/O
 def eig(E):
  s=surf(E-en[bo]);assert max(abs(s.imag),default=0)<1e-12
  a=en.copy();a[bo]+=v*v*s.real
  return eigh_tridiagonal(a,off,select='i',select_range=(0,0))
 E=brentq(lambda E:eig(E)[0][0]-E,lo-1e-8,1e-10,xtol=1e-14)
 ev,u=eig(E);u=u[:,0];r=surf(E-en[bo]).real
 tail=v*v*u[bo]**2*r*r/(1-r*r);u/=np.sqrt(1+tail.sum())
 if u[0]<0:u=-u
 assert lo-1e-10<=E<=1e-10 and -2<E<O-2
 be=~bo;sig=np.zeros(N+1,complex);sig[be]=v*v*surf(E-en[be])
 He=np.diag(en+sig)+np.diag(off,1)+np.diag(off,-1)
 G=np.linalg.solve(E*np.eye(N+1)-He,u);width=-2*np.vdot(u,G).imag
 assert width>0 and abs(E-ev[0])<1e-11
 return E,u,r,width,lo,1-np.dot(u,u)
def full(O,g,p=1,N=12,L=120,delta=0):
 K=N+1;n=np.arange(K);en=float(O)*n**p;H=lil_matrix((K*(L+2),K*(L+2)))
 H.setdiag(np.r_[en,en,np.repeat(en,L)])
 for i in range(K):
  H[i,K+i]=H[K+i,i]=delta
  if i<N:
   for a,b in [(i,K+i+1),(K+i,i+1)]:H[a,b]=H[b,a]=g*np.sqrt(i+1)
  j=2*K+i*L;H[i,j]=H[j,i]=v
  for k in range(j,j+L-1):H[k,k+1]=H[k+1,k]=1
 return H.tocsr()
def vec(u,r,L):
 K=len(u);a=np.zeros(K*(L+2));a[K+np.arange(0,K,2)]=u[::2];a[np.arange(1,K,2)]=u[1::2]
 for j,i in enumerate(range(1,K,2)):a[2*K+i*L:2*K+(i+1)*L]=v*u[i]*r[j]**np.arange(1,L+1)
 return a
rows=[]
for O,g,p in [(3,.1,1),(3,.4,1),(3,.8,1),(2.2,.4,1),(3.8,.4,1),(3,.4,1.5),(3,.4,2),*[(float(o),float(g),1) for o,g in zip(rng.uniform(2.3,4,6),rng.uniform(.1,.7,6))]]:
 a=solve(O,g,p,12);b=solve(O,g,p,24);E,u,r,w,lo,tail=a
 H=full(O,g,p,12,40);x=vec(u,r,40);res=np.linalg.norm(H@x-E*x);norm=abs(np.linalg.norm(x)-1)
 assert res<1e-8 and norm<1e-10 and abs(E-b[0])<1e-9 and abs(w-b[3])<1e-7
 rows.append([O,g,p,E,u[0]**2,tail,w,res,norm,abs(E-b[0]),abs(w-b[3])]);print(rows[-1])
print('max errors',np.max(np.array(rows)[:,-4:],axis=0))
O=3.;g=.4;N=16;n=np.arange(N+1);K=N+1;E,u,r,w,lo,tail=solve(O,g,1,N)
Hd=full(O,g,1,N,1).toarray()[:2*K,:2*K]
def spectral(e,delta):
 A=(e*np.eye(2*K)-Hd).astype(complex);A[:K,:K]-=np.diag(v*v*surf(e-O*n));A[:K,K:]-=delta*np.eye(K);A[K:,:K]-=delta*np.eye(K)
 s=np.zeros(2*K);s[K]=1
 return -np.linalg.solve(A,s)[K].imag/np.pi
for delta in [.04,.02,.01,.005]:
 pk=minimize_scalar(lambda e:-spectral(e,delta),bounds=(E-10*w*delta**2,E+10*w*delta**2),method='bounded',options={'xatol':1e-13}).x
 half=spectral(pk,delta)/2;f=lambda e:spectral(e,delta)-half
 width=brentq(f,pk,pk+10*w*delta**2,xtol=1e-14)-brentq(f,pk-10*w*delta**2,pk,xtol=1e-14)
 print('width',delta,pk,width,width/(w*delta**2));assert abs(width/(w*delta**2)-1)<.04
N=12;L=180;E,u,r,w,lo,tail=solve(O,g,1,N);x=vec(u,r,L);K=N+1
par=np.r_[(-1.)**np.arange(K),-(-1.)**np.arange(K),np.repeat((-1.)**np.arange(K),L)]
for delta in [0,.04,.1]:
 H=full(O,g,1,N,L,delta);z=expm_multiply(-1j*H,x,start=0,stop=60,num=121)
 norm=np.max(abs(np.sum(abs(z)**2,axis=1)-1));energy=np.max(abs(np.sum(z.conj()*(H@z.T).T,axis=1).real-E))
 odd=np.sum(abs(z[:,par<0])**2,axis=1);surv=abs(z@x)**2
 print('time',delta,norm,energy,odd[-1],surv[-1],np.sum(abs(z[-1,2*K:])**2));assert norm<1e-9 and energy<1e-8
 if delta==0:assert max(abs(surv-1))<1e-9 and max(abs(odd-1))<1e-9
for q in [.1,.2,.4,*rng.normal(size=5)]:
 H=full(3,0,1,0,L,delta=g*q);xx=np.zeros(L+2);xx[1]=1
 z=expm_multiply(-1j*H,xx,start=0,stop=60,num=2);norm=abs(np.vdot(z[-1],z[-1]).real-1)
 print('frozen',q,abs(z[-1,1])**2,norm);assert norm<1e-9
~~~

Physical prediction: engineer opposite dispersive couplings and symmetric radiative port, calibrate lead half-bandwidth 2J, oscillator gap OJ, optical imbalance delta J, and gJ separately; prepare odd dressed photon mechanically near ground state. Compare parity-preserving changes to static symmetry breaking, measure local dark spectroscopy and late photon emission, resolve phonon sidebands. Predicted angular linewidth ~ C delta² J/hbar, with C a measured-model prediction not a universal number. Symmetric injection cannot excite the bound state; independent local dark preparation needed. Realistic absorption, phonon damping, additional antisymmetric optical ports or wider bath with open odd sidebands invalidate exact protection. Strong coupling and narrow engineered photonic band are apparatus assumptions, not existing experimental verification.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for existence in the specified Hamiltonian, static-control obstruction and finite numerical checks. P1/G1 OPEN. No prime selection, critical-line or logarithmic spectrum; no fundamental discovery claim. Manager handoff: quantum displacement variance does not determine coherent leakage; parity plus independent energy threshold decides whether a dark channel is protected. This advances PSI29's backreaction question but uses established symmetry-protected BIC physics. No routine user notification warranted. RESUME HERE: retire further fixed two-cavity sweeps; if manager agrees, examine multiple local mechanical modes with competing parity labels and propagating sideband thresholds; identify whether composition yields a nontrivial interaction-sensitive multiplicative law without encoded arithmetic, otherwise retire the BIC family. No other files, schedules, workflows or gates edited.
