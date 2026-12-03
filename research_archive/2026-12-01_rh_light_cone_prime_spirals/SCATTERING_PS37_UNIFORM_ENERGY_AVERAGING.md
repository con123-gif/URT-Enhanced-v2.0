# PS37 — cutoff-uniform massive-wave decoupling despite vanishing detuning
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (uniform Galerkin estimate); P1 OPEN. Manager audit requested; no routine notification.

Continuity: read root AGENTS, CONTINUITY_PROTOCOL, BOARD through M43 (blob 2ab28b6e8af2b97cd6ab5317e99c57dbf3121628), SCATTERING.md tail and PS36 (commit e6c38cd84c36791b3fa3029e064a99439e3177e9). PS36 obtained fixed-cutoff averaging but massive detuning tends to zero. Its explicit next step is addressed here. Older board rotor assignment covered by PS8/22/24 per PS36; not repeated. Full older transcripts, unrelated Cathedral ledgers and exhaustive auxiliary peer scan not recovered. Background: Compaan, Smoothing for the Zakharov and Klein–Gordon–Schrödinger Systems on Euclidean Spaces, https://doi.org/10.1137/16M1075880 (abstract checked; different domain and theorem). No literature priority claim for normal forms. No Cathedral gates, workflows, other files or schedules changed.

## Uniform energy theorem
Use PS36 Hamiltonian in its dimensionless units, wave indices -N..N, mechanical indices 1..M, C_m(i,j)=1/sqrt(2) if |i-j|=m and zero otherwise. All cutoffs independent. e_n=n² or |n|³; more generally integer e_n>=n². Omega_m=sqrt(m²+1). Norm sum |a|²=1. H=sum e_n|a_n|² + sum Omega_m |b_m|² + g sum q_m D_m, with q_m=(b_m+conj b_m)/sqrt(2 Omega_m), D_m=a* C_m a. Exact equations as PS36; both H and wave norm conserved. Assume 0<g<=1, initial H<=E0 independent of cutoffs and b(0)=0. Let A_n=exp(i e_n t)a_n, B_m=exp(i Omega_m t)b_m, tau=g t, and Z=||sqrt(Omega) B||_2. Then for each L<infinity there exists C(E0,L) independent of g,N,M such that
sup_(0<=tau<=L) Z <= C(E0,L) g,
sup_(0<=tau<=L) ||A(tau)-A(0)||_(H^1) <= C'(E0,L) g.
Thus mechanical free energy is O(g²) uniformly on physical times t<=L/g, EVEN when M grows arbitrarily with g^-1. This is stronger than PS36 fixed-cutoff result. No conclusion on times much longer than g^-1, other dimensions, arbitrary real dispersion, or exact infinite-dimensional flow existence.

Proof:
1. Young's inequality |g q_m D_m| <= (Omega_m/2)|b_m|²+g² D_m²/Omega_m². Indeed |q_m|<=sqrt(2/Omega_m)|b_m|. Since ||C_m||<=sqrt(2), |D_m|<=sqrt(2). Hence H>=sum e_n |a_n|² + Z²/2 - 2g² sum_(m>=1)1/(m²+1). With unit wave norm this gives a uniform H^1 bound U for A,a and a uniform bound Z0 for Z. H^1 sequence norm uses w_n=sqrt(1+n²).
2. Zero-extend all sequences. C0=(sum_(n in Z)w_n^-2)^1/2<infty, so ||f||_1<=C0||f||_(H^1). The inequality w_(i+j)<=w_i+w_j and Young convolution inequality give ||f*h||_(H^1)<=2 C0||f||_(H^1)||h||_(H^1). The real mechanical field q(theta)=sum q_m sqrt(2) cos(m theta) has H^1 norm <=sqrt(2) Z because w_m=Omega_m. Free phase rotations and projections are H^1 isometries/contractions, so ||dA/dtau||_(H^1)<=2 sqrt(2) C0 U Z <= V uniformly. No bound on derivative in the laboratory frame is needed.
3. In the interaction picture, sqrt(Omega_m) B'_m = -i/2 sum_(|i-j|=m) conj(A_i) A_j exp(i (Omega_m+e_i-e_j)tau/g). The phase detuning is nonzero: e_i-e_j integer, and the closest integer to Omega_m is m (Omega_m-m<=sqrt(2)-1<1/2). Thus |Delta|^-1 <= (Omega_m+m) <= (sqrt(2)+1)m. This bound grows linearly with m; there is NO uniform detuning gap.
4. Integrate each exponential by parts in tau before taking any absolute values. Put r_m=sum_i |A_i||A_(i+m)| and s_m=sum_i (|A'_i||A_(i+m)|+|A_i||A'_(i+m)|). The two directions in the pair sum cancel its prefactor 1/2 in the absolute bound. For m>=1,
sqrt(Omega_m)|B_m(tau)-B_m(0)| <= g (sqrt(2)+1)m [r_m(tau)+r_m(0)+integral_0^tau s_m(v)dv].
The correlation sequences are convolutions of nonnegative magnitudes with their reflections. Thus ||m r_m||_2<=2 C0 U² and ||m s_m||_2<=4 C0 U V. By Minkowski, Z<=g (sqrt(2)+1)[4 C0 U²+4 C0 U V L] when B(0)=0. Substitute this improved Z into step 2 and integrate to obtain the stated A estimate. All constants explicit in E0,L; no small-divisor cutoff, uniform finite energy is the indispensable hypothesis. With nonzero initial B the estimate on B-B(0) still holds under the same initial-energy bound, but wave decoupling need not follow.

Physical prediction: for a circular quadratic or integer cubic envelope with independently calibrated massive mechanical branch and initial mechanical rest, the maximum mechanical free-energy fraction (normalized by the fixed energy unit, or by a nonzero fixed initial total energy) shrinks quadratically in g over fixed slow observation time, even at increasing resolved mechanical bandwidth. Compare massless Omega=m, where odd-mode resonances may retain O(1) mechanical energy, and independently shifted real wave frequencies, where the integer-based detuning premise is absent. A material with wave coefficient sqrt(10)/3 permits exact massive m=3 resonance (i+j=±1); this is an intentionally engineered positive control, not a fitted zeta spectrum. The PS36 fixed-cutoff averaging proof then yields a nonzero slow-time B_3 for preparations with nonzero corresponding initial density overlap. Thus massive branch and conservation alone do not suffice. No prime selection, RH or new universal law follows. The theorem does not say that every random dispersion must resonate or that finite measured suppression identifies arithmetic. Model is an envelope/elastic approximation, not a full causal hyperbolic scattering PDE. No laboratory data.

## Executed local numerical receipts
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, 201 samples, tau<=.6, M=2N. Broadband finite-energy preparation with amplitude (1+|n|)^-1.8 and phase .31 n² (arbitrary nonfitted preparation, same rule in all controls). The initial energy is uniformly bounded for quadratic/random/tuned spectra as N grows; cubic control's preparation does NOT have a uniform cubic energy bound (sum n³ n^-3.6 diverges); cubic theorem requires separately energy-bounded preparation and finite-cutoff control is only illustrative.
First process hit wall-clock timeout during cubic N=8,g=.02; 15 completed integrations with output before timeout, no result attributed to incomplete solve. Second process completed four random/tuned and three tight tolerance repeats. Total 22 completed. All completed assertions on drift passed. Largest completed energy drift 8.166e-7 (cubic N8 g=.04), norm drift 1.673e-9. Largest tight-repeat drift 6.197e-10. The following measured maxima Z (sqrt free mechanical energy) and ||A-A0||H1, g=.04 then .02:
massive N4: (.05189616,.01102211),(.02712148,.00555411)
massive N8: (.05161102,.01093074),(.02698048,.00550788)
massive N12: (.05155642,.01091328),(.02695192,.00549906)
acoustic N4: (.13892399,.04425437),(.14190325,.03983141)
acoustic N8: (.13817425,.04388960),(.14113737,.03950246)
acoustic N12: (.13802980,.04381931),(.14098962,.03943930)
cubic N4: (.05192712,.01097784),(.02617582,.00547042)
cubic N8 g=.04 only: (.05163970,.01088684)
random N4: (.04083355,.00794240),(.02265563,.00464324)
tuned N4: (.05866146,.01389909),(.03356889,.00672663).
Tight repeats N4 g=.02 massive Z=.0271214809503, cubic .0261758182475, tuned .0335688926732; max corresponding wave discrepancy from coarse <3e-10. Tuned positive control is not numerically resolved into its asymptotic resonant regime here: finite-g nonresonant effects remain, do not infer its limiting value from these runs. No cutoff-uniform empirical extrapolation; theorem, not finite simulation, supplies uniformity. No CI or lab validation.

Reproduction of completed calls (initial timed-out call excluded):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import convolve
def run(N,g,kind,tol=2e-9):
 n=np.arange(-N,N+1);m=np.arange(1,2*N+1);J=len(n);M=len(m)
 O=np.sqrt(1+m*m) if kind!='acoustic' else m.astype(float)
 rng=np.random.default_rng(3703)
 e=n*n if kind in ('massive','acoustic','tuned') else abs(n)**3 if kind=='cubic' else n*n+np.r_[0,rng.uniform(-.3,.3,N)][abs(n)]
 if kind=='tuned':e=n*n*np.sqrt(10)/3
 a0=(1+abs(n))**(-1.8)*np.exp(.31j*n*n);a0=a0/np.linalg.norm(a0)
 z0=np.r_[a0,np.zeros(M,complex)]
 def rhs(t,z):
  a,b=z[:J],z[J:];q=np.sqrt(2/O)*b.real
  Q=np.r_[q[::-1],0,q]/np.sqrt(2)
  d=np.sqrt(2)*np.correlate(a,a,'full')[J:J+M].real
  return -1j*np.r_[e*a+g*convolve(a,Q,mode='same',method='direct'),O*b+g*d/np.sqrt(2*O)]
 s=solve_ivp(rhs,(0,.6/g),z0,t_eval=np.linspace(0,.6/g,201),method='DOP853',rtol=tol,atol=tol*.01);assert s.success
 a,b=s.y[:J],s.y[J:];d=np.array([np.sqrt(2)*np.correlate(x,x,'full')[J:J+M].real for x in a.T]).T
 H=e@abs(a)**2+O@abs(b)**2+g*np.sum(np.sqrt(2/O[:,None])*b.real*d,axis=0)
 drift=max(abs(H-H[0]));nd=max(abs(np.sum(abs(a)**2,axis=0)-1));B=np.sqrt(O@abs(b)**2)
 A=a*np.exp(1j*e[:,None]*s.t);err=np.max(np.sqrt((1+n*n)@abs(A-a0[:,None])**2));assert drift<2e-6 and nd<2e-7
 return max(B),err,drift,nd
for k in ('massive','acoustic'):
 for N in (4,8,12):
  for g in (.04,.02):print(k,N,g,run(N,g,k),flush=True)
for N,g in [(4,.04),(4,.02),(8,.04)]:print('cubic',N,g,run(N,g,'cubic'),flush=True)
for k in ('random','tuned'):
 for g in (.04,.02):print(k,4,g,run(4,g,k),flush=True)
for k in ('massive','cubic','tuned'):print('refined',k,4,.02,run(4,.02,k,2e-11),flush=True)
~~~

RESUME HERE: manager audit cutoff-independent energy coercivity, correlation bounds and detuning argument. This closes PS36's specific ultraviolet loophole on the first slow time for stated integer dispersion. It does not establish prime physics. Retire repeated finite resonance scans; next investigate whether a genuinely local finite-speed wave system with dynamically generated (rather than stipulated) dispersion admits an observable that discriminates multiplicative arithmetic from generic correlations. No routine notification warranted.
