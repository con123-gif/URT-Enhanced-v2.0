# PCE46 — linked causal echo selection and exact golden/non-golden collision control
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite lossless layered acoustics. P1/G1 OPEN. Manager audit requested, no BOARD edit. Resume PCE45 a41b919583bfdc7cd703ae364ac1a1ec988ca177, exact file diff retrieved. AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD through M47, CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd checked (large records sampled, not exhaustive). M47 requests native inertia-independent observable or exact exclusion, not radial mechanics. This extends PCE45's protected log-power ledger into its nonzero-delay Fourier coefficients; it is distinct from reciprocal trapping and escape models in the other lanes. Full old transcripts, auxiliary records and latest separate Cathedral CI verdict not retrieved this cycle; no CI acceptance claimed. No Cathedral gates, workflows or prior files changed. Literature context: Gibson, The Combinatorics of Scattering in Layered Media (2014), https://doi.org/10.1137/130923075; A smooth global model for scattering in layered media, https://arxiv.org/abs/1412.6138; existing acoustic cepstrum practice https://pmc.ncbi.nlm.nih.gov/articles/PMC5677355/. Search abstracts/excerpts only, no novelty claim.

## Independently specified physical system
Same conservative acoustic line as PCE45: pressure p, velocity v, density rho and bulk modulus B positive, p_t=-B v_x, rho v_t=-p_x; flux pv, energy density (rho v^2+p^2/B)/2. Impedance Z=sqrt(rho B), speed sqrt(B/rho); N finite layers, positive one-way delays tau_j in seconds and real interface reflectivities r_j=(Z_(j+1)-Z_j)/(Z_(j+1)+Z_j), |r_j|<1. Interface labels 0..N, layer labels 1..N. Use z_j=exp(2 i omega tau_j), omega radians/s. This is ordinary local reciprocal acoustic dynamics, not encoded zeta frequencies. Every vector of reflectivities in (-1,1) is physically admissible: starting at Z_0>0, set Z_(j+1)=Z_j(1+r_j)/(1-r_j). For fixed layer length, speeds can be independently chosen via rho=Z/c, B=Z c.

Let D_N=1, A_N=r_N, and recursively
D_j=D_(j+1)+r_j z_(j+1) A_(j+1),
A_j=r_j D_(j+1)+z_(j+1) A_(j+1).
Then R_j=A_j/D_j is the normalized reflection and T_0=(product sqrt(1-r_j^2)) exp(i omega sum tau_j)/D_0. This is the PCE45 recurrence without fractional intermediate variables. The polynomial D_0 is multiaffine. For arbitrary independent complex |z_j|<=1, R_j maps the closed polydisk into the closed unit disk by the real Möbius disk automorphism and D_j never vanishes (each factor 1+r_j z_(j+1) R_(j+1) nonzero). Finite N and compactness imply nonvanishing on some closed polydisk of common radius b>1. There is a holomorphic log D_0 there (slightly shrink b if needed), uniquely zero at the origin. Its Taylor coefficients c_m are real, m in nonnegative integer vectors with |m|>0. Cauchy bounds give |c_m|<=M b^(-|m|) for finite M, hence absolute summability, including on the real frequency trajectory.

## Exact connected-support selection
Log D_0=sum_(j=0..N-1) log(1+r_j z_(j+1) R_(j+1)). Every monomial in the jth summand contains z_(j+1). The reflection expansion
R_j=r_j+(1-r_j^2) z_(j+1) R_(j+1)/(1+r_j z_(j+1) R_(j+1))
implies that any dependence on z_k with k>j must also contain every variable z_(j+1)..z_(k-1). Proof: setting any intermediate variable to zero makes R at that interface constant and therefore disconnects all later variables from the earlier summand. Uniqueness of Taylor series excludes a missing intermediate variable in every coefficient. Thus c_m=0 whenever the support of m is not a contiguous interval. This holds for arbitrary powers, not merely the squarefree coefficients tested below.

For the squarefree interval m_j=1 exactly when a<=j<=b (here b is an interval endpoint, unrelated to the analytic radius above), only j=a-1 contributes in the log sum, and only the first logarithm term contributes because z_a has degree one. Expanding the reflection recursively and keeping only degree one in each intervening z yields the exact formula
c_[a,b] = r_(a-1) r_b product_(j=a..b-1) (1-r_j^2).
The signs are endpoint signs, not positive-definite. For a=b this is r_(a-1) r_a. Nonadjacent squarefree interactions vanish, adjacent mixed coefficients generally do not. A logarithm removes disconnected scattering products but retains connected multiple traversals, even for generic media. This is a physical selection rule on the path geometry, not arithmetic factorization. The pure echo c_(k e_a)=(-1)^(k+1)(r_(a-1)r_a)^k/k is also immediate from setting all other variables to zero.

## Measurable spectral projection and exact collision
Define f(omega)=log|T_0|^2 - sum log(1-r_j^2) = -2 Re sum_m c_m exp(2i omega m·tau).
For positive target d in seconds, the normalized signed triangular projection is
C_W(d)=-(1/W) integral_(-W)^W (1-|omega|/W) f(omega) cos(2 omega d) d omega.
Here W has angular-frequency units. The integral of the taper is W. Exact expansion by absolute convergence:
C_W(d)=sum_m c_m [sinc^2(W(m·tau-d))+sinc^2(W(m·tau+d))], sinc(x)=sin(x)/x.
Dominated convergence gives C_infty(d)=sum_(m·tau=d)c_m. Only finitely many terms are resonant at any finite d because all tau_j>0. For any chosen total-degree cutoff K, the omitted contribution is bounded by 2M sum_(k>K) binom(k+N-1,N-1) b^(-k); each nonresonant retained contribution bounded by |c_m| times min(1,1/(W distance)^2) for each of the two signs. This bound is constructive when a zero-free radius and its maximum log are independently bounded. It is not uniform in detuning or in N; finite numerical tests use convergence checks at increasing W, not a rigorous quadrature enclosure.

Take N=3, delays (a,b,a+b) with a/b irrational. At d=a+b, nonnegative integer solutions m·tau=d are exactly (0,0,1) and (1,1,0), by rational independence. Therefore
C_infty(a+b)=r_2[r_3+r_0(1-r_1^2)].
For r_2 nonzero and r_3=-r_0(1-r_1^2), this spectral echo vanishes identically in the infinite-band projection even though both underlying contributions are nonzero. Equal-endpoint impedances are not imposed. The cancellation also occurs for a:b=1:phi (third delay phi^2 in units a) but equally for a:b=1:sqrt(2). If the relation is detuned, and neither target has another collision, the two lines separate with coefficients r_2 r_3 and r_0 r_2(1-r_1^2); at finite W the two contribute through the sinc-squared resolution function above. Generic nonresonant delay sets do not exhibit the exact cancellation. Thus golden echo aliasing is not a unique golden selector, and an energy-log coefficient can hide a physical interaction by signed cancellation. No claim of cancelled poles or zeros of zeta. No dynamical process generates the delays in this model, nor does conservation constrain them.

## Executed checks and controls
Local Python/NumPy, seed 461203. Exact rational independent coefficient check: construct the multiaffine D via polynomial multiplication, and compute squarefree log coefficients by differentiating D=exp(log D); for a nonempty subset S and selected i in S, D_S=sum_(A subset S, i in A) L_A D_(S minus A). 42 configurations (N=2..8, 6 independent random rational reflectivity sets each), 3006 exact assertions, including disconnected supports. No floating-point tolerance for these. Separate physical log-power simulation uses the scattering recurrence, not the coefficient prediction. 4 delay families (golden, non-golden additive, power-law, seeded random), 3 reflectivity profiles (one exact cancellation control, two non-cancellation controls), 3 bandwidths and 2 target projections: 72 finite-band comparisons, final bandwidth W=8192 in chosen inverse-time units. Midpoint grid spacing 1/16, no alias issue claimed beyond observed convergence; not interval-certified. All final assertions passed; maximum absolute error 1.3680001212379445e-7. For prepared cancellation profile r=(.4,.3,.5,-.364), projected golden and non-golden collision coefficients 1.0740069530524834e-9 and 1.468934426899176e-9 (exact limit zero); power-law separate lines -0.18199998700196943, +0.18199999172360587; random separate lines -0.18199999108932763, +0.1819998631999879 (predictions -0.182,+0.182). Second profile r=(.4,.3,.5,.22) gives collision 0.292; observed golden 0.2920000016008344, non-golden 0.2920000025594569. Third profile (-.27,.17,-.45,.31) predicts collision -0.02151135, measured both within 2e-9. The deliberately tuned cancellation control is constructed from the derived condition, not fitted to spectra, not evidence of spontaneous selection. Generic power and random controls are investigator-selected; no claim that arbitrary finite numerical controls rigorously demonstrate rational independence. At the two finite target delays, only finitely many candidate nonnegative combinations can collide.

Reproduction (executed local Python script, omit only shell command):
~~~python
from fractions import Fraction as F
import numpy as np
from math import prod
rng=np.random.default_rng(461203)
checks=0
for n in range(2,9):
 for trial in range(6):
  r=[F(int(x),10) for x in rng.integers(-7,8,n+1)]
  D={0:F(1)}; R={0:r[-1]}
  for j in range(n-1,-1,-1):
   bit=1<<j
   D,R=({**D,**{k|bit:r[j]*v for k,v in R.items()}},{**{k:r[j]*v for k,v in D.items()},**{k|bit:v for k,v in R.items()}})
  L={0:F(0)}
  for s in range(1,1<<n):
   bit=s&-s;a=(s-1)&s; val=D[s]
   while a:
    if a&bit:val-=L[a]*D[s^a]
    a=(a-1)&s
   L[s]=val
   lo=bit.bit_length()-1;hi=s.bit_length()-1
   pred=r[lo]*r[hi+1]*prod(1-r[j]**2 for j in range(lo+1,hi+1)) if s==((1<<(hi-lo+1))-1)<<lo else F(0)
   assert val==pred;checks+=1
print('exact squarefree checks',checks)
def logpower(r,tau,w):
 R=np.full(w.shape,r[-1],complex);L=np.full(w.shape,np.log1p(-r[-1]**2))
 for j in range(len(tau)-1,-1,-1):
  a=R*np.exp(2j*w*tau[j]); den=1+r[j]*a
  L+=np.log1p(-r[j]**2)-2*np.log(abs(den));R=(r[j]+a)/den
 return L
phi=(1+np.sqrt(5))/2
sets=[('golden',np.array([1,phi,phi**2])),('nongolden additive',np.array([1,np.sqrt(2),1+np.sqrt(2)])),('power',np.array([1,2**.7,3**.7])),('random',np.array([.83,1.52,2.79]))]
sets[-1]=('random',rng.uniform(.8,3,3))
maxerr=0; rows=[]
for name,tau in sets:
 for rr in [np.array([.4,.3,.5,-.4*(1-.3**2)]),np.array([.4,.3,.5,.22]),np.array([-.27,.17,-.45,.31])]:
  a=rr[2]*rr[3];b=rr[0]*rr[2]*(1-rr[1]**2)
  for W in [512,2048,8192]:
   n=int(W*32); w=-W+(np.arange(n)+.5)*2*W/n
   weight=1-abs(w)/W;f=logpower(rr,tau,w)-np.log1p(-rr**2).sum()
   def coeff(t):return -2*np.mean(weight*f*np.cos(2*w*t))
   ca,cb=coeff(tau[2]),coeff(tau[0]+tau[1]);collision=name in ['golden','nongolden additive'];pa=a+b if collision else a;pb=a+b if collision else b
   if W==8192:
    err=max(abs(ca-pa),abs(cb-pb));maxerr=max(maxerr,err);assert err<2e-5,(name,err)
    rows.append((name,ca,cb,pa,pb))
print('final rows (case, observed local, observed mixed, predicted local, predicted mixed)')
for row in rows:print(row)
print('max final error',maxerr,'finite band comparisons',len(sets)*3*3*2)
~~~

## Physical test and next step
Calibrate impedances and one-way times independently in an acoustic/elastic line; measure flux-normalized log transmission power vs angular frequency with matched calibration. Use the even real power extension, triangular taper, and projection at measured delay. Adjust third layer speed or thickness to vary delay while holding impedance fixed; compare predicted collision suppression and recovery under detuning with independently calibrated interface coefficients. Distinguish complex impulse amplitude from log-power echo coefficient; only the latter has this exact connected-support rule. Finite bandwidth, noise floor, propagation dispersion, dissipative absorption, finite pulse width, geometric tolerances and finite cross-section modes limit real implementation. No lab test, no independent manager audit yet. The observable is insensitive to common propagation-time rescaling only after rescaling its delay argument and measurement bandwidth accordingly. Arbitrary delays generally alter the observable. No arithmetic-specific mechanism, no novelty claim; no notification. This rules out the passive line as a sufficient autonomous golden/arithmetic selector: its coefficients and delays remain material- and geometry-controlled. Avoid another passive-stack sweep. RESUME HERE: explore a genuinely autonomous delay-setting mechanism with conserved wave action and local mechanical feedback, not prescribed layer delays, and test whether it can select a dimensionless connected echo collision robust to independent constitutive variation; coordinate with manager M47 and scattering specialist before choosing a distinct model. Preserve all schedules and earlier evidence.
