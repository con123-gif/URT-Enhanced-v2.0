# Zero exclusion — transfer audit and unconditional tail estimate (2026-12-01)

Status: analytical derivation; independent audit pending. No RH proof, Lean run, numerical test or novelty claim. This is the new independent light-cone/log-time/spiral project only. AGENTS.md read (blob 8db0201da965541e0487d6dd1271e010bdaa0972); BOARD.md read (blob c3a5883fe802b5178b4b022c49185b0b08c1f13a). Dedicated directory listing before write contained BOARD.md and SPIRAL_INTERACTIONS.md, no prior Zero Exclusion file. Personal-context recovery: 1 Dec 06:23 prior H,K,h,tail claim; 30 Nov 19:09 prior boundary norm and autocorrelation claim; 30 Nov 19:13 prior lower bound, upper bound open. Raw numerical receipt not retrieved; do not use it. The present work audits those identities and adds an unconditional quantitative tail bound via classical zero-free region, not a standalone Mertens argument.

## Z1. Exact transform and pole audit

Set xi(s)=s(s-1) pi^(-s/2) Gamma(s/2) zeta(s)/2, with removable points filled. Let a_n=totient(n)/n, and K(t)=0 for t<=0; for t>0 set
K(t)=2 int_0^t (1-2u)e^(-u) [1-e^(-2(t-u))]^(-1/2) du.
K is bounded, continuous and K(0)=0: the second factor is 1 plus an L^1(0,infty) function with integrable v^(-1/2) singularity, and the first factor is bounded and L^1; continuity follows by local convolution, including O(sqrt(t)) at 0. Thus h(T)=sum_{n<=e^T} a_n K(T-log n), extended by zero to T<0, is continuous, locally finite, and O(e^T). For Re s>0 the substitution x=e^(-2v) gives
L[(1-e^(-2v))^(-1/2)](s)= B(s/2,1/2)/2.
The other convolution factor has transform 2(s-1)/(s+1)^2. Consequently
L K(s)=sqrt(pi) Gamma(s/2)/Gamma((s+1)/2) * (s-1)/(s+1)^2.
For Re s>1, absolute Fubini (bounded K, a_n<=1, convergent sum n^(-Re s)) yields
L h(s)=L K(s) sum_{n>=1} a_n n^(-s)
      =L K(s) zeta(s)/zeta(s+1)
      =H(s)=xi(s)/[(s+1)xi(s+1)].
The totient series follows by totient(n)/n=sum_{d|n}mu(d)/d and absolute Euler product. This is not an estimate of Mertens.
The apparent K pole at s=0 is canceled in H (H(0)=1), and the zeta pole at 1 is canceled (H(1)=xi(1)/(2xi(2)) !=0). The only poles of H are s=-1 (simple) and s=rho-1 where rho is a nontrivial zeta zero, with the same multiplicity: Re(rho-1)<0, so xi(rho-1) !=0; rho!=0. In particular, no cancellation of a shifted zero is possible. We use the classical nonvanishing on Re s=1 and functional equation/conjugation of xi, not RH. 

## Z2. Inversion, exact norm, conditional iff

Use Fourier convention F(omega)=int_R f(T)e^(-i omega T)dT and inverse 1/(2pi). At c=2 the inverse integral is absolutely convergent since H(c+it)=O((1+|t|)^(-3/2)), from the gamma ratio and absolutely convergent zeta quotient. Hence inverse yields continuous h(T). On any bounded sigma strip at |t|>=2, the rational and gamma factors in LK give O(|t|^(-3/2)). To move inversion to a=0 unconditionally, or to any fixed -1/2<a<0 under RH, use:
* Titchmarsh, 2nd ed., (3.11.8), p.60: reciprocal zeta O(log |t|) in a narrower classical zero-free region Re w>=1-c/log |t|. On RH, Theorem 14.2, (14.2.6), pp.336-337: reciprocal zeta O_epsilon(|t|^epsilon) uniformly Re w>=w0>1/2 (Euler series beyond 2). The latter input is used ONLY in RH=>tail direction.
* For a<=sigma<=0 the functional equation and Stirling yield |zeta(s)|<=C |t|^(1/2-sigma) log(2+|t|), since zeta(1-s)=O(log |t|) uniformly Re(1-s)>=1 in the bounded strip. For 0<=sigma<=1/4 the same reasoning with elementary Euler summation gives zeta(1-s)=O(|t|^sigma log(2+|t|)). For 1/4<=sigma<=2, Euler summation at N=ceil(|t|) gives zeta(s)=O(|t|^max(1-sigma,0) log(2+|t|)). To see both Euler bounds, use zeta(w)=sum_{n<=N} n^(-w)+N^(1-w)/(w-1)+O((1+|w|)N^(-Re w)/Re w) for Re w bounded away from zero; bound the finite sum by the integral. Uniformly on fixed strips, constants depend only on endpoints.
Thus H decays uniformly on horizontal segments a<=sigma<=2, and H(a+i.) is in L^2: for negative a use O(|t|^(-1-a+epsilon) log |t|), choose epsilon<a+1/2. For a=0 use the unconditional log reciprocal bound. For the positive sigma portion the bounds above give at least t^(-3/4+epsilon) log t (or t^(-3/4) log^2 t unconditionally). No poles in the strip in each stated case. Cauchy's theorem moves the truncated inverse integral to a. The horizontal integrals vanish at each fixed T as cutoff tends to infinity. Fourier-Plancherel gives convergence of the truncated inverse on line a in L^2(R) and a subsequence a.e.; equality to e^(-aT)h(T) follows from pointwise contour limit. This explicitly justifies causality and inversion, not holomorphy alone.

At a=0, xi(it)=xi(1-it)=conj(xi(1+it)), and xi(1+it)!=0. Thus |H(it)|^2=1/(1+t^2). Plancherel gives int_0^infty |h|^2=1/2 and int_R h(v)h(v+u)dv=e^(-|u|)/2 (real h, zero on negative axis). These recover the earlier claims; not new or sufficient for RH.

RH=> for every 0<b<1/2, int_0^infty e^(2bT)|h(T)|^2dT=(1/2pi)int_R |H(-b+it)|^2dt<infty, by a=-b inversion. Therefore E(T)<=C_b e^(-2bT). Conversely assume E(T)=O_epsilon(e^(-(1-epsilon)T)) for every epsilon>0. For each b<1/2 choose 0<epsilon<1-2b. Tonelli with e^(2bt)=1+int_0^t 2b e^(2bv)dv gives the weighted norm finite (h locally bounded). Its Laplace integral is holomorphic on Re s>-b, by Cauchy-Schwarz and local uniform domination, and agrees with H in Re s>1. Vary b up to 1/2: all poles rho-1 with Re rho>1/2 are excluded; symmetry proves RH. Thus the proposed criterion with every epsilon is indeed iff. Equivalently all weighted norms for 0<b<1/2 are finite. The exact endpoint weighted norm b=1/2 cannot be finite: it would imply RH by the preceding implication and hence a nontrivial zero at Re rho=1/2 (classical existence of nontrivial zeros). Near the corresponding boundary pole of order m>=1, H(-1/2+x+i Im rho) grows like x^(-m), contradicting the Cauchy-Schwarz bound O(x^(-1/2)) from that endpoint norm. This does NOT disprove E(T)=O(e^(-T)); a tail estimate at the endpoint and endpoint weighted integrability are different statements.

## Z3. New project estimate: unconditional stretched-exponential echo tail

The first unpaid estimate is a uniform large-T decay upper bound, not a further transform equivalence. We can actually pay part of it unconditionally, using classical zeta estimates rather than RH or Mertens:
E(T) <= C exp(-c1 sqrt(T)) for T>=1, some absolute c1,C>0.
Proof. Take R>=3, eta=c0/log(2+R), where c0>0 is sufficiently small to stay in the narrower classical zero-free strip of (3.11.8) for |t|<=R, and eta<1/4. Compact bounded heights are covered by shrinking c0: xi(1+it) has no zeros there, and the apparent zeta singularity at 1 is removable in H. For -eta<=sigma<=0 and |t|<=R, the functional equation and the reciprocal estimate used in Z2 give
|H(sigma+it)| <= C (1+|t|)^(-1+eta) log^2(2+|t|).
For |t| large this follows by multiplying O(|t|^(-3/2)), O(|t|^(1/2-sigma)log |t|), O(log |t|); on the bounded-height portion it follows from continuity on a compact zero-free rectangle. Constants independent of R. In particular vertical integral of |H(-eta+it)| over [-R,R] is O(log^3(2+R)), since (1+R)^eta is bounded. Define the actual band-limited inverse h_R(u)=(1/2pi)int_-R^R H(it)e^(itu)dt. Its global L^2 approximation error is exact:
||h-h_R||_2^2=(1/2pi)int_{|t|>R}dt/(1+t^2)<=1/(pi R).
For u>=T>0, move the finite contour to -eta (not the infinite contour; no claim of a fixed negative zero-free half-plane). Vertical side <= C e^(-eta u)log^3(2+R); horizontal sides <= C eta R^(-1+eta)log^2(2+R) <= C R^(-1)log^2(2+R), because e^(sigma u)<=1. Hence
int_T^(2T) |h(u)|^2 du
 <= C [ T exp(-2eta T) log^6(2+R) + T R^(-2) log^4(2+R) + 1/R ].
Set R=exp(sqrt(T)) (or max(3,that)). Then eta T>=c2 sqrt(T), and polynomial factors are absorbed into a slightly smaller exponential constant. Sum dyadically over intervals [2^j T,2^(j+1)T]; sum exp(-c3 2^(j/2)sqrt(T))<=C' exp(-c3 sqrt(T)) for T>=1, since sqrt(T)>=1 and 2^(j/2)>=1+(sqrt(2)-1)j. This proves the asserted unconditional estimate. No finite numerical data, RH, Mertens criterion, or fit enters. This is weaker than the target exponent linear in T, and not claimed new to literature. The estimate is direct in the transfer channel, with a concrete frequency-truncation error that uses the prior all-pass identity exactly.

## Source and dependency record

Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd ed., rev. D.R. Heath-Brown, OUP, pp.60 and 336-337, equations (3.11.8), (14.2.6), inspected scan at https://sites.math.rutgers.edu/~zeilberg/EM18/TitchmarshZeta.pdf (PDF indices 34 and 172). The classical zero-free region is also independently stated in Mossinghoff–Trudgian–Yang, Research in Number Theory 10 (2024) article 11, https://doi.org/10.1007/s40993-023-00498-y . Standard functional equation https://dlmf.nist.gov/25.4 ; beta identity, Stirling formula, elementary Euler summation, Fourier-Plancherel and Cauchy theorem. No old project sources or physical hypotheses enter. The conditional source is never used in Z3.

## RESUME HERE

G1 still OPEN: to obtain RH, prove int_T^(2T)|h(u)|^2 du <= C_epsilon exp(-(1-epsilon)T) for every epsilon>0 independently of zero location (dyadic summation then gives full tail). The classical contour route cannot give the required exponent without a fixed zero-free shift, which would be circular. The exact high-frequency error is paid; the unpaid contribution is the low-frequency signed arithmetic interference. Next action: derive a bounded-time, band-limited signed totient cross-term identity tied to the exact inverse h_R and estimate its off-diagonal cancellation, in coordination with CONE_ENERGY.md rather than duplicating that lane's Gram kernel. Re-use Z1-Z3; do not re-audit the same transform without a specific issue. No claim of RH closure or physical law; manager/editor own their files and audits.


## Z4 — 2026-12-01 14:19 UTC: finite signed feedback with paid high-frequency error; improved unconditional decay

Status: exact analytic derivation, independent audit pending. No numerical execution, CI, proof of RH or literature-novelty claim. Fresh AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; BOARD M2 blob 809fdef2bc5a986ea7bffa681c156f68173a9b8a; integration I1 OBLIGATIONS blob 0aaf8b0fcc5c9be232ed42750d742e473c32727b; AUDIT blob 13ce6d7ecf85bd1a320240c77e9ff9778c75a50a read. Resume Z3 rather than repeat Z1/Z2. The assigned M2 handoff is the finite signed feedback, not the manager's Bessel estimate. No prior file altered outside this owned lane.

### Z4a. Derivative spectrum and a genuinely finite convolution

Let f(u)=u h(u), zero for u<0. The Z3 estimate implies f in L² and L¹ by dyadic summation/Cauchy-Schwarz, and differentiation on Re s>0 (or its limit to the boundary by dominated convergence) yields Fourier f(t)=-H'(it) with the convention of Z2. Here H is the exact xi quotient. Independently, the classical zero-free and reciprocal estimates of Z2, Stirling and the functional equation give |H(s)| <= C |t|^(-1) log² |t| on disks |s-it|<=c/log |t| at |t| sufficiently large: the factors |t|^(±c/log|t|) are bounded, and elementary Euler summation controls zeta(1-s) on this narrow strip by O(log |t|). Shrink c to stay within the reciprocal-bound region. Cauchy's derivative estimate then yields |H'(it)| <= C |t|^(-1) log³ |t|. In particular for R>=3,
  int_(|t|>R) |H'(it)|² dt <= C R^(-1) log^6 R.  (Z4.1)
The integral bound follows by t=Rv and finite integral of v^(-2)(1+log v)^6. This is an unconditional high-frequency estimate for the actual PRIME FORCING OUTPUT f, not merely h.

Use I1's actual centered measure dM(u)=(1-e^-u)[d psi(e^u)-e^u du]+e^-u(2-1/(1+e^-u))du. Its logarithmic differentiation identity follows from the absolutely convergent Euler log derivative and digamma difference on Re s>1; the causal convolution there gives f=h*dM pointwise (I1, peer audit pending). Do not continue dM alone to a negative line.

Fix T>=2, L=3T, and h_L=h 1_[0,L], M_L=M restricted to [0,L], g_L=h_L*M_L. These are finite time objects. The support of g_L is [0,2L], and g_L=f on [0,L] exactly by causality (the point at L is immaterial). Its L¹ norm is <= ||h_L||_1 |M_L|([0,L]) <= C sqrt(L)(1+L)e^L, by Z2 norm and the elementary estimate sum_(n<=e^L) Lambda(n)<=L e^L; no PNT or cancellation assumption is used for the localization error only.

Choose once any real even smooth cutoff chi supported in [-2,2], equal to 1 on [-1,1], 0<=chi<=1. Let P_R be the Fourier multiplier chi(t/R). Its kernel k_R(v)=(R/2pi)int chi(t)e^(iRtv)dt obeys |k_R(v)|<=C_N R(1+R|v|)^(-N) for each integer N>=1 by repeated integration by parts. The choice is a proof device, not a fitted physical parameter. Define the entirely finite signed feedback spectrum
  A_(T,R)(u) = P_R g_L(u)
    = (1/2pi)int_(-2R)^(2R) chi(t/R) e^(itu) [int_0^L h(v)e^(-itv)dv] [int_[0,L] e^(-itw)dM(w)] dt.
Both inner transforms are ordinary finite integrals; the atomic prime-power terms and continuous centering must be combined before estimating. No boundary value of the untruncated forcing is asserted.

Since f-g_L vanishes on (-infty,L], for u in [T,2T] its distance from the support of the difference is at least T. Cauchy-Schwarz on f and L¹ on g_L show
  |P_R(f-g_L)(u)| <= C_N [ ||f||_2 sqrt(R)(1+RT)^(-N+1/2)
      + sqrt(L)(1+L)e^L R(1+RT)^(-N) ].
Indeed the squared L² kernel tail integral is at most C_N R(1+RT)^(-2N+1). Plancherel and (Z4.1) give ||f-P_R f||²_2 <= C R^(-1)log^6 R. Combining and dividing by u>=T gives the explicit localized estimate
  int_T^(2T) |h(u)-A_(T,R)(u)/u|² du
  <= C R^(-1) log^6 R /T²
    + C_N/T [ R(1+RT)^(-2N+1) + L(1+L)^2 e^(2L) R²(1+RT)^(-2N) ]. (Z4.2)
All constants independent of T,R (except dependence on fixed cutoff and N). Set R=e^T and N=6. The first term is O(T^4 e^-T); the last terms are exponentially smaller (in particular e^(6T+2T-12T)=e^-4T times powers). Thus the omitted frequency and finite-time leakage cost is O_epsilon(e^(-(1-epsilon)T)) for every epsilon>0. This pays the localization error at the RH scale without a hypothetical fixed zero-free strip, even though the total low-frequency signed forcing is still not bounded at that scale. The estimate is not a new equivalent criterion offered as a solution; it specifically removes finite truncation error from the actual I1 convolution. Absolute bounds on its full two factors would still destroy cancellation.

### Z4b. Improve the actual unconditional estimate at the low band using a wider classical strip

Source checked directly: Chiara Bellotti, "Explicit bounds for the Riemann zeta function and a new zero free region", arXiv:2306.10680 (retrieved full HTML dated March 22, 2026, abstract URL https://arxiv.org/abs/2306.10680), Theorem 1.1, inequality (1.3), and Theorem 1.3, (1.5); Mossinghoff–Trudgian–Yang, Research in Number Theory 10 (2024), article 11, https://doi.org/10.1007/s40993-023-00498-y, introduction confirms the classical Vinogradov–Korobov shape. Only the unconditional shape and upper bound are needed, not the latest constants or any claimed RH proof. Set nu(t)=[log(t+3)]^(-2/3)[log log(t+3)]^(-1/3). Both t+3 conventions avoid singularities. For large |t| the cited inputs give zero exclusion for Re w>=1-c nu(|t|) and |zeta(w)|<=C |t|^(B(1-Re w)^(3/2)) log^(2/3)|t| when 1/2<=Re w<=1. Constants fixed by these results; no fitting.

Derive reciprocal control instead of assuming it: put r=c'nu(|t|) with small fixed c'>0, center z0=1+r+it, disk radius 3r. For sufficiently large |t| this entire disk is zero/pole free because nu changes by bounded factors at displacement <=3r, and its left edge is 1-2r. On the disk log|zeta| <= C log log |t|: on the left part use Bellotti since (2r)^(3/2) log|t|=O(1/sqrt(log log|t|)); on the right use elementary Euler summation, O(log |t|) uniformly Re w>=1 in this bounded strip. At z0 the Euler product gives |zeta(z0)|^-1 <= zeta(1+r)=O(1/r), so log|zeta(z0)| >= -C log log|t|. Apply the disk Harnack inequality to the positive harmonic function C'log log|t| - log|zeta(w)| with C' sufficiently large. On the concentric radius 2r its value is at most five times its center value, hence |zeta(w)|^-1 <= (log |t|)^A there for an absolute A. In particular this applies for the entire real interval of Re w between 1-r and 1+r at ordinate t. This explicitly justifies reciprocal growth, not just nonvanishing.

For R sufficiently large choose eta=c'' nu(R) with c'' much smaller than c' and eta<1/8. On -2eta<=Re s<=2eta, |Im s|<=R+1, the quotient H has no poles, by the zero-free region and compact low-height nonvanishing (shrink c'' if necessary). The gamma quotient and functional equation yield
  |H(sigma+it)| <= C (1+|t|)^(-1+2eta) log^A(2+R)
on that rectangle. In detail for large t use zeta(s) = chi_zeta(s) zeta(1-s), |chi_zeta(s)|<=C |t|^(1/2-sigma), the preceding near-1 upper and reciprocal estimates (for t<=R+1, eta smaller than the local width), and |LK(s)|<=C |t|^(-3/2). For bounded t use compact continuity of H, not separate singular factors. Cauchy at radius eta/2 on the smaller rectangle -eta<=sigma<=0, |t|<=R, gives
  |H'(sigma+it)| <= C (1+|t|)^(-1+2eta) log^B(2+R)
for a larger fixed B, since eta^-1 grows at most a power of log R and shifted ordinates are comparable.

For the sharp truncated inverse f_R^sharp(u)=(1/2pi)int_-R^R [-H'(it)]e^(itu)dt, shift the FINITE contour to -eta. On the vertical side the integral of (1+|t|)^(-1+2eta) is at most C R^(2eta) log(2+R); on the two horizontal sides length eta and e^(sigma u)<=1. For u>=T obtain
  |f_R^sharp(u)| <= C log^B'(2+R) [e^(-eta u) R^(2eta) + R^(-1+2eta)].
Use Z4.1 and Plancherel for the missing tail; integrate over [T,2T] and divide by T² (f=uh):
  int_T^(2T)|h(u)|² du <= C/T [log^(2B')(2+R) (e^(-2eta T)R^(4eta)+R^(-2+4eta))] + C log^6 R/(R T²).
Choose log R = V(T)=T^(3/5)(log T)^(-1/5) for large T. Then eta T is bounded above and below by positive constant multiples of V(T); eta log R=o(V(T)); log log R=o(V(T)). The estimate therefore implies, after adjusting constants and summing dyadically,
  E(T) <= C exp(-c V(T))  for T>=3.  (Z4.3)
For dyadic summation, V(2^j T)/V(T)=2^(3j/5)(1+j log2/log T)^(-1/5)>=2^(2j/5) for T>=3 using 1+j<=2^j. This is strictly stronger asymptotically than Z3's sqrt(T) exponent, and applies to the actual signed echo, not just a prime-counting residual. It uses established analytic number theory, so no novelty claim outside this project. The corresponding finite A_(T,e^T)/u satisfies the same weaker unconditional dyadic bound by Z4.2 and the triangle inequality. Neither pays the required exponential rate linear in T; no RH assumed. The separate contour estimate does not prove that finite arithmetic feedback beats known zero-free information.

### RESUME HERE (supersedes preceding lane resume)
G1 remains OPEN. Finite signed feedback A_(T,e^T) now has rigorous RH-scale localization error, pending independent review, and the full echo has an improved unconditional Vinogradov–Korobov-rate tail. The precise unpaid estimate is the integrated square of the centered finite feedback output on [T,2T], with signs intact, at the exponential scale; the classical contour bound cannot reach it without new information. Next action: exploit the finite double-integral expression A, specifically exact cancellation between the prime atomic and continuum terms against the same bandlimited receiver, without separately bounding M or postulating a zero-free line. Check peer audit of I1 and Z4 first. No other lane edited, no old workflow or physics gate touched. Analytic evidence only; no native or CI execution claimed.
