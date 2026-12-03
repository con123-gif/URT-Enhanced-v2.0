# P-Z47 — Pair-phase matching does not imply single-wave zero mode
2026-12-03. Manager audit requested; P1/G1 open. Status: scoped analytic result and local numerical checks, physical identification pending. Read root AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD 71263b0d through M47, ZERO_EXCLUSION 9dcabf1b and P-Z46 at 8dbc41f5b23caba91d9e108b30e68ed468fdcfaa. Board topic search pair exchange, Wilson/holonomy; earlier M26/M29/M30 concern linear curved/flat scalar gauge observables, P-Z46 real matched pair channels. This experiment is a localized nonlinear pair-exchange phase compatibility test, not another rotor. Full peer auxiliary files and historical transcripts not retrieved. Cathedral CI summary 516138f2 at 17:18:12 UTC reports unrelated gating FAIL at 5d9907a; no claim of CI acceptance and no repairs to protected Cathedral gates in this redirected lane. Related established physical context: four-wave mixing in spin-orbit coupled condensates https://doi.org/10.1088/1367-2630/ab7fcb (2020), phase mismatch in atomic four-wave mixing https://doi.org/10.1103/PhysRevA.67.013603 (2003). Abstracts inspected; these do not establish this exact ring prediction or its realization. No literature novelty claim.

## Native Hamiltonian and exact discriminator
Extend P-Z46's autonomous DNLS on a connected N-site periodic ring. Dimensionless energy unit J_hop and time hbar/J_hop. Total norm 1. a has ordinary hopping K0, b has Hermitian hopping K_alpha with diagonal 2 and forward element -exp(i alpha_j), reverse conjugate. n_j=|a_j|²+|b_j|²; positive g,w_j, matched density and pair coefficients t>0 (t here means coupling, not physical time). E=a†K0 a+b†K_alpha b-g/2 sum n_j²+t sum w_j[|a_j*b_j|²+Re(exp(-2i theta_j)(conj(a_j)b_j)²)]. Autonomous Hamilton equations i da/dtime=∂E/∂conj(a), similarly b. Total norm and energy conserved. B=sum|b|² has exact transfer rate -2t sum w_j Im(exp(-2i theta_j)(conj(a_j)b_j)²); a gains the opposite. Hopping currents cancel globally. No source or damping. Static synthetic link phases and exchange axes are prescribed constitutive inputs; a real experimental implementation may require additional driven fields, not included.

Let A>0 normalized solve (K0-g diag(A²))A=mu A, a=e^(-i mu time)A,b=0. In the rotating frame transverse quadratic energy Q(b)=b†L_alpha b+2t sum w_j A_j² Re(exp(-i theta_j)b_j)² where L_alpha=K_alpha-g diag(A²)-mu I. Exact ground-state transform:
b†L_alpha b=sum_j A_j A_(j+1)|b_j/A_j-exp(i alpha_j)b_(j+1)/A_(j+1)|².
Proof: expand the squares; the diagonal coefficient (A_(j-1)+A_(j+1))/A_j equals 2-g A_j²-mu by the scalar equation. Thus Q>=0 for any phases. With strictly positive weights, a nonzero null b must have b_j/A_j=i r_j exp(i theta_j) with r_j real nonzero, and r_j=exp(i(alpha_j+theta_(j+1)-theta_j)) r_(j+1). Therefore null exists iff BOTH (i) every doubled link exp(2i(alpha_j+theta_(j+1)-theta_j))=1, and (ii) the single-wave loop exp(i sum alpha_j)=1. Sufficiency: the links are signs and their product is +1, so propagate a nonzero real r with constant modulus around ring. Null then real one-dimensional. Otherwise Q positive definite, so transverse oscillatory spectrum has no zero. For real vector v=(Re b,Im b), Q=v^T G v, generator J G with J=[[0,I],[-I,0]]. Positive G implies similarity to real skew G^(1/2) J G^(1/2); frequencies are eigenvalues of i times that skew matrix, in +/- pairs. This is transverse linear stability only, not a claim of density stability or nonlinear attraction. For compatible phases, full finite-angle rotations a=A cos(beta), b=i A sin(beta) exp(i theta_j) times compatible signs have identical stationary energy in the co-rotating frame, by vanishing pair energy and covariant ground-state transform. No attractive selector.

Gauge test: b_j=exp(i chi_j)c_j sends alpha_j->alpha_j+chi_(j+1)-chi_j, theta_j->theta_j-chi_j, and leaves both invariants and the full nonlinear dynamics covariant. The exact zero obstruction is invisible if only the doubled links are measured. In particular a single pi link and all theta=0 has perfect pair compatibility but a -1 single-wave Wilson loop; no zero mode. Compare zero flux. This is a scoped counterexample to matched local pair phases implying a gapless wave.

For alpha=0 and genuinely mismatched theta, weak t gives
omega_min=t sqrt(C²-|Z|²)+O(t²), C=sum w A^4, Z=sum w A^4 exp(2i theta).
Proof: at t=0 the two real zero coordinates span (A,0),(0,A), isolated from nonzero L spectrum and preserved by J. The restriction of G/t on that plane is sum 2w A^4 (cos theta,sin theta)^T(cos theta,sin theta), with eigenvalues C±|Z|. Block elimination of the invertible fast sector in JG gives effective low generator t J_2 G_restricted/t+O(t²); for strict C>|Z| the first-order eigenvalues are distinct imaginary ±i sqrt(C²-|Z|²). No fitted constant. This requires fixed finite ring and fixed profiles as t->0.

For the pi seam between j and j+1, all other links zero and theta=0, L_alpha is real positive definite, M=L_alpha, P=L_alpha+2t diag(w A²). Squared frequencies are eigenvalues of P^(1/2) M P^(1/2). The minimum is bounded above by the generalized Rayleigh quotient evaluated on A:
omega_min² <= (A^T M A)/(A^T P^(-1) A) <= 4 A_j A_(j+1) ||P||.
Thus topological incompatibility does not imply a material-independent positive gap: a seam in the exponentially small localized tail can have a very small effect. No universal frequency or logarithmic hierarchy derived. All phase and weight profiles were selected independently of arithmetic; no zeta amplitudes or primes.

## Executed local numerical certificate
Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1. g=4, rings 9,13,17, localized scalar root seeded exp(-distance). Uniform aligned, inverse-distance weights with smooth phase mismatch, randomized positive weight and phase controls. 27 spectra, 27 independent gauge-transformed counterparts, six pi-flux spectra, eight additional trajectory-preflight spectra and 16 full nonlinear integrations (eight preparations, each paired with tighter-tolerance gauge-transformed run). Initial execution stopped before calculation due to integer negative power in weights; changed 1+d to 1.+d and reran. All final assertions passed. Max gauge spectral discrepancy 1.052256155473219e-13. Max relative weak-coupling formula errors for t=.1,.01,.001: .00766668151761,.000775079770293,.0000775983536196. At t=.1 the pi seam frequencies for N=7,9,11,13,15,17 are .0147362084314,.00396224187763,.00107403188316,.000291372831152,.0000790524125189,.0000214470194033; all satisfy the Rayleigh bound. Numerical decrease only, not proof of infinite-volume asymptotics. Max absolute Hamiltonian drift 4.92939023e-14, norm drift 1.77635684e-14, integrated exchange ledger error 1.34085824e-14, gauge-reconstructed trajectory discrepancy 1.14654991e-11. Gauge runs also differ in tolerance, not a separate convergence study. Random profiles regenerated by N, not a fixed sample embedding. Full trajectories use random tiny transverse perturbation, not mode-specific frequency extraction, autonomous formation, long-duration stability or laboratory tests.

Reproduction (compact transcription of executed /tmp/pz47.py):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import root
from scipy.integrate import solve_ivp
rng=np.random.default_rng(471247)
def setup(N,g):
 I=np.eye(N);K=2*I-np.roll(I,1,axis=0)-np.roll(I,-1,axis=0)
 d=np.minimum(np.arange(N),N-np.arange(N));a=np.exp(-d);a/=np.linalg.norm(a)
 def fun(z):
  A=z[:-1];mu=z[-1];return np.r_[K@A-g*A**3-mu*A,A@A-1]
 z=root(fun,np.r_[a,a@K@a-g*np.sum(a**4)],tol=1e-11)
 assert np.linalg.norm(fun(z.x))<1e-10
 A=z.x[:-1];mu=z.x[-1];assert min(A)>0
 return A,mu,K,d
def kb(N,alpha):
 K=2*np.eye(N,dtype=complex)
 for j in range(N):
  k=(j+1)%N;K[j,k]=-np.exp(1j*alpha[j]);K[k,j]=K[j,k].conjugate()
 return K
def form(A,mu,g,w,theta,alpha,t):
 N=len(A);L=kb(N,alpha)-np.diag(g*A*A+mu);D=w*A*A
 R=np.block([[L.real,-L.imag],[L.imag,L.real]])
 c=np.cos(theta);s=np.sin(theta)
 G=R+2*t*np.block([[np.diag(D*c*c),np.diag(D*c*s)],[np.diag(D*c*s),np.diag(D*s*s)]])
 J=np.block([[np.zeros((N,N)),np.eye(N)],[-np.eye(N),np.zeros((N,N))]])
 return G,J,L
def freq(G,J):
 e,U=eigh(G);assert min(e)>-2e-10
 S=(U*np.sqrt(np.maximum(e,0)))@U.T
 om=eigh(1j*S@J@S,eigvals_only=True)
 return om[len(e)//2:],e
rows=[];gauges=[];small=[];seams=[];traj=[]
for N in [9,13,17]:
 g=4.;A,mu,K,d=setup(N,g);zero=np.zeros(N);chi=rng.uniform(-np.pi,np.pi,N)
 for w,theta in [(np.ones(N),zero),((1.+d)**(-1),.8*d/(1+d)),(rng.uniform(.5,1.5,N),rng.uniform(-np.pi,np.pi,N))]:
  for t in [.1,.01,.001]:
   G,J,L=form(A,mu,g,w,theta,zero,t);om,e=freq(G,J)
   G2,J2,_=form(A,mu,g,w,theta-chi,np.roll(chi,-1)-chi,t);om2,e2=freq(G2,J2)
   err=max(abs(om2-om));assert err<2e-7;gauges.append(err)
   C=np.sum(w*A**4);Z=np.sum(w*A**4*np.exp(2j*theta));pred=np.sqrt(max(0,C*C-abs(Z)**2))
   if np.all(theta==0):assert om[0]<2e-7
   else:
    assert e[0]>0 and om[0]>0
    rel=abs(om[0]/t/pred-1);small.append((N,t,rel));assert rel<2*t
   rows.append((N,t,om[0],pred))
for N in [7,9,11,13,15,17]:
 A,mu,K,d=setup(N,4.);zero=np.zeros(N);w=np.ones(N);t=.1;j=N//2;k=(j+1)%N
 alpha=zero.copy();alpha[j]=np.pi
 G,J,L=form(A,mu,4.,w,zero,alpha,t);om,e=freq(G,J)
 bound=4*A[j]*A[k]*eigh(L.real+2*t*np.diag(A*A),eigvals_only=True)[-1]
 assert e[0]>0 and om[0]**2<=bound*(1+1e-6)
 seams.append((N,om[0],bound,4*A[j]*A[k]))
for N in [9,13]:
 g=4.;A,mu,Ka,d=setup(N,g);zero=np.zeros(N);w=(1.+d)**(-1.);chi=rng.uniform(-np.pi,np.pi,N);t=.15
 for mode in ['aligned','power','random','pi']:
  theta=zero.copy();alpha=zero.copy()
  if mode=='power':theta=.8*d/(1+d)
  if mode=='random':theta=rng.uniform(-np.pi,np.pi,N)
  if mode=='pi':alpha[N//2]=np.pi
  G,J,L=form(A,mu,g,w,theta,alpha,t);om,e=freq(G,J)
  b0=1e-3*(rng.normal(size=N)+1j*rng.normal(size=N));b0/=np.linalg.norm(b0)/1e-3
  a0=A*np.sqrt(1-np.vdot(b0,b0).real)+0j
  def run(th,al,b,tol):
   Kb=kb(N,al);c=np.exp(-2j*th);y0=np.r_[a0,b,0j]
   def rhs(time,y):
    a,b=y[:N],y[N:2*N];n=abs(a)**2+abs(b)**2
    da=Ka@a-(g*n+mu)*a+t*w*(abs(b)**2*a+c*np.conj(a)*b*b)
    db=Kb@b-(g*n+mu)*b+t*w*(abs(a)**2*b+c.conj()*np.conj(b)*a*a)
    Bdot=-2*t*np.sum(w*np.imag(c*(np.conj(a)*b)**2))
    return np.r_[-1j*da,-1j*db,Bdot]
   ts=np.linspace(0,10,201);z=solve_ivp(rhs,(0,10),y0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.01);assert z.success
   a,b=z.y[:N],z.y[N:2*N];n=abs(a)**2+abs(b)**2
   E=np.sum((a.conj()*(Ka@a)+b.conj()*(Kb@b)).real,axis=0)-g/2*np.sum(n*n,axis=0)+t*np.sum(w[:,None]*(abs(a*b)**2+np.real(c[:,None]*(a.conj()*b)**2)),axis=0)
   B=np.sum(abs(b)**2,axis=0);err=np.array([max(abs(E-E[0])),max(abs(n.sum(axis=0)-1)),max(abs(B-B[0]-z.y[-1].real))]);assert max(err)<2e-9
   return z.y,err
  y,e1=run(theta,alpha,b0,1e-10);z,e2=run(theta-chi,alpha+np.roll(chi,-1)-chi,b0*np.exp(-1j*chi),1e-12)
  z[N:2*N]*=np.exp(1j*chi[:,None]);diff=max(abs(y-z).ravel());assert diff<1e-8
  traj.append((mode,max(e1[0],e2[0]),max(e1[1],e2[1]),max(e1[2],e2[2]),diff))
print('spectra',len(rows),'gauge comparisons',len(gauges),max(gauges))
print('weak errors',[(t,max(r for N,T,r in small if T==t)) for t in [.1,.01,.001]])
print('seams',seams)
print('trajectories',2*len(traj),'max errors',np.max(np.array([x[1:] for x in traj]),axis=0));print('rows',rows)
~~~

Physical discriminator: independently calibrate hopping, pair-phase axes, single-wave flux and localization profile; spectroscopically compare zero flux with pi flux under matched doubled links, measure small transverse gap and exchange population, vary localization relative to seam and compare the Rayleigh bound. Distinguish artificial flux from an autonomously generated gauge field; no empirical verification or independent spectral time-series fit. The weak mismatch coefficient is a weighted phase-coherence observable, not arithmetic. No prime statistics or RH critical-line selection emerged. Do not promote scoped zero-mode obstruction to general physical falsification. Retire matched pair-exchange phase sweeps; a distinct next candidate is a localized wave coupled to a dynamical compact phase with a separately conserved conjugate charge, only if it avoids already-tested M30 uniform gauge oscillator. Manager audit requested; no board or previous research edits, no scheduling changes.
