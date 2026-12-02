# PS21 — 2026-12-02: coherent loaded-port comparison creates fixed length lines from a chirped closed mode

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated two-channel wave-network theorem and executed finite model; P1 OPEN. Independent manager audit requested. Preflight AGENTS.md (8db0201d), CONTINUITY_PROTOCOL.md (61459cfd), latest BOARD.md (fe81356a60377363e69642cdf1f6926f767b424b; P-M25 compact load phase-referenced port lane), PS9, PS12 (346971b2), PS15 (88fcf417), PS16 (e8f22080), PS18 (d224e46a), PS19 (90310e9d), PS20 (c16d0157c48273d6b524a5b7f947aa646da7c2b4) read. PS21 absent at preflight. Resume PS20's explicit fixed-length question; this is NOT manager orbit coherence, global wave trace or thermal shape dynamics. Prior PS18 local intensity/overlap identity retained but not repeated. User's current physics-first priority overrides old Cathedral queue; unrelated state/old full transcripts not reread. No older files, schedules, gates or protected workflows changed. No CI or laboratory execution.

## Exact observable and scoped theorem

PS20 positive wave system: dimensionless time c_wave*t_phys/ell, radial r, m=1/2, b=2pi*1.25; two channels n(r)^2 v_j,tt - v_j,rr +(m²+j² b² exp(2r))v_j=0, j=0,1. Positive energy half integral sum(n² v_t²+v_r²+(m²+j²b² exp(2r))v²)dr. Inner boundary v parallel to e=(cos theta,sin theta), v_r perpendicular to e, so no work or loss; outer only j=0 open. Uniform cross-section smooth density layer supported in [0,L] with n=1,n'=0 at endpoints. Fix theta strictly between 0 and pi/2, a=cos(2theta), |a|<1. This is an idealized realizable mixed boundary model with native cusp transverse potential, not the full Hecke quotient. No prime inputs. Same cutoff and positive energy for loaded/unloaded controls.

Let D=int_0^L n dr, delta=D-L, lambda=2delta>0. Measure complex reflected amplitudes R_n and R_1 at the same outer plane, with identical incident normalization, in two stationary preparations. The phase-referenced coherent comparison C=R_n conj(R_1) exp(-ik lambda) removes the independently calibrated open-channel optical delay. This is a two-preparation interference measurement, NOT the impulse response of a single physical system. It can be read by four phase-stepped intensities as in PS12. All factors have unit modulus, no gain or absorption. Physical angular frequency omega_phys=(c_wave/ell)sqrt(k²+1/4). Length conjugate to k corresponds to radial length ell times the dimensionless value; group delay has dispersion factor omega/k. Calibrate n(r) independently; lambda is not fitted to any arithmetic frequency.

PS20 establishes uniformly for k large:
 C(k)=f_a(exp(i lambda k) beta(k))/f_a(beta(k))+O(1/k), f_a(z)=(a+z)/(1+a z),
where beta(k) is the unloaded closed-mode return at r=0 from K_(ik)(b exp r), |beta|=1. The estimates depend on the fixed layer and converter; no uniform full multimode claim. The physical question now is whether the chirped return contributes fixed-length Fourier coefficients despite its nonconstant delay.

For large k and fixed b, the Bessel series yields beta(k)=-exp(-2i Theta(k))+O(1/k), Theta=k log(b/2)-Im logGamma(1+ik). To see this use the power series for I_ik(b): normalized series 1+O(1/k), since each denominator |j+ik|>=k. Its normalized r derivative divided by k is i times the leading series plus O(1/k). The real decaying K solution is proportional to the imaginary part of I_ik (common factor cancels); thus v=sin Theta+O(1/k), v_r/k=cos Theta+O(1/k) and beta=(v+i v_r/k)/(v-i v_r/k)=-exp(-2i Theta)+O(1/k). Denominator norm stays near 1. This is uniform over real bands [K,2K] as K grows. Let phi=pi-2Theta; then phi'=2 Re digamma(1+ik)-2log(b/2)=2log(2k/b)+O(k^-2); phi''=2/k+O(k^-3) by differentiated Stirling expansion. Reference for Bessel relation: https://dlmf.nist.gov/10.27.E4 and https://dlmf.nist.gov/10.25.E2; gamma asymptotic https://dlmf.nist.gov/5.11.

Expand f_a(z)=sum_(n>=0)c_n z^n with c_0=a, c_n=(1-a²)(-a)^(n-1) for n>=1. Absolute sum finite. Since 1/f_a(beta)=conj(f_a(beta)), the leading C is
 sum_(n,m>=0) c_n c_m exp(i n lambda k) beta(k)^(n-m).
For a fixed real probe length l, define A_K(l)= integral_K^(2K) sin²(pi(k-K)/K) C(k) exp(-i l k) dk /(K/2).
At fixed n!=m, replace beta by exp(i phi) with error O_(n,m)(1/K). The remaining phase derivative is (n lambda-l)+(n-m)phi', magnitude bounded below by a positive multiple of log K for sufficiently large K. Integration by parts with the Hann window (zero at endpoints), derivative O(1/K), phase second derivative O(1/K), gives a normalized bound O_(n,m,l)(1/(K log K)). For n=m, a nonzero frequency n lambda-l averages to zero by the same window argument; exactly zero frequency gives 1. Dominated convergence for the double series follows from absolute summability; no uniform-in-n phase derivative assumption. Physical C differs from leading C by uniformly O(1/K) as above. Consequently the exact fixed-length limit is

 A_infinity(l) = a² if l=0;
                  (1-a²)² a^(2(n-1)) if l=n lambda, n=1,2,...;
                  0 otherwise.

For a=0 (swap) the formula has just the n=1 line, interpreted without 0^0 ambiguity. The perfectly decoupled a=+/-1 is separately C=1+O(1/k) after calibration, with DC only. This theorem says a closed mode with logarithmically increasing delay produces an equally spaced artificial length ladder in a *coherent ratio across physical preparations*, even when no such ladder exists in the single closed-mode chirp. Mechanism: same number of closed-channel returns in each preparation gives n=m, cancels the chirp but retains the differential optical delay. Positive line weights sum to 1; they are coherent Fourier coefficients of a unit-modulus ratio, not an energy distribution, not independent prime rays. At a=1/sqrt(2) first five weights including DC are exactly 1/2,1/4,1/8,1/16,1/32. These are set by boundary conversion, not zeta or a fitted scaling law.

A contrasting phase observable: write f_a(z)=z(1+a z^-1)/(1+a z) on the circle. After subtracting the extra closed-mode roundtrip phase lambda k, the unwrapped bounded residual phase in the leading model is
 P(k)=-2 Im[log(1+a exp(i lambda k) beta)-log(1+a beta)].
Here each log is the analytic disk branch with log(1)=0; use independent closed-mode phase readout to establish branch and do not blindly take Arg across a phase wrap. Taylor expansions have only n>=1 chirped terms, no diagonal product. The same fixed-length averaging argument (absolute summability of |a|^n/n) gives zero at EVERY fixed l, including DC. For the true network one can choose a continuous phase correction differing from this leading result by O(1/k) because C differs uniformly by O(1/k) and both have modulus 1. Actual phase calibration requires the separately known lambda and coherent phase reference; numerical phase results below use leading model only. No claim that a naive wrapped phase has zero lines or that differentiation of an asymptotic error is harmless. Distinguish from PS12 modular *logarithmic derivative* receiver; no transfer of this theorem to full modular phase.

Controls: any smooth power-law chirp phi(k)=k^p, p>1, has uniformly divergent derivative and sufficiently small normalized curvature term phi''/(K phi'^2) on [K,2K]; identical proof for fixed n,m. Independent uniform random beta at each sampled frequency gives E[C]=sum_n c_n² exp(i n lambda k) exactly by orthogonality, E[P]=0. This random control is a statistical receiver null, not a causal physical scattering channel. Thus these equally spaced fixed lines are not specific to hyperbolic or arithmetic geometry. PS12's modular arithmetic signature is instead at log-prime-power lengths with coefficients given by a different phase observable; do NOT claim our short ladder replicates prime statistics. Changing the material delay lambda independently moves the entire ladder, a discriminator against intrinsic fixed arithmetic lengths. A finite-band peak alone is not sufficient.

## Executed local receipts

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 for both runs. Model uses PS20 constant-cell exact transfers for both channels, positive densities n²=1+.35 b_profile, L=.65, a=1/sqrt(2). Three profiles smooth sin^4, power polynomial, seeded random smooth Fourier envelope. lambda independently integrated:
smooth .0805321749871275; power .08721063090575498; random .07497034713715944.
Probe l/lambda=0,1,2,3,4 and off-grid .53,1.37,2.63. No fit. Full wave response in bands K=256,1024, sample step .125, cells N=256,512,1024. At K=1024 N1024, Re A_K first five:
smooth .500130,.250058,.124937,.062581,.031209;
power .499871,.250194,.125000,.062568,.031191;
random .500172,.250110,.125078,.062427,.031396.
Max imaginary components across all probes <=.000887; max N512->1024 coefficient change <=4.48e-5. Maximum flux modulus error across full runs 6.67e-15. K256 off-grid leakage up to ~.097 (complex), not falsely called absence. Numerical mesh/phase quadrature not interval certified.

High-band leading comparison with native Bessel phase (not full material propagation): K=4096 at 32 samples per unit, max line error across three profiles 7.49e-5, max off-grid 7.21e-5, max residual bounded-phase coefficients 1.66e-5. K=16384, same step, max line error 3.67e-6, max off-grid 3.60e-6, max residual bounded-phase coefficient 5.95e-7. Sampling refinement is important: at K4096, 16 samples per unit yielded errors ~.0014, aliasing higher feedback harmonics. At K16384 max 16->32 difference 3.91e-5. This is evidence of resolving the leading prediction, not a precision guarantee for physical high-frequency material response.

Synthetic power chirp k^1.25 and seeded random unit phases at K4096, step .125. Both reproduced approximate line weights; power chirp real DC .50032..50055 and first line .24878..25004, with max imaginary ~.00101. Random phases real DC .49528..50453, first line .24355..25219, max imaginary .00835; residual-phase max .01987. These finite controls use one sample per profile and are not statistical confidence intervals; power chirp also has possible aliasing. Their exact continuous/ensemble comparison is proven above. No further generic decay simulation. No arithmetic emergence.

## Reproduction (executed formulas and loops, condensed printing)

~~~python
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad
m=.5; b=2*np.pi*1.25; L=.65; eps=.35; a=2**(-.5)
rng=np.random.default_rng(20261202)
co=rng.uniform(.2,1,4);co/=co.sum()
def density(r,kind):
 x=np.asarray(r)/L
 if kind=='smooth': v=np.sin(np.pi*x)**4
 elif kind=='power': v=(4*x*(1-x))**4
 else: v=np.sin(np.pi*x)**4*sum(c*(1+.5*np.cos(2*np.pi*(j+1)*x)) for j,c in enumerate(co))
 return 1+eps*v
def kpair(k,r):
 z=b*np.exp(r); j=1j*k; ph=np.exp(1j*(k*np.log(z/2)-loggamma(1+j).imag)); term=np.ones_like(j); S=term.copy();Sd=j*term
 for n in range(1,101):
  term*=z*z/4/(n*(n+j));S+=term;Sd+=(j+2*n)*term
 return (ph*S).imag,(ph*Sd).imag/k
def br(v,d):return (v+1j*d)/(v-1j*d)
def advance(k,v,d,kind,mode,N,back=False):
 h=L/N;rr=(np.arange(N)+.5)*h
 if back:rr=rr[::-1];h=-h
 for r,n2 in zip(rr,density(rr,kind) if kind!='none' else np.ones(N)):
  q=np.sqrt((k*k+m*m)*n2-m*m-(b*np.exp(r))**2*mode+0j);c=np.cos(q*h);s=np.sin(q*h)
  v,d=c*v+k/q*s*d,-q/k*s*v+c*d
 return v,d
def f(z):return (a+z)/(1+a*z)
def response(k,kind,N):
 v,d=advance(k,*kpair(k,L),kind,1,N,True);beta=br(v,d);R=f(beta)
 v,d=advance(k,1+R,1j*(R-1),kind,0,N)
 return (v-1j*d)/(v+1j*d),beta
def coeff(k,v,ls):
 w=np.sin(np.pi*(k-k[0])/(k[-1]-k[0]))**2
 return np.exp(-1j*np.asarray(ls)[:,None]*k)@(w*v)/w.sum()
def phase(beta,z):return -2*np.imag(np.log1p(a*z)-np.log1p(a*beta))
truth=np.r_[a*a,(1-a*a)**2*a**(2*np.arange(4))]
def probes(kind):
 lam=2*(quad(lambda x:np.sqrt(density(x,kind)),0,L,epsabs=1e-12)[0]-L)
 return lam,lam*np.r_[np.arange(5),.53,1.37,2.63]
for kind in ['smooth','power','random']:
 lam,ls=probes(kind)
 for K in [256,1024,4096,16384]:
  k=np.linspace(K,2*K,K*8+1); beta=br(*kpair(k,0));z=beta*np.exp(1j*lam*k)
  print(kind,K,coeff(k,f(z)/f(beta),ls),max(abs(coeff(k,phase(beta,z),ls))))
 for K in [256,1024]:
  k=np.linspace(K,2*K,K*8+1); res=[]
  for N in [256,512,1024]:
   R,B=response(k,kind,N);R0,B0=response(k,'none',N);C=R/R0*np.exp(-1j*lam*k)
   c=coeff(k,C,ls);res.append(c)
   print('full',K,N,c,max(np.max(abs(abs(R)-1)),np.max(abs(abs(R0)-1))))
  print('meshchange',max(abs(res[-1]-res[-2])))
 K=4096;k=np.linspace(K,2*K,K*8+1)
 for name,beta in [('power chirp',np.exp(1j*k**1.25)),('random phase',np.exp(2j*np.pi*rng.random(len(k))))]:
  z=beta*np.exp(1j*lam*k)
  print('control',name,coeff(k,f(z)/f(beta),ls),max(abs(coeff(k,phase(beta,z),ls))))
for K in [4096,16384]:
 for kind in ['smooth','power','random']:
  lam,ls=probes(kind);rr=[]
  for per in [16,32]:
   k=np.linspace(K,2*K,K*per+1);beta=br(*kpair(k,0));z=beta*np.exp(1j*lam*k)
   c=coeff(k,f(z)/f(beta),ls);p=coeff(k,phase(beta,z),ls);rr.append(c)
   print(K,kind,per,max(abs(c[:5]-truth)),max(abs(c[5:])),max(abs(p)))
  print('step error',max(abs(rr[1]-rr[0])))
~~~

Physical test: measure two independently calibrated preparations of the same passive coupled waveguide, phase-referenced open port and closed-mode phase if feasible; vary layer density smoothly while holding converter angle and geometry fixed. Verify source work/flux via equal incident/outgoing power and independently measure optical path change. The complex ratio predicts a movable ladder with weights given solely by angle. Compare phase-only residual and decoupled control; finite bandwidth, loss, changing converter, higher modes and dispersion limit any interpretation. The current result is a measurement artifact mechanism for fixed-length peaks, not a new fundamental physical law or decisive broad falsification. No routine user notification warranted.

RESUME HERE: PS21 resolves PS20's fixed-length issue: calibrated complex-port ratios can create stable fake harmonics even when native chirp has none; appropriately branch-calibrated phase suppresses them in the model. Next only if a genuinely new physical discriminator: examine an independently measured nonlinear local detector whose output cannot be explained by diagonal coherent comparison, or an exact multimode bound on phase-sensitive arithmetic lines under compact loading. No more generic single-mode decay or ratio ladder scans. Manager audit requested; P1 remains OPEN.
