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


## Z5 — 2026-12-01: exact signed arrival-layer energy and its paid contribution to the retained feedback

Status: analytic derivation with executed finite numerical control; independent audit pending. G1 OPEN. AGENTS and continuity read (8db0201da965541e0487d6dd1271e010bdaa0972 and 61459cfddab270c187cf628ed60b84749d290a0c); BOARD M3, AUDIT A2 (9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19), preceding Z4 (329db348c1c9ae87e37e0dddceccbb7f9eaa6d62), S8–S10 and X2 read. I1 and K formula independently accepted in A2; Z4's independent audit still pending. Conversation summaries preserved; raw earlier receipts not retrieved. This is the actual prime atom-minus-continuum contribution in a short receiver-lag region, NOT the cusp high-frequency law X2a or the full-echo radius-increment law M3. No additional criterion, old-route work or standalone Mertens argument.

### Z5.1. A signed portion of the finite double integral, evaluated

Write y=e^u, k(z)=4z arccos(z)-2 sqrt(1-z²), 0<=z<=1, and K(v)=k(e^-v). Let 0<r<=1 be fixed. For y>=3, define the exact short-lag piece of f(u)=u h(u)=h*dM(u) by restricting its forcing variable w to log(y-r)<w<=log y:
  B_r(log y)=int_(log(y-r),log y] h(log y-w)dM(w).
Since y/(y-r)<2, h(v)=K(v) throughout this region. With the actual I1 signed measure and the change of variable z=e^w, this becomes B_r(log y)=A_r(y)-C_r(y) where
  A_r(y)=sum_(y-r<n<=y) (1-1/n) Lambda(n) k(n/y),
  C_r(y)=int_(y-r)^y [1-1/(z+1)-2/z²] k(z/y) dz.
Thus the continuum and atoms are evaluated against precisely the SAME receiver, with no separate estimate of dM or negative-line convergence. Define both as zero for y<3 for subsequent L² use. The cutoff is a proof decomposition, not a physical parameter.

Define J_j(Y)=int_Y^(2Y) dy/[y² (log y)^j], j=1,2. The result, with r fixed and Y->infinity, is
  int_Y^(2Y) |B_r(log y)/log y|² dy/y
       = 4 r² J_1(Y) - (32/9) r³ J_2(Y) + o_r(1/[Y log² Y]).   (Z5.1)
In particular its leading term is 2 r²/(Y log Y). The NEGATIVE second term is the actual prime atom-continuum cancellation. This is not the full echo, since other delays and their interference remain.

Proof: uniformly for 0<=x<=r and y>=3, k(1-x/y)=2 sqrt(2x/y)+O_r((x/y)^(3/2)), from elementary Taylor expansion. Hence
  C_r(y)=(4 sqrt(2)/3) r^(3/2) y^(-1/2)+O_r(y^(-3/2)).
For r<=1 at most one integer belongs to (y-r,y] except immaterial endpoints; the atom's support in y is [n,n+r). The exact squared atomic term integrated with dy/[y(log y)²] is therefore a single sum. On y=n+x, replace y^-2(log y)^-2 by n^-2(log n)^-2 at relative error O_r(1/Y); (1-1/n) can also be replaced by 1 with that relative error. The two cut-off boundary cells cost O_r(Y^-2) since Lambda(n)<=log n. The leading atom-square integral is
  8 int_0^r x dx * sum_(Y<=n<2Y) Lambda(n)^2/[n²(log n)²]
   = 4 r² J_1(Y)+o_r(1/[Y log²Y]).
The integrated positive atom-continuum product with the factor 2 is
  (32/3) r^(3/2) int_0^r sqrt(x) dx * sum_(Y<=n<2Y) Lambda(n)/[n²(log n)²]
   = (64/9) r³ J_2(Y)+o_r(1/[Y log²Y]).
The continuum square integrates to (32/9) r³ J_2(Y)+O_r(1/[Y² log²Y]). Subtract the cross term exactly.

For the two weighted sum replacements, use the classical unconditional PNT psi(x)=x+O(x exp(-c sqrt(log x))) (a weaker shape than the explicit Johnston–Yang bound below). By partial summation, for w(x)=1/[x²(log x)²], sum Lambda(n) w(n)=int_Y^(2Y)w(x) dx+O(exp(-c' sqrt(log Y))/(Y log²Y)). For the squared weights, theta(x)=x+O(x exp(-c' sqrt(log x))) follows by removing higher prime powers, whose total Lambda weight is O(sqrt(x) log²x). The total squared higher-power weight up to 2Y is O(sqrt(Y) log³Y), by Lambda(n)<=log(2Y). At primes Lambda(p)^2=log(p)*Lambda(p), so partial summation against d theta with test log(x)w(x) gives int_Y^(2Y) dx/[x² log x]+O(exp(-c'' sqrt(log Y))/(Y log Y))+O(Y^(-3/2) log Y). Both errors are o(1/[Y log²Y]). The Taylor/endpoint errors are also smaller at that scale. This proves the stated two-term law without prime-pair hypotheses or RH. Source for quantitative PNT: D.R. Johnston and A. Yang, Some explicit estimates for the error term in the prime number theorem, arXiv:2204.01980, https://arxiv.org/abs/2204.01980 (abstract checked: explicit unconditional 9.39 x (log x)^1.515 exp(-0.8274 sqrt(log x)) bound for |psi(x)-x|, sufficient for the weaker shape here). No claim of literature novelty.

### Z5.2. This contribution can be removed from the SAME Z4 bandlimited output

Take T large, L=3T, R=e^T and the smooth Fourier multiplier P_R in Z4. Define b_{r,L}(u)=B_r(u) 1_[log 3,L](u). This is an exact additive component of g_L(u) at each u in that interval (the forcing and receiver lags are within their actual retained supports). Outside the interval we assign all g_L to the remainder. Thus
  A_(T,R)=P_R b_{r,L}+P_R(g_L-b_{r,L})
identically, not a new approximate equation. Z5.1 on radius dyadic intervals gives int_V^infty |B_r(u)|²du=O_r((1+V)e^-V) for V>=log 3: multiply the local estimate by max(u²) on each log-radius interval, and sum the geometric series. In particular the raw B_r has a finite global L² norm.

Split b_{r,L} into u>=T-1 and u<T-1. The first part has global squared L² norm O_r(T e^-T), so by ||P_R||_(2->2)<=1 its contribution to int_T^(2T) |P_R b/u|²du is O_r(e^-T/T). The second part is at distance >=1 from every u in [T,2T]. With the Schwartz kernel bound of Z4a, Cauchy-Schwarz gives |P_R b_early(u)|<=C_(r,N) sqrt(R)(1+R)^(-N+1/2) for fixed N>=2, uniformly in L,T. After squaring/integration/division by u², its contribution is O_(r,N)(R^(2-2N)/T), smaller than e^-T/T when R=e^T. Consequently
  int_T^(2T) |P_(e^T) b_(r,3T)(u)/u|² du = O_r(e^-T/T).    (Z5.2)
The signed short-lag output has thus been paid at better than the required rate inside the actual retained feedback A, not merely in a global forcing norm. Its cross term with the remaining output is not assumed zero: triangle inequality in L² is legitimate for subtracting an already-small component. No bound on the full retained output follows.

For a wider proof decomposition, let r=r(y)=(log y)^A for a fixed A>=0, using y large enough that r<=y/2 and y/(y-r)<2. Without PNT or pair estimates, the integer count <=r+1, Lambda(n)<=log y, and the same receiver Taylor bound give |B_r(log y)| <= C (log y)(1+r)^(3/2)y^-1/2, with the continuum also included. Thus its divided squared tail is O_A((1+T)^(3A)e^-T); the same P_R split gives O_A((1+T)^(3A+2)e^-T) or better. More generally r=exp(o(log y)) admits a target-scale bound with every epsilon. This removes a growing near-arrival strip, but does not pay any fixed-positive-fraction logarithmic delay. Counting the atoms separately here is used only for this already-paid narrow strip. It is not a proposal to replace the remaining signed measure by its variation.

### Executed numerical control (local NumPy/SciPy, no CI; not evidence of an asymptotic proof)

For r=1, integrated each complete integer cell of the actual signed formula with 32-point Gauss–Legendre, and continuum after substitution x=t². Prime powers included, no fit. Columns Y, integrated signed energy, atom-square / (4 J1), cross / ((64/9) J2), continuum-square / ((32/9) J2), total / two-term prediction:
256 0.0011159349251721466 0.9959974704215862 1.0231435541285716 0.9884493760664236 0.9848924437295731
1024 0.0002327319000717478 0.9829543662217436 0.9908314180802485 0.9971151928120493 0.982730938899001
4096 5.0145979590282035e-05 0.9867643709558294 0.9914804530356038 0.9992797297614516 0.9871190637543076
16384 1.1039502518605822e-05 0.9930251512487067 0.9952562676867838 0.9998201316752404 0.9932526575635903
65536 2.4708195745631733e-06 1.0008412277090766 1.0020145652820365 0.9999550726911477 1.0005675880505935
Actual code (exit 0):
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    from scipy.integrate import quad
    N=131072
    lam=np.zeros(N+1); prime=np.ones(N+1,dtype=bool); prime[:2]=False
    for p in range(2,int(N**.5)+1):
        if prime[p]: prime[p*p::p]=False
    for p in np.flatnonzero(prime):
        q=int(p)
        while q<=N: lam[q]=np.log(p); q*=int(p)
    x,w=leggauss(32); x=(x+1)/2; w=w/2
    v=x*x; wv=w*2*x
    k=lambda d:4*(1-d)*np.arccos(1-d)-2*np.sqrt(d*(2-d))
    for Y in [256,1024,4096,16384,65536]:
        E=A=C=X=0.
        for start in range(Y,2*Y,1024):
            n=np.arange(start,min(start+1024,2*Y))[:,None]; y=n+x
            atom=(1-1/n)*lam[n]*k(x/y)
            z=y[:,:,None]-v
            density=1-(1/(1+1/z)+2/z)/z
            cont=np.sum(density*k(v/y[:,:,None])*wv,axis=2)
            ww=w/(y*np.log(y)**2)
            A+=np.sum(ww*atom**2); C+=np.sum(ww*cont**2); X+=np.sum(ww*2*atom*cont); E+=np.sum(ww*(atom-cont)**2)
        I1=quad(lambda t: 1/(t*t*np.log(t)),Y,2*Y)[0]
        I2=quad(lambda t: 1/(t*t*np.log(t)**2),Y,2*Y)[0]
        print(Y,E,A/(4*I1),X/(64/9*I2),C/(32/9*I2),E/(4*I1-32/9*I2))
No quadrature error certified; reported values are finite sanity checks only.

### RESUME HERE — Z5
Ask audit to check two-term constants, prime-power weights and P_R late projection. G1 remains unpaid for the complementary finite feedback g_L-b_{r,L}; Z5 removes only the near-arrival strip at the required rate and supplies an explicit actual signed cross term. Next action: extend the exact signed same-receiver calculation to two overlapping integer arrivals and determine the surviving weighted prime-pair term, then attempt to bound the growing-width remainder without an RH-scale premise. Do not simply raise r in the unsigned bound and declare success. No changes to other lanes, old research, gates, workflows or schedules; no native/CI acceptance.


## Z6 — 2026-12-01: overlapping arrival layers, parity cancellation and exact centered pair residual

Status: analytic derivation and executed local numerical control, independent audit pending; G1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a, OBLIGATIONS I3 666ed1e1453b24e1657a754eb7521577ca451833 and Z5 blob 21605160506b3c2f79127156afb83c2dac757f1f (commit 512e7200af00359e2b0421494bbea2f1457aad41) read. A3 accepts M3 increments and I2/C2 in stated scope; no Z4/Z5 independent acceptance asserted. I3 pays high rational frequencies in spatial receiver, pending audit; this lane instead treats actual I1 prime forcing. No old reconstruction or independent Mertens route. Raw historical conversation receipts not newly retrieved.

### Z6.1 Uniform overlapping-arrival formula (new)

Use exactly Z5's B_r(log y), but allow a radius width 1<=r<=Y/4 constant throughout [Y,2Y], Y>=8. Then y/(y-r)<=4/3<2, so h(v)=K(v) still holds for all receiver lags in the strip. Define
 w(y)=1/(y² log² y), J=integral_Y^(2Y) w(y)dy,
 L1=sum_(Y<=n<2Y) Lambda(n) w(n),
 L2=sum_(Y<=n<2Y) Lambda(n)^2 w(n),
 Q_d=sum_(Y<=n<2Y) Lambda(n)Lambda(n-d) w(n) (1<=d<r),
 I_d(r)=integral_0^(r-d) sqrt(x(x+d)) dx.
Here Q_d is a weighted actual prime-power pair count, not an assumed correlation limit. All n-d positive. Put U_r(Y)=integral_Y^(2Y)|B_r(log y)/log y|²dy/y. Then with an absolute error constant,
 U_r(Y) = 4r² L2 + 16 sum_(1<=d<r) I_d(r) Q_d
          -(64/9)r³ L1 +(32/9)r³ J + O(r^4/Y²).       (Z6.1)

Proof: set P(y)=sum_(y-r<n<=y) Lambda(n)sqrt(y-n), m=(2/3)r^(3/2). Uniform Taylor on 0<=x/y<=1/4 gives k(1-x/y)=2sqrt(2x/y)+O((x/y)^(3/2)). On this interval 1-1/n differs from 1 by O(1/Y), continuum density differs from 1 by O(1/Y). Since at most r+1 integers occur and Lambda(n)<=log(2Y), the actual receiver B_r(log y) is 2sqrt(2/y)(P(y)-m)+O(r^(5/2)log Y/Y^(3/2)). The leading term is O(r^(3/2)log Y/sqrt Y). The squared-energy error after integration with dy/(y log² y) is O(r^4/Y²), using r<=Y/4 for the error-square term. Thus U_r(Y)=8 integral w(y)(P(y)-m)^2 dy+O(r^4/Y²).

For P², write the diagonal over n and twice the pairs over larger n and smaller n-d. Each pair is supported on y=n+x, 0<=x<r-d, with product sqrt(x(x+d)); the diagonal integral is r²/2. For P the kernel integral is m. Freeze w(y) to w(n) at relative error O(r/Y) since |w'/w|<=C/Y on the extended range [Y-r,2Y+r]. The unweighted P² and m P terms are each pointwise O(r³ log² Y); after multiplying by w and integrating, freezing costs O(r^4/Y²). End corrections near Y and 2Y occupy total length <=2r and have the same pointwise bound, hence cost O(r^4/Y²). Equivalently apply these bounds to the extended edge cells before truncating to n in [Y,2Y). Substitution yields the four terms in Z6.1. No prime-pair asymptotic, RH or independence. In particular for r<=Y^(1/4) the uniform approximation error itself is at the required O(Y^-1) local scale even for polynomially growing widths. The signed pair expression is NOT thereby paid.

### Z6.2 Exact parity gain and first genuine twin-prime term

For fixed odd d, if Lambda(n)Lambda(n-d)>0 then one integer is even and must be a power of 2. At most O(log Y) possibilities, so Q_d=O_d(log Y/Y²)=o(J). Thus for every fixed 1<=r<=2, Z5's two-term law holds unchanged:
 U_r(Y)=4r² J1(Y)-(32/9)r³ J2(Y)+o_r(J2(Y)).
Here J_j are Z5's integrals; use its unconditional quantitative PNT to replace L2 by J1 and L1 by J2 with o(J2) error for fixed r. For 2<r<=3 only the d=2 term survives at order J2:
 U_r(Y)=4r² J1(Y)-(32/9)r³ J2(Y)+16 I_2(r) Q_2+o_r(J2(Y)).   (Z6.2)
The coefficient I_2(r)>0. The contribution to Q_2 from either integer a proper prime power is O(Y^(-3/2)log Y)=o(J2), by counting O(sqrt Y log Y) powers. Hence
 Q_2=sum_(Y<=p<2Y, p and p-2 prime) p^-2 + o(J2).
Indeed log(p-2)/log p=1+O(1/(Y log Y)). Selberg's classical upper sieve gives Q_2=O(J2) (Rudnick, Selberg's sieve—twin primes, Theorem 1.2, indexed text retrieved at https://www.math.tau.ac.il/~rudnick/courses/sieves2015/selberg%20sieve%20twin%20primes.pdf#page=2; direct PDF open failed; also J.-H. Evertse, ANT Chapter 12, indexed p. 66, https://pub.math.leidenuniv.nl/~evertsejh/ANT-Chapter12.pdf#page=10). No assumed asymptotic for Q_2/J2. Thus the first overlapping prime pair enters at precisely the same potential order as the continuum cancellation, with POSITIVE sign. It cannot be set to zero by geometric phase averaging. The fixed-width sector r<=3 still satisfies the Z5.2 paid projection estimate; its exact second-order coefficient for r>2 is not evaluated. This is not a claim that an RH proof requires resolving twin primes.

### Z6.3 Growing widths: cancel the common continuum term before norms

Extend I_d to real 0<=d<=r. It is nonnegative decreasing (write integral_d^r sqrt(v(v-d)) dv) and its integral over d is 2r³/9 by Tonelli, since it is half the square of integral_0^r sqrt(v)dv. Therefore sum_(1<=d<r) I_d = 2r³/9+O(r²), with absolute constant bounded via I_0=r²/2. Define q=L1²/J (J>0). Exact regrouping of Z6.1 gives
 U_r(Y)=4r² L2 +16 sum_(1<=d<r) I_d(Q_d-q)
     +(32/9)r³ (L1-J)^2/J
     +O(r² q+r^4/Y²).                                 (Z6.3)
This squares the actual empirical mean discrepancy, rather than replacing L1 by its PNT prediction prematurely. The O(r² q) is an explicit discretization error, not a presumed cancellation. For large Y, Z5's quantitative PNT gives L2=O(1/(Y log Y)), q=O(J), but does not make the discrepancy term small enough for polynomial r using that estimate alone. The signed centered Q_d-q sum remains unbounded at the required scale. Dropping all pair signs gives at most U_r(Y)=O(r³/(Y log Y)): indeed P²<=(r+1)sum Lambda(n)^2(y-n); integrate against w using support length r and L2 on the enlarged dyadic interval, and include m²J. This only improves a logarithm over Z5's elementary bound; no fixed-positive power width is paid. 

An attempted use of square-root short-interval variance also fails to establish the required bound by this route. For D_y(v)=sum_(y-v<n<=y) Lambda(n)-v, Stieltjes integration by parts gives P(y)-m=sqrt(r)D_y(r)-(1/2)integral_0^r D_y(v)dv/sqrt(v). Even if one supplied the hypothetical bound integral_Y^(2Y)|D_y(v)|²dy<=C Y v log^A Y uniformly for 0<v<=r, Minkowski only gives ||P-m||_2<=C' sqrt Y r log^(A/2)Y and U_r(Y)=O(r² log^(A-2)Y/Y+r^4/Y²). The r² cost is still too large for r=Y^delta and arbitrary epsilon. This is a limit of that norm argument, not a lower bound or a universal impossibility theorem. A new signed cancellation across delay ranges, or a stronger bound for the actual joint receiver, is needed. Do not spend subsequent cycles seeking a twin-prime asymptotic merely for the already-paid fixed widths.

### Executed local control (Python NumPy/SciPy, no CI)

For integer r=2,3, direct 48-point Gauss–Legendre integration of original signed B_r compared with Z6.1, with all prime powers and exact finite Q_d. Columns Y,r,U_r, (U_r-pred)/U_r, pair term/diagonal, Q_2/J, Q_1/J:
256 2 0.00359370621671 -0.0251201 0.00469576 1.11713 0.0330482
256 3 0.00722057318456 -0.0300944 0.0970224 1.11713 0.0330482
1024 2 0.000798208168212 -0.00633663 0 1.42851 0
1024 3 0.00172710804737 -0.00793704 0.0955433 1.42851 0
4096 2 0.000177362732256 -0.00225935 0 1.37592 0
4096 3 0.00038600088962 -0.00262287 0.0771425 1.37592 0
16384 2 3.98564170327e-05 -0.000400977 0 1.36456 0
16384 3 8.71453688794e-05 -0.000523599 0.0655289 1.36456 0
65536 2 9.0431272549e-06 -0.000158026 1.82446e-05 1.33883 0.000247527
65536 3 1.98096912579e-05 -0.00018835 0.0560596 1.33883 0.000247527

Actual code executed with OPENBLAS_NUM_THREADS=1, exit 0:
    import numpy as np
    from numpy.polynomial.legendre import leggauss
    from scipy.integrate import quad
    N=131072
    lam=np.zeros(N+1); prime=np.ones(N+1,dtype=bool); prime[:2]=False
    for p in range(2,int(N**.5)+1):
        if prime[p]: prime[p*p::p]=False
    for p in np.flatnonzero(prime):
        q=int(p)
        while q<=N: lam[q]=np.log(p); q*=int(p)
    x,w=leggauss(48); x=(x+1)/2; w=w/2
    v=x*x; wv=w*2*x
    k=lambda d:4*(1-d)*np.arccos(1-d)-2*np.sqrt(d*(2-d))
    for Y in [256,1024,4096,16384,65536]:
        ns=np.arange(Y,2*Y); wt=1/(ns**2*np.log(ns)**2)
        S0=np.dot(wt,lam[ns]**2); S1=np.dot(wt,lam[ns]); S=[np.dot(wt,lam[ns]*lam[ns-d]) for d in [1,2]]
        J2=quad(lambda t: 1/(t*t*np.log(t)**2),Y,2*Y)[0]
        for r in [2,3]:
            E=0.
            for start in range(Y,2*Y,512):
                n=np.arange(start,min(start+512,2*Y))[:,None]; y=n+x
                atom=sum((1-1/(n-d))*lam[n-d]*k((x+d)/y) for d in range(r))
                z=y[:,:,None]-r*v
                density=1-1/(z+1)-2/z**2
                cont=np.sum(density*k(r*v/y[:,:,None])*r*wv,axis=2)
                E+=np.sum(w/(y*np.log(y)**2)*(atom-cont)**2)
            Is=[quad(lambda t: np.sqrt(t*(t+d)),0,r-d,epsabs=1e-12)[0] for d in range(1,r)]
            pairs=16*np.dot(Is,S[:r-1]); diag=4*r*r*S0; pred=diag+pairs-64/9*r**3*S1+32/9*r**3*J2
            print(f'{Y:6d} {r} E={E:.12g} rel_error={(E-pred)/E:+.6g} pair/diag={pairs/diag:.6g} S2/J2={S[1]/J2:.6g} S1gap/J2={S[0]/J2:.6g}')
No certified quadrature error or inferred twin prime limit; finite sanity control only.

### RESUME HERE — Z6
G1 OPEN. Z6.1 uniform expansion error paid up to r=Y^(1/4), Z6.2 first twin-pair correction, Z6.3 common continuum cancellation and centered residual. Independent review pending. Next action: move beyond separate near-arrival strip norms: derive exact mixed covariance between the paid short-delay B_r and the neighboring delayed strip, with the same receiver and no independence assumption; investigate whether summing signed delay blocks before taking norms cancels the r² variance cost identified here. Do not rederive Z5/Z6 or claim fixed-width pair estimates imply full echo. Coordinate with integration I3, no edits to its ledger. No old project, other lane, gate, workflow or schedule changes. No CI/native acceptance asserted.


## Z7 — 2026-12-01: uniform near-arrival Gram coercivity, signed adjacent covariance

Status: analytic derivation, independent audit pending; G1 OPEN. Preflight read AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972), CONTINUITY (61459cfddab270c187cf628ed60b84749d290a0c), BOARD M5 (41975ae864700f5be8a52911d28f8192afbbc001), OBLIGATIONS I4 (8c0c5643de728703fae133331daff68475b7fde1), AUDIT A4 (63088e46a6b56561c76ed7c4b16211d2198f52cd), Z6 (a0b1ca78af5a5e4e26de6c15ddc682f04a5081d9), and relevant S8/S11/S17, L7 and S4 peer records. M4 pole preservation is already independently audited in A4; do not redo it. M5 explicitly assigns this lane the adjacent short-delay covariance; this is not the global rank-one Gram of S8, nor the scalar divisor-family obstruction M5.1. Raw historical conversation receipts not newly retrieved; use prior repository provenance only. No new criterion or separate Mertens problem.

### Z7.1 Uniform Gram estimate for arbitrary signed delay profiles in the actual prime receiver

For Y sufficiently large and 1<=r<=Y/4, set w(y)=1/(y^2 log^2 y), J_j(Y)=int_Y^(2Y) dy/(y^2 log^j y), and L2=sum_(Y<=n<2Y) Lambda(n)^2 w(n), as in Z6. For complex f,g in L^2([0,r]), extend by zero to the real line. Define A_f(y)=sum_(n>=1) Lambda(n) f(y-n), m_f=int_0^r f(x)dx, Z_f=A_f-m_f. All evaluations of L^2 profiles are understood a.e. in y (representative independent). Use the inner product linear in its first argument. Then uniformly over f,g and r,

 |int_Y^(2Y) w(y) Z_f(y) conj(Z_g(y))dy - L2 <f,g>| <= C r J_2(Y) ||f||_2 ||g||_2.       (Z7.1)

Here the constant is absolute. In particular L2~J_1(Y) by the unconditional PNT argument of Z5. This estimate covers *any* signed or complex superposition of neighboring receiver-lag profiles, not just a fixed width or fixed pair of strips.

Proof of the pair bound used below: for even d, 1<=d<=r, the uniform upper-bound sieve gives # {p in [Y-r,2Y] : p-d prime} <= C Y/(log Y)^2 times product_(p'|d,p'>2) (p'-1)/(p'-2). Use Lichtman–Teravainen, On the Hardy–Littlewood–Chowla conjecture on average, Forum of Mathematics Sigma 10 (2022), e57, Lemma 2.3, k=2, shifts 0,-d and X=ceil(3Y); DOI https://doi.org/10.1017/fms.2022.54, https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-the-hardylittlewoodchowla-conjecture-on-average/C19085D31D180641DCE8C6208B5061DA . This is the unconditional Selberg upper bound, not the Hardy–Littlewood asymptotic. Odd differences have no two odd primes in this large range. The sum of the products over d<=r is O(r): expand each product as sum_(a|d, a odd squarefree) prod_(p|a) 1/(p-2), then count multiples of a, obtaining at most r prod_(p>2)(1+1/[p(p-2)])<infinity times r's coefficient. For each d, prime-power pairs not both primes number O(sqrt(Y) log Y), since one of the two integers is a proper prime power <=2Y. Their Lambda products are <=log^2(2Y). Hence

 sum_(1<=d<r) sum_(Y-r<=n<=2Y) Lambda(n)Lambda(n-d) <= C r Y.       (Z7.2)

Only positive n-d occur here. The source for the product formula was also checked against Montgomery–Vaughan Multiplicative Number Theory II, p.238, PDF index 249, https://personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf ; no conjectural lower bound is imported.

Now expand the atomic Gram BEFORE estimating. For equal atoms the integral is sum_n Lambda(n)^2 int_0^r 1_[Y,2Y](n+x) w(n+x) f(x)conj(g(x))dx. Away from the edge cells, replace w(n+x) by w(n) at relative O(r/Y) (logarithmic derivative O(1/Y)). The total diagonal differs from L2<f,g> by O(((r/Y)L2+(r+1)/Y^2)||f||||g||), including the two edges: there are O(r+1) integers there and Lambda(n)^2 w(n)=O(Y^-2). This is O(r J_2 ||f||||g||), since r>=1, L2=O(J_1) and log^2 Y/Y bounded. For unequal atoms n,n-d the integral in x has absolute value at most sup w times ||f||||g|| by Cauchy–Schwarz; same for the opposite orientation. Apply (Z7.2) and sup w=O(1/(Y^2 log^2 Y)) to bound the *entire* unequal-atom Gram by O(r J_2 ||f||||g||). For the continuum cross terms, |int w A_f|<=C J_2 ||f||_1 by psi(2Y)=O(Y), finite sum, and support; ||f||_1<=sqrt(r)||f||. The two mixed terms with m and the continuum-continuum term are each O(r J_2 ||f||||g||). Combining proves (Z7.1). It is an operator-norm Gram estimate, uniform over arbitrary lag-only profiles, including Y-dependent ones. No assumption of statistical independence or sign of pair correlations.

Now return to the EXACT I1 receiver (not its Taylor approximation). For x>0 set q_f(x)=f(x)/sqrt(x), and define

 B_f(y)=sum_(y-r<n<=y) (1-1/n)Lambda(n) k(n/y) q_f(y-n)
       - int_(y-r)^y (1-1/(z+1)-2/z^2) k(z/y) q_f(y-z) dz.

Values at x=0 are immaterial a.e. This is the actual signed near-arrival feedback with a lag-only amplitude profile; the unmodified feedback B_r(log y) is obtained with f(x)=sqrt(x) on [0,r]. Since y/(y-r)<=4/3<2 the actual h equals K at all these receiver lags. Define R_f(y)=sqrt(y/8) B_f(y)-Z_f(y). The uniform Taylor expansion of Z6, together with n,z>=Y-r, gives

 |R_f(y)| <= C (r/Y) [A_|f|(y)+int_0^r |f(x)|dx].

Indeed k(1-x/y)/(sqrt(8x/y))=1+O(x/y) uniformly, including its limiting value at x=0, and both exact density/atom factors are 1+O(1/Y). This also establishes well-defined integrability of the exact continuum for f in L^2. The preceding *uncentered* Gram proof gives ||A_|f|||_(L2(w))^2 <= C(J_1+r J_2)||f||^2; the constant continuum obeys the same upper bound. Therefore ||R_f||_(L2(w)) <= C(r/Y) sqrt(J_1+r J_2)||f||. Cauchy–Schwarz on the Taylor cross terms with Z_g gives an error O((r/Y)(J_1+r J_2)||f||||g||), again O(r J_2||f||||g||) for r<=Y/4. Consequently, for the exact signed receiver,

 G_Y(f,g):=int_Y^(2Y) B_f(y) conj(B_g(y)) dy/[y log^2 y],

 |G_Y(f,g)-8 L2 <f,g>| <= C r J_2(Y)||f|| ||g||.           (Z7.3)

In particular for *all* profiles in any growing sublogarithmic window 1<=r=o(log Y),

 G_Y(f,f)=(8+o(1)) J_1(Y)||f||^2,

uniformly relative to ||f||^2. This is near-isometry of the actual signed feedback at short lags; no choice of phases or real signs among disjoint short-lag profiles can cancel an order-one fraction of their diagonal energy in this range. This is a rigorous restricted obstruction, not a statement about arbitrary y-dependent weights, macroscopic delays or the full echo. For f=sqrt(x), it gives U_r(Y)=(4+o(1))r^2 J_1(Y). The r^2 cost already seen in Z6 is real at sublog widths; it is not just an artifact of Minkowski or of using unsigned norms. At r comparable to or greater than log Y the error may rival the diagonal; this estimate does not determine the sign or size there.

### Z7.2 Mixed signed covariance: explicit anticorrelation at the first neighboring unit strip

For f(x)=sqrt(x) on (0,1) and zero elsewhere, g(x)=sqrt(x) on (1,2) and zero elsewhere, <f,g>=0. Only a pair at integer difference 1 can contribute to the unequal-atom Gram, up to null endpoints. As Z6.2 shows, a nonzero Lambda pair at odd difference must contain a power of two; its weighted count Q_1=O(log Y/Y^2)=o(J_2). Thus int w A_f conj(A_g)=o(J_2). For each of these fixed profiles, the first atomic moment is L1 m_f+O(Y^-2) (freeze w, count edge cells; L1 as Z6), and L1=J_2+o(J_2) by PNT. Hence the centered covariance equals -J_2 m_f m_g+o(J_2). The Taylor error in this fixed-width case is O(J_1/Y)=o(J_2) as above. Therefore

 G_Y(f,g)= -(32/9)(2 sqrt(2)-1) J_2(Y)+o(J_2(Y)).         (Z7.4)

The signed interference of these two actual neighboring windows is negative, with an explicit constant and no twin-prime assumption. Its magnitude is one logarithmic order smaller than their respective self-energies, which are asymptotic to 4 J_1 and 12 J_1. For arbitrary disjoint first/second windows of equal width s, s=o(log Y), use (Z7.3) with r=2s to get mixed covariance O(s^3 J_2), versus diagonal order s^2 J_1 for the unmodified sqrt(x) profiles. This quantitatively identifies why merely mixing these local delays cannot remove their leading noise.

### Scope relative to actual M4/A7

For the M4 scalar U(Y)=int_0^(log 2) w_M4(v) h(log Y+v)dv, split the exact I1 feedback h(u)=u^-1(h*dM)(u), u>0. A lag-only short block B_f gives the exact additive scalar contribution int w_M4(v) B_f(Y exp v)/(log Y+v)dv. By Cauchy–Schwarz in v, its modulus is <=||w_M4||_2 sqrt(G_Y(f,f)). For the unmodified short block f=sqrt(x), r=o(log Y), this is O(r/sqrt(Y log Y)) and hence at the required scalar amplitude scale with any positive epsilon. This does NOT bound the remaining scalar, and there is no lower bound for the scalar from the Gram coercivity: smoothing may cancel a signed function even with positive energy. Z5 had already paid polylogarithmic narrow widths for the projected output; the actual new delta is the *uniform two-sided Gram estimate* and explicit signed mixed coefficient, not an enlarged paid range or an RH breakthrough. The cross term with the complementary long-delay feedback remains uncontrolled. No fixed-power improvement to A7 asserted.

No numerical experiment or CI/native run in Z7; analytic derivation only. Independent audit requested for the uniform sieve use, arbitrary L^2 endpoints and exact Taylor error. No claim of literature novelty, physical identification or proof of RH.

### RESUME HERE — Z7

G1 OPEN. Local mixed interference is now bounded uniformly and its first neighboring coefficient evaluated. Do not repeat fixed-width covariance, assume phase randomness, or seek twin-prime asymptotics for an already-paid block. Next single action: in the actual M4/A7 coherent receiver, choose a genuinely nonlocal mixed delay block (outside the sublogarithmic width proved near-isometric), and seek cancellation jointly with the remaining signed feedback using M5's rough-factor grouping; distinguish its arithmetic receiver weights from independent local lag profiles. No new criterion, other-lane edits, old project, gates, protected workflows, or schedules changed.


## Z8 — 2026-12-01: joint nonlocal prime-delay deletion at the full-echo energy scale

Status: analytic derivation with local exact finite partition check; independent audit pending; G1 OPEN. Preflight read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M6 c190ec7e47a7d2b5481922c7a2851c461ff27630, OBLIGATIONS I5 1eb5926854dd220a267d2494ddd0665157ac3933, Z7 05058486bbe5b010e3e60c34a8f8003a844ebb31, A8 7a23aaa109ad885d45e85da83ca59b4a6df15b84, X5 db3580628fd512d82aaf7993091c1b2af2e94e65, C8 f4838eda0321d728847e75c886a9c533cbb932be, U7 787486a0b0a6593dd3365dd288f0b3628e8d5ba8 and integration manuscript sections 4,7,8. Prior raw conversations not newly recovered; only the user-given reconstruction and repo evidence are used. M6 assigns genuinely nonlocal mixed delay blocks, not more Z7 local covariance. The result below concerns the divisor-delay representation of the ACTUAL echo, not a new estimate of the I1 forcing covariance, nor a rederivation of A8's large-prime expansion. It extends M5.3 by jointly counting rough-factor multiplicity and small-prime product, including cases in neither old nor rough-only deletion, and works without coherent smoothing.

### Z8.1 Exact capped arithmetic time and tilted bound

For Y sufficiently large set T=log Y, z=floor(T), and for each squarefree d<=2Y define a=product_(p|d,p<=z)p, b=d/a, k=omega(b). Thus a|P_z, gcd(b,P_z)=1, and the exact signed coefficient is mu(a)mu(b)/(ab). Define the capped time (NOT the original cone time)
  C_T(d)=log a + k log z = sum_(p|d) min(log p,log z).
In particular C_T(d)<=log d. Keep all actual coefficients and the receiver S or V; do not replace signs with independent phases. For 0<theta<=1 and each eps>0 we prove the uniform weighted estimate
  sum_(d<=2Y, mu(d)!=0, C_T(d)>=theta T) 1/d = O_(theta,eps)(Y^(-theta+eps)).  (Z8.1)
In fact a more explicit upper bound for large T is
  exp[-theta T + 2 theta T log(log T)/log T + O(T/log T)].  (Z8.2)

Proof: put delta=2 log(log T)/log T, lambda=1-delta, which is in (0,1) for sufficiently large T. Since d is squarefree and all factors <=2Y, extend the positive tilted sum to ALL squarefree divisors of prod_(p<=2Y)p:
  sum_(d<=2Y,mu(d)!=0) exp(lambda C_T(d))/d
  <= prod_(p<=z)(1+p^(-delta)) prod_(z<p<=2Y)(1+z^lambda/p).
The logarithm of the first product is <=sum_(2<=n<=z)n^(-delta)=O(T/(log T)^2) by the elementary integral comparison, delta<1/2 eventually. For the second, z^lambda<=T^lambda=T/(log T)^2. To bound the prime harmonic sum without importing a new PNT estimate, take q=1+1/T; for p<=2Y, p^(1/T)<=exp(1+log(2)/T)<=e^2. Hence sum_(p<=2Y)1/p <=e^2 sum_p p^(-q)<=e^2 log zeta(q)<=e^2 log(1+T), from the absolutely convergent positive Euler logarithm and integral comparison. Thus the second logarithm is O(T/log T). Multiply the tilted sum by exp(-lambda theta T); this proves Z8.2 and Z8.1. No RH, estimate for the signed Moebius sum, short-interval PNT, or statistical model enters.

The genuinely mixed part at theta=1/2 is
  J_Y={d: a<sqrt(Y), z^k<sqrt(Y), a z^k>=sqrt(Y), mu(d)!=0}.
It is disjoint from the old M5 deletion a>=sqrt(Y) and from the rough-count-only deletion z^k>=sqrt(Y). It includes the nonlocal block log a>=T/4, k log z>=T/4 with each below T/2; actual logarithmic delays log a and log b are then each >=T/4, not a fixed-lag or nearby prime window. The inequality pays the whole block even though neither separately satisfies its standalone threshold. In fact this mixed block is nonempty for all sufficiently large Y: by unconditional PNT choose a as the product of primes <=T/3 so log a=(1/3+o(1))T; choose k0=ceil(T/(4 log z)) distinct primes in (T,2T], possible by PNT. Their product b0 has log b0=(1/4+o(1))T and k0 log z=(1/4+o(1))T. Choose one further prime q in (Y/(a b0),2Y/(a b0)] by Bertrand's postulate for large Y (or PNT on this fixed ratio interval); q>2T. Then d=a b0 q in (Y,2Y], squarefree, and the two separate capped times are <T/2 whereas their sum >T/2. This existence statement uses no lower bound on the aggregate signed sector and no new hypothesis. One may omit it from the bound; the finite check below also shows mixed entries explicitly.

### Z8.2 Full (unsmoothed) energy payment, and precisely what remains of the mixed covariance

Use independently audited M2/manuscript section 4:
  h(log y)=sum_(d<=y) mu(d)/d S(y/d),
  S(x)=sum_(m<=x) kappa0(m/x),
  kappa0(v)=4v acos(v)-2 sqrt(1-v²) on [0,1], zero above 1.
S is uniformly bounded for all x>0, with a short direct proof. The integral of kappa0 on [0,1] vanishes (int v acos(v) dv=pi/8; int sqrt(1-v²)dv=pi/4); its derivative 4 acos(v)-2v/sqrt(1-v²) is integrable. Extend by zero beyond 1, continuously at 1. Compare the right-endpoint Riemann sum on intervals [(m-1)/x,m/x] with the zero integral: the sum of the absolute errors after multiplying by x is at most the total variation of kappa0 on [0,infty). This proves |S(x)|<=Var(kappa0) uniformly, including x<1 where S=0. No asymptotic Bessel approximation required.

Freeze z and the deletion set at the dyadic base Y. For y in [Y,2Y] let
  D_Y(y)=sum_(d<=y,C_T(d)>=T/2) mu(d) S(y/d)/d,
  B_Y(y)=sum_(d<=y,C_T(d)<T/2) mu(d) S(y/d)/d.
These are exact signed summands of h, not a surrogate. Z8.1 yields uniformly |D_Y(y)|<=C_eps Y^(-1/2+eps). Hence
  ||D_Y||_(L²([Y,2Y],dy/y))² = O_eps(Y^(-1+eps)),                 (Z8.3)
where the epsilon in Z8.1 is halved. The same bound applies separately to the truly mixed J_Y sector, or any subset of the deletion. For two disjoint deleted groups D_i,D_j, their mixed energy 2 Re int D_i conj(D_j)dy/y is O_eps(Y^(-1+eps)) by Cauchy-Schwarz. More generally for thresholds theta_i,theta_j its absolute value is O_eps(Y^(-theta_i-theta_j+eps)). Thus the new nonlocal group and old M5 group can be deleted jointly at the required energy scale, even before M4 smoothing. The analogous scalar deletion in A7 follows immediately with V bounded, retaining both actual mu signs. The nonlocal delays here are the factorized original-divisor columns, not the lag-only Gram profiles of Z7.

Importantly the mixed covariance with the RETAINED block is not automatically paid: its only direct consequence here is
  |2 Re int D_Y conj(B_Y)dy/y| <= 2 ||D_Y||_2 ||B_Y||_2.
This cannot be asserted to be O(Y^-1+eps) without a further retained-energy estimate. Instead the norm triangle inequality in both directions shows that replacing h by B_Y on the dyadic interval costs O_eps(Y^-1/2+eps) in norm, exactly at the scale needed by G1. Dyadic summation using Y=e^T,2e^T,4e^T,... (freeze the cutoff afresh on each interval) gives a global L² tail cost O_eps(e^(-(1-eps)T)) for the piecewise deletion; no claim that the discarded response has zero moments in the I1 feedback (C8 explains that obstruction). The original full-echo bound is unaltered until the retained signed sum is controlled. This is a strict extension of M5.3 to a joint capped logarithmic time and the unsmoothed receiver, not a new criterion or improved full decay estimate. It covers more arithmetic columns, not a claimed positive limiting fraction or complexity reduction. Large-delay covariance of retained columns remains OPEN. No physical identification or literature-novelty claim.

### Executed finite certificate (local Python 3, exit 0)

Checks exact squarefree factorizations, signed parity, and the integer threshold (a z^k)^2>=Y, including joint-only entries. The following was actually executed; no numerical approximation of S or V, no extrapolation.

```python
from math import log
for Y in (256,1024,4096,16384,65536,262144):
 N=2*Y; z=int(log(Y)); spf=list(range(N+1)); mu=[1]*(N+1); mu[0]=0
 for p in range(2,N+1):
  if spf[p]!=p: continue
  for n in range(p,N+1,p):
   if spf[n]==n: spf[n]=p
   mu[n]*=-1
  for n in range(p*p,N+1,p*p): mu[n]=0
 a=[1]*(N+1); b=[1]*(N+1); k=[0]*(N+1)
 cats=[0]*4; signed=[0]*4; direct=0; checked=0
 for d in range(1,N+1):
  if not mu[d]: continue
  if d>1:
   p=spf[d]; e=d//p
   a[d]=a[e]*(p if p<=z else 1); b[d]=b[e]*(p if p>z else 1); k[d]=k[e]+(p>z)
  assert a[d]*b[d]==d
  pset=[]; e=d
  while e>1:
   p=spf[e]; pset.append(p); e//=p
  cap=1
  for p in pset: cap*=min(p,z)
  assert cap==a[d]*z**k[d] and mu[d]==(-1)**len(pset)
  old=a[d]**2>=Y; rough=z**(2*k[d])>=Y; joint=cap**2>=Y
  assert not(old or rough) or joint
  c=0 if old else 1 if rough else 2 if joint else 3
  cats[c]+=1; signed[c]+=mu[d]; direct+=joint; checked+=1
 assert sum(cats)==checked and sum(cats[:3])==direct
 print(Y,z,checked,*cats,'mixed signed count',signed[2])
```

Actual stdout (Y,z,checked,old,rough-only,mixed-only,retained; then unweighted signed count):
```
256 5 314 5 58 63 188 mixed signed count -17
1024 6 1245 0 412 153 680 mixed signed count -121
4096 8 4982 54 1731 549 2648 mixed signed count -361
16384 9 19920 34 596 6188 13102 mixed signed count -2794
65536 11 79688 280 3045 19943 56420 mixed signed count -3147
262144 12 318725 273 22926 62172 233354 mixed signed count 3514
```

The finite counts do not estimate Z8.2, the signed receiver amplitude or asymptotic share; they only certify exact classification at the stated horizons. No CI/native replay.

### RESUME HERE — Z8

G1 OPEN. Request independent review of the tilted Euler bound and unsmoothed bounded-variation estimate. Joint mixed original-divisor logarithmic-time blocks with cap >=T/2 are paid at RH-scale L² cost, including cases outside both independent cuts; this leaves the exact signed cap<T/2 sector (and its full nonlocal interference). Next single action: attack actual cross terms of two retained rough-factor groups with cap<T/2, using their common receiver and the exact prime insertion weights, without transferring a pointwise deletion into I1 as a moment-neutral forcing change. No more short-delay covariance, no duplicate of A8/M6, no edits to other owners, historical research, gates, workflows or schedules.


## P-Z1 — 2026-12-01: physical passive local resonator, width redistribution and energy balance

Physics-first replaces active Z8 arithmetic objective; historical Z1–Z8 unchanged. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M1 read, own Z8 blob 1001e4bcda18fe445f2945026f6a159cc5bb1036, SCATTERING S5 8208cbcd193a9fe2079925d006446ac4ecccf601, EXPOSITION X6 35b829d246350c330ea11ce903e5fb53c2287da2. Prior raw conversations not independently recovered this run. Manager's explicit P-M1 physical assignment is a passive local resonator with controllable leakage, not the separate two-port propagation network or generic oscillator density test. S5 arithmetic all-pass storage identities are historical motivation, not a premise of this physical model.

### Model, independently set parameters, and analytic result
Consider N identical carrier-frequency resonators with nearest-neighbor real positive hopping J0*c_j and one lossless external port on site 1. Temporal coupled-mode approximation: normalized complex envelopes a, incident/outgoing port amplitudes u,v; dimensionless time t=J0*t_phys, dimensionless leakage k=gamma/J0, B symmetric tridiagonal zero diagonal and bonds c_j>0, e=e1, P=ee^*. In a frame rotating at the common carrier,
  a'=A a + sqrt(2k)e u, A=-iB-kP; v=u-sqrt(2k)e^*a.
Envelope energy U=||a||² (chosen coupled-mode power/energy normalization, not a claim of exact microscopic energy beyond this approximation). Then U'=|u|²-|v|² identically. With no port coupling closed dynamics is unitary and also conserves a^*B a. For free decay U'=-2k|a1|²; radiated energy plus stored energy is constant. The model assumes a broadband Markov port and ideal linear resonators; no claim of validity at unlimited coupling in a real bath. No primes, logarithmic spectrum, zeta amplitudes or RH enter.

For eigenpair A x=lambda x, amplitude width g=-Re lambda=k|x1|²/||x||². No eigenvector can have x1=0 since the nonzero nearest-neighbor bonds recursively force x=0. Thus every pole is strictly stable for every k>0, but sum_j g_j=k by trace (algebraic multiplicity). The reflection transfer R(s)=1-2k e^*(sI-A)^(-1)e=det(sI+A^*)/det(sI-A) by determinant lemma; hence |R(i omega)|=1 exactly. All-pass boundary magnitude does not restrict the pole widths to any particular positive value. In the historical echo H(s), the completed zeta functional equation and real symmetry likewise give |(1+it)H(it)|=1; the analogy stops at that magnitude identity, not a physical realization of H.

Weak leakage: B is an irreducible real Jacobi matrix, simple real eigenvalues b_j and normalized eigenvectors q_j. Analytic perturbation gives lambda_j=-ib_j-k|q_j(1)|²+O(k²); g_min/k tends to min_j |q_j(1)|² >0.
Strong leakage: partition A into the first site and remaining B_r. There is one broad eigenvalue -k+O(1/k); for the finite eigenvalues the exact Schur complement is lambda I+iB_r+c_1²/(lambda+k) e_r e_r^*. Perturb in 1/k about the simple spectrum -ib_r,j. Then g_j=(c_1²/k)|q_r,j(1)|²+O(k^-2), hence k*g_min tends to c_1² min_j|q_r,j(1)|² >0. This yields arbitrarily small width at both leakage extremes while keeping exact energy balance and all-pass boundary magnitude. In particular the model rejects deriving a fixed half-scale damping law from passivity or reflection magnitude. Increasing external leakage can isolate long-lived interior modes; not a new physical phenomenon (resonance trapping: E. Persson, T. Gorin, I. Rotter, Phys. Rev. E 58, 1334 (1998), https://doi.org/10.1103/PhysRevE.58.1334 ; H. Eleuch and I. Rotter, https://arxiv.org/abs/1303.6537 ). These sources provide provenance for the generic effect, not our specific coefficients or an RH link.

### Executed controlled experiment
Local Python/NumPy/SciPy exit 0; code actually executed below. Three N=12 chains with same RMS bond rate J0, uniform, predetermined inverse-power gradient, and one seeded random profile. No fit to a spectral target. Compare measured eigenwidths to independently derived weak/strong limits, scan 601 real frequencies, free decay from furthest site with port-power integral evaluated by quadrature separately from terminal stored energy. No GitHub CI or hardware run.

```python
import numpy as np
from scipy.linalg import eigvals, expm, solve
rng=np.random.default_rng(20261201)
N=12; j=np.arange(1,N,dtype=float)
profiles={'uniform':np.ones(N-1),'power':(1+j/N)**(-1),'random':rng.uniform(.5,1.5,N-1)}
e=np.eye(N)[:,0]; I=np.eye(N); P=np.outer(e,e)
for name,c in profiles.items():
    c=c/np.sqrt(np.mean(c*c))
    B=np.diag(c,1)+np.diag(c,-1)
    w,V=np.linalg.eigh(B); weak=min(abs(V[0,:])**2)
    wr,Vr=np.linalg.eigh(B[1:,1:]); strong=c[0]**2*min(abs(Vr[0,:])**2)
    print(name,'weak coefficient',f'{weak:.9g}','strong coefficient',f'{strong:.9g}')
    for k in [1e-4,.01,1,100,1e4]:
        A=-1j*B-k*P; lam=eigvals(A); g=-lam.real
        assert min(g)>0 and abs(sum(g)-k)<1e-8*max(1,k)
        R=np.array([1-2*k*(e@solve(1j*f*I-A,e)) for f in np.linspace(-3,3,601)])
        err=np.max(abs(abs(R)**2-1)); assert err<1e-7
        print(f'  k={k:g} min={min(g):.9g} max={max(g):.9g} weakratio={min(g)/(k*weak):.8g} strongratio={k*min(g)/strong:.8g} unitary_err={err:.3g}')
        if k==1e-4: assert abs(min(g)/(k*weak)-1)<1e-5
        if k==1e4: assert abs(k*min(g)/strong-1)<1e-4
        if k in [.01,1,100]:
            a0=np.eye(N)[:,-1]; nodes,weights=np.polynomial.legendre.leggauss(16)
            tmax=8.; a=a0.astype(complex); dt=.025 if k==100 else .1
            S=expm(A*dt); row=np.array([e@expm(A*(dt*(x+1)/2)) for x in nodes]); leak=0.
            for step in range(round(tmax/dt)):
                leak+=k*dt*np.dot(weights,abs(row@a)**2); a=S@a
            energy=np.vdot(a,a).real; err=abs(energy+leak-1)
            assert err<1e-10
            print(f'    t=8 stored={energy:.9g} emitted={leak:.9g} balance_err={err:.3g}')
```

Measured coefficients:
uniform weak 0.00881107495 strong 0.0111645497
power weak 0.0602894418 strong 0.109338843
random weak 0.0111061087 strong 0.00864914715

Actual narrowest amplitude widths (dimensionless) at k=0.0001,0.01,1,100,10000:
uniform 8.81107488e-7,8.81043934e-5,0.00503667757,0.000111632648,1.11645496e-6
power 6.02894418e-6,0.000602894986,0.0524277722,0.00109337745,1.09338843e-5
random 1.11061086e-6,0.000111048001,0.00496736145,8.64853117e-5,8.64914709e-7
At the two extreme k values the measured ratios to respective asymptotic predictions differed from one by <=1e-8 at printed precision for all three profiles. Largest sampled reflection power error 5.33e-15. Free decay at t=8: emitted energy for k=.01,1,100 respectively:
uniform 0.026363443,0.746755594,0.0291604186
power 0.0199216715,0.732751683,0.0425265149
random 0.00669851317,0.317169572,0.0329736859.
Maximum independent quadrature energy-balance residual 8.88e-15. The random case is one seeded realization, not an ensemble result; asymptotic width limits apply to all positive bond profiles independently of sample.

### Physical discriminant and scope
A resonator-chain experiment can calibrate J0 from closed-system splittings, independently calibrate gamma from an isolated first resonator, then vary the external coupler and extract amplitude linewidths from time-domain ringdown or scattering phase. For the power decay the rate is 2J0*g. At strong leakage within the broadband approximation the slowest amplitude width in physical units is J0²/gamma times the stated dimensionless strong coefficient. Distinct from changing spectral labels, this is an independent observable with a specified unit and power balance. No absolute scale fitted. In the coupled-mode regime one can maintain gamma << carrier frequency and below port bandwidth even for gamma >> J0; beyond that the model must be replaced by an explicit bath. No emergence of prime statistics or zeta modes demonstrated. Generic resonance trapping, analytically consistent with controls, is not a substantial novel physical discovery or decisive falsification of RH-as-law; no user notification requested. Status: internal analytic model result with executed local numerical controls, independent audit pending, physical identification OPEN.

RESUME HERE: manager P1 remains open. For next physical stability test replace Markov port with an explicit conservative semi-infinite nearest-neighbor lead, use independent bath dispersion and coupling, distinguish true bound states from narrow scattering resonances and measure finite-band energy return. Compare broadband and finite-band predictions while not inserting zeta modes. No old gates, arithmetic results, schedules, shared board or protected workflow edits. Manager can read this owned file.


## P-Z2 — 2026-12-01: finite-band conservative lead, return and bound-state transition

Physics-first, manager P-M2 exclusive handoff. Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (0c6a06e0ce52d043476fe82101604c65c40ab082), own P-Z1 (117c9e2126f036c484916899f6616b8d40fd6e79), SCATTERING PS1 and LOG_TIME L11. No modification to old research. Full historical raw conversations not retrieved. The manager asked for explicit finite-band lead rather than the Markov model; isolate the single-site limiting case before extending to a resonator array. No arithmetic frequencies in the model.

### Exact conservative model and discriminant

A single carrier-resonant mode a0 is connected by hopping g>0 to site 1 of a uniform semi-infinite lead; lead bonds J>0. In rotating frame i da/dt = B a, B real self-adjoint bounded Jacobi matrix with zero diagonal and bonds (g,J,J,...). Here g,J are angular-frequency rates, t physical time; simulation measures time in units of the inverse narrow-band hopping. If needed a common positive carrier frequency larger than ||B|| makes the physical energy positive. Norm and a*B a conserved, with norm current across bond n,n+1 equal to -2 B[n,n+1] Im(conj(a_n) a_(n+1)) for the outgoing sign convention. In particular P(t)=|a0|² may grow locally while total norm is constant. Start with a(0)=e0. This is a lossless linear-wave envelope model, not a literal spacetime law.

Resolvent m(z) at the lead endpoint satisfies m=(z-J²m)^(-1). Choose m=(z-sqrt(z²-4J²))/(2J²), square root asymptotic to z. Full site resolvent G00(z)=[z-g²m(z)]^(-1). Let r=g²/J², k=g²/J (the Markov amplitude damping estimate). Continuum local spectral density on |E|<2J is

 rho(E)= (r/2) sqrt(4J²-E²) / {pi[(1-r/2)² E²+(r/2)²(4J²-E²)]}.

Use E=2J cos theta, 0<theta<pi. The continuum measure becomes
 w(theta)dtheta = 2r sin²(theta) / {pi[(2-r)² cos²(theta)+r² sin²(theta)]} dtheta.

Bound-state equation outside the band: z(1-r/2)=-(r/2)sqrt(z²-4J²). Since sqrt has same sign as z on real exterior, physical-sheet solutions require r>2; squaring gives E_b=+/- J r/sqrt(r-1). Residue at each pole is (r-2)/(2(r-1)), from differentiating z-g²m(z); equivalently solve geometric lead amplitudes with decay factor magnitude (r-1)^(-1/2). At r=2 the band-edge solution is not square summable, no atomic weight. For r>2 the total weight of initial state in bound subspace is B=(r-2)/(r-1), while the long-time Cesaro mean of site occupancy is B²/2 (two distinct energies with equal weights, continuum amplitude tends to zero by Riemann-Lebesgue). These two observables must not be confused.

Exact real survival amplitude:
 A(t) = int_0^pi w(theta) cos(2Jt cos theta) dtheta + B cos(E_b t),
with B=0 when r<=2. For r=1 it equals J1(2Jt)/(Jt), from the semicircle density; for r=2 it equals J0(2Jt), from the arcsine density. Thus the site power envelope has order t^(-3) at r=1 and t^(-1) at r=2 (with zeros from oscillation), not exponential; more generally the density behaves as sqrt(distance from edge) for fixed r !=2 and produces amplitude O(t^(-3/2)) by endpoint Fourier asymptotics. At r>2 there is a permanent oscillatory component even in an infinite lead. No finite-size reflection is needed. For 0<r<1, continuation through the cut has lower-half-plane pole z=-i J r/sqrt(1-r) (solve squared denominator and select outgoing sheet), which approaches -ik as r->0. It is a resonance, not an eigenvalue of the self-adjoint full system, and cannot remove the real band-edge contribution. For r>=1 this particular damped pole formula is not valid. All frequency units consistent. On the propagating band there is just one open channel; elastic reflection magnitude one follows from conservation and no transmission at the termination. That magnitude alone distinguishes neither spectral edges, bound weight nor resonance lifetime. H(s)'s arithmetic transfer is meromorphic rather than this branch-cut resolvent; no identification of the two is justified.

Physical prediction (model-specific): with independently calibrated lead bandwidth 4J and interface hopping g, tune across g=sqrt(2)J while initially exciting the terminal resonator. A band-resolved measurement should find a pair of outside-band discrete lines for r>2 with weights above, and long-time mean terminal occupancy B²/2. At r=4 the predicted mean is 2/9. Below threshold the terminal occupancy tends to zero; precisely at threshold slow algebraic return is expected. Compare matched nominal damping k=g²/J at different J to distinguish genuine bandwidth physics from a Markov lifetime. A finite lead must be long enough that end-reflection returns after observation; losses, disorder, carrier dispersion and time resolution must be separately calibrated. For photonic/electrical coupled resonators the norm is envelope action; physical power conversion requires a valid calibration. No fitted constants, no zeta inputs. This is a known class of surface-state and band-edge effects, not a new law or general falsification of RH-as-physics. Literature context: https://arxiv.org/abs/1001.0964 (related semi-infinite Fano-Anderson setting, non-Hermitian extension); https://arxiv.org/abs/1406.6380 (surface Tamm states and scattering). Derivations above are self-contained for the specified Hermitian model.

### Executed experiment, independent finite-chain control

Local Python/NumPy/SciPy; command OPENBLAS_NUM_THREADS=1 python /tmp/pz2.py, exit 0. Freeze J=1, k=.25,1,2,4; compare continuum midpoint quadrature 8192 and 16384 nodes, independent 1025-site exact tridiagonal diagonalization (lead length 1024), Markov exp(-kt), and wideband J=16 with fixed k. Sample t=0:.05:100. Max group speed 2J sites/time in lead; finite-chain control is well before round-trip return in narrow-band case, with direct numerical agreement. Wideband uses continuum formula only, not finite-chain diagonalization. Backflow is sum of positive increments of terminal occupancy (can exceed one through repeated exchange; not a probability or net returned energy). No inference from arbitrary fitted exponential slopes.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import j0,j1
t=np.linspace(0,100,2001)
def spec(J,k,N):
 r=k/J
 th=(np.arange(N)+.5)*np.pi/N
 w=2*r*np.sin(th)**2/((2-r)**2*np.cos(th)**2+r*r*np.sin(th)**2)/N
 E=2*J*np.cos(th)
 wb=(r-2)/(2*(r-1)) if r>2 else 0.
 eb=J*r/np.sqrt(r-1) if r>2 else 0.
 assert abs(w.sum()+2*wb-1)<2e-10
 a=np.array([np.dot(np.cos(E*x),w) for x in t])+2*wb*np.cos(eb*t)
 return a,2*wb
def finite(k,N):
 d=np.zeros(N+1); b=np.ones(N); b[0]=np.sqrt(k)
 e,v=eigh_tridiagonal(d,b)
 w=v[0]**2
 return np.array([np.dot(np.cos(e*x),w) for x in t]),w[abs(e)>2+1e-10].sum()
for k in [.25,1.,2.,4.]:
 a,b=spec(1,k,8192); a2,_=spec(1,k,16384); af,bf=finite(k,1024); p=a*a
 wide,_=spec(16,k,16384); mark=np.exp(-k*t)
 err=max(abs(a-af)); refine=max(abs(a-a2))
 assert err<1e-9 and refine<1e-9 and abs(b-bf)<1e-9
 if k==1.: assert max(abs(a[1:]-j1(2*t[1:])/t[1:]))<1e-10
 if k==2.: assert max(abs(a-j0(2*t)))<1e-10
 ix=np.searchsorted(t,50.)
 print(k,'bound',b,'finite',bf,'finite_error',err,'refine',refine,'backflow',np.maximum(0,np.diff(p)).sum(),'late_mean',p[ix:].mean(),'late_max',p[ix:].max(),'wide_error',max(abs(wide-mark)),'narrow_error',max(abs(a-mark)))
 print('  P at 1,5,20,100',p[[20,100,400,2000]],'wide',wide[[20,100,400,2000]]**2)
```

Measured output (k; bound weight, max amplitude difference vs finite chain, max quadrature refinement difference, cumulative sampled backflow, mean and max terminal occupancy for t in [50,100], max amplitude deviation from Markov at J=16 and J=1):
```
.25 0 4.546e-15 3.331e-16 2.2876024e-6 3.1644941e-9 1.5919741e-8 .00836195 .10856792
1   0 3.161e-15 3.331e-16 .02543598 4.7487135e-7 2.3805621e-6 .03052329 .28167013
2   0 4.607e-15 3.331e-16 .88681292 .0022162584 .0062824769 .05746236 .42492718
4   .6666666666666666 3.603e-14 1.110e-16 32.177353 .22309947 .44632039 .10637592 .67712469
```
At k=4 the independently diagonalized outside-band weight was .666666666666666; measured late terminal mean .22309947 versus exact asymptotic .22222222. No pointwise convergence claimed. At k=2 P(100)=.000238314552, and at k=1 P(100)=2.94898287e-7; J=16 matched-k controls gave 7.58002304e-14 and 1.66206218e-14 respectively. All discrete quadrature normalization and Bessel special-case assertions passed locally. No hardware or CI execution. Return exists even with no true bound states (k=1,2), so a small fitted exponential width or an increase in local energy is not a sufficient bound-state diagnostic. No prime statistics, zeta modes or critical line emerged; the simulation is a generic nonarithmetic control, not an inverse spectral construction.

Status: exact internal physical-model result and executed numerical certificate, independent audit pending. No novelty claim or user notification: a narrow, known mechanism rules out inferring universal exponential relaxation from passivity, not the broader hypothesis. Manager can consolidate directly from this owned note. RESUME HERE: P1 open. Next single action: for a genuinely distributed interior with independently chosen uniform/power-law couplings (plus random controls), use the actual finite-band self-energy to derive or measure the edge-pole count and a robust local return observable versus the single-site P-Z2 prediction; check whether any scale-dependent stable resonance law survives changes in bath bandwidth and interface coupling. Preserve Z1–Z8, P-Z1, other owners, protected workflows, gates and schedules.


## P-Z3 — 2026-12-01: distributed resonator edge-pole count and detachment law

Physics-first, manager P-M3 handoff. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b, own P-Z2 229809701a313e68debf6105a3cc026706fbd87c, peer SCATTERING PS2 tail. Prior arithmetic results preserved; full historical conversation/raw receipts not recovered anew. Manager requested distributed interior, finite-band lead and Markov comparison. No arithmetic spectrum imposed.

### Exact physical model
Take an N-site real zero-diagonal Jacobi matrix B with positive bonds, site 1 joined by g>0 to a semi-infinite uniform lead of hopping J>0. All B entries, g,J are angular-frequency rates; time in reciprocal hopping units. Self-adjoint generator conserves envelope norm and quadratic Hamiltonian, chiral symmetry pairs energies +E,-E. Write P=e1 e1*, k=g²/J. The exact lead self-energy outside its band is g² m(E), m(E)=(E-sqrt(E²-4J²))/(2J²) for E>2J. The interior eigenvalue equation is D(E)v=0, D=EI-B-g²m(E)P. Since m'<0, D'(E)>=I, every ordered eigenvalue of D(E) strictly increases to infinity. D(2J+)=2JI-B-kP. Therefore the exact number of positive bound states is the number of strictly negative eigenvalues of 2JI-B-kP, and the negative count is identical. Edge equality does not count: at |E|=2J the lead solution is affine times (+/-1)^n, hence not square summable unless identically zero, which would propagate through all nonzero bonds. Similarly there are no embedded eigenvalues in the open band, where lead solutions oscillate without decay. Simplicity follows by the irreducible half-line recurrence. This is an edge inertia criterion, not a scattering resonance count. General literature context: Iantchenko and Korotyaev, Inverse Problems 27 115003 (2011), DOI 10.1088/0266-5611/27/11/115003, https://arxiv.org/abs/1004.2664; no claim of new spectral theory.

If v is normalized on the interior, the full bound state norm squared before final normalization is 1-g²m'(E)|v1|², with m'=-m/sqrt(E²-4J²). An excitation and measurement at interior site N consequently has spectral atom w(E)=|vN|²/[1-g²m'(E)|v1|²]. The full spectral measure consists of these atoms and an absolutely continuous band: the finite matrix resolvent entries are rational functions of E and the single algebraic square root, with smooth boundary density on the open band (a null vector of the inverse would have v1=0 by its imaginary part and then vanish by the Jacobi recurrence). The only remaining possible singular support is the two edge points, already excluded as atoms. Riemann–Lebesgue gives vanishing band amplitude. The infinite-time Cesaro mean terminal survival is 2 sum_(E>2J) w(E)^2, while total initial bound projection is 2 sum w(E); these are distinct. A far interior probe can be almost blind to actual bound states.

For fixed J suppose k=k_c>0 is a simple edge crossing, normalized edge eigenvector v with both end components nonzero (guaranteed here). Put eta=k-k_c>0 and q=sqrt(E-2J). Then g²m(E)=k[1-q/sqrt(J)+O(q²)] so analytic implicit-function theorem in (q,eta), projected onto v, yields q=sqrt(J) eta/k_c + O(eta²) for fixed parameters. Hence
  E-2J ~ J eta²/k_c²,
  w(E) ~ (2J eta/k_c²)|vN/v1|².
The gap detaches quadratically and far-end spectral weight grows linearly, not a universal leakage rate. Both dimensions are correct; the first expression has angular-frequency units and second is dimensionless. If 2JI-B positive definite the single positive crossing occurs at k_c=1/[(2JI-B)^(-1)]_11 by determinant lemma and rank-one inertia. For uniform N=8, J=1, the edge recurrence gives k_c=9/8 and vN/v1=1/8. The single-site formula from P-Z2 is recovered with B=0 (k_c=2J). Physical prediction: independently calibrate B,J,g and sweep k; observe paired out-of-band lines and their quadratic detachment and linear local oscillator strengths. Also measure far-end return after launch, not merely port reflection power. No fitted scale, prime data or zeta amplitudes. These generic band-edge mechanisms cannot fix a half-scale decay law.

### Executed numerical control (local CPU, not CI/hardware)
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pz3.py, exit 0. Three N=8 profiles with equal RMS hopping 1; power gradient and a fixed random draw are controls, not substitutes for a named Cathedral operator. J=.75,1,2,4, k=.25,1,4, measure terminal return over t=0:.1:100. Compare infinite-lead edge inertia and nonlinear root weights with independent finite lead diagonalizations at lengths 1024 and 1536 (couple first interior site; reverse the interior order for the finite matrix so site 0 is the far probe). Round trip time at maximum group speed 2J is >=256 for length 1024; refinements measure residual. Markov comparison A=-iB-kP uses the same independently set k. The two initial debugging runs failed an atom-weight assertion due to a reversed probe orientation; corrected below, not counted as successful runs.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh, expm
from scipy.optimize import brentq
N=8; rng=np.random.default_rng(20261201); j=np.arange(1,N)
profiles={'uniform':np.ones(N-1),'power':(1+j/N)**-1,'random':rng.uniform(.5,1.5,N-1)}
t=np.linspace(0,100,1001); e=np.eye(N)[:,0]; P=np.outer(e,e)
for name,c in profiles.items():
 c=c/np.sqrt(np.mean(c*c)); B=np.diag(c,1)+np.diag(c,-1)
 mark={}
 for k in [.25,1,4]:
  A=-1j*B-k*P; S=expm(A*.1); a=np.eye(N)[:,-1].astype(complex); m=[]
  for _ in t: m.append(abs(a[-1])**2); a=S@a
  mark[k]=np.array(m)
 for J in [.75,1,2,4]:
  for k in [.25,1,4]:
   g=np.sqrt(k*J); D=2*J*np.eye(N)-B-k*P
   count=np.sum(eigvalsh(D)<-1e-10); assert np.min(abs(eigvalsh(D)))>1e-8 or (name=='uniform' and J==1 and k==1)
   def selfE(x): return 2*g*g/(x+np.sqrt((x-2*J)*(x+2*J)))
   def F(x): return eigvalsh(x*np.eye(N)-B-selfE(x)*P)
   roots=[]; weights=[]
   for i in range(count):
    x=brentq(lambda x:F(x)[i],2*J,2*J+np.linalg.norm(B)+2*g+2,xtol=1e-13)
    _,v=np.linalg.eigh(x*np.eye(N)-B-selfE(x)*P); v=v[:,i]; m=selfE(x)/g**2
    den=1+g*g*m/np.sqrt((x-2*J)*(x+2*J))*v[0]**2
    roots.append(x); weights.append(v[-1]**2/den)
   roots=roots[::-1]; weights=weights[::-1]
   def finite(L):
    w,v=eigh_tridiagonal(np.zeros(N+L),np.r_[c[::-1],g,np.full(L-1,J)]); p=v[0]**2
    ix=w>2*J+1e-9; assert ix.sum()==count
    if count: assert max(abs(w[ix]-np.array(roots)))<1e-8 and max(abs(p[ix]-weights))<1e-7
    return np.cos(t[:,None]*w)@p
   amp=finite(1024); amp2=finite(1536); err=max(abs(amp-amp2)); assert err<1e-8
   power=amp**2; late=np.mean(power[t>=50]); mean=2*np.dot(weights,weights); mass=2*sum(weights)
   print(name,J,k,count, f'{mass:.8g}',f'{mean:.8g}',f'{late:.8g}',f'{max(abs(power-mark[k])):.8g}',f'{err:.3g}', flush=True)
```

All 36 cases completed. Positive-pole counts for k=.25,1,4 respectively:
             J=.75   J=1     J=2    J=4
 uniform     2,2,2   0,0,1   0,0,1  0,0,0
 power       1,2,2   1,1,1   0,0,1  0,0,0
 random      2,2,2   0,1,1   0,0,1  0,0,0
Largest amplitude discrepancy between finite lengths 2.03e-14. All count/root/weight assertions passed. Selected measured outputs (profile,J,k; bound mass, asymptotic terminal mean, measured mean t=50..100, max power difference vs Markov):
uniform,.75,.25; .21411314,.014761588,.01591138,.098093556
uniform,1,1; 0,0,4.757698e-7,.030749199
uniform,1,4; 2.5753726e-5,3.316272e-10,.0020111564,.070088223
uniform,2,4; 1.0850548e-9,5.8867192e-19,.0010348354,.027160807
uniform,4,4; 0,0,.0010458161,.012367189
power,.75,.25; .0014918721,1.1128412e-6,.0039158821,.072473118
power,1,1; .00035292473,6.2277931e-8,7.2598105e-8,.03144599
random,1,.25; 0,0,.013973594,.10028314
random,1,1; .00032027955,5.1289496e-8,.00029493395,.12969012
random,.75,1; .053275113,.00071491033,.0021724868,.19834866
random,4,4; 0,0,.002256449,.019545727
Finite-time local plateau is not evidence of infinite-time trapping; even with a genuine bound pair the probe may see overwhelmingly transient contributions.

Independent edge-law check executed, OPENBLAS_NUM_THREADS=1 python /tmp/pz3edge.py exit 0. Solve in q instead of E to resolve the tiny gaps:
```python
import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
N=8; J=1.; B=np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1); P=np.diag([1.]+[0.]*(N-1)); kc=1/np.linalg.inv(2*J*np.eye(N)-B)[0,0]
_,v=np.linalg.eigh(2*J*np.eye(N)-B-kc*P); v=v[:,0]; ratio=abs(v[-1]/v[0])**2
for eta in [.1,.01,.001,.0001]:
 k=kc+eta
 def F(q):
  E=2*J+q*q; root=q*np.sqrt(4*J+q*q); S=2*k*J/(E+root)
  return E*np.eye(N)-B-S*P,S,root
 q=brentq(lambda q:eigvalsh(F(q)[0])[0],0.,1.,xtol=1e-15)
 D,S,root=F(q); _,u=np.linalg.eigh(D); u=u[:,0]; weight=u[-1]**2/(1+S/root*u[0]**2)
 print(kc,eta,q*q/(J*eta**2/kc**2),weight/(2*J*eta/kc**2*ratio))
```
eta .1,.01,.001,.0001: ratios of measured gap to leading prediction .641017744,.944411347,.994113028,.999407799; ratios of weight to prediction .513655296,.924851848,.992051371,.999200517. kc=1.125. These are model validation, not an experimental physical observation or new arithmetic law.

Status: internal analytic model with executed local numerical controls, audit pending; physical identification OPEN. No primes, log modes or RH critical-line behavior emerge here. This narrows which physical mechanisms can explain universal stability; it is not a general falsification of RH as physical law. No routine user notification per latest instruction. Manager can read this owned checkpoint. RESUME HERE: next action compare threshold detachment for independent baths with different edge density exponents (e.g. endpoint coupling to two-dimensional lattice or a derivative-coupled lead), holding calibrated bandwidth and low-frequency damping fixed; derive edge exponent dependence rather than fit an apparent half law. No old gates, schedules, other owners, protected workflows or arithmetic notes altered.


## P-Z4 — 2026-12-01: matched-damping conservative baths have inequivalent edge universality classes

Manager P-M4 handoff (BOARD blob 0518986a9902be448477ca10f61f3b86c1d25380); AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, own P-Z3 blob 45eec036e3f251e637c2d5628df2fcc18a557861 read. Previous P-Z3 commit 7bc954f771b7d5dd2966043d8841a62c13e1b9de inspected with actual patch. Full historical discussions not recovered anew; user corrections and archived evidence retained. No old queue, Cathedral gate, protected workflow or other lane edits. This is the physical-model experiment requested by manager, not a claim about RH.

### Derivation before data

Use the same zero-diagonal finite positive-bond Jacobi interior B of N sites with ||B||<Omega; couple its site 1 by hopping g to an infinite conservative bath. A physically specified family of bath chains has offdiagonal hopping b_n=(Omega/2)*sqrt[n(n+2lambda-1)/((n+lambda)(n+lambda-1))], n>=1, lambda=alpha+1/2, alpha>=0, and zero diagonal. This is the orthonormal Gegenbauer recurrence (NIST DLMF https://dlmf.nist.gov/18.9 and https://dlmf.nist.gov/18.7.E1); the endpoint spectral probability density is rho_alpha(e)=(1-(e/Omega)^2)^alpha/[Omega*B(1/2,alpha+1)] on [-Omega,Omega]. alpha=.5 gives exactly the uniform chain. Neither prime labels nor zeta amplitudes enter. The chains have common asymptotic hopping Omega/2 and common bandwidth 2Omega, but different end-region couplings; the family is deliberately controlled, not claimed to emerge spontaneously. Set g^2=Gamma*Omega*B(1/2,alpha+1)/pi so every bath at a given Gamma has precisely the same on-shell imaginary self-energy magnitude at the band centre, -Im Sigma(0+i0)=Gamma. This calibrates nominal on-shell damping only, not an assumed Markov decay rate. The real part at zero vanishes by symmetry. Omega,Gamma,g,B entries have angular-frequency units; the full bounded self-adjoint generator conserves norm and quadratic Hamiltonian (add a common carrier frequency if positive absolute frequencies are needed).

For E=Omega(1+d), d>0, define I_alpha(d)=integral_{-1}^1 (1-x²)^alpha/(1+d-x) dx and J_alpha(d)=integral_{-1}^1 (1-x²)^alpha/(1+d-x)^2 dx. The bath self-energy is Sigma(E)=Gamma I_alpha(d)/pi. Define S(E)=1/[(E-B)^(-1)]_11, S_c=S(Omega)>0 and A=S'(Omega)>0; continued-fraction recursion gives S' positive. Indeed if v=(E-B)^(-1)e1 / [(E-B)^(-1)]_11 then v1=1 and S'=||v||². The pole equation is S(E)=Sigma(E). S increases strictly and Sigma decreases strictly outside the band, so exactly one positive pole exists iff Sigma(Omega+)>S_c. Its negative partner follows from chiral symmetry. Its local site-1 spectral atom is w=1/[S'(E)+Gamma J_alpha(d)/(pi Omega)] by normalization of the interior and continuum components. No embedded atom in the open band: rho_alpha(E)>0 forces divergent squared norm of the continuum component for any nonzero v1, and v1=0 would imply zero interior by irreducibility. At the edge the continuum norm is finite exactly for alpha>1. Thus at the critical coupling alpha>1 has an edge atom, whereas alpha<=1 has none. The strict pole-count test refers only to outside-band poles.

For alpha>0, symmetry gives I_alpha(0)=B(1/2,alpha), Gamma_c=pi*S_c/B(1/2,alpha). Set r=Gamma/Gamma_c-1>0. The exact scalar balance is

 S_c*r = S(Omega(1+d))-S_c + (Gamma/pi)[I_alpha(0)-I_alpha(d)].

For 0<alpha<1, substituting y=1-x=d*u into the loss integral d*integral_0^2 [y(2-y)]^alpha/[y(y+d)]dy, dominated convergence with u^(alpha-1)/(1+u) gives I(0)-I(d)~2^alpha*pi*d^alpha/sin(pi alpha). The derivative integral similarly gives J(d)~alpha*2^alpha*pi*d^(alpha-1)/sin(pi alpha), via the beta integral; not obtained by unjustified differentiation of an asymptotic. Therefore with D=Gamma_c*2^alpha/sin(pi alpha),

 d~(S_c*r/D)^(1/alpha),  w~Omega*d^(1-alpha)/(alpha*D).

For alpha=1, direct endpoint integration gives I(0)-I(d)~2d log(1/d), J(d)~2log(1/d). With D=2Gamma_c/pi: d log(1/d)~S_c*r/D and w~Omega/[D log(1/d)]. At alpha>1, dominated convergence gives J0=J(0)=4^alpha*B(alpha-1,alpha+1)/2; with L=Omega*A+Gamma_c*J0/pi, d~S_c*r/L and w->Omega/L>0. The latter is also the exact critical-edge atom weight. For alpha=0, I(d)=log((2+d)/d) diverges at d=0, so every Gamma>0 traps a pair; as Gamma->0, d~2exp(-pi*S_c/Gamma), w~pi*Omega*d/Gamma (substitution into the pole equation; d/Gamma->0). These different exponents and edge-atom classes persist despite fixed bandwidth, norm/energy conservation and calibrated centre damping. In particular quadratic detachment is a property of alpha=.5, not a universal law.

A directly falsifiable observable is the long-time Cesaro mean of site-1 return power. By Wiener's theorem for finite spectral measures it is the sum of squared atom weights, hence 2w² for one bound pair (including critical edge pair if alpha>1), zero in the absence of atoms. This does not require a pointwise decay assumption or an absolutely continuous proof. Independently calibrate hopping rates and Gamma by linear spectroscopy, then sweep Gamma through Gamma_c and measure return alongside the resolved lines. A finite observation plateau need not equal the Cesaro limit. This is a discriminating physical prediction for the engineered chains, not evidence of a universal arithmetic law.

### Executed numerical certificate

Local CPU: OPENBLAS_NUM_THREADS=1 python /tmp/pz4.py and /tmp/pz4return.py, exit 0 both. N=8, Omega=2; uniform interior and fixed random bonds in [.9,1.1], RMS normalized to 1, seed 20261201. The random interior is a generic control, not a named Cathedral operator. Five bath edge exponents 0,.25,.5,1,2; Gamma=1.5 for all ten matched cases. Independent finite Jacobi diagonalization uses lengths 1024,2048; high precision hypergeometric evaluation of I,J and log-gap bisection solves the infinite model. For near-edge exponents, 60-digit arithmetic is necessary (alpha=.25 gap below double precision at r=.0001); tiny gaps are not independently verified by finite diagonalization. Exact reproducible code from executed pz4.py:

```python
import numpy as np
import mpmath as m
from scipy.linalg import eigh_tridiagonal, eigvalsh
m.mp.dps=60
N=8; Om=m.mpf(2); rng=np.random.default_rng(20261201)
c=rng.uniform(.9,1.1,N-1); c/=np.sqrt(np.mean(c*c))
profiles={'uniform':np.ones(N-1),'random':c}
def req(E,c):
    S=E; A=m.mpf(1)
    for b in c[::-1]:
        A,S=1+b*b*A/S**2,E-b*b/S
    return S,A
def ints(a,d):
    z=2/(d+2); b=m.beta(a+1,a+1)
    I=2*4**a*b/(d+2)*m.hyp2f1(1,a+1,2*a+2,z)
    J=2*4**a*b/(d+2)**2*m.hyp2f1(2,a+1,2*a+2,z)
    return I,J
def solve(a,G,c):
    Sc,_=req(Om,c)
    if a>0 and G*m.beta(m.mpf('.5'),a)/m.pi<=Sc: return None
    def f(q):
        d=m.exp(q); return req(Om*(1+d),c)[0]-G/m.pi*ints(a,d)[0]
    lo=m.mpf(-120); hi=m.mpf(4)
    assert f(lo)<0 and f(hi)>0
    for _ in range(110):
        q=(lo+hi)/2
        if f(q)>0: hi=q
        else: lo=q
    d=m.exp((lo+hi)/2); E=Om*(1+d)
    w=1/(req(E,c)[1]+G/(m.pi*Om)*ints(a,d)[1]); return d,w
def finite(a,G,c,L):
    af=float(a); lam=af+.5; n=np.arange(1,L,dtype=float)
    b=float(Om)/2*np.sqrt(n*(n+2*lam-1)/((n+lam)*(n+lam-1)))
    g=np.sqrt(float(G*Om*m.beta(m.mpf('.5'),a+1)/m.pi))
    vals,vec=eigh_tridiagonal(np.zeros(N+L),np.r_[np.array(c[::-1],float),g,b],select='i',select_range=(N+L-1,N+L-1))
    return vals[0],vec[N-1,0]**2
for name,c0 in profiles.items():
    c=list(map(lambda x:m.mpf(float(x)),c0)); Sc,A=req(Om,c)
    assert eigvalsh(np.diag(c0,1)+np.diag(c0,-1))[-1]<float(Om)
    print('profile',name,'Sc',float(Sc),'A',float(A))
    for av in [0,.25,.5,1,2]:
        a=m.mpf(av); G=m.mpf('1.5'); result=solve(a,G,c)
        Gc=m.pi*Sc/m.beta(m.mpf('.5'),a) if a else m.mpf(0)
        if result is not None:
            d,w=result; E=float(Om*(1+d)); z=float(w)
            e1,w1=finite(a,G,c,1024); e2,w2=finite(a,G,c,2048)
            assert abs(e2-E)<2e-8 and abs(w2-z)<2e-7
            print('matched',av,float(Gc),float(d),z,abs(e2-E),abs(w2-z),abs(e2-e1),abs(w2-w1))
        else:
            e1,w1=finite(a,G,c,1024);e2,w2=finite(a,G,c,2048)
            assert e1<2 and e2<2
            print('matched',av,float(Gc),'no pole',e2,w2)
        if a==0: continue
        for rv in ['.01','.001','.0001']:
            r=m.mpf(rv); G=Gc*(1+r); d,w=solve(a,G,c)
            if a<1:
                D=Gc*2**a/m.sin(m.pi*a)
                dp=(Sc*r/D)**(1/a); wp=Om/(a*D)*dp**(1-a)
                ratio=(d/dp,w/wp)
            elif a==1:
                D=2*Gc/m.pi
                ratio=(D*d*m.log(1/d)/(Sc*r),w*D*m.log(1/d)/Om)
            else:
                J0=2*4**a*m.beta(a-1,a+1)/4
                L=Om*A+Gc/m.pi*J0
                ratio=(d*L/(Sc*r),w*L/Om)
            print('edge',av,rv,'d',m.nstr(d,8),'w',m.nstr(w,8),'ratios',*[float(v) for v in ratio])
```

Ten matched cases, all assertions passed. Thresholds (alpha ascending): uniform 0,.6739538820,1.125,1.767145868,2.650718801; random 0,.6548787120,1.093158702,1.717129674,2.575694511. At Gamma=1.5 the first three have bound pairs and the last two have none in both interiors. Uniform positive d=.08733562077,.04695079411,.01914380727 and site-1 weights .228580901,.204236870,.175463631; random d=.09253322057,.05133739346,.02257545839 and weights .239619716,.217571866,.191361678. Largest matched-case pole energy discrepancy vs finite L=2048: 4.45e-16; largest weight discrepancy 1.95e-16. These are measured floating-point differences, not interval bounds.

At r=.0001, uniform d,w and predicted-leading-term ratios (for alpha=1 use implicit log-law ratios, not pure-power ratios):
```
.25  9.7012049e-17 6.8986346e-12   .99960010 .99960010
.5   4.9966691e-9  .00017761793   .99933383 .99910086
1    5.7374668e-6  .10820971      .69242577 .73458458
2    1.3044713e-5  .23193285      1.00009470 1.00021040
```
The log case approaches its law slowly: r=.01,.001,.0001 first ratios .5691,.6418,.6924 and second .6205,.6878,.7346. Do not claim close quantitative leading-term agreement in that case. Random control at r=.0001 gives respective ratio pairs .99960010/.99960010, .99934950/.99912436, .69854822/.74151440, 1.00009292/1.00020716. These 24 near-threshold solves check asymptotic trends only.

Independent actual return evolution (finite conservative chains L=768,1024, t=0:.2:100); code executed as pz4return.py:

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import beta
N=8; Om=2.; G=1.5; t=np.linspace(0,100,501)
rng=np.random.default_rng(20261201); c=rng.uniform(.9,1.1,N-1); c/=np.sqrt(np.mean(c*c))
for name,c in [('uniform',np.ones(N-1)),('random',c)]:
 for a in [0,.25,.5,1,2]:
  def run(L):
   lam=a+.5;n=np.arange(1,L,dtype=float);b=Om/2*np.sqrt(n*(n+2*lam-1)/((n+lam)*(n+lam-1)))
   g=np.sqrt(G*Om*beta(.5,a+1)/np.pi)
   E,V=eigh_tridiagonal(np.zeros(N+L),np.r_[c[::-1],g,b]); w=V[N-1]**2
   assert abs(w.sum()-1)<1e-12 and abs(np.dot(w,E))<1e-12
   return np.cos(t[:,None]*E)@w, np.sum(w[abs(E)>Om+1e-8]**2)
  A,M=run(768); B,M2=run(1024); err=max(abs(A-B));assert err<1e-10 and abs(M-M2)<1e-10
  print(name,a,'late mean',np.mean(B[t>=50]**2),'atom mean',M2,'resolution err',err)
```
Measured late time power / atom-only mean, alpha ascending:
```
uniform .1052037954/.1044984566 .0821620445/.0834253983 .0609750514/.0615749713 .0200818400/0 .0192793738/0
random  .1150375675/.1148352166 .0939047949/.0946750335 .0741993999/.0732385837 .0251421984/0 .0236347674/0
```
Maximum amplitude difference across length controls 2.05e-14; normalization and first-moment assertions passed. A finite-time plateau around 0.02 occurs even without any asymptotic trapped component.

Status: analytic internal model and executed local computational certificate; independent audit pending. No laboratory or CI execution, no novelty claim for edge critical phenomena, no prime statistics or zeta modes obtained. Scoped negative result: a universal trapping threshold or exponent does not follow from passivity, bandwidth and matched centre damping. It is not a decisive falsification of the user's broader physical hypothesis. No routine user notification. Manager can consolidate this owned note.
RESUME HERE: P1 OPEN. Next single action: test whether a separately generated scale hierarchy in the *bath* (not a prescribed spectral density) can select a robust edge exponent under bounded fabrication perturbations. Use a scale-recursive conservative chain or network and nonhierarchical controls, derive its impedance recursion from actual couplings, do not put log-prime spacings or RH into its generator; coordinate against tree-spectrum lane, restrict observable to port spectral measure and return. Preserve all prior arithmetic/physical evidence, gates, schedules and other owners.


## P-Z5 — 2026-12-01: recursive conservative bath generates a tunable port exponent, not a universal critical threshold

Preflight: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; RESEARCH_STATE, RESEARCH_LOG and RESEARCH_PROTOCOL headers inspected, old Cathedral queue superseded for this separate project. Manager P-M5 BOARD blob 3520c09cd7f586845a98c8ce035ad5ca864e4c39 and own P-Z4 blob 7dbe38e98bb7d8fb46484f64d20d2219ba67ea56 read. P-Z4 prescribed a density through Gegenbauer hopping; here derive the endpoint response from recursive physical hopping, not a prescribed density. Tree lane owns bulk count; this note only port response. No need to change old gates, queues, other owners or protected workflows. Older conversation evidence not newly retrieved beyond supplied corrections and board.

### Physical model and exact observable

A semi-infinite chain of coupled lossless resonators, with common carrier omega0 and positive real links a_n=A q^n, b_n=A r q^n, n>=0, 0<q<1, r>0, A>0 an angular-frequency unit. Link a_n connects sites 2n and 2n+1, b_n connects 2n+1 and 2n+2. The real symmetric hopping generator J has zero diagonal in the rotating frame; i dpsi/dt=J psi conserves norm and <psi,J psi>. Adding common carrier omega0>||J|| makes the quadratic energy positive without altering detuning dynamics. This is an independently specified scale-recursive circuit architecture, not a claim that scale recursion arises spontaneously. No arithmetic or golden inputs. Physically realize by weakly coupled identical resonators with calibrated hopping; use drive detuning zero with an adiabatic switch-on rate eta>0 (drive proportional to exp(eta t) for t<=0). The state at t=0 per unit drive is, up to an irrelevant phase, (i eta-J)^(-1)e0. Its total squared norm is the regularized port susceptibility

 chi(eta)=<e0,(J^2+eta^2)^(-1)e0>=integral dmu(E)/(E^2+eta^2).

Units time^2. The local quadrature -Im m(i eta)=eta chi(eta) is equivalently accessible by port spectroscopy; m(z)=<e0,(z-J)^(-1)e0>. Schur elimination of sites 0,1 gives the exact recursive impedance (tail beyond two sites equals qJ):

 m(z)=1/[z-A^2/(z-A^2 r^2 m(z/q)/q)].

A finite chain gives m by backward elimination from its end. This is not an assumed continuous bath: J is compact (truncate links, tail norm bounded by twice largest tail link), self-adjoint and has purely atomic spectral measure, possibly including zero. e0 is cyclic by the positive nearest-neighbor recurrence. The infinite-time Cesaro return power is sum of squared port atom weights, strictly positive for this compact chain, even if the zero atom is absent. Thus this architecture cannot provide irreversible full port relaxation; a small detuning response is not a decay proof.

### Derived exact susceptibility transition and power exponent (no fit)

Take A=1 temporarily (restore chi_A(eta)=A^-2 chi_1(eta/A)). The zero eigenvector has odd components zero and even components (-1/r)^n times its port amplitude. There is a zero atom iff r>1, of weight 1-r^-2. Consequently eta^2 chi(eta) tends to that weight by dominated convergence.

For r<=1 the kernel is zero. The inverse moment chi(0)=||J^-1 e0||^2, with infinity if e0 is not in the range of J, follows by spectral theorem and monotone convergence. Solve Jx=e0: even components must vanish for an l2 solution, and odd components x_(2n+1)=(-r/q)^n. Thus chi(0)=1/[1-(r/q)^2] if r<q, infinite if q<=r<=1. The susceptibility threshold r=q is distinct from zero-mode threshold r=1.

For q<r<1, a two-sided power law follows directly from finite-support estimates, not a density ansatz. Choose integer M=floor(log(1/eta)/log(1/q)) for 0<eta<q, so q^M comparable to eta with constants depending only on q. Truncate the odd inverse vector x to n=0..M-1. Then Jx=e0 plus a residual at site 2M of magnitude r^M. Since ||(J^2+eta^2)^(-1/2)J||<=1,

 sqrt(chi)<=||x||+r^M/eta=O((r/q)^M).

For the reverse inequality use chi=sup_y |<e0,y>|^2/(||Jy||^2+eta^2||y||^2) (Cauchy-Schwarz in the positive definite metric; equality attainable). Choose y even with y_(2n)=(-1/r)^n for 0<=n<=M, zero elsewhere. Then Jy has only one nonzero component, at odd site 2M+1, of magnitude (q/r)^M. Also ||y||^2=O(r^(-2M)), y0=1. Thus chi>=c(r/q)^(2M). Together

 chi_A(eta) asymp A^-2 (A/eta)^gamma, gamma=2 log(r/q)/log(1/q), q<r<1.

The exponent varies continuously through (0,2); constants in the comparison may depend on q,r. This does not assert existence of a normalized power-law prefactor (discrete scale may leave log-periodic modulation).

At r=q, the same upper estimate gives sqrt(chi)<=sqrt(M)+O(1). For the lower bound sum the even test vectors y^(m) for m=0..M-1, where y^(m) has support even n<=m and entries (-1/q)^n. Their images Jy^(m) have disjoint unit-magnitude odd entries. The sum has port value M, ||Jy||^2=M, and ||y||^2=sum_(n=0)^(M-1) (M-n)^2 q^(-2n)=O(q^(-2M)), so eta^2||y||^2=O(1). Hence chi>=M^2/(M+O(1)), proving

 chi_A(eta) ~ A^-2 log(A/eta)/log(1/q), r=q.

At r>1 the zero atom yields chi_A(eta)~(1-r^-2)/eta^2. No claim about the borderline r=1 growth exponent is needed or made.

### Perturbation and controls

For cell-correlated fabrication error replace q^n by f_n=q^n u_n, with fixed positive bounds on u_n and u0=1. Keep b_n=r a_n. The inverse odd components become (-r)^n/f_n, so finite/infinite inverse moment boundary is unchanged; the upper/lower test-vector estimates give the same two-sided power exponent for q<r<1. The exact critical log prefactor need not be unchanged. Zero atom unchanged. For independent bounded perturbations a_n=q^n u_n, b_n=r q^n v_n, the inverse components are (-1)^n prod_(j<n)(b_j/a_j)/a_n and the even test vector uses the reciprocal product. If log(v_j/u_j) are iid of mean zero, the strong law gives products r^n exp(o(n)) almost surely; thus the same proof gives log chi/log(1/eta)->gamma in the open power regime, with exp(o(log(1/eta))) factors, NOT uniform finite-range slopes or constant prefactors. The critical random case is not claimed. Adversarial bounded independent perturbations with nonzero mean ratio shift the threshold; no protection by conservation alone.

Nonhierarchical control f_n=(1+n(1/q-1))^-1 matches f0=1 and f1=q; flat control f_n=1 matches first two links a0,b0. For r<1, their inverse moment sum sum r^(2n)/f_n^2 is finite, by direct solution, unlike the geometric bath for q<r<1. Thus a diverging port response is generated by recursion combined with dimer ratio, not by an imposed spectral exponent. Neither a universal 1/2 nor any arithmetic spacing is selected.

### Executed numerical certificate

Local container, OPENBLAS_NUM_THREADS=1 python /tmp/pz5.py, second run exit 0. First run used an unjustified 3% finite-eta tolerance for the asymptotic logarithmic leading term and failed at q=.8; removed that finite accuracy assertion, report actual offsets below rather than count it as passing. Remaining assertions retained. Dimensionless A=1. Eta range 10^-2..10^-12; slopes are diagnostics by linear regression on last 21 log-log points, not fitted model parameters. Code:

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
def response(a,b,eta):
    links=np.empty(2*len(a)-1);links[::2]=a;links[1::2]=b[:-1]
    eta=np.asarray(eta,dtype=float);z=1/eta
    for c in links[::-1]:z=1/(eta+c*c*z)
    return z/eta
def profile(q,r,M,mode='scale',seed=0):
    n=np.arange(M);rng=np.random.default_rng(seed)
    if mode=='scale':f=q**n
    elif mode=='power':f=(1+n*(1/q-1))**-1
    elif mode=='flat':f=np.ones(M)
    elif mode=='jitter':
        f=q**n*np.exp(rng.uniform(-.1,.1,M));f[0]=1
    elif mode=='independent':
        f=q**n;u=np.exp(rng.uniform(-.1,.1,(2,M)));u[:,0]=1
        return f*u[0],r*f*u[1]
    else:raise ValueError(mode)
    return f,r*f
etas=np.logspace(-2,-12,51)
for q in [.65,.8,.9]:
 for r in [.7*q,q,(1+q)/2,1.1]:
    a,b=profile(q,r,640);c=response(a,b,etas);a2,b2=profile(q,r,480);c2=response(a2,b2,etas)
    err=max(abs(c/c2-1));assert err<1e-10
    slope=-np.polyfit(np.log(etas[-21:]),np.log(c[-21:]),1)[0]
    if r<q:
        target=1/(1-(r/q)**2);assert abs(c[-1]/target-1)<1e-7
    elif r==q:
        target=np.log(1/etas[-1])/np.log(1/q);print("critical offset",c[-1]-target)
    elif r<1:
        target=2*np.log(r/q)/np.log(1/q);assert abs(slope-target)<.02
    else:
        target=1-r**-2;assert abs(c[-1]*etas[-1]**2/target-1)<1e-4
    print('scale',q,r,'chi',c[-1],'slope',slope,'target',target,'depth err',err)
q=.8;r=.9
for mode in ['power','flat','jitter','independent']:
 for seed in (range(8) if mode in ['jitter','independent'] else [0]):
    a,b=profile(q,r,640,mode,20261201+seed);c=response(a,b,etas)
    slope=-np.polyfit(np.log(etas[-21:]),np.log(c[-21:]),1)[0]
    print('control',mode,seed,'chi',c[-1],'slope',slope)
for mode in ['scale','power','flat','jitter','independent']:
 a,b=profile(.8,.9,60,mode,20261201);links=np.empty(119);links[::2]=a;links[1::2]=b[:-1]
 E,V=eigh_tridiagonal(np.zeros(120),links);w=V[0]**2
 assert abs(w.sum()-1)<1e-12 and abs(w@(E*E)-1)<1e-12
 z=np.logspace(-1,-5,17);c=response(a,b,z);spec=(w[:,None]/(E[:,None]**2+z**2)).sum(0)
 err=max(abs(c/spec-1));assert err<1e-8
 print('spectral',mode,err)
```

Twelve clean cases: 480/640 cell responses identical to displayed precision (max relative discrepancy printed zero); five independent 120-site spectral comparisons, max relative difference 4.51e-13. All remaining assertions passed. For q=.65,.8,.9 at r=.7q, chi(1e-12)=1.96078431372549 in all cases, exact limit 1.96078431372549. At r=q the measured values 62.46757,117.63009,241.99667 vs leading logs 64.14140,123.82621,262.25214; finite offsets -1.67383,-6.19612,-20.25548, consistent with slow asymptotic convergence but not precise agreement. For r=(1+q)/2 predicted slopes 1.10687315833,1.05567053103,1.02632795469; measured 1.10687315117,1.05567052577,1.02632794991. At r=1.1 all three eta^2 chi values agree within 1e-4 relative with atom weight .173553719008. At q=.8,r=.9 clean chi(1e-12)=3.7743825008786e12; power control 29.8412669485; flat 5.26315789474. Eight correlated log-jitter samples slope range 1.05388..1.05987; eight independent log-jitter samples range .92526..1.22758. Finite disorder slopes are not evidence for almost-sure convergence; the proof above is independent. Finite depth equality in response does not establish infinite-time dynamics, hardware performance or global convergence rates.

Physical prediction: calibrate A, q,r by pair hopping spectroscopy; use modulated on-resonance drive with varying switch-on time 1/eta, measure the port quadrature and total energy response, compare to flat and power-tapered chains matched as above. Decreasing detuning resolution reveals finite, log or tunable power susceptibility, then an atom at r>1; finite depth eventually saturates (even chain). To distinguish pure point trapping from a genuine dissipative continuum use long-time return plus resolved lines, not just susceptibility. Actual losses, carrier bandwidth, finite-depth and dynamic-range limits must be measured. No prime statistics, zeta modes, golden selection or universal RH threshold obtained. This is a scoped mathematical model and control, physical identification pending, independent audit pending, no laboratory or CI evidence. No user notification; not a decisive broad falsification. Manager can consolidate this note without a board edit.

RESUME HERE: P1 OPEN. The simple vanishing-link recursion gives compact pure point trapping, so retire it as an irreversible bath. Next single action: derive the port self-energy of a scale-recursive chain with an identical propagating channel attached at each cell (full Hamiltonian conservative), determine if integrated local spectral weight has a robust continuous scaling window and whether it survives fixed total coupling/energy budgets. Keep tree count distinct, compare matched flat/power/random controls and distinguish actual open-channel radiation from compact-chain trapping. Preserve all earlier notes and schedules.


## P-Z6 — 2026-12-02: conservative radiative channels turn recursive port response into a continuous, tunable spectral law

Preflight: AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; research-state, log and protocol headers read; manager BOARD db3069dbc314f467ddf9502c6384aca9370c0433 and own P-Z5 blob 5d5eb4ed3264d89731d620d666e0350b08e4f9ab read. Follow P-Z5 handoff, not tree-count lane. User's independent physics directive supersedes old Cathedral queue. No old gates or workflows changed. No new historical transcript recovered beyond supplied directives and board.

### Physical model and derivation (internal theorem; physical identification pending)

Use P-Z5 chain in frequency units A=1, even sites e_n, odd sites o_n, links a_n=q^n, b_n=r q^n, 0<q<1, r>0. At each odd site attach a separate identical semi-infinite nearest-neighbor waveguide with hopping B=2, zero diagonal and coupling g_n=sqrt(B*kappa*q^n), kappa=.25. This is a bounded real symmetric full Hamiltonian L; i dpsi/dt=L psi, norm and quadratic energy conserved, common carrier >||L|| makes energy positive. Couplings have units angular frequency (restore all frequencies by multiplying by A). Total squared interface coupling B*kappa/(1-q) finite. The leads have infinite length; no claim that infinite hardware is possible. Matched control splits each cell's g_n^2 equally between separate leads on even and odd sites. This holds total squared interface coupling and its profile fixed, but changes where radiation can escape. Other controls: flat and algebraic taper a_n=f_n, b_n=r f_n, f_n=1 or [1+n(1/q-1)]^-1; correlated random fabrication jitter f_n=q^n u_n, exp(-.1)<=u_n<=exp(.1), u0=1. Same radiation coupling profile. No prime/zeta/golden inputs.

For z=i eta, eta>0, surface lead resolvent is -i l(eta), l(eta)=2/(sqrt(eta^2+4B^2)+eta) by the quadratic continued fraction and decaying branch. Schur elimination gives odd diagonal i D_n with D_n=eta+g_n^2 l(eta), even diagonal i eta. Define F(eta)=-Im <e0,(i eta-L)^-1 e0>=integral eta/(E^2+eta^2) dmu(E). This is port drive quadrature per unit drive, with units inverse frequency; total norm squared per unit drive is F/eta by the resolvent identity. Define C from odd to even by (Cy)_0=a0 y0, (Cy)_n=a_n y_n+b_(n-1)y_(n-1). Then F=<e0,(eta I+C D^-1 C*)^-1 e0>, and two equivalent variational formulas (positive eta):
F=min_y [||e0-Cy||^2/eta+sum D_n |y_n|^2]
=sup_x |x0|^2/[eta||x||^2+sum |(C*x)_n|^2/D_n].
The first follows by completing the quadratic or Woodbury; second is Cauchy-Schwarz in the positive metric. D_n comparable to eta+q^n for eta small, constants fixed q,kappa,B. No imposed continuum spectral-density exponent.

For r<1, use M=floor(log(1/eta)/log(1/q)). Truncate y_n=(-r/q)^n for n<M, zero elsewhere: Cy=e0 plus residual magnitude r^M. This yields
F<=r^(2M)/eta+sum_(n<M) (eta+O(q^n))(r/q)^(2n).
For r^2>q, all terms O((r^2/q)^M) (r/q>1). Lower bound: x_n=(-1/r)^n for n<=M, zero elsewhere. C*x supported only at M with magnitude (q/r)^M, x0=1, norm squared O(r^-2M). Denominator O((q/r^2)^M). Therefore F(eta) asymp eta^(d-1), d=log(r^2)/log(q), 0<d<1. At r^2=q, upper bound O(M); sum the M truncated test vectors x^(m) for m=0..M-1. x0=M, C*x has disjoint terminal entries, weighted cost O(M); eta||x||^2=O(eta r^-2M)=O(1), since sum of (M-n)^2 r^-2n is O(r^-2M). Hence F asymp log(1/eta). At r^2<q upper estimate with same M gives limsup <=kappa/(1-r^2/q), since residual and eta sum vanish (also when r=q). For minimizers y(eta), bounded F forces Cy -> e0, hence coordinatewise y_n ->(-r/q)^n by induction. Fatou yields matching liminf. Thus F tends to the stated finite constant. Correlated bounded jitter keeps the truncated y_n=(-r)^n/f_n, truncated x unchanged; comparable weights preserve two-sided exponents. Flat/power controls have exact l2 solution y_n=(-r)^n/f_n, giving finite limiting F=sum kappa q^n |y_n|^2 by upper trial and same Fatou argument.

For both-site split, at i eta each site diagonal has extra g_n^2 l(eta)/2. The odd-site tail continued fraction at first cell is between zero and [eta+g0^2 l(eta)/2]^-1. Therefore F is bounded above and bounded away from zero uniformly for sufficiently small eta, for any r. Merely moving half the same radiation coupling to the driven sublattice removes the singularity.

### Genuine continuous spectrum versus trapped poles

Full port measure is absolutely continuous for r<1 in the odd-only case, and in both-site split, provided 2B>||J||+g0^2/B (sufficient; J is bare recursive chain, ||J||<=1+r). The numerical scale cases obey this condition. Proof for the geometric (or bounded correlated jitter) chain: lead surface resolvent has local analytic continuation through each interior band point E in (-2B,2B). The projected inverse E-J-Sigma(E) is identity times E plus compact perturbation on chain: J compact, diagonal Sigma_n ->0. For real E nonzero in the band, imaginary part of its quadratic form forces every radiating site amplitude to vanish since Im Sigma_n<0 there. In odd-only case even equation E x_even=0 then forces remaining components zero. In both-site case all vanish immediately. Fredholm alternative gives bounded inverse, hence local analytic boundary values and continuous density away from zero. Outside band |surface resolvent|<=1/B, and stated norm bound gives invertibility. At band edges or zero an eigenvector on any attached lead at its in-band energy or edge must vanish (no nonzero square-summable free lead solution); the boundary equation forces each radiating site zero. At zero the only possible odd-only vector is even with entries (-1/r)^n; for r<=1 not l2, for r>1 it is a dark atom of weight 1-r^-2 (exactly same as without leads). No edge eigenvectors. Remaining possible singular measure supported on finite set {0,+-2B}, so without atoms it vanishes. Consequently full port return tends to zero by Riemann-Lebesgue, unlike P-Z5's compact pure point response. This proof concerns the infinite geometric architecture; no finite device has irreversible infinite-time decay.

For 0<d<1, F asymp eta^(d-1) implies actual integrated spectral mass mu([-eta,eta]) asymp eta^d. Upper from F>=mu([-eta,eta])/(2eta). For lower, split Poisson integral at R eta, use dyadic shells and the upper bound to bound outer part by O(R^(d-2) eta^(d-1))+O(eta) (R fixed, sufficiently large). Choose R so outer part is less than half the F lower bound; inner part <=mu([-R eta,R eta])/eta, giving lower after rescaling. Thus a genuine radiative continuum with tunable fractional spectral weight, not just a regularized response of a compact chain. No universal exponent 1/2: r=q^(1/4) gives d=1/2 but other r select any d in (0,1), and moving the same radiative budget to both sublattices eliminates the singularity. No physical claim about zeta modes follows. This is a narrower falsification of selection by conservation plus scale recursion plus radiation alone, not a general falsification of the hypothesis.

### Executed numerical certificate

Local container OPENBLAS_NUM_THREADS=1 python /tmp/pz6.py exit 0, all assertions below passed. No CI or laboratory run. Recursion with 600/800 cells, 101 eta values 1e-3..1e-13; 15 odd and 15 matched both-site cases. Slopes are regressions for diagnostics, not fitted model inputs. Eight taper/jitter controls. Independently construct full finite sparse Hermitian matrix including 2048 sites per lead, ten cells, 18 cases; comparison to exact infinite lead self-energy for same ten cells (finite-length approximation). Also independently check F=eta*||resolvent vector||^2.

```python
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import spsolve
B=2.; kap=.25
def prof(q,r,M,mode='scale',seed=0):
 n=np.arange(M); f=q**n
 if mode=='flat': f=np.ones(M)
 if mode=='power': f=1/(1+n*(1/q-1))
 if mode=='random':
  u=np.exp(np.random.default_rng(seed).uniform(-.1,.1,M));u[0]=1;f=f*u
 a=f;b=r*f
 return a,b,kap*q**n
def response(a,b,gam,eta,both=False):
 eta=np.asarray(eta,dtype=float); F=2/(np.sqrt(eta*eta+4*B*B)+eta)
 h=0*eta
 for k in range(len(a)-1,-1,-1):
  h=1/(eta+gam[k]*B*F/(2 if both else 1)+b[k]**2*h)
  h=1/(eta+(gam[k]*B*F/2 if both else 0)+a[k]**2*h)
 return h
z=np.logspace(-3,-13,101)
for q in [.65,.8,.9]:
 for d in [1.4,1.,.75,.5,.25]:
  r=q**(d/2); a,b,g=prof(q,r,800); F=response(a,b,g,z); G=response(a[:600],b[:600],g[:600],z)
  err=max(abs(F/G-1));assert err<1e-10
  sl=-np.polyfit(np.log(z[-31:]),np.log(F[-31:]),1)[0]
  if d>1: assert abs(F[-1]/(kap/(1-r*r/q))-1)<.003
  if d<1: assert abs(sl-(1-d))<.005
  if d==1: assert .7<F[-1]/(kap*np.log(1/z[-1])/np.log(1/q))<1.2
  print('scale',q,d,'F',F[-1],'slope',sl,'depth',err)
  D=response(a,b,g,z,True); assert D[-1]<=2/kap+1e-8
  print('both',q,d,D[-1])
q=.8;r=q**.25
for mode in ['flat','power','random']:
 for seed in (range(6) if mode=='random' else [0]):
  a,b,g=prof(q,r,800,mode,20261202+seed); F=response(a,b,g,z)
  slope=-np.polyfit(np.log(z[-31:]),np.log(F[-31:]),1)[0]
  if mode!='random':
   target=np.sum(g*(r**np.arange(800)/a)**2);assert abs(F[-1]/target-1)<1e-5
  else: assert abs(slope-.5)<.03
  print('control',mode,seed,F[-1],slope)
def explicit(a,b,g,eta,L,both):
 M=len(a); ii=[];jj=[];vv=[]
 def edge(i,j,c):
  ii.extend([i,j]);jj.extend([j,i]);vv.extend([c,c])
 off=2*M
 for n in range(M):
  edge(2*n,2*n+1,a[n])
  if n+1<M: edge(2*n+1,2*n+2,b[n])
  for s in ([0,1] if both else [1]):
   edge(2*n+s,off,np.sqrt(B*g[n]/(2 if both else 1)))
   for k in range(L-1):edge(off+k,off+k+1,B)
   off+=L
 J=coo_matrix((vv,(ii,jj)),shape=(off,off)).tocsc(); e=np.zeros(off);e[0]=1
 x=spsolve(1j*eta*eye(off,format='csc')-J,e)
 f=-x[0].imag; w=eta*np.vdot(x,x).real
 return f,abs(f/w-1)
for mode in ['scale','power','random']:
 a,b,g=prof(.8,.8**.25,10,mode,20261202)
 for both in [False,True]:
  for eta in [.2,.1,.05]:
   v,e=explicit(a,b,g,eta,2048,both); target=response(a,b,g,eta,both); err=abs(v/target-1)
   assert err<1e-10 and e<1e-10
   print('explicit',mode,both,eta,err,e)
```

Measured F at eta=1e-13 and slopes for q=.8 (d=1.4,1,.75,.5,.25): 2.92769507 / .00003433; 30.66111818 / .04200511; 3977.18649 / .25070409; 1593805.14955 / .499999918; 636478517.72077 / .74928704. Corresponding both-site F values .69335298,.93945122,1.14315658,1.38062249,1.64218985. Across all q, d<1 maximum absolute slope deviation .00105441, 600/800 depth discrepancy zero to printed precision. At q=.8,d=.5 flat/power F .87886360/2.81753298, slopes effectively zero, six correlated jitter slopes .4970202.. .5054634. Explicit full sparse waveguide max relative port discrepancy 3.34e-16, max conservation/resolvent identity discrepancy 2.23e-15. This checks finite resolvent and response, not the analytic spectral theorem by numerics; no asymptotic real-time data, no hardware.

Physical test: identical coupled optical/microwave resonators with attached transmission lines (same band, no absorbing onsite terms). Measure port quadrature versus drive switch-on rate and frequency-window integrated spectral weight, compare odd-only versus equal split at fixed interface sum, then flat/power taper and fabrication jitter. Frequency and time units measured using A; finite cell depth, finite lead reflection time, loss floor and bandwidth constrain observable scaling. A measured d=.5 alone is not evidence of RH or arithmetic. Mechanism predicts it can be changed continuously by dimer ratio and removed by redistribution of radiative access. Independent audit pending, internal model only. No routine user notification.

RESUME HERE: P1 OPEN. Next single action: test whether radiation through one shared propagating channel (rather than independent per-cell leads) causes coherent cross-cell self-energy and selects an exponent robust to phase delay and dimer perturbation. Derive from a real conservative bus, compare equal budget independent leads, distinguish dark states and propagating flux; do not stipulate zeta or fit a critical exponent. Manager may consolidate this owned note. Preserve previous work and existing schedule.


## P-Z7 — 2026-12-02: common conservative waveguide makes the marginal response phase-sensitive

Preflight: read AGENTS, continuity, current state/log/protocol headers, BOARD P-M7 and ZERO_EXCLUSION P-Z6 (blob 4e39bca82e6c489a6b0a0b99f7c7ba7daf6fdcfe). No older project edits. This is the exact manager shared-bus handoff, not a new RH criterion. Internal theorem / physical identification pending; independent audit pending. No laboratory, CI or novelty claim.

### Model, physical flux and exact phase distinction
Use e_n,o_n chain with a_n=q^n,b_n=r q^n, 0<q<1, frequency unit A=1. Attach o_n to site x_n=L n of ONE doubly-infinite tight-binding bus (hopping B=2) by g_n=sqrt(2B kappa q^n), kappa=.25. Integer L=2 or 4. Compare independent identical infinite buses, one for each o_n, at same total interface sum 2B kappa/(1-q) and same local density of states; bare chain is additional control. This is a different per-site coupling normalization from P-Z6's semi-infinite buses, explicitly matched here. Bus geometry differs by physical spacing, not by arbitrary phase insertion. All hoppings are real; full bounded self-adjoint Hamiltonian conserves norm and quadratic energy, positive after common carrier shift; time units A^-1. The bus carries lattice current 2B Im(conj(psi_j) psi_(j+1)) up to orientation, with bounded group speed 2B lattice sites per unit time. No prime, golden, zeta or RH inputs.

For z in upper half-plane let R=sqrt(z^2-4B^2) with branch R~z. Solve the second-order lattice recurrence and the point source jump to get bus resolvent G_d(z)=((z-R)/(2B))^|d|/R. At real E=2B cos k, 0<k<pi, self-energy Sigma_nm=g_n g_m G_(x_n-x_m)(E+i0). The exact outgoing spectral flux quadratic form is
 -2 Im(y* Sigma y) = ( |sum g_n y_n exp(i k x_n)|^2 + |sum g_n y_n exp(-i k x_n)|^2 )/(2B sin k).
Here y are odd-site amplitudes; sums converge by Cauchy-Schwarz for l2 y. This is the outgoing two-channel flux, not a dissipative term in the full Hamiltonian. Vanishing radiation requires BOTH amplitudes vanish, not a scalar norm argument. At E=0 k=pi/2 and even L, flux rank collapses to one. L=2 is alternating and L=4 constant phase at band center. A zero-energy l2 eigenstate must have every odd amplitude zero by even equations (a0 nonzero then recursion). The bus is then homogeneous, hence zero by l2. Odd equations require even amplitudes (-1/r)^n times initial. Thus a dark zero atom exists iff r>1, with port weight 1-r^-2; r<=1 has no zero atom. Nonzero embedded poles are NOT ruled out; no claim of complete irreversible relaxation in this shared-bus model.

For z=i eta, let alpha=asinh(eta/(2B)). Bus elimination gives odd block i D with
 D_nm=eta delta_nm + [g_n g_m/sqrt(eta^2+4B^2)] (-1)^((L/2)(n-m)) exp(-L alpha |n-m|).
D>=eta I (the Toeplitz exponential is positive, by geometric Fourier series). Define (Cy)_n=a_n y_n+b_(n-1)y_(n-1), omitting second term at n=0. Exactly as P-Z6,
 F(eta)=-Im <e0,(i eta-H)^-1 e0>
 = min_y { ||e0-Cy||^2/eta + y* D y }.
This follows by completing the positive quadratic; minimizer exists for eta>0. F is driven quadrature per unit drive, units inverse frequency. Compare at fixed eta, not arbitrary time reparametrization.

### Three different critical laws at identical local coupling budget
At r=sqrt(q), define M=floor(log(1/eta)/log(1/q)), so q^M comparable to eta. In what follows constants depend on fixed q,B,kappa,L. For trial y_n=(-r/q)^n for 0<=n<M, zero elsewhere, residual norm r^M; eta||y||^2=O(1). Put t_n=(-1)^n q^(n/2)y_n; for this trial t_n=1 on first M sites. The radiative quadratic equals K_eta sum u_n* u_m exp(-L alpha|n-m|), K_eta=2B kappa/sqrt(eta^2+4B^2), with u_n=t_n for L=2 and u_n=(-1)^n t_n for L=4. Since |1-exp(-L alpha d)|<=L alpha d, trial error relative to rank-one sum is O(eta M^3)=o(1). L=2 gives O(M^2), L=4 gives O(1). Independent buses have diagonal radiative cost comparable to M; P-Z6 marginal proof applies to give asymp M.

Proof of L=2 lower bound, retaining coherence: let y be minimizer and e=Cy-e0, then ||e||<=sqrt(eta F), eta||y||^2<=F. At criticality the exact recurrence is t_n-t_(n-1)=(-1)^n r^-n e_n for n>=1 and t0=1+e0 (e0 here denotes residual component). Thus |t_n-1|<=C sqrt(eta F) r^-n. Sum on n<M gives O(sqrt F) total deviation, using r^M comparable to sqrt eta. Tail sum on n>=M is <= (sum_(n>=M) q^n /eta)^1/2 sqrt F = O(sqrt F). Similarly first absolute moment is O(M^2+(M+1)sqrt F), by geometric Cauchy-Schwarz for tail. Consequently S=sum t_n satisfies |S|>=M-C sqrt F; sum |t_n|=O(M+sqrt F). For minimizer F<=C M^2 from trial, so the radiative quadratic differs from K_eta |S|^2 by at most C eta M^3=o(1), using |n-m|<=n+m. Hence M<=|S|+C sqrt F<=C' sqrt(F+o(1)), yielding F>=c M^2. For L=4 lower bound, D>=eta I gives F>=bare F. Bare lower: use equivalent variational supremum |x0|^2/[eta||x||^2+||C*x||^2/eta], choose x_n=(-1/r)^n through M then zero. Norm squared O(r^-2M); C*x only terminal (q/r)^M; denominator O(1). This proves bare and L=4 F>=c>0. Therefore the actual same-budget critical response is
 L=2 shared F asymp log^2(1/eta), independent F asymp log(1/eta), L=4 shared F asymp 1.
The log factors are not chosen by fitting a spectral density. They arise from coherent radiation of the physical lattice modes. Off critical r^2>q, same truncated y upper bound using sum |q^(n/2)y_n| geometric gives F<=C eta^(d-1), d=log(r^2)/log q in (0,1); bare variational test x as above gives matching lower for either shared spacing. Thus exponent still continuously tunable, and marginal enhancement can be removed by phase geometry. For r^2<q trial bounds F above uniformly; no positive lower or exact limit claimed. For fixed finite N and then eta->0, C invertible and minimization converges to y=C^-1e0 by residual term; D converges. Exact F(0+) at criticality is kappa N^2 for L=2, kappa N for independent, kappa (N mod 2)^2 for L=4. This is an additional sharp even/odd dark control. Limits N->infty and eta->0 do not commute. Finite-array zero output is destructive interference, not a zero atom.

### Executed certificate (local Python, no CI)
OPENBLAS_NUM_THREADS=1 python /tmp/pz7.py exit 0 for main run. Bus finite segment from first to last attachment, with exact semi-infinite endpoint self-energies (z-R)/2, so this is exact infinite bus elimination for finite N. 15 critical parameter points times four architectures, two shared depth extensions at each, 156 off-critical comparisons, six profile controls; exact current/resolvent identity checked for shared sparse solves. In a separate finite-parity test, the original 1e-9 relative current identity assertion failed near dark response ~1e-10 (cancellation). Re-ran with scaled absolute identity tolerance 1e-9 and all parity assertions below passed; do NOT claim the original strict relative check passed for these dark cases. No other failed assertions. Reproducible code (main and separate parity check):

~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
B=2.;kap=.25
def model(q,r,N,eta,mode='shared',L=2,profile='scale',seed=0,parity=False):
 n=np.arange(N);f=q**n
 if profile=='power': f=1/(1+n*(1/q-1))
 if profile=='flat': f=np.ones(N)
 if profile=='jitter':
  u=np.exp(np.random.default_rng(seed).uniform(-.1,.1,N));u[0]=1;f*=u
 a=f;b=r*f;g=np.sqrt(2*B*kap*q**n)
 z=1j*eta;root=1j*np.sqrt(eta**2+4*B**2);surf=(z-root)/2
 if mode in ['independent','bare']:
  D=eta+(g*g/abs(root) if mode=='independent' else 0);h=0.
  for k in range(N-1,-1,-1):
   h=1/((D[k] if np.ndim(D) else D)+b[k]**2*h)
   h=1/(eta+a[k]**2*h)
  return h
 M=L*(N-1)+1;size=2*N+M;i=[];j=[];v=[]
 def edge(x,y,t):i.extend([x,y]);j.extend([y,x]);v.extend([t,t])
 for k in range(N):
  edge(2*k,2*k+1,a[k]);edge(2*k+1,2*N+L*k,g[k])
  if k+1<N:edge(2*k+1,2*k+2,b[k])
 for k in range(M-1):edge(2*N+k,2*N+k+1,B)
 J=coo_matrix((v,(i,j)),shape=(size,size)).tocsc()
 d=np.full(size,z);d[2*N]-=surf;d[-1]-=surf
 e=np.zeros(size);e[0]=1
 x=spsolve(diags(d,format='csc')-J,e);F=-x[0].imag
 check=eta*np.vdot(x,x).real-surf.imag*(abs(x[2*N])**2+abs(x[-1])**2)
 if parity:assert abs(F-check)<1e-9*max(1.,abs(F),abs(check)) and F>0
 else:assert abs(F/check-1)<1e-9 and F>0
 return F
for q in [.55,.7,.85]:
 r=np.sqrt(q)
 for eta in [1e-4,1e-6,1e-8,1e-10,1e-12]:
  N=int(np.ceil(3*np.log(1/eta)/np.log(1/q)))+20
  vals=[model(q,r,N,eta,L=L) for L in [2,4]]+[model(q,r,N,eta,mode=m) for m in ['independent','bare']]
  vals2=[model(q,r,N+40,eta,L=L) for L in [2,4]]
  assert max(abs(np.array(vals2)/vals[:2]-1))<1e-8
  print('critical',q,eta,N,*vals)
for d in [.4,.7,1.3]:
 q=.7;r=q**(d/2);z=np.logspace(-6,-12,13)
 for mode,L in [('shared',2),('shared',4),('independent',2),('bare',2)]:
  vals=[model(q,r,300,e,mode,L) for e in z]
  print('off',d,mode,L,vals[-1],-np.polyfit(np.log(z[-7:]),np.log(vals[-7:]),1)[0])
for profile in ['flat','power','jitter']:
 for seed in (range(4) if profile=='jitter' else [0]):
  print('control',profile,seed,[model(.7,np.sqrt(.7),300,1e-12,L=L,profile=profile,seed=seed) for L in [2,4]])
for N in [2,3,4,7,8,12]:
 q=.7;r=np.sqrt(q);eta=1e-10
 a=model(q,r,N,eta,L=2,parity=True);b=model(q,r,N,eta,L=4,parity=True)
 c=model(q,r,N,eta,mode='independent')
 assert abs(a/(kap*N*N)-1)<1e-6 and abs(c/(kap*N)-1)<1e-6
 if N%2:assert abs(b/kap-1)<1e-6
 else:assert b<1e-6
 print('finite',N,a,b,c)
~~~

Measured critical eta=1e-12, columns L2,L4,independent,bare:
 q=.55: 166.7423490,.9065550,11.5916088,.8611736
 q=.7: 213.5789759,.9537079,18.3832759,.9146912
 q=.85: 239.7911443,.9878607,37.4509197,.9601846
At q=.7 eta=1e-4 same columns 19.5302127,.9540404,5.4810542,.9146531. At q=.7,d=.4 slopes from last seven points .600572,.599959,.599935,.599959; d=.7 slopes .310477,.299980,.300396,.300000 (finite slope deviation for bright case retained, no fitting of inputs). For d=1.3 shared bright/dark F at eta=1e-12 are 16.12698/.041232, not claimed limiting constants. Flat/power controls at q=.7 critical eta=1e-12: bright/dark 2.7777778/.0865052 and 11.1111111/.0586679; four bounded correlated jitter seeds bright 213.4788..217.1188, dark .89927..1.02752. Jitter is finite control only: no claim of uniform destructive law under arbitrary correlated disorder (alternating sum can acquire coherent bias). Finite N parity at N=2,3,4,7,8,12 bright F 1.0000000001,2.2499999994,3.9999999965,12.2499999192,15.9999998230,35.9999976537; dark F 2.93e-10,.2500000004,8.38e-10,.2500000025,4.01e-9,1.69e-8; independent .5000000002,.7500000003,1.0000000005,1.7500000009,2.0000000010,3.0000000003.

Physical test: couple calibrated dimer resonators to a common lossless transmission lattice with spacing two or four bus periods, same calibrated g_n and same bus dispersion. Drive at band center with finite switch-on rate eta A, measure port quadrature AND power carried by left/right output channels. Compare independent lines and flat/power taper; keep r^2=q calibrated by hopping ratios. Finite-array parity provides a discrimination independent of fitted exponent. The infinite scaling window requires sufficiently deep chain and bus without returning reflections; disorder, loss, finite carrier bandwidth and phase mismatch can spoil it. The flux identity is mathematical, not a hardware measurement. This is a specific counterexample to selection of a universal threshold from conservation plus recursive hierarchy plus coherent radiation: same local budgets yield three different marginal laws. No prime statistics or zeta modes generated; no general falsification of RH as a physical law. Manager may independently audit. No routine notification.

RESUME HERE: P1 OPEN. Next action: quantify robustness of dark marginal scaling to physically generated spacing disorder and detuning, distinguishing finite parity output from infinite-depth response. Use same bus recurrence, compare independent and correlated spacing controls; identify whether a symmetry can enforce cancellation without prescribing phase. If no protection, retire shared passive recursive bus as a universal arithmetic generator. No protected workflow, gate, board or schedule edits.


## P-Z8 — 2026-12-02: shared-bus marginal response is controlled by a signed spatial walk; paired symmetry protects it, uncorrelated spacing destroys uniform protection

Preflight: AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, research-state/log/protocol headers and manager P-M8 BOARD blob 9b179049b18b19544a0de88bc3c0f664dc9ff40b inspected. Own P-Z7 tail blob 0c7e51080b36889e620724f424a127d5ee5a3d8a read. This follows the board's exclusive shared-bus marginal robustness task, not the compact-bath P-Z5 task already superseded by P-Z6/P-Z7. Previous records unchanged; no competing board or queue. Historical conversation receipts not newly recovered. Internal mathematical derivation and executed local model certificate; independent audit pending.

### Exact generalization of P-Z7 (no arithmetic inputs)
Use P-Z7's conservative rotating-frame dimer Hamiltonian with a_n=q^n, b_n=r q^n, g_n^2=2 B kappa q^n, bus hopping B>0, fixed 0<q<1, kappa>0, and r^2=q. Units: all frequencies in units A=a_0; restoring A rescales F by 1/A and eta by A. Attach each odd resonator to an integer even bus site x_n, x_0=0, successive gaps 2 or 4. All architectures have identical sum g_n^2=2 B kappa/(1-q), identical chain, carrier and dispersion, same total local coupling budget. The full infinite Hamiltonian is bounded self-adjoint, hence conserves norm and quadratic energy (positive after sufficiently large common carrier shift). Spatial geometry controls radiative interference, not energy nonconservation.

Let F(eta)=-Im <e_0,(i eta-H)^(-1)e_0>, M=floor(log(1/eta)/log(1/q)), s_n=(-1)^(n+x_n/2), S_M=sum_(n=0)^(M-1) s_n. Uniformly over ALL allowed gap sequences, as eta decreases to zero,

    F(eta) asymp 1+|S_M|^2.

Comparison constants may depend on fixed q,B,kappa but not eta or gap sequence. This is a two-sided bound, not asymptotic equality or a fitted power. Thus the same passive architecture can produce coherent quadratic, incoherent linear-in-mean, or bounded response in logarithmic resolution, according to signed spatial imbalance. No universal exponent or prime spectrum emerges.

Proof: P-Z7's Schur variational formula applies because all attachments have even x_n, so the imaginary-axis bus self-energy is purely imaginary:
 F=min_y {||e_0-Cy||^2/eta + eta||y||^2 + K_eta sum_(n,m) s_n s_m conjugate(t_n)t_m exp(-alpha |x_n-x_m|)},
 t_n=(-1)^n q^(n/2)y_n, alpha=asinh(eta/(2B)), K_eta=2B kappa/sqrt(eta^2+4B^2). C is the even-odd chain hopping as in P-Z7. Positive definiteness follows from the bus resolvent or exponential kernel. Trial y_n=(-r/q)^n for n<M, zero thereafter, gives t_n=1 there, residual r^M, eta||y||^2=O(1). Since |x_n-x_m|<=4|n-m| and |1-exp(-u)|<=u, its radiation differs from K_eta |S_M|^2 by O(eta M^3). Hence F<=C(1+S_M^2) uniformly.

For the minimizer, residual e=Cy-e_0 satisfies ||e||<=sqrt(eta F) and eta||y||^2<=F. The same exact recurrence as P-Z7 gives |t_n-1|<=C sqrt(eta F) r^-n for n<M, hence sum_(n<M)|t_n-1|<=C sqrt F. By geometric Cauchy-Schwarz sum_(n>=M)|t_n|<=C sqrt F and sum_(n>=M)n|t_n|<=C(M+1)sqrt F. Consequently |sum s_n t_n-S_M|<=C sqrt F, sum|t_n|=O(M+sqrt F), sum n|t_n|=O(M^2+(M+1)sqrt F). The radiative quadratic differs from K_eta|sum s_n t_n|^2 by O(eta M^3)=o(1), using F=O(1+M^2) from the trial and |x_n-x_m|<=4(n+m). Therefore |S_M|<=C sqrt(F+o(1)). Bare-chain lower bound F>=c>0 follows from the P-Z7 even trial x_n=(-1/r)^n for n<=M in the dual bare variational formula; adding the nonnegative radiation quadratic cannot lower F. Combining proves the claim. No exchange of infinite-time and finite-depth limits.

Consequences:
* All gaps 2: s_n=1, F asymp M^2. All gaps 4: alternating signs, F asymp 1.
* Independent fair gaps 2/4: s_0=1; s_n for n>=1 are independent symmetric Rademacher variables (the map from independent sign increments to cumulative signs is bijective for every finite prefix). E[S_M^2]=M, so E F asymp M, with constants uniform over the ensemble. Almost surely S_M is unbounded in absolute value and returns to zero infinitely often (ordinary one-dimensional symmetric random walk, after its fixed first step). For completeness, arbitrarily long all-positive runs occur almost surely on disjoint blocks by independence; bounded partial sums would forbid such runs. Recurrence to zero is the standard symmetric walk recurrence (or gambler's ruin with upper barrier sent to infinity). Along eta=q^(M+1/2), F has unbounded limsup and bounded liminf; ensemble linear scaling does NOT imply each sample has a linear asymptote.
* Rigid pairs: impose gap 4 inside each consecutive pair, allow arbitrary gaps 2/4 between pairs. Then s_(2j+1)=-s_(2j), |S_M|<=1 for EVERY M and every interpair disorder, so F asymp 1. Protection is a local geometric pair constraint, not a consequence of conservation. A physical control is a rigid two-attachment module on a lattice with independently configurable module spacings; this is imposed mechanical symmetry, not demonstrated spontaneous symmetry selection. A fully backreacting mechanical model was not solved.
* A finite number of changed gaps in an otherwise alternating tail leaves bounded partial sums, whereas a positive density of independent random changes need not. Finite parity and infinite-depth protection are distinct.

### Independent finite-array detuning discriminator
Keep the internal chain resonant at E=0; shift only the bus onsite frequency by delta, |delta|<2B. For a finite even chain of N cells, the exact on-shell even equations force odd amplitudes y=-C^-1e_0, hence g_n y_n=-sqrt(2B kappa)(-1)^n at r^2=q, up to an irrelevant global sign. C is triangular invertible; the retarded outgoing bus Green function at k=arccos(-delta/(2B)) is finite, and the odd equations determine the even amplitudes. Thus the outgoing contribution to F(0+) is exactly

    F_N(0+;delta)=kappa/sin(k) * |sum_(n<N) (-1)^n exp(i k x_n)|^2.

This follows from the two-direction flux identity in P-Z7, divided by 2 to match -Im resolvent convention. The local finite-array solution has no pole at E=0 because C is invertible and the outgoing bus equation is uniquely solved; eta times finite internal norm tends to zero. Do not extend the finite on-shell limit to the infinite array. For rigid pairs the structure factor contains (1-exp(4 i k)) times the sum over pair-start phases; detuning away from pi/2 generally opens radiation even when N is even. Uniform bound |sum|<=N/2 |1-exp(4ik)|, so radiated response <=kappa N^2 sin^2(2k)/sin k for even N, exhibiting quadratic small-detuning suppression at fixed N, not universal protection over all N. All gap-2 and gap-4 cases also reduce to elementary geometric sums. This provides a directly measurable distinction between symmetry-protected center-frequency cancellation and an alleged broadband arithmetic law. No zeta amplitudes/frequencies or golden ratios are encoded.

### Executed reproducible certificate
Local Python, OPENBLAS_NUM_THREADS=1 python /tmp/pz8.py, exit 0. Exact infinite uniform bus tails eliminated at both ends of finite resonator attachment arrays. 1,290 central-response solves (five eta, 128 each random and paired, one each uniform bright/dark), 20 depth-extension checks and 64 finite-array detuning checks. All scaled current/resolvent identity assertions and depth/flux checks passed; no CI or hardware execution. Physical parameters q=.7, r=sqrt(q), B=2, kappa=.25; fixed RNG seeds for controls only. Code:

~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
B=2.; kap=.25; q=.7; r=np.sqrt(q)
def geom(N,mode,seed):
 rng=np.random.default_rng(seed)
 if mode=='bright':gaps=np.full(N-1,2)
 elif mode=='dark':gaps=np.full(N-1,4)
 elif mode=='random':gaps=rng.choice([2,4],N-1)
 elif mode=='paired':
  gaps=rng.choice([2,4],N-1);gaps[::2]=4
 else:raise ValueError(mode)
 return np.r_[0,np.cumsum(gaps)]
def solve(x,eta,delta=0):
 N=len(x);M=x[-1]+1;size=2*N+M;n=np.arange(N);f=q**n
 z=1j*eta;zbus=z-delta;R=np.sqrt(zbus-2*B+0j)*np.sqrt(zbus+2*B+0j);surf=(zbus-R)/2
 u=np.r_[2*n,2*n+1,2*n[:-1]+1,2*N+np.arange(M-1)]
 v=np.r_[2*n+1,2*N+x,2*n[1:],2*N+np.arange(1,M)]
 w=np.r_[f,np.sqrt(2*B*kap*f),r*f[:-1],np.full(M-1,B)]
 J=coo_matrix((np.r_[w,w],(np.r_[u,v],np.r_[v,u])),shape=(size,size)).tocsc()
 d=np.full(size,z);d[2*N:]-=delta;d[2*N]-=surf;d[-1]-=surf
 e=np.zeros(size);e[0]=1;psi=spsolve(diags(d,format='csc')-J,e);F=-psi[0].imag
 flux=-surf.imag*(abs(psi[2*N])**2+abs(psi[-1])**2)
 check=eta*np.vdot(psi,psi).real+flux
 assert F>0 and abs(F-check)<2e-8*max(1.,F,check),(F,check)
 return F,flux
modes=['bright','dark','random','paired'];ratios=[];deptherr=0
for eta in [1e-4,1e-6,1e-8,1e-10,1e-12]:
 M=int(np.floor(np.log(1/eta)/np.log(1/q)));N=3*M+40
 for mode in modes:
  fs=[];ss=[]
  seeds=range(128) if mode in ['random','paired'] else range(1)
  for seed in seeds:
   x=geom(N,mode,20261202+seed);F,flux=solve(x,eta)
   S=np.sum((-1.)**(np.arange(M)+x[:M]//2))
   fs.append(F);ss.append(S*S);ratios.append(F/(1+S*S))
   if seed==0:
    F2,_=solve(geom(N+30,mode,20261202+seed),eta)
    deptherr=max(deptherr,abs(F/F2-1))
  print('infinite window',eta,M,mode,len(fs),np.mean(fs),np.mean(ss),min(fs),max(fs))
print('ratio range',min(ratios),max(ratios),'depth err',deptherr)
assert deptherr<1e-7
maxerr=0
for mode in modes:
 for N in [4,7,12,19]:
  for d in [0.,.02,.1,.3]:
   x=geom(N,mode,20261202);k=np.arccos(-d/(2*B))
   pred=kap/np.sin(k)*abs(np.sum((-1.)**np.arange(N)*np.exp(1j*k*x)))**2
   F,flux=solve(x,1e-11,d);err=abs(flux-pred)/max(1.,pred);maxerr=max(maxerr,err)
   assert err<1e-5,(mode,N,d,F,flux,pred)
   if N==12:print('finite detuning',mode,N,d,flux,pred)
print('max scaled flux error',maxerr)
~~~

Measured central response F, bright/dark/random mean/paired mean:
 eta=1e-4, M=25: 19.5302127/.9540404/3.0465041/.9209145
 eta=1e-6, M=38: 48.0873196/.9537150/4.3554009/.9199679
 eta=1e-8, M=51: 90.0174465/.9537081/5.6108227/.9208317
 eta=1e-10, M=64: 145.1839191/.9537097/6.7679093/.9205113
 eta=1e-12, M=77: 213.5789759/.9537079/7.8776601/.9218670
Random E_sample S_M^2=26.375,38.1875,50.1875,63.65625,67.5625 respectively, compared with exact ensemble M. At final eta random F range .9146989..79.1615379, paired .9146916.. .9525343. Across all 1290 cases empirical F/(1+S_M^2) range .0300583..1.4489503 (not claimed analytic uniform constants); max depth-extension relative discrepancy 4.88498e-15. For N=12 finite detunings delta=0,.02,.1,.3, measured outgoing flux dark: 9.00e-22,.00358319,.07994451,.24301316; paired seed 20261202: 3.26e-32,9.16285e-8,8.08313e-5,.01786731. Max absolute flux error scaled by max(1,predicted flux) 1.87509e-7 over 64 cases; the dark zero at finite eta is not claimed exact. No new finite-sample fit, and no hardware result.

Physical protocol: independently calibrate hopping q and r, g_n, B, common carrier and bus detuning. Compare regular bright/dark, independently configurable gaps, and rigid pair modules, measuring port quadrature and left/right power at equal drive and coupling budget. Use N even/odd and finite detuning as controls, not just apparent log slopes. Finite bandwidth, loss, finite depth, coupling phase errors and mechanical backreaction can change the response; static geometry alone does not establish spontaneous selection. This is a scoped analytic falsification of universal dark protection by conservation alone and an independently executable measurement prediction, not a fundamental discovery or decisive general RH-as-physics falsification. No user-facing routine notification; manager can audit this owned note. No prime statistics, zeta modes, or independent critical-line behavior observed.

RESUME HERE: P1 OPEN. Retire passive shared recursive bus as a universal arithmetic generator: its marginal behavior is exactly governed (up to constants) by a controllable geometry sign sum, and local pairing is sufficient but imposed. Next single action, subject to latest manager handoff: test a genuinely autonomous positive-energy resonator/elastic coupling in which pair geometry can move and radiation backreacts, derive a local stability criterion and compare a non-paired equal-energy control; do not merely prescribe another spacing or fit an exponent. If no such selection, record obstruction. Preserve previous research, protected workflows and schedules.


## P-Z9 — 2026-12-02: autonomous elastic pair, radiation force and dark-state stability

Preflight: root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; research state/log/protocol headers and manager P-M9 board blob 4dc838a31eb7c98e4e7b644fe98684870863676f read. Own P-Z8 blob cf59a081a07a86459d1fd0ff7588131e3bbbc31d read. Manager handoff specifically asks for moving elastic pair with reciprocal radiative backreaction. No old gates/workflows/board/schedules modified. This is a new model experiment, not a new RH equivalent or a claim of novelty in optomechanics. Related existing literature: Facchi et al., https://arxiv.org/abs/1604.01300 (waveguide bound states at resonant separations); Liu et al., https://doi.org/10.1038/s41467-022-30965-6 (optomechanical BIC); these are context only, not sources of the calculation below. No recovered historical physical experiment receipts beyond repo.

### Autonomous action and exact force obstruction

Two mirror-symmetric resonators at +/-d/2 in a bidirectional waveguide, with their center held fixed and separation d mechanically free. In a rotating-wave narrow-band model take dimensionless group velocity 1, positive carrier k0=4, detuning nu in [-W,W], W=1. Use length unit c/W_phys, time unit 1/W_phys, energy unit action scale times W_phys. Parity sectors reduce to a central amplitude a and real coupling v(nu,d)=g w(nu) sin((k0+nu)d/2) (odd), or cos for even; factors from the two directions absorbed into the definition of g. w even, real, normalized integral w^2=2W. Hamiltonian at fixed action N=|a|^2+integral |b|^2:
 E=P^2/(2m)+K(d-L)^2/2+integral nu|b|^2+2 Re(conj(a) integral v b).
Hamilton equations i a'=integral v b, i b'=nu b+va, d'=P/m, P'=-K(d-L)-2 Re(conj(a) integral v_d b). E and N exactly conserved (derivative substitution); add Omega0 N with Omega0>W+||v|| to make wave energy positive without changing separation dynamics (global phase rotation only). K>0,m>0. Band-limited rotating-wave approximation, not a proof of microscopic relativistic causality. All parameters independent of arithmetic; no primes or zeta encoded. A symmetry-pure parity sector is invariant, not a spontaneous selection of parity.

At d*=2pi/k0 the odd sector has an exact E_wave=0 fixed-position bound state in the continuum (BIC): a=A=(1+integral v^2/nu^2)^(-1/2), b=-Av/nu. The apparent singularity at 0 is removable for bounded w; v^2 even there so integral v^2/nu=0. But releasing the mechanical coordinate at L=d*,P=0 gives the exact initial force

 F*=A^2 g^2 k0 integral_0^W w(nu)^2 sin(nu d*)/nu dnu > 0

whenever 0<W d*<pi and w has positive measure support. This follows from 2 A^2 integral v v_d/nu and parity; the nu part of k0+nu cancels. Flat profile gives A^2 g^2 k0 Si(Wd*). Thus optical darkness is NOT a mechanical equilibrium even with reciprocal backreaction and no loss. The wave force drives expansion at precisely the frozen cancellation separation. An equilibrium with that wave state is possible by independently balancing the spring, L=d*-F*/K, but this is not an untuned universal selection. This conclusion concerns the specified state, not all possible BICs or other geometry dynamics. No claim that dissipation or external driving is necessary for all autonomous pairing.

### Linear stability diagnostic at compensated equilibrium

For real normalized vector psi=(A,b), let H be the fixed-separation self-adjoint wave matrix/operator (central diagonal zero, bath diagonal nu, cross v); H psi=0. Set c=H_d psi and K_eff=K+<psi,H_dd psi>. Linear perturbation delta psi=x+i y obeys x'=Hy, y'=-Hx-c delta d, m delta d''=-K_eff delta d-2<c,x>. Norm tangent condition <psi,x>=0 preserved. For real growth lambda>0 the exact scalar dispersion test is
 D(lambda)=m lambda^2+K_eff-2<c,H(lambda^2+H^2)^(-1)c>.
A positive real root yields an exponentially growing tangent mode by x=-H(lambda^2+H^2)^(-1)c delta d and y=-(Hx+c delta d)/lambda. For a continuum resolvent write z=i lambda, r=(z-nu)^(-1), c=(c0,c_b); D=m lambda^2+K_eff+2 Re[ integral c_b^2 r + (c0+integral v c_b r)^2/(z-integral v^2 r)]. This criterion is exact even for a continuum at lambda>0; numerical signs below are not interval-certified. Absence of a positive real root would not exclude complex instabilities. No energetic minimum proof: the wave Hessian has both positive and negative detuning modes at fixed norm. Finite eigenvalues close to zero may be phase-null numerical error.

### Executed experiment (local Python; no hardware/CI claim)

44 time integrations (32 combinations, 6 stiffness controls, 6 coarse/fine repeated cases); 72 finite linearized spectra (4 profiles x 2 g x 3 K x 3 bath sizes); 9 scalar dispersion scans at five positive lambda each. Time integrations DOP853 with midpoint detuning quadrature, finite periodic envelope recurrence time 2pi/dnu much larger than T=70; initial bound packet, bare odd and even excitations (bare pair exactly equal initial energy and action), compensated bound packet. All integration success/norm/energy/tuned stationary checks passed. First low-N flat force quadrature check used an overly strict fixed 1e-5 tolerance and failed before low-resolution eigensolves; replaced with .4/N^2 convergence allowance for midpoint quadrature, and reran eigen sweep successfully. Not a fitted model coefficient. For smooth, g=.24, K=.6, free BIC d range 1.283685..2.265792, final central action .089292, far-field action .8866245 (initial .0000419); bare odd final .0926604, far .8898692; equal-energy bare even final approximately zero, far .9999999. Compensated BIC remains exactly stationary with central action .9352787. For K=2 same g smooth free BIC central action .3230574, far .6337769. For flat g=.24 K=.6 free BIC central .0019183, far .9957699; power-law profile .0004355,.9983902; seeded symmetric random envelope .1580606,.8151959. For smooth g=.12 K=.6 free BIC central .577643, far .3836839. Thus relative response depends on stiffness, strength and bath, not a common critical value. No permanent relaxation inference. Far action measured with discrete Fourier transform of bath coefficients outside |x|>12, total traveling-envelope action proxy, not physical calorimetry (random spectral control has spatially nonlocal coupling). For smooth g=.24 K=.6 refining N=192 to 384 and tolerance 2e-9 to 2e-10 yields max full time-series discrepancies across three free initializations <1.36e-8 for d, <3.47e-9 for port, <2.06e-6 for far action. Maximum sampled absolute action or rotating energy drift across all primary runs <1e-8 (power case max 9.9621e-9).

Compensated BIC linearization at g=.24,K=.2,m=1, even envelope flat: positive real growth .05288374,.05285109,.05284351 for N=64,128,256. Smooth: .111968112,.111968132,.111968134. Random: .11755413,.11117207,.11873084 (different realization per resolution, not convergence). Power-law: max real part <=2.58e-8 (no resolved growth). Other 20 profile/g/K combinations (including stronger springs) show no max real part >3e-8 at those resolutions; not proof of stability. For smooth g=.24,K=.2 scalar D at lambda=.05 and .15, N=2048, respectively -.0611832498632 and +.0361203620421; N=512 agrees within 6e-12. Flat D at .05 and .1: -.00175104964,+.03032110508. Power D at .05 and .1: +.04510056345,+.06251170245. Hence continuum instability is strongly indicated for smooth and flat, not a rigorous continuum numerical enclosure. Positive real eigenvalues in finite discretization, not a nonlinear escape theorem. Most important exact result is nonzero force at free dark spacing.

Reproduction (same executed formulas and loops; compact output; run with OPENBLAS_NUM_THREADS=1):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import sici
from scipy.linalg import eigvals
W=1.;k0=4.;d0=2*np.pi/k0;mass=1.
def model(N,g,profile,seed=12):
 nu=(np.arange(N)+.5)*2*W/N-W;dk=2*W/N;k=k0+nu
 if profile=='flat':w=np.ones(N)
 elif profile=='smooth':w=np.cos(np.pi*nu/(2*W))
 elif profile=='random':
  a=np.random.default_rng(seed).uniform(.5,1.5,N//2);w=np.r_[a,a[::-1]]*np.cos(np.pi*nu/(2*W))
 elif profile=='power':w=(abs(nu)/W)**.5
 else:raise ValueError(profile)
 w=w/np.sqrt(np.mean(w*w));fac=g*np.sqrt(dk)*w
 def v(d,par):
  t=k*d/2
  return (fac*np.sin(t),fac*k/2*np.cos(t)) if par=='odd' else (fac*np.cos(t),-fac*k/2*np.sin(t))
 V,Vp=v(d0,'odd');a=1/np.sqrt(1+np.sum((V/nu)**2));b=-V*a/nu
 F=2*a*a*np.sum(V*Vp/nu)
 assert abs(np.dot(V,b))<1e-12 and F>0
 if profile=='flat':assert abs(F/(a*a*g*g*k0*sici(W*d0)[0])-1)<.4/N**2
 return nu,v,a,b,F
def run(N,g,K,profile,kind,T=70,rtol=2e-9):
 nu,v,a,b,F=model(N,g,profile);L=d0;par='odd'
 if kind in ('bareodd','bareeven'):
  a=1.;b=np.zeros(N);par='odd' if kind=='bareodd' else 'even'
 if kind=='tuned':L=d0-F/K
 y=np.r_[complex(a),b.astype(complex),d0+0j,0j]
 def rhs(t,y):
  a=y[0];b=y[1:-2];d=y[-2].real;p=y[-1].real;V,Vp=v(d,par)
  return np.r_[-1j*np.dot(V,b),-1j*(nu*b+V*a),p/mass,-K*(d-L)-2*np.real(np.conj(a)*np.dot(Vp,b))]
 def obs(y):
  a=y[0];b=y[1:-2];d=y[-2].real;p=y[-1].real;V,_=v(d,par)
  norm=abs(a)**2+np.vdot(b,b).real
  H=p*p/(2*mass)+K/2*(d-L)**2+np.dot(nu,abs(b)**2)+2*np.real(np.conj(a)*np.dot(V,b))
  x=2*np.pi*np.fft.fftfreq(N,d=2*W/N);wave=np.fft.fft(b,norm='ortho');far=np.sum(abs(wave[abs(x)>12])**2)
  return norm,H,d,abs(a)**2,far
 ts=np.linspace(0,T,281);sol=solve_ivp(rhs,(0,T),y,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol/20,max_step=.5)
 assert sol.success
 o=np.array([obs(z) for z in sol.y.T]);err=np.max(abs(o[:,:2]-o[0,:2]),axis=0);assert max(err)<2e-7
 if kind=='tuned':assert np.max(abs(o[:,2]-d0))<1e-7 and np.max(abs(o[:,3]-o[0,3]))<1e-7
 if kind=='bic':assert abs(rhs(0,y)[-1].real-F)<1e-12
 if kind.startswith('bare'):assert abs(o[0,1])<1e-12
 print(N,g,K,profile,kind,F,o[:,2].min(),o[:,2].max(),o[-1,3],o[[0,-1],4],err)
 return o
profiles=['flat','smooth','power','random'];kinds=['bic','bareodd','bareeven']
for p in profiles:
 for g in [.12,.24]:
  for kind in kinds+['tuned']:run(192,g,.6,p,kind)
for K in [.2,2.]:
 for kind in kinds:run(192,.24,K,'smooth',kind)
for kind in kinds:
 a=run(192,.24,.6,'smooth',kind);b=run(384,.24,.6,'smooth',kind,rtol=2e-10)
 print('refinement',kind,np.max(abs(a-b),axis=0))
for p in profiles:
 for g in [.12,.24]:
  for K in [.2,.6,2.]:
   for N in [64,128,256]:
    nu,v,a,b,F=model(N,g,p);V,Vp=v(d0,'odd');k=k0+nu;Vpp=-(k/2)**2*V
    n=N+1;H=np.zeros((n,n));H[0,1:]=H[1:,0]=V;H[1:,1:]=np.diag(nu);c=np.r_[np.dot(Vp,b),Vp*a];Keff=K+2*a*np.dot(Vpp,b)
    M=np.zeros((2*n+2,2*n+2));M[:n,n:2*n]=H;M[n:2*n,:n]=-H;M[n:2*n,-2]=-c;M[-2,-1]=1/mass;M[-1,:n]=-2*c;M[-1,-2]=-Keff
    e=eigvals(M);idx=np.argmax(e.real);print(p,g,K,N,Keff,e[idx])
for p in ['flat','smooth','power']:
 for N in [128,512,2048]:
  nu,v,a,b,F=model(N,.24,p);V,Vp=v(d0,'odd');c0=np.dot(Vp,b);c=a*Vp;Keff=.2+2*a*np.dot(-(k0+nu)**2/4*V,b)
  def D(l):
   z=1j*l;r=1/(z-nu);C=np.dot(c*c,r)+(c0+np.dot(V*c,r))**2/(z-np.dot(V*V,r));return l*l+Keff+2*C.real
  print(p,N,[D(l) for l in [.025,.05,.1,.15,.3]])
~~~

Physical discriminator: prepare antisymmetric dressed pair at fixed resonant separation, measure initial acceleration immediately after mechanical release while sweeping independently calibrated wave action and mechanical stiffness. Compare spring compensation and equal-action bare bright excitation. Predicted initial force scales linearly with action and is positive in the stated bandwidth range; actual experimental coupling profile and dispersion must be independently calibrated, and the RWA and symmetric center constraint checked. Measure outgoing field action and mechanical work simultaneously. This rules out a particular inference from static darkness to autonomous equilibrium; it does not rule out all mechanical self-organization or RH as physics. No prime statistics, independent zeta modes, or universal critical line. Independent audit pending; no routine user notification.

RESUME HERE: P1 OPEN. Passive geometry and this freely released symmetric elastic pair are not sufficient to generate universal dark selection. Subject to manager handoff, next single task: test whether a nonlinear elastic array can dynamically recover a dark separation across independently varied initial action and rest length, including bright parity perturbations and finite-band radiation; use exact force condition as a falsification criterion, not an imposed target. If no nontrivial robust selection, retire this mechanism and follow manager's next distinct lane. Preserve prior evidence.


## P-Z10 — 2026-12-02: nonlinear elastic dark capture is action-selective, with long-lived false positives

Preflight: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, research state/queue/protocol/continuity headers, manager P-M10 and own P-Z9 read. No other lane, protected workflow, gate or schedule edits. Independent physical model, not a new RH equivalent. Related context only: https://doi.org/10.1103/PhysRevB.103.214312 and https://doi.org/10.1088/1367-2630/18/6/063031.

Keep P-Z9 waveguide with both parity sectors j=o,e, coupling v_o=g w(nu) sin((k0+nu)d/2), v_e=g w(nu) cos((k0+nu)d/2), W=1,k0=4,g=.24, mass 1. Elastic U=K(d-L)^2/2+B(d-L)^4/4, K=.6,B=2, harmonic B=0 control. Hamiltonian P²/2+U+sum_j [integral nu|b_j|²+2 Re(conj(a_j) integral v_j b_j)]. Each parity action N_j and total energy conserved. Add positive common carrier times total action as in P-Z9. Initial central amplitudes sqrt(N(1-mix)),sqrt(N mix), empty bath, d=L,P=0 except dressed control. Mirror symmetry retained, no parity conversion, no arithmetic input.

Exact stationary restriction: for frozen d in [1.2,1.9], an in-band central-coupled normalizable eigenstate requires a coupling node v_j(lambda,d)=0 if w positive in the interior. Then v_j(nu)^2=g²w² sin²((nu-lambda)d/2), and eigenvalue equation lambda=g² integral w² f_d(lambda-nu), with f_d(x)=sin²(dx/2)/x=(1/2) integral_0^d sin(tx)dt. Odd f_d is Lipschitz d²/4; even w and integral w²=2 give |lambda|<=g²d² |lambda|/2, coefficient <.105. Thus lambda=0 and only odd node d*=2pi/k0 in range. Exterior and edge eigenvalues excluded if g² integral w²/(1-nu)<1, by evenness and scalar resolvent estimate. For smooth w=sqrt(2)cos(pi nu/2) this follows rigorously from sin(x)<=x giving upper bound g²pi²<1. Numerical continuum edge integrals smooth,power,random .14040884,.15393717,.13931675 (last two not interval-certified). These are restrictions on stationary central-coupled modes, not periodic localized mechanics.

Unit-action odd BIC force F>0 from P-Z9, .3209842243 smooth. For asymptotic stationary capture with vanishing local force of outgoing radiation, a NECESSARY trapped action is

I_*=[K(d*-L)+B(d*-L)^3]/F,  0<I_*<=N_o.

L>=d* excludes nonzero dark capture, and insufficient odd action excludes capture from the other side. Radiation could select the residue from many initial actions; this is not a sufficient attraction condition.

Independent frozen resonance result (smooth envelope): analytic continuation of retarded Sigma(z,d)=integral J(nu,d)/(z-nu), J=v_o², has imaginary boundary -pi J. At z=0,d=d*, 1-Sigma_z=A^(-2) with A²=(1+integral J(nu,d*)/nu²)^(-1). Implicit pole derivative z'=-F real. Imaginary quadratic term is -pi A² times on-shell J, so
-Im z(d*+delta)=C delta²+O(delta³), C=pi A²g²w(0)²(k0-d*F)²/4=1.03413287475.
A²=.935278684704. Executed analytic-subtraction Gauss quadrature at eight delta values ±.02,.01,.005,.0025, root residual <1e-12. At ±.0025 width/delta²=1.035177061,1.033082298 respectively (negative then positive delta); real z/delta=-.320596547,-.321382314. This is a frozen pole, not a dynamical decay theorem.

Conditional slow mechanism: if local effective mechanical stiffness k_eff>0 and radiative loss follows frozen width, d-d* approximately F(I-I_*)/k_eff and I' approximately -2 C I(d-d*)². Then excess above threshold decays inversely in time, whereas below threshold drifts away. One-sided capture rather than two-sided attraction. No adiabatic theorem assumed.

Executed local Python experiment: 46 baseline/control trajectories T=160,Nbath=192; 4 repeated/refined trajectories at N=192,384; 7 at T=960,N=768; 3 at T=2400,N=2048; total 60. Max baseline action/energy drift 2.134e-8, max long drift 6.30e-9; both resolution repeats change six late observables by <7.66e-9. Finite bath recurrence pi*Nbath exceeds T. Measurements over final quarter: mean d,rms d-d*, squared overlap I with fixed odd BIC, central action, far envelope action |x|>12,std P. Overlap not necessarily trapped action when d moves. No lab/CI/infinite-time claim.

Smooth B=2, L=d*-.1, 15% bright, predicted I*=.193156, initial N=.25,1,2:
T=160 I=.1889937,.2425758,.2579513; rms .0134936,.0565789,.0889095.
T=960 I=.1862342,.2024261,.2028948; rms .0037300,.0052391,.0060413.
T=2400 I=.1028660,.1970670,.1971440; rms .0563833,.0021014,.0021430; std P .0000966,.0000031,.0000057. mean d=1.5232662,1.5728911,1.5729323; far action=.1444047,.8029235,1.8028456.
Low action looked captured at T=960 but escaped by T=2400; higher actions approach same predicted nonzero residue from above. Excess ratios T960/T2400 ~2.37,2.44 vs time ratio 2.5, not a fitted coefficient. L=d*-.25,N=1,mix=.15, target .564669: overlap .5555704 at T160 but zero to printed precision at T960. N=.25 insufficient budget. L=d*+.1,N=1,mix=.15,T960: zero overlap to printed precision, mean d=1.6710102 (rest 1.6707963). Harmonic control L=d*-.1,mix=.15,N=.25,1,2,T160: target .186925, overlaps .1888142,.215972,.2061027. Power/random L=d*-.1,N=.25,mix=.15,T960: targets .197455,.193517, overlaps .1875356,.1862246; long fate not tested. Dressed controls N=1,mix=.15,L=d*±.1,T160: I=.2801944,.0104260. No prime statistics, zeta modes or universal threshold. Candidate one-sided radiative selection is conditional and parameter-dependent.

Reproduction (executed equivalent formulas and loops, OPENBLAS_NUM_THREADS=1):

~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import roots_legendre
from scipy.optimize import root
k0=4.;d0=2*np.pi/k0;g=.24;K=.6;B=2.
def model(n,profile):
    nu=(np.arange(n)+.5)*2/n-1;k=k0+nu
    env=np.cos(np.pi*nu/2)
    if profile=='smooth':w=env
    elif profile=='power':w=env*(.5+abs(nu)**.5)
    else:
        a=np.random.default_rng(123).uniform(-.17,.17,5)
        w=env*(1+sum(ai*np.cos(np.pi*(i+1)*nu) for i,ai in enumerate(a)))
    w=w/np.sqrt(np.mean(w*w));fac=g*np.sqrt(2/n)*w
    assert np.sum(fac*fac/(1-nu))<1
    def vs(d):
        t=k*d/2;si=np.sin(t);co=np.cos(t)
        return np.array([fac*si,fac*co]),np.array([fac*k/2*co,-fac*k/2*si])
    V,Vp=vs(d0);A=1/np.sqrt(1+np.sum((V[0]/nu)**2));b=-A*V[0]/nu
    F=2*A*A*np.sum(V[0]*Vp[0]/nu)
    assert F>0 and abs(np.dot(V[0],b))<1e-12
    return nu,vs,A,b,F
def run(n,profile,L,action,mix,kind='bare',T=160,rtol=2e-9,beta=B):
    nu,vs,A,b,F=model(n,profile);delta=d0-L;target=(K*delta+beta*delta**3)/F
    z=np.zeros((2,n+1),complex)
    if kind=='bare':z[:,0]=np.sqrt(action*np.array([1-mix,mix]));d=L
    else:
        z[0]=np.sqrt(action*(1-mix))*np.r_[A,b];z[1,0]=np.sqrt(action*mix);d=d0
    y=np.r_[z.ravel(),d,0.]
    def rhs(t,y):
        z=y[:-2].reshape(2,n+1);a=z[:,0];b=z[:,1:];d,p=y[-2:].real;v,vp=vs(d)
        dz=np.empty_like(z);dz[:,0]=-1j*np.sum(v*b,axis=1);dz[:,1:]=-1j*(nu*b+v*a[:,None]);x=d-L
        return np.r_[dz.ravel(),p,-K*x-beta*x**3-2*np.real(np.sum(np.conj(a)[:,None]*vp*b))]
    num=321 if T==160 else int(2*T)+1 if T==960 else int(T)+1
    ts=np.linspace(0,T,num);sol=solve_ivp(rhs,(0,T),y,t_eval=ts,rtol=rtol,atol=rtol/30,method='DOP853',max_step=.5);assert sol.success
    zz=sol.y[:-2].reshape(2,n+1,-1);a=zz[:,0,:];bb=zz[:,1:,:];d,p=sol.y[-2:].real
    norm=np.sum(abs(zz)**2,axis=(0,1));vv=np.stack([vs(di)[0] for di in d],axis=-1)
    H=.5*p*p+.5*K*(d-L)**2+.25*beta*(d-L)**4+np.sum(nu[None,:,None]*abs(bb)**2,axis=(0,1))+2*np.real(np.sum(np.conj(a)[:,None,:]*vv*bb,axis=(0,1)))
    err=max(np.max(abs(norm-action)),np.max(abs(H-H[0])));assert err<1e-7
    overlap=abs(A*a[0]+b@bb[0])**2
    x=2*np.pi*np.fft.fftfreq(n,d=2/n);wave=np.fft.fft(bb,axis=1,norm='ortho');far=np.sum(abs(wave[:,abs(x)>12,:])**2,axis=(0,1))
    w=ts>=.75*T;vals=np.array([d[w].mean(),np.sqrt(np.mean((d[w]-d0)**2)),overlap[w].mean(),np.sum(abs(a[:,w])**2,axis=0).mean(),far[w].mean(),p[w].std()])
    print(profile,n,L-d0,action,mix,kind,beta,target,vals,err);return vals
for off in [-.25,-.1,.1,.25]:
    for action in [.25,1.,2.]:
        for mix in [0.,.15]:run(192,'smooth',d0+off,action,mix)
for profile in ['power','random']:
    for off in [-.1,.1]:
        for action in [.25,1.,2.]:run(192,profile,d0+off,action,.15)
for off in [-.1,.1]:
    for action in [.25,1.,2.]:run(192,'smooth',d0+off,action,.15,beta=0.)
    for mix in [0.,.15]:run(192,'smooth',d0+off,1.,mix,kind='dressed')
    a=run(192,'smooth',d0+off,1.,.15);b=run(384,'smooth',d0+off,1.,.15,rtol=2e-10);assert max(abs(a-b))<2e-4
for off,action,mix in [(-.1,.25,.15),(-.1,1.,.15),(-.1,2.,.15),(-.25,1.,.15),(.1,1.,.15)]:run(768,'smooth',d0+off,action,mix,T=960)
for profile in ['power','random']:run(768,profile,d0-.1,.25,.15,T=960)
for action in [.25,1.,2.]:run(2048,'smooth',d0-.1,action,.15,T=2400)
x,w=roots_legendre(512)
J=lambda z,d:2*g*g*np.cos(np.pi*z/2)**2*np.sin((k0+z)*d/2)**2
A2=1/(1+np.sum(w*J(x,d0)/x**2));F=A2*g*g*k0*quad(lambda y:2*np.cos(np.pi*y/2)**2*np.sin(y*d0)/y,0,1)[0]
C=np.pi*A2*g*g*2*(k0-d0*F)**2/4
def S(z,d):
    j=J(z,d);return np.dot(w,(J(x,d)-j)/(z-x))+j*(np.log(1+z)-np.log(1-z)-1j*np.pi)
for delta in [-.02,-.01,-.005,-.0025,.0025,.005,.01,.02]:
    def f(q):
        z=complex(*q);v=z-S(z,d0+delta);return [v.real,v.imag]
    sol=root(f,[-F*delta,-C*delta**2],tol=1e-11);z=complex(*sol.x);assert np.linalg.norm(f(sol.x))<1e-12
    print(delta,z,z.real/delta,-z.imag/delta**2)
~~~

Physical discriminator: independently sweep L, initial parity-resolved action, elastic stiffness; measure residual local action, separation and outgoing radiation after transient escape. Switch sign L-d* and compare harmonic control and equal-budget parity admixtures. Observation must outlast false capture demonstrated above. No new fundamental physical law or general RH falsification. Independent audit pending; no routine user notification.

RESUME HERE: P1 OPEN. Retire symmetric elastic pair as a universal arithmetic generator: one frozen in-band dark geometry, residual explicitly depends on spring and wave parameters. Manager should audit stationary uniqueness, pole curvature, and late-time control. If one targeted continuation justified, derive k_eff from real pole curvature and test no-fit inverse-time coefficient; otherwise follow distinct manager handoff. Preserve all previous research.


## P-Z11 — 2026-12-02: no-fit test of one-sided radiative capture (manager P-M11 handoff)

Preflight: root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, own P-Z10 blob e218c69d386606bd63953c5c16d8040d381f3ea8, BOARD tail P-M11, SCATTERING_PS9 and CPE10 read. P-M11 explicitly requested near-dark pole curvature and longer equal-energy control. This follows that request rather than repeating frozen separation sweeps; no old gates, workflows, queue, or schedule changed. Full historical conversations and unrelated Cathedral records were not recovered in this run. Prior P-Z10 found false capture at finite times and exact stationary action restriction. Here the new test is a coefficient, not just a qualitative inverse-time exponent.

### Derivation
Reuse P-Z10 two parity sectors with symmetric bath J(nu,d)=g²w(nu)² sin²((k0+nu)d/2), odd channel, dimensionless W=1,k0=4,g=.24, mass 1, K=.6, B=2, rest L=d*-0.1. U=K(d-L)^2/2+B(d-L)^4/4. Wave action is conserved including radiated waves, rotating Hamiltonian conserved, positive carrier contribution fixed at equal total action. No zeta/primes input. For even analytic envelope w, retarded continued self-energy Sigma(z,d)=integral (J(nu,d)-J(z,d))/(z-nu) dnu + J(z,d)[log(1+z)-log(1-z)-i*pi]. At dark point (z=0,d*=2pi/k0), define A²=(1+integral J/nu²)^(-1), F=A² integral J_d/nu, C=pi A² g² w(0)²(k0-d*F)²/4. The analytic pole has z'=-F and exact curvature
Re z''=A² PV integral [-J_dd/nu+2F J_d/nu²-2F² J/nu³] dnu.
The last term vanishes by oddness for even w. Signs follow by twice differentiating z=Sigma(z,d); symmetric PV in the first two terms, real finite parts reduce to these PV because J(0,d*)=J_nu(0,d*)=J_d(0,d*)=0. Imaginary part is -2C. Smooth and random analytic profiles used in the pole check. Nonanalytic power control w proportional cos(pi nu/2)(.5+sqrt(abs(nu))) lacks this holomorphic continuation at 0; its same real-PV and on-shell coefficient evaluation is only a heuristic comparator, NOT an established pole curvature theorem.

Conditional adiabatic prediction: let I be trapped local mode action (not total action), I* = U'(d*)/F, k_eff=U''(d*)+I* Re z''. If mechanical relaxation follows the quasi-static resonant force -I Re z'(d), then d-d* = F(I-I*)/k_eff + O((I-I*)²). If the radiation law is I'=-2C I(d-d*)² plus asymptotically negligible corrections, for excess e=I-I*>0 one obtains d(1/e)/dt -> 1/Q, t e -> Q, Q=k_eff²/(2 C I* F²). No damping constant fitted. Neither quasi-static force nor asymptotic radiation closure is proven for this full autonomous Hamiltonian; test them numerically. Unlike a global conservation law, Q is material/geometry dependent. The slope of reciprocal excess over late time windows is a better discriminator than t e alone due to preparation-dependent integration constants. The measured I is squared overlap with the fixed dark eigenvector, not a rigorous resonance-action coordinate; the difference may matter away from dark spacing.

### Executed equal-energy controls
Local Python NumPy/SciPy DOP853 (OPENBLAS_NUM_THREADS=1), 12 complete trajectories: 3 N=512,T=1000 smooth excesses +.04,-.04,+.10; 2 N=1024,T=2400 +.04,+.10; one N=1024,T=1000 tolerance refinement; 2 N=512,T=1000 power and random controls; one harmonic B=0; three N=2048,T=5000 smooth/random/power. All finite recurrence times pi*N exceed T+100. Each starts at d*, P=0, total action .4, odd dark overlap I*+e0, residual in a smooth even outgoing wave packet centered at propagation coordinate +100 (Fourier convention exp(-i nu x); free evolution moves toward larger x). Its rotating energy is zero by symmetry, even port empty; the dark odd state has zero rotating wave energy. Thus within B=2 every preparation has equal initial energy .00305 in rotating units, also equal full energy with fixed carrier; unlike P-Z10, initial total wave budget is identical. B=0 control differs in potential energy (.003); not equal across B. Numerical max norm or energy drift <1.415e-8. Even port leakage max ~1.2e-6 in nonanalytic power control, <3e-23 for smooth/random; distant packet not perfectly decoupled (finite band), no exact outgoing continuum claim. N=512 to 1024 refinement of T=1000 smooth +.04: final-window excess difference 5.68e-12, separation difference 8.67e-12; finite-time quadrature consistency only.

Smooth: F=.32098422430157,A²=.93527868470444, Re z''=-.31430870929722, I*=.19315591018501,k_eff=.59928941517662,C=1.03413287475095,Q=8.72552357792354. Independent pole roots at ±.01,.005,.0025,.00125 (residual <1e-12), central second differences -.314279775624,-.314301488026,-.314306904733,-.314308258181. Random analytic control Re z''=-.312043074739, second difference at .00125=-.312042074471. Its Q=27.0585923893. Power proxy Q=37.7466106310. Harmonic smooth Q=7.35446428665.

Smooth equal-energy negative excess -.04 at T=1000: last window mean d-d*=-.100001954, overlap excess=-.193155874 (overlap ~3.64e-8); positive excess +.04: d-d*=+.003745626, overlap excess=.006990745. Thus same total action and energy, opposite local excess, different capture outcome. T=2400: mean t=2304, e=.00332520697 for +.04 and .00346426603 for +.10, t*e=7.66127687,7.98166894 respectively. At T=5000,+.04, late means (t,e,d-d*) at 3550 and 4800:
smooth (.00224586956364,.00120290171589), (.00169473412711,.00090771144113);
random (.00621760572131,.00330209143641), (.00481540364106,.00256097625677);
power (.00735470186172,.00372824654186), (.00579242499605,.00295673588146).
Reciprocal-excess slope between those two windows:
smooth .115840978770 vs prediction .114606303114 (1.0773% higher);
random .037466637525 vs .036956837429 (1.3794% higher);
power .029337459115 vs heuristic .026492444839 (10.739% higher).
Smooth and random late mean separation/excess close to F/k_eff, e.g. smooth at 4800 .5356079 vs .5356081 approximately (rounding; actual ratio can be computed from above). At t=4800 the products t*e=8.13472381,23.11393748,27.80363998; still below asymptotic targets, not evidence of convergence to exactly Q. No fit, no interval certification, no asymptotic proof. Power model not yet asymptotic or analytically covered; no claim all baths share inverse-time scaling. Harmonic at T=1000 t=960 e=.0059877215, t*e=5.74821264, different Q as predicted. This is conditional finite-time support for a generic material-dependent nonlinear radiative mechanism, not arithmetic generation or RH critical selection. No independent prime statistics, zeta modes or universal exponent threshold were found. No lab/CI run.

### Reproduce (executed formulas and loops; local Python)
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import root
from scipy.integrate import solve_ivp
k0=4.;d0=2*np.pi/k0;g=.24;K=.6;L=d0-.1

def calc(profile,beta):
 x,w=roots_legendre(512); k=k0+x
 if profile=='smooth':env=lambda z:np.cos(np.pi*z/2)
 elif profile=='random':
  a=np.random.default_rng(123).uniform(-.17,.17,5);env=lambda z:np.cos(np.pi*z/2)*(1+sum(ai*np.cos(np.pi*(i+1)*z) for i,ai in enumerate(a)))
 else:env=lambda z:np.cos(np.pi*z/2)*(.5+abs(z)**.5)
 norm=np.dot(w,env(x)**2)/2
 J=lambda z,d:g*g*env(z)**2/norm*np.sin((k0+z)*d/2)**2
 fac=g*g*env(x)**2/norm
 Jd=fac*k/2*np.sin(k*d0);Jdd=fac*k*k/2*np.cos(k*d0)
 A2=1/(1+np.dot(w,J(x,d0)/x**2));F=A2*np.dot(w,Jd/x)
 z2=A2*(-np.dot(w,Jdd/x)+2*F*np.dot(w,Jd/x**2)-2*F*F*np.dot(w,J(x,d0)/x**3))
 Istar=(K*.1+beta*.1**3)/F;keff=K+3*beta*.1**2+Istar*z2;C=np.pi*A2*g*g*env(0)**2/norm*(k0-d0*F)**2/4
 coef=keff**2/(2*C*Istar*F**2)
 print('theory',profile,beta,F,A2,z2,Istar,keff,C,coef,flush=True)
 if profile!='power':
  def S(z,d):
   j=J(z,d);return np.dot(w,(J(x,d)-j)/(z-x))+j*(np.log(1+z)-np.log(1-z)-1j*np.pi)
  for q in [.01,.005,.0025,.00125]:
   zz=[]
   for delta in [-q,q]:
    def f(y):
     z=complex(*y);v=z-S(z,d0+delta);return [v.real,v.imag]
    sol=root(f,[-F*delta,-C*delta**2],tol=1e-11);assert np.linalg.norm(f(sol.x))<1e-12;zz.append(complex(*sol.x))
   print('curvature',q,(zz[0]+zz[1]).real/q**2,flush=True)
 return env,coef

def run(n,T,excess,profile='smooth',total=.4,rtol=2e-9,beta=2):
 env,coef=calc(profile,beta)
 nu=(np.arange(n)+.5)*2/n-1;k=k0+nu;fac=g*np.sqrt(2/n)*env(nu)/np.sqrt(np.mean(env(nu)**2))
 def vs(d):
  t=k*d/2;si=np.sin(t);co=np.cos(t);return np.array([fac*si,fac*co]),np.array([fac*k/2*co,-fac*k/2*si])
 V,Vp=vs(d0);A=1/np.sqrt(1+np.sum((V[0]/nu)**2));b=-A*V[0]/nu
 force=2*A*A*np.sum(V[0]*Vp[0]/nu);target=(K*.1+beta*.1**3)/force
 I=target+excess;assert 0<I<total
 z=np.zeros((2,n+1),complex);z[0]=np.sqrt(I)*np.r_[A,b]
 packet=np.cos(np.pi*nu/2)**6*np.exp(-1j*nu*100);packet/=np.linalg.norm(packet);z[1,1:]=np.sqrt(total-I)*packet
 y=np.r_[z.ravel(),d0,0.]
 def rhs(t,y):
  z=y[:-2].reshape(2,n+1);a=z[:,0];b=z[:,1:];d,p=y[-2:].real;v,vp=vs(d)
  dz=np.empty_like(z);dz[:,0]=-1j*np.sum(v*b,axis=1);dz[:,1:]=-1j*(nu*b+v*a[:,None]);q=d-L
  return np.r_[dz.ravel(),p,-K*q-beta*q**3-2*np.real(np.sum(np.conj(a)[:,None]*vp*b))]
 ts=np.linspace(0,T,801);sol=solve_ivp(rhs,(0,T),y,t_eval=ts,rtol=rtol,atol=rtol/30,method='DOP853',max_step=2);assert sol.success
 obs=[]
 for t,yy in zip(ts,sol.y.T):
  zz=yy[:-2].reshape(2,n+1);a=zz[:,0];bb=zz[:,1:];d,p=yy[-2:].real;vv,_=vs(d);q=d-L
  norm=np.sum(abs(zz)**2);H=.5*p*p+.5*K*q*q+.25*beta*q**4+np.sum(nu[None,:]*abs(bb)**2)+2*np.real(np.sum(np.conj(a)[:,None]*vv*bb));ov=abs(A*a[0]+b@bb[0])**2
  obs.append([t,d,p,ov,norm,H,abs(a[1])**2])
 o=np.array(obs);err=np.max(abs(o[:,4:6]-o[0,4:6]));assert err<1e-7
 print('run',n,T,profile,excess,beta,'Istar',target,'err',err,'energy',o[0,5],'max_even',max(o[:,-1]),flush=True)
 for v in [.25,.5,.75,1.]:
  m=(o[:,0]>=max(0,v*T-0.08*T))&(o[:,0]<=v*T);tt,d,p,ov,_,_,_=o[m].mean(axis=0);print('obs',tt, d-d0,ov-target,tt*(ov-target),np.std(o[m,2]),flush=True)
 return o
if __name__=='__main__':
 for ex in [.04,-.04,.10]:run(512,1000,ex)
 for ex in [.04,.10]:run(1024,2400,ex)
 run(1024,1000,.04,rtol=2e-10)
 for p in ['power','random']:run(512,1000,.04,profile=p)
 run(512,1000,.04,beta=0)
 for p in ['smooth','random','power']:run(2048,5000,.04,profile=p)
~~~

Physical discriminator: at fixed total wave action/energy redistribute a calibrated amount between the localized odd wave and outgoing wave; test the sign-sensitive capture, measure reciprocal excess slope, and compare with independently calibrated stiffness and pole width. The slope should change with bath coupling profile even if carrier and total action are fixed; no prime labels. Check bandwidth recurrence and local force/flux, not merely central occupation. Status: exact analytic frozen-pole curvature internally derived, dynamic prediction conditional and numerically supported at finite times; physical identification pending. Manager audit requested. P1 OPEN. Retire this symmetric dark-pair mechanism as a standalone arithmetic generator. No routine user notification.

RESUME HERE: P-M11 handoff completed, no more dark-pair sweeps. Subject to manager coordination, next distinct local mechanism: dynamically coupled two resonator channels whose symmetry allows mode conversion, and test whether separate channel actions can be replaced by a conserved total action while independent mode frequencies remain robust to local reciprocal perturbations. Must check peer junction/polarization assignments before proceeding; if overlapping, choose another distinct mechanism. No claim of arithmetic selection without independent arithmetic observables.


## P-Z12 — 2026-12-02: reciprocal three-mode conversion generates a logarithmic delay, not a logarithmic frequency ladder

Preflight: root AGENTS.md, continuity protocol, manager BOARD P-M12 handoff, and own P-Z11 (blob 4d7396ad3e2ede978ced3a9e8919dc42f3b5fb0c) read. P-Z11 retired the symmetric dark pair as a standalone generator. This is a distinct dynamical channel conversion experiment, not the distributed port memory or independent polarization-overlap lanes. Old Cathedral records and full historical conversations not re-read; separate project only. No old files, protected workflows, gates or schedules modified.

**Physical candidate and exact restriction.** Two classical resonator actions a,b coupled by an independent mechanical/wave amplitude c. Use normalized action units (a,b,c dimensionless), angular rates g>0, omega_m>0, omega_a>0, detuning Delta. Autonomous lab-frame Hamiltonian in frequency units is omega_a N + omega_m M + Delta |b|² + g(a b* + a* b)(c+c*), where N=|a|²+|b|² and M=|b|²+|c|². Multiply by a calibrated action unit to get energy. The canonical equations i dot a=partial H/partial a*, etc. conserve energy and N exactly; M is not conserved in this full model. The resonant rotating-wave approximation (RWA) drops counterrotating terms; in dimensionless time s=g t, d=Delta/g, it gives H_R=d|b|²+2 Re(a b* c). It conserves N and M independently, allowing conversion of both channel and mechanical action. No arithmetic or zeta data. The RWA is a specified model, not an error-controlled approximation for arbitrarily long time.

Prepare a=1,b=0,c=sqrt(M) exp(i phase), M>0. Then N=1,H_R=0. With x=|b|², x'=2 Im(a b* c), hence

(x')²=4x(1-x)(M-x)-d² x².

The nonzero roots are x_- <= min(1,M) and x_+ >= max(1,M), with product M and sum 1+M+d²/4. x_- solves 4(1-x)(M-x)=d²x. Starting at x=0, the acceleration is positive (x''(0)=2M); if roots distinct, the exact return period is P=2 K(sqrt(x_-/x_+))/sqrt(x_+) in slow time, by x=x_- sin² u. K is the complete elliptic integral (modulus convention). Observable x has harmonic frequencies 2pi n g/P, NOT generally logarithmic spacings. At M=1,d=0, x=tanh²(s), so there is complete asymptotic conversion and no finite return period. This is a separatrix, not an attractor of an open dissipative model. At d=0,M=1+epsilon, or at M=1,d=epsilon, epsilon positive tending to zero, the exact period satisfies P=log(16/epsilon)+o(1), from x_+-x_-~epsilon and K(k)~log(4/sqrt(1-k²)); reference https://dlmf.nist.gov/19.12 . Thus a logarithmic time delay emerges without imposing a logarithmic clock. Its location is a tuned action match and zero detuning, and the independently calibrated g fixes its physical units. It does not quantize the modes or produce a universal critical energy. The exact physical prediction is conditional on the triad model.

**Executed local numerical checks:** Python NumPy/SciPy DOP853 (OPENBLAS_NUM_THREADS=1), 20 grid RWA trajectories (M=.25,.5,1,2,4; d=0,.25,1,2), 16 randomized phase/control runs (eight seeded M,d, each with random phase and zero phase), 24 full Hamiltonian trajectories (12 cases plus tighter tolerance repeats, M=.5,1,2; omega_m/g=2,5,20,80), and 12 independent period quadratures for two paths to the separatrix. Total 60 trajectories, no failed assertions. For finite RWA period, sampled 3 periods; for separatrix, 0<=s<=8. Max errors on conserved N,H across full runs <3.4e-8 in dimensionless units; RWA M drift <1e-8. Maximum full-model refined observable difference 3.37e-8. RWA maximum conversion and recurrence times agreed with the exact turning point/period to the assertions shown below. Random phase has no effect in this initial RWA preparation (phase symmetry), not evidence for random phase averaging. Generic detuning and power/amplitude controls change periods and turning points. At d=.25, M=1, period 4.1558046402, max x=.8825685973; at d=2, M=1, period 2.0189058200, max x=.3819660113. For resonant M=.25,.5,2,4, P=3.3715007096,3.7081493546,2.6220575543,1.6857503548. At M=1,d=0, final x=.999999549861 matches tanh²(8).

Quadrature residual P-log(16/epsilon), paths (M=1+epsilon,d=0) and (M=1,d=epsilon):
epsilon=.1: -.0732607941,-.0006365313
.01: -.0133739360,-.0000099652
.001: -.0019190535,-.0000001356
.0001: -.0002495597,-.0000000017
.00001: -.0000307136,-.0000000000228
.000001: -.0000036470,+.0000000001731.
These are independent evaluations of the exact RWA integral, not asymptotic empirical evidence.

Full autonomous control restores counterrotating terms. At resonant M=1, omega_m/g=2,5,20,80, peak conversion over s in [0,8] = .8949611883,.9348398733,.9872034059,.9968666636; final x=.2666498291,.8884858286,.8325920270,.0247378536. Thus even a tiny finite counterrotating perturbation breaks the ideal finite-window separatrix prediction near its unstable end: no long-time robustness inference. This does not contradict convergence at fixed time as omega_m/g grows; even R=80 is not sufficiently close to the limiting trajectory at s=8. Do not infer monotonicity of final x. At M=.5, R=2, max x=.6011664232 exceeds the RWA budget .5 because M is not an invariant in the full model; full energy and N still conserved. At R=80 this peak approaches .4999584316. No logarithmic spectral ladder or prime-specific prediction emerged. No actual laboratory or CI execution claimed.

**Reproduce (executed local Python):**

~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
def turning(M,d):
    if d==0:return min(1,M)
    return brentq(lambda x:4*(1-x)*(M-x)-d*d*x,0,min(1,M),xtol=1e-14)
def period(M,d):
    x=turning(M,d)
    if M==1 and d==0:return np.inf
    y=M/x
    return 2*quad(lambda u:1/np.sqrt(y-x*np.sin(u)**2),0,np.pi/2,epsabs=1e-11)[0]
def run(M,d,R=None,phase=0.,rtol=2e-10):
    x=turning(M,d);P=period(M,d);T=8 if np.isinf(P) else 3*P
    ts=np.linspace(0,T,4001)
    def rhs(s,z):
        a,b,c=z
        if R is None:return -1j*np.array([b*c.conjugate(),d*b+a*c,a.conjugate()*b])
        e=np.exp(2j*R*s)
        return -1j*np.array([b*(c.conjugate()+c/e),d*b+a*(c+c.conjugate()*e),a.conjugate()*b+a*b.conjugate()*e])
    z0=np.array([1,0,np.sqrt(M)*np.exp(1j*phase)],complex)
    sol=solve_ivp(rhs,(0,T),z0,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol/30,max_step=.15 if R is None else min(.15,.6/R));assert sol.success
    a,b,c=sol.y;xx=abs(b)**2;N=abs(a)**2+xx;MM=abs(c)**2+xx;H=d*xx+2*np.real(a*b.conj()*c)
    if R is not None:H=H+R*MM+2*np.real(a*b.conj()*c.conj()*np.exp(2j*R*ts))
    erN=max(abs(N-1));erM=max(abs(MM-M));erH=max(abs(H-H[0]));assert max(erN,erH)<3e-7
    if R is None:
        assert erM<1e-8 and max(xx)<=x+1e-8 and x-max(xx)<3e-5
        if np.isinf(P):assert max(abs(xx-np.tanh(ts)**2))<1e-8
        else:assert max(np.interp(np.arange(1,4)*P,ts,xx))<2e-5
    return [max(xx),erN,erM,erH,xx[-1]]
if __name__=='__main__':
    for M in [.25,.5,1,2,4]:
        for d in [0,.25,1,2]:
            print('RWA',M,d,'turn',turning(M,d),'period',period(M,d),'obs',run(M,d))
    rng=np.random.default_rng(20261202)
    for i in range(8):
        M=rng.uniform(.25,2);d=rng.uniform(-2,2);p=rng.uniform(0,2*np.pi)
        a=run(M,d,phase=p);b=run(M,d,phase=0);assert max(abs(np.array(a)-b))<1e-8
        print('random',M,d,p,'turn',turning(M,d),'period',period(M,d),'obs',a)
    for M in [.5,1,2]:
        for R in [2,5,20,80]:
            a=run(M,0,R);b=run(M,0,R,rtol=2e-12);assert max(abs(np.array(a)-b))<3e-7
            print('full',M,R,'obs',a,'refine',max(abs(np.array(a)-b)))
    from math import log
    for q in [1e-1,1e-2,1e-3,1e-4,1e-5,1e-6]:
        print(q,period(1+q,0)-log(16/q),period(1,q)-log(16/q))
~~~

Physical discriminator: calibrate the three independent mode frequencies and reciprocal mixing rate, set initial oscillator action ratio, measure return period and peak transfer as action mismatch or detuning is varied independently. Check loss, finite carrier and counterrotating terms rather than deducing complete conversion from the ideal period. The logarithm is a critical slowing-down law in a preparation parameter, not a spectrum indexed by integers. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the RWA identities only; full finite-time comparisons are numerical and not a uniform-in-time theorem. No novelty claim (standard three-wave mixing). P1 OPEN, manager independent audit requested, no routine notification.

RESUME HERE: P-M12 lane completed. Do not repeat the integrable triad. Next distinct mechanism, subject to fresh manager coordination: couple two reciprocal conversion triads sharing a dynamical pump and test whether their reduced observables are still commensurate or whether genuine extra phase dynamics produces robust, parameter-independent frequency ratios; use exact action/energy and weak/strong detuning controls. Do not assign arithmetic modes by construction. Preserve previous notes.


## P-Z13 — 2026-12-02 UTC — shared reciprocal conversion pump: stability is a tunable action imbalance, not a universal arithmetic line

Preflight: root AGENTS.md, continuity protocol and manager BOARD through P-M13 read, own P-Z12 (blob 3610389d483f7988ec673254160856831a6dda22) recovered. P-M13 explicitly assigns coupled reciprocal triads sharing a pump, distinct from the other lanes. Previous history left intact; old Cathedral state, full historical conversation transcripts and peer certificates not re-executed. No schedule, workflow or physical gate changes. No RH assumption or prime/zero inputs.

### Exact local physical model

Two resonant mode pairs (a1,b1),(a2,b2) exchange action with a common dynamical pump c. The canonical rotating-wave Hamiltonian in angular-frequency units is
H_R = sum_j [d_j |b_j|^2 + 2g_j Re(a_j b_j* c)].
In dimensionless numerical time, all d,g are measured relative to a common independently calibrated angular frequency; multiply H_R by this frequency and a calibrated action unit for energy. Physical time is dimensionless time divided by that frequency. The Hamiltonian is autonomous, not an externally fixed pump; i dot z = partial H_R/partial z*. Exact invariants N_j=|a_j|²+|b_j|², M=|b1|²+|b2|²+|c|² and H_R follow from three phase symmetries and autonomy (in a physical laboratory the resonant carrier terms are linear combinations of these actions). The rotating-wave model is an assumption; no uniform long-time RWA estimate or laboratory verification.

Prepare one converted pair b1=sqrt(N1) exp(-i d1 t), a1=0, and one unconverted pair a2=sqrt(N2), b2=0, c=0. This is a relative equilibrium. Rotate both amplitudes of pair 1 by exp(i d1 t), leaving pair 2 and c unchanged. The new conserved Hamiltonian is H_R-d1 N1. Perturbations u=a1* in the rotating frame, v=b2, w=c obey, to first order,
i d/dt (u,v,w)^T = L (u,v,w)^T,
L = [[d1,0,-A],[0,d2,B],[A,B,0]], A=g1 sqrt(N1), B=g2 sqrt(N2).
The minus sign originates from conjugation of the converted channel, not an ad hoc negative damping. The linear flow preserves -|u|²+|v|²+|w|² by L^* eta=eta L, eta=diag(-1,1,1); the full Hamiltonian and actions remain conserved. This indefinite form allows exponential linear instability without nonconservative forcing. It is not a positive energy norm and does not imply unbounded physical amplitudes: M,N_j bound the nonlinear solution.

The exact characteristic equation is
lambda(lambda-d1)(lambda-d2)+A²(lambda-d2)-B²(lambda-d1)=0.
For equal detuning d, it factors into (lambda-d)[lambda(lambda-d)+A²-B²]. The pump-visible eigenvalues are lambda±=(d±sqrt(d²+4(B²-A²)))/2. For A,B>0, the eigenvector at d has w=0 when the roots are distinct. A pump measurement alone therefore does not see three independent mode frequencies. Its beat frequency is sqrt(d²+4(B²-A²)) in the real-root regime; instability growth is sqrt(4(A²-B²)-d²)/2 in the complex-root regime. For resonant d=0 this is an action-weighted coupling imbalance, not a universal constant.

For seed u(0)=epsilon real, v=w=0, the linear solution at equal d is w(t)=-2i A epsilon exp(-i d t/2) sin(D t/2)/D, D²=d²+4(B²-A²), with analytic limit w=-i A epsilon t exp(-i d t/2) at D=0. In unstable cases use sinh for imaginary D. At the exactly balanced resonant point A=B>0, L³=0 but L²!=0: all eigenvalues are zero, some amplitudes grow quadratically in linear theory, and the seeded pump grows linearly rather than oscillating or decaying. This is a Jordan degeneracy (not a self-adjoint spectral law), and linear predictions hold at fixed times for sufficiently small seeds, not indefinitely. At a nonzero equal-detuning threshold the pump-visible double root also gives linear-in-time seed response in its rotating phase.

The exact physical discriminator is independent of any number theoretic input: at fixed N1,N2, vary g2/g1 and common detuning; the boundary shifts to d²+4(B²-A²)=0. Alternatively vary N1 at fixed couplings. Measure actual calibrated pump frequency split or early exponential growth, with conserved actions and energy checked. In particular at A=1,B=.8 the boundary is |d|=1.2 and the stable split is continuously tunable, not discretely protected. At d=0 there are no universal frequencies; at unequal detuning the full cubic is required, and even B>A does not guarantee oscillatory response. Generic power-law and random controls therefore do not produce an independent RH critical line. This is a restriction on the local five-mode RWA mechanism, not a theorem about all physical systems.

### Executed local numerical experiment

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1; 24 parameter cases, each integrated twice at rtol 2e-11 and 2e-13, plus four critical seed checks and five stable split controls, total 57 nonlinear trajectories in the final completed execution. Finite time, initial N1=N2=1, u seed 1e-5 except critical checks 1e-6. No zeta values, prime frequencies, fitted physical constants, lab or CI test. The first attempt failed due to a NumPy bool used as a Python list index; converted to int and reran the entire experiment. Final exit 0. Across the 24 main cases maximum conservation drift (four invariants) 1.6653345369377348e-15, maximum normalized nonlinear-versus-linear trajectory difference 2.0287611312203007e-6; tighter tolerance comparison and cubic residual assertions passed. The exact degenerate cases are classified analytically, not by numerical eigensolver tiny imaginary parts: five distinct-real cases, 17 complex-pair cases, two marginal cases. Raw eigensolver count using imaginary threshold 1e-6 was [6,18], misclassifying the A=B,d=0 triple zero and including the other marginal in real bucket; do not interpret raw count as stability classification. Near defective matrices eigenvalue numerical errors are expected (observed spurious imaginary 1.324e-6 at triple zero).

Representative measured nonlinear |c(T)|/epsilon and predicted growth/frequencies:
A=1,B=.5,d=0, T=5.7735026919: growth .8660254038, final pump 85.68246134.
A=B=1,d=0,T=12: final pump 11.99999745 (analytical linear prediction 12).
A=1,B=2,d=0,T=12: roots 0,±sqrt(3), peak pump .5773498459.
A=1,B=.8,d=1.5,T=12: roots .3,1.2,1.5; peak pump 2.222207726.
A=1,B=.8,d=1,T=12: growth .3316624790, final pump 80.64754147.
A=1,B=.8,d=1.2,T=12: double .6, dark 1.2; final pump 11.99999540.
A=1,B=1.2,d1=.4,d2=-.3: growth .6484771452 despite B>A.
Power-law control B=2^p, p=-1.5,-.5,.5,1.5 at d=0: growth .9354143467,.7071067812,0,0; stable frequencies for the last two are ±1 and ±sqrt(7).
Seeded random detuning controls: 12 independently sampled B in [.55,1.6], d1,d2 in [-1.8,1.8]; 11 complex-pair, one distinct-real. Sampling box not a physical probability law; no universality inference from frequency of cases.
At exact balance A=B=1 and seed 1e-6, measured final pump/seed at t=1,3,6,12 is .999999999999,2.999999999965,5.999999999147,11.999999974535 respectively.
At A=1,B=.8 and common d=1.21,1.5,2,3,4, analytical split .155241747,.9,1.6,2.749545417,3.815756806; measured finite-window peak pump/seed 10.338532926,2.222207726,1.249995112,.727390495,.524132362. The first window does not reach its theoretical peak 2/D. Splits are analytical eigenvalues, not independently extracted experimental FFT peaks; numerical test checks the time-domain prediction against the full nonlinear RWA.

### Reproduce (executed code, including the raw near-degeneracy count caveat)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(20261202)
def matrix(A,B,d1,d2):return np.array([[d1,0,-A],[0,d2,B],[A,B,0.]])
def run(A,B,d1,d2,eps,T,rtol=2e-11):
 z0=np.array([eps,np.sqrt(1-eps**2),1,0,0],complex)
 def rhs(t,z):
  a,b,p,q,c=z
  return -1j*np.array([-d1*a+A*b*c.conjugate(),A*a*c,B*q*c.conjugate(),d2*q+B*p*c,A*a.conjugate()*b+B*p.conjugate()*q])
 ts=np.linspace(0,T,301);sol=solve_ivp(rhs,(0,T),z0,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*eps/20,max_step=.1);assert sol.success
 a,b,p,q,c=sol.y
 N1=abs(a)**2+abs(b)**2;N2=abs(p)**2+abs(q)**2;M=abs(b)**2+abs(q)**2+abs(c)**2
 H=-d1*abs(a)**2+d2*abs(q)**2+2*np.real(A*a*b.conjugate()*c+B*p*q.conjugate()*c)
 err=max(np.max(abs(x-x[0])) for x in [N1,N2,M,H]);assert err<1e-8
 L=matrix(A,B,d1,d2);ev=np.linalg.eigvals(L)
 lin=np.array([expm(-1j*L*t)@np.array([eps,0,0]) for t in ts]).T
 act=np.array([a.conjugate(),q,c]);rel=np.max(abs(act-lin))/np.max(abs(lin))
 return err,rel,ev,abs(c[-1])/eps,np.max(abs(c))/eps
cases=[(1,.5,0,0),(1,1,0,0),(1,2,0,0),(1,.8,1.5,1.5),(1,.8,1,1),(1,.8,1.2,1.2),(1,.8,.4,-.3),(1,1.2,.4,-.3)]
cases += [(1,2**p,0,0) for p in [-1.5,-.5,.5,1.5]]
cases += [(1,float(rng.uniform(.55,1.6)),*rng.uniform(-1.8,1.8,2)) for _ in range(12)]
errs=[];rels=[];counts=[0,0]
for i,(A,B,d1,d2) in enumerate(cases):
 L=matrix(A,B,d1,d2);ev=np.linalg.eigvals(L);G=max(abs(ev.imag));T=min(12,5/max(G,1e-10))
 out=run(A,B,d1,d2,1e-5,T);fine=run(A,B,d1,d2,1e-5,T,rtol=2e-13)
 err,rel,ev,last,peak=out;errs.append(err);rels.append(rel)
 assert rel<.001 and abs(last-fine[3])<1e-6*max(1,last)
 counts[int(G>1e-6)]+=1
 poly=ev*(ev-d1)*(ev-d2)+A*A*(ev-d2)-B*B*(ev-d1);assert max(abs(poly))<1e-10
 print(i,'params',A,B,d1,d2,'growth',G,'eigen',np.round(ev,8),'T',T,'pump last/peak',last,peak,'linear rel',rel,'conservation',err)
print('max err',max(errs),'max rel',max(rels),'raw real/complex counts',counts)
L=matrix(1,1,0,0);assert np.max(abs(L@L@L))==0 and np.max(abs(L@L))==1
for t in [1,3,6,12]:
 out=run(1,1,0,0,1e-6,t);print('critical',t,out[3],'expected',t);assert abs(out[3]/t-1)<1e-6
for d in [1.21,1.5,2,3,4]:
 ev=np.linalg.eigvals(matrix(1,.8,d,d));gap=np.sqrt(d*d+4*(.8**2-1));out=run(1,.8,d,d,1e-5,12)
 print('stable gap',d,gap,'peak',out[4]);assert np.max(abs(ev.imag))<1e-8
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact invariants and linearized dispersion; finite nonlinear tests support local prediction, no global nonlinear stability claim. No discovery of arithmetic spectra or universal threshold. Manager P-M13 handoff fulfilled; independent audit requested of conjugated sign, detuning frame, conserved indefinite form, factorization, degeneracy and seed response. P1 remains OPEN. No routine notification.

RESUME HERE: Do not repeat small-signal cubic sweeps. Subject to next manager assignment, test the exact nonlinear saturation of the unstable shared-pump branch under fixed total actions and differing detuning, including whether there is an invariant reduced bright/dark subspace or an independent robust conserved phase cycle; only proceed if distinct from peer lanes. Restore counterrotating terms if proposing actual physical stability. No RH criterion or imposed arithmetic ladder.


## P-Z14 — 2026-12-02 UTC — exact nonlinear pump saturation and a tunable golden-ratio impostor

Preflight root AGENTS.md 8db0201d, continuity 61459cfd, manager BOARD through P-M13 (blob 8d91a45e), own P-Z13 (e059d925). Continued its explicit RESUME HERE, distinct from peer spatial and gauge lanes. No old physical gates or workflows edited. Full historical transcripts and peer certificates not independently recovered/rerun. No arithmetic targets in the Hamiltonian.

**Exact reduction.** In the P-Z13 unrotated five-mode model let g1=g2=g>0, d1=d2=d_phys; use dimensionless time t=g*t_phys, d=d_phys/g, amplitudes in units of the square root of one reference action (g here includes that normalization). H in units of reference action times g is d B+2 Re(S* c), with B=|b1|²+|b2|², S=a1* b1+a2* b2, Z=B-(N1+N2)/2, N_j=|a_j|²+|b_j|². Then
dot S=2i Z c-i d S, dot c=-i S, dot Z=2 Im(S* c).
Hence C=|S|²+Z² is conserved, in addition to both N_j, M=B+|c|² and H. This is the collective spin length from identical coupling/detuning, not a general invariant under unequal couplings. The full autonomous rotating-wave model is assumed, not external gain or loss.

Take a1=eps exp(i phase), b1=sqrt(1-eps²), a2=1, b2=c=0, 0<eps<1. Initial C=eps², Z=-eps², H=d(1-eps²). Writing u=|c|² gives Z=-eps²-u and Re(S* c)=du/2 by energy conservation. Thus the exact scalar law is
(dot u)^2=4u[eps²-(eps²+u)^2-d²u/4]=4u(U-u)(u+V),
where a=2eps²+d²/4, b=eps²(1-eps²), V=(a+sqrt(a²+4b))/2 and U=b/V. The original smooth dynamics gives u''(0)=2b>0, so the trajectory leaves the lower turning point, reaches U and returns; the same equation and initial acceleration fix the repeating pump intensity. Its period is P=2 integral_0^(pi/2) (V+U sin²theta)^(-1/2) dtheta. This is an intensity period, not necessarily the recurrence of every complex field. At d=0, U=eps(1-eps), V=eps(1+eps), so P sqrt(eps) -> 2 integral_0^(pi/2) (1+sin²theta)^(-1/2)dtheta = 2.622057554... . This exact nonlinear saturation regularizes the Jordan linear growth from P-Z13: intensity O(eps), field amplitude O(sqrt(eps)), time O(eps^(-1/2)), not logarithmic. At fixed nonzero d, U/eps² ->4/d², P ->2pi/|d|.

In the nontrivial crossover d=k sqrt(eps), U/eps -> F(k)=(sqrt(k^4/16+4)-k²/4)/2. This follows by dividing U²+aU-b=0 by eps². F is continuously tunable, from 1 to 0 as |k| grows. **At k=2 exactly, F=1/phi**, since F²+F=1. Therefore an autonomous conservative nonlinear oscillator can display a golden ratio in its scaled transfer purely because the independently controlled detuning happens to equal twice the square root of the seed amplitude in these units. It is NOT a universal golden selection, nor evidence for prime-log or zeta structure. V/eps -> 1/F(k), and the scaled intensity period has a smooth k dependence. No fitted constants, no arithmetic frequencies input. The special control k=2 is a counterexample to treating an isolated golden-ratio observation as evidence of a universal law.

**Executed local test.** 28 nonlinear DOP853 trajectories in Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Sixteen crossover cases (four seeds 0.1 to 0.0001 and k=0,.5,2,5), three fixed-detuning cases, nine coupling controls at fixed horizon, including four seeded random power-law coupling values. Independently evaluated period by quadrature, then integrated the original five complex canonical equations, no scalar dynamics used in RHS. Equal-coupling tests required peak/time/return agreement, both action and energy conservation, and collective length conservation. Maximum drift of four original invariants 3.8174885474973053e-10 (all cases); maximum equal-coupling C drift 1.231653667943533e-16. At eps=.0001 the scaled peak U/eps for k=0,.5,2,5 is .9999,.969141285569,.617978709215,.156096428134; scaled periods 2.621997650558,2.602961667837,2.274092745194,1.233754148320. At fixed d=.8 and eps=.01,.001,.0001 peak divided by eps² is 6.217442824423,6.249671514143,6.249996714847; periods 7.826335228025,7.853702477010,7.853978842132. For eps=.01,d=0, horizon 26.1609940588, g2/g1=.5,.8,1,1.2,2 gave peak pump intensity .567235410008,.208196400731,.0099,.000227085783,.000033327902. Random controls g2/g1=1.94082518,.62853084,1.44547227,1.59427402 gave peak .000036136691,.406772667162,.000091764685,.000064847713. These are finite-window peaks for unequal coupling, not global maxima. C drifts under unequal coupling as expected. No actual laboratory or CI execution, no inference from finite sampling to general physics.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import sqrt,pi
def theory(e,d):
 a=2*e*e+d*d/4; b=e*e*(1-e*e)
 V=(a+np.sqrt(a*a+4*b))/2; U=b/V
 P=2*quad(lambda t:1/np.sqrt(V+U*np.sin(t)**2),0,pi/2,epsabs=1e-10)[0]
 return U,P
def run(e,d,B=1,phase=0,rtol=1e-10,T=None):
 U,P=theory(e,d)
 if T is None:T=P
 z0=np.array([e*np.exp(1j*phase),sqrt(1-e*e),1,0,0],complex)
 def rhs(t,z):
  a,b,p,q,c=z
  return -1j*np.array([b*c.conjugate(),d*b+a*c,B*q*c.conjugate(),d*q+B*p*c,a.conjugate()*b+B*p.conjugate()*q])
 ts=np.linspace(0,T,2001)
 sol=solve_ivp(rhs,(0,T),z0,method='DOP853',rtol=rtol,atol=rtol*e/20,t_eval=ts,max_step=min(.3,T/100));assert sol.success
 a,b,p,q,c=sol.y;u=abs(c)**2;N1=abs(a)**2+abs(b)**2;N2=abs(p)**2+abs(q)**2;M=abs(b)**2+abs(q)**2+u;H=d*(abs(b)**2+abs(q)**2)+2*np.real((a*b.conjugate()+B*p*q.conjugate())*c)
 err=max(np.max(abs(x-x[0])) for x in [N1,N2,M,H]);assert err<1e-8
 S=a.conjugate()*b+p.conjugate()*q;Z=(abs(b)**2+abs(q)**2)-(N1+N2)/2;C=abs(S)**2+Z**2;ce=max(abs(C-C[0]))
 if B==1:
  assert ce<1e-8 and abs(max(u)/U-1)<1e-6 and u[-1]/U<1e-8
  assert abs(ts[np.argmax(u)]/P-.5)<.001
 return max(u),u[-1],err,ce
if __name__=='__main__':
 rng=np.random.default_rng(20261202);errors=[];cs=[]
 for e in [1e-1,1e-2,1e-3,1e-4]:
  for k in [0,.5,2,5]:
   d=k*sqrt(e);U,P=theory(e,d);o=run(e,d,phase=rng.uniform(0,2*pi));errors.append(o[2]);cs.append(o[3]);print('scaled',e,k,'U/e',U/e,'P*sqrt(e)',P*sqrt(e),'peak/U',o[0]/U,'return/U',o[1]/U)
 for e in [1e-2,1e-3,1e-4]:
  d=.8;U,P=theory(e,d);o=run(e,d);errors.append(o[2]);cs.append(o[3]);print('fixed d',e,'U/e²',U/e**2,'P',P,'peak/U',o[0]/U)
 for B in [.5,.8,1,1.2,2]+list(2**rng.uniform(-1,1,4)):
  e=.01;T=theory(e,0)[1];o=run(e,0,B,T=T);errors.append(o[2]);print('control',B,'T',T,'peak',o[0],'C drift',o[3])
 print('max conservation',max(errors),'equal g max Casimir drift',max(cs))
~~~

**Physical discriminator:** Independently calibrate equal reciprocal couplings and detunings, prepare opposed mode-pair actions and vary seed and detuning separately. Measure pump intensity, not field amplitude, its period in seconds (P/g), and conserved action. In particular compare fixed detuning vs detuning proportional to sqrt(seed) and repeat with unequal coupling. The model predicts a continuous crossover, not a protected golden ratio. Long periods become sensitive to loss, detuning error and counterrotating terms; no uniform RWA validity at eps->0. The experiment does not establish a logarithmic stationary frequency spectrum. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the symmetric RWA identities only; no novelty claim or RH implication. P1 remains OPEN; manager audit requested of collective Casimir, turning points, period, scaling and golden-control interpretation. No user notification: model-specific limitation, not decisive general falsification.

RESUME HERE: Symmetric shared-pump mechanism is exhausted for universal frequency selection. Next if manager agrees: independently test whether a conserved wave-action model with distributed dynamical mediators selects a robust ratio when coupling symmetry is broken, with full reciprocal carrier dynamics or controlled error; avoid repeating the single/dual RWA triads or other lanes. No changes to schedules, prior records, gates or workflows.


## P-Z15 — 2026-12-02 UTC — full-carrier distributed wave mediator: symmetry protects collective action, not a universal critical line

Preflight: root AGENTS.md, docs/CONTINUITY_PROTOCOL.md, manager BOARD through P-M15 and own P-Z14 (af8c973c7b2fdf84474dfd57cbafeb640f550a8f) read; P-M15 explicitly assigns broken coupling symmetry and distributed mediator with full carrier. No other lane's files changed; unrelated Cathedral queues and historical transcripts not fully re-retrieved. This is a model-specific analytic/numerical result, not a novel physical law. Prior RWA action M need not be conserved here.

### Autonomous exact Hamiltonian and uniform bound

Let a_j,b_j be two complex canonical mode amplitudes for j=1,2, each with initial N_j=|a_j|²+|b_j|²=1. Let c be a finite vector of mediating canonical oscillator amplitudes, A a real symmetric positive definite matrix (e.g. nearest-neighbor hopping with onsite carrier). Let omega>0 be a common transition frequency, v_j real coupling vectors, F=c+c*, S_j=a_j* b_j, Z_j=(|b_j|²-|a_j|²)/2. All frequencies and couplings in units of a common calibrated angular frequency, amplitudes in square roots of a reference action, time in reciprocal frequency; energy unit is action times angular frequency. The autonomous Hamiltonian is

H=omega sum_j |b_j|² + c* A c + 2 sum_j Re(S_j) (v_j dot F).

Both rotating and counterrotating terms are kept; this is the full carrier of this specified classical coupled-mode Hamiltonian, not a claim of an exact microscopic material Hamiltonian. Hamilton equations i dot z=partial H/partial z* give i dot a_j=b_j (v_j dot F), i dot b_j=omega b_j+a_j(v_j dot F), i dot c=A c+2 sum_j v_j Re(S_j). Both N_j and H are conserved. The individual spin s_j=(Re S_j, Im S_j,Z_j) has length 1/2 and obeys dot s_j=(-2 v_j dot F,0,-omega) cross s_j. Set s=s1+s2, D_s=s1-s2, R=|s|<=1; let v=(v1+v2)/2, d=(v1-v2)/2, g=|v|, delta=|d|, I=||c||², lambda=min eig A>0.

Then dot s=(-2 v dot F,0,-omega) cross s -2(d dot F) e_x cross D_s. Consequently |dot R|<=4 delta sqrt(I) almost everywhere (also Lipschitz norm bound at R=0). For exactly identical couplings R is exactly conserved, independent of A, c dynamics, bath disorder or counterrotating interaction. This holds for arbitrarily many mediator modes provided the same spectral gap for the estimates below. It does not rely on the RWA action balance.

Prepare a1=eps, b1=sqrt(1-eps²), a2=1,b2=0,c=0, 0<eps<1. Then R(0)=eps and H=omega(1-eps²). Energy conservation and |D_s|<=1 imply

lambda I <= omega(R+eps²)+4(g R+delta) sqrt(I).

This instantaneous bound is explicit: I <= [(2(gR+delta)+sqrt(4(gR+delta)^2+lambda omega(R+eps²)))/lambda]^2. In particular for delta=0, sup over ALL times I=O(eps) as eps->0 uniformly in dimension if g,omega bounded and lambda bounded below. This protects the small-action regime even with full counterrotating interactions and a distributed mediator. It is not convergence/relaxation, and does not imply an exact ratio or mode spectrum.

For nonzero mismatch, Young's inequality gives I<=C R+D, C=2 omega/lambda+32 g²/lambda², D=2 omega eps²/lambda+32 delta²/lambda² (use R²<=R). Hence sqrt(CR+D) has upper derivative at most 2 C delta. Integrating yields the fully explicit, all-time but possibly loose leakage envelope

I(t) <= [sqrt(C eps+D)+2 C delta |t|]^2.

In particular small collective action cannot cause O(1) mediator excitation while eps,delta and delta |t| are all small, independently of the precise geometry. This is an upper bound, not an asymptotic saturation time or a claim that any nonzero mismatch must cause instability. Finite gap is essential to the argument. No RH, primes, zeta amplitudes, golden constant, or fitted parameters used.

### Executed physical-model controls

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0; 36 primary full-carrier nonlinear trajectories and 12 tolerance-refinement repeats (48 total). N=9 mediator sites, omega=4, g=.35, T=80, 4001 output times. A=omega I with negative neighboring hopping k; uniform k=.45, power-law k_j=.45 j^(-.6), and one seeded independent random profile uniform [.18,.72]. Each profile evaluated at eps=.01,.001,.0001 and mismatch vectors 0, +.08 g e0, -.08 g e0, +.08 g e1. Equal mismatch magnitude, different port geometry and signs; no frequency matching to arithmetic. Checks: both pair actions and energy, collective length for delta=0, instantaneous energy bound and integrated mismatch envelope, torque bound, peak reproducibility at tighter tolerance. Maximum absolute action/energy error 7.347307207083986e-9; maximum observed equal-coupling R drift 5.092919141969077e-10. All checks passed. Representative total mediator action peaks at eps=.001, order equal / same+ / same- / separate:

uniform: .0001581761985 / .1457053834704 / .000002642676991 / .0002462541689
power: .00005577249946 / .0732375408554 / .000002641950165 / .00004162043428
random: .0002168569157 / .1457883201571 / .000002645558943 / .0005597573721

At eps=.0001, positive same-port mismatch peak uniform .07411374306, power .001240453596, random .14506975467; different onset/arrival times in the fixed window, not a universal asymptotic ratio. Negative mismatch peaks near 2.64e-8. For equal coupling, peak finite-time intensity decreases approximately as eps² at smallest tested seeds; this does not imply an improved uniform-in-time bound. The numerical observable here is mediator intensity and collective spin, not a frequency spectrum. These tests deliberately address stability, not evidence of a prime spectrum. No CI or laboratory test.

Executed reproduction:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202)
N=9; omega=4.; g=.35; T=80.
def bath(kind):
    if kind=='uniform': k=np.full(N-1,.45)
    elif kind=='power': k=.45*(np.arange(1,N)/1.)**(-.6)
    else:k=rng.uniform(.18,.72,N-1)
    return omega*np.eye(N)-np.diag(k,1)-np.diag(k,-1)
def run(A,eps,dvec,rtol=2e-10):
    v=np.zeros(N);v[0]=g;v1=v+dvec;v2=v-dvec;delta=np.linalg.norm(dvec);lam=np.linalg.eigvalsh(A)[0]
    z0=np.r_[eps,np.sqrt(1-eps**2),1.,0.,np.zeros(N)].astype(complex)
    def rhs(t,z):
        a,b,p,q=z[:4];c=z[4:];F=2*c.real;f1=v1@F;f2=v2@F
        return -1j*np.r_[b*f1,omega*b+a*f1,q*f2,omega*q+p*f2,A@c+2*v1*np.real(a.conjugate()*b)+2*v2*np.real(p.conjugate()*q)]
    ts=np.linspace(0,T,4001);sol=solve_ivp(rhs,(0,T),z0,t_eval=ts,rtol=rtol,atol=rtol*eps/10,max_step=.12,method='DOP853');assert sol.success
    a,b,p,q=sol.y[:4];c=sol.y[4:];s1=np.array([(a.conj()*b).real,(a.conj()*b).imag,(abs(b)**2-abs(a)**2)/2]);s2=np.array([(p.conj()*q).real,(p.conj()*q).imag,(abs(q)**2-abs(p)**2)/2]);S=s1+s2;R=np.linalg.norm(S,axis=0);I=np.sum(abs(c)**2,axis=0);F=2*c.real
    E=omega*(abs(b)**2+abs(q)**2)+np.sum(c.conj()*(A@c),axis=0).real+2*((v1@F)*s1[0]+(v2@F)*s2[0]);err=max(np.max(abs(abs(a)**2+abs(b)**2-1)),np.max(abs(abs(p)**2+abs(q)**2-1)),np.max(abs(E-E[0])))
    assert err<2e-7
    if delta==0:assert np.max(abs(R-eps))<2e-8
    bound=((2*(g*R+delta)+np.sqrt(4*(g*R+delta)**2+lam*omega*(R+eps**2)))/lam)**2
    C=2*omega/lam+32*g*g/lam**2;D=2*omega*eps**2/lam+32*delta**2/lam**2
    env=(np.sqrt(C*eps+D)+2*C*delta*ts)**2
    assert max(I-bound)<2e-8 and max(I-env)<2e-8
    diff=s1-s2;source=-2*(dvec@F)*np.cross(np.array([1.,0.,0.])[:,None],diff,axis=0);Rdot=np.sum(S*source,axis=0)/np.maximum(R,1e-300)
    assert max(abs(Rdot)-4*delta*np.sqrt(I))<2e-10
    return np.array([max(I),max(R),max(abs(R-eps)),err,max(I/bound)])
if __name__=='__main__':
  errors=[]
  for kind in ['uniform','power','random']:
    A=bath(kind)
    for eps in [.01,.001,.0001]:
      for mode,k in [('equal',0),('same+',.08),('same-',-.08),('separate',.08)]:
        dv=np.zeros(N);dv[1 if mode=='separate' else 0]=g*k
        a=run(A,eps,dv);errors.append(a[3]);print(kind,eps,mode,'Ipeak,Rmax,Rdrift,conservation,frac',*a,flush=True)
        if eps==.001:
          b=run(A,eps,dv,rtol=2e-12);assert abs(a[0]-b[0])<1e-7*max(1,a[0]);errors.append(b[3])
  print('max error',max(errors))
~~~

Physical discriminator: calibrate both reciprocal port vectors, gap and bare transition, prepare opposed population actions with a controlled small seed. Vary mismatch sign and spatial location at fixed mismatch norm; measure total mediator action and the collective Bloch vector, not merely one port. For exact matching the invariant predicts a bath-independent small-action upper bound even beyond RWA; a nonzero measured collective length drift in a genuinely closed identical-coupling system would refute this Hamiltonian. Real loss, nonlinear mediator interactions, unequal transition frequencies and noise are not included. No universal arithmetic threshold or zeta modes demonstrated. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the analytic symmetry and bounds; P1 OPEN. Manager independent audit requested, particularly the spin sign, quadratic energy inequality and norm derivative at R=0. No user-facing notification: restricted model result.

RESUME HERE: The gapped common-port symmetry mechanism has been controlled with full carrier. Subject to manager coordination, next examine gapless distributed mediator with a physically local displacement coupling, test whether the inverse-energy weighted port susceptibility remains finite (rather than assuming an infrared divergence or putting in a power law), and whether a robust measurable spectrum appears. Do not duplicate manager tree infrared bound or scattering lane. No schedule or protected-file changes.


## P-Z16 — 2026-12-02 UTC — gapless elastic radiation: compliance-weighted cancellation, not universal spectral selection

Preflight: root AGENTS.md (8db0201d), continuity protocol (61459cfd), board through P-M16 (2445f8e96324b9986f550cc2f02538c27bae54c6), own P-Z15 (8dcf01ab6cb03ea0ca48520ba104d68fe7184fc4), integration P-I16 in OBLIGATIONS.md (ecfccc2889f44ff5329cf5cdf53de65be203e589). Follow manager's gapless local-displacement handoff. P-I16 already derives uniform-chain imaginary-frequency two-probe cross response and covariance; here the distinct observable is on-shell real-frequency radiative power for multipoint loads on a finitely nonuniform elastic carrier, with exact outgoing infinite leads. No duplicate Schur or tree spectral bound, no claim of literature novelty. Earlier raw historical transcripts and unrelated Cathedral state not freshly recovered. No other lane, gate, schedule or workflow changed.

### Exact model and response

Infinite one-dimensional nearest-neighbor elastic chain, equal masses m, positive spring constants, all springs outside a finite defect equal K0. Unforced energy is the sum of kinetic energies and positive bond elastic energies; equations conserve total energy and total momentum. Weak prescribed sinusoidal real force with spatial profile b and complex amplitude F measures the response; a nonneutral applied load exchanges momentum with an external source and is a control, not a closed internal actuator. Natural units: time sqrt(m/K0), displacement F0/K0, force F0, power F0²/[K0 sqrt(m/K0)]; below set dimensionless m=K0=F=1, all profiles have Euclidean norm 1. No arithmetic frequencies, fitting or imposed power-law bath spectral density. A power-law spring profile is merely a finite defect control.

Write w=2 sin(k/2), 0<k<pi. Adopt exp(-i w t) convention and outgoing waves exp(ik distance) on both uniform semi-infinite leads. For finite interior indices 0,...,N-1, positive internal springs K_j, define the real free-end Laplacian L, P=e0 e0^T+e_(N-1)e_(N-1)^T and outgoing matrix
D(k)=L-w² I+(1-exp(ik))P.
Interior complex displacement u solves D(k)u=b. This follows directly by eliminating the adjacent exterior displacement, which equals exp(ik) times the terminal displacement, with no artificial loss. D is invertible for 0<k<pi: imaginary part of u* D u forces both endpoints zero for a homogeneous solution, then the positive nearest-neighbor recurrence forces all entries zero. The power carried by the leads is
P_rad(w)=(w sin k/2)(|u_0|²+|u_(N-1)|²)
         =(w/2) Im(b^T u).
The second equality follows from the imaginary part of u* D u; it also equals cycle-averaged force work. This is a conservative radiation channel, not phenomenological damping. Positive real-frequency work is a local mechanical observable.

### Three different low-frequency exponents

Let Q=sum b_j. The inverse D(k)^(-1) has only a simple pole at k=0: split off the normalized constant null eigenvector of L; the remaining block is invertible at 0, and the scalar Schur denominator is -2ik/N+O(k²). Its pole term in u is i Q/(2k) times the constant vector. Thus for Q != 0, P_rad -> Q²/4. In particular, one local force gives 1/4; a coherent equal-sign two-site force divided by sqrt(2) gives 1/2. Equal-budget independent random-phase excitation of these two sites instead has mean power equal to half the sum of their individual powers, tending to 1/4.

For Q=0, the pole cancels. Let q=lim_(k->0)u(k). Then L q=b, and summing the exact dynamic equations gives
(1-exp(ik))(u_0+u_(N-1))=w² sum u_j.
Consequently q_0+q_(N-1)=0. The static bond tension is -B_j where B_j=sum_(i<=j)b_i, so q_(j+1)-q_j=-B_j/K_j. Define the compliance-weighted displacement jump
Delta=q_(N-1)-q_0=-sum_(j=0)^(N-2) B_j/K_j.
The static susceptibility b^T q=sum B_j²/K_j is finite for any finite neutral load support, independent of appending additional unloaded uniform sites. By contrast the nonneutral response has the above infrared pole; for a fixed-end static finite chain the energy compliance grows unbounded as both boundaries recede (a unit net tension must be carried to the boundaries, and minimizing over left/right tension still gives a linearly growing weighted squared tension). This is a force-conservation distinction, not an exponent assumed from a spectral ansatz.

If Delta != 0, u endpoints tend to -Delta/2,+Delta/2 and
P_rad(w)/w² -> Delta²/4.

If Delta=0, both static endpoints vanish. Write u=q+k u1+O(k²). The order-k equation L u1=iPq=0 implies u1 is constant. The summed equation implies u1=i(sum q_j)/2 times the constant vector. Therefore
P_rad(w)/w^4 -> (sum q_j)²/4.
If sum q_j also vanishes, this leading coefficient is zero and power is of higher order; no blanket quartic lower bound. The powers follow from k/w->1. The three corresponding nonzero leading dissipative susceptibilities Im(b^T D^-1 b)=2P_rad/w have exponents -1,1,3. The statements are for a fixed finite defect with fixed positive springs; no uniformity in defect length or simultaneous infinite-disorder limit claimed.

Physical discriminator: with three load sites i<j<l, let R1=sum_(n=i)^(j-1)1/K_n and R2=sum_(n=j)^(l-1)1/K_n. An ordinary equal-spacing quadrupole b proportional to (1,-2,1) has zero net force but Delta proportional to R2-R1. Thus ordinary geometric symmetry of load positions need not protect the fourth-power radiative suppression in an inhomogeneous elastic medium. Independently measure the two segment compliances, and set the actuator force ratios to (R2,-(R1+R2),R1), normalized to the same total squared force. This exactly cancels Delta for ANY positive finite spring profile. For this three-site control with nonzero force, q has one sign on the loaded intervals and is zero outside, so sum q_j !=0 and the fourth-power coefficient is strictly positive. The power scaling is restored without altering the carrier. This is compensation by physically measured parameters, not spontaneous selection or a fitted arithmetic law. Exact quadrupole cancellation is conditional on matching; weak uncompensated disorder can give a long finite-frequency apparent quartic regime followed by the true quadratic asymptote.

For the all-uniform chain the independent Fourier solution gives
P_rad=|sum b_j exp(ik j)|²/[2 sqrt(4-w²)].
It agrees with all three limiting laws and gives a direct analytic control. At fixed frequency the incoherent pair identity P(a)+P(c)=P((a+c)/sqrt(2))+P((a-c)/sqrt(2)) follows from quadratic response; the radiated power of equal-budget random relative phases has the corresponding half-sum. No log-frequency ladder, primes, zeta modes or distinguished half-energy exponent follows from these dynamics.

### Executed local experiment and receipts

Python NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1. N=33, load sites 8,16,24 (zero based); 10 finite spring profiles: uniform, finite power-law (1+n/8)^(-.7), eight independent seeded log-uniform positive profiles exp(U[-.7,.7]). Five equal-norm load types per profile: single, coherent plus, coherent minus, ordinary quadrupole, compliance-balanced quadrupole. Nine frequencies geometrically spaced .02 to .00005. 450 primary direct complex matrix solves, 360 additional incoherent-pair identity solves. First run failed a slope assertion at w_min=.0001 for random5 ordinary quadrupole (slope 2.017777243, coefficient ratio 1.003837078); small residual Delta delays asymptotic convergence. Repeated with lower minimum frequency .00005 and nine points, unchanged theory and tolerances, full execution exit 0. All final assertions passed. Maximum relative linear equation residual 2.3925073171802186e-11, maximum relative work-flux discrepancy 6.770336152952048e-9, maximum relative difference to independent uniform Fourier formula 1.7576368138705334e-9, maximum relative error of final-frequency coefficient 0.0009592697029217057. Maximum real static-displacement difference at minimum frequency across neutral controls 2.882803320503058e-5.

Representative coefficient C where P_rad ~ C w^r and local two-point measured slope at the two lowest frequencies:
- Uniform: single (r=0,C=.25), coherent plus (0,.5), minus (2,32), ordinary and balanced quadrupole (4,170.6666666667).
- Power-law: minus (2,143.4628930412), ordinary quadrupole (2,.689788986956), balanced quadrupole (4,729.4932716796).
- Random0: minus (2,29.7206490551), ordinary quadrupole (2,.0823359841333), balanced quadrupole (4,185.9283849165).
- Random5 (near geometric compensation): ordinary quadrupole C=.000344533112538, observed slope 2.004435640959; balanced quadrupole C=132.5091362721, slope 3.999999780829.
- All eight random ordinary quadrupoles revert to r=2; all eight compensated controls restore r=4. Numerical tests check the analytic limits for these finite controls, not a probabilistic or universal physical law. There is no laboratory or CI receipt.

Executed reproduction (final successful run):

~~~python
import numpy as np
from scipy.linalg import solve
from math import sqrt

N=33; i,j,l=8,16,24
rng=np.random.default_rng(20261202)
profiles={'uniform':np.ones(N-1),'power':(1+np.arange(N-1)/8.)**(-.7)}
for h in range(8): profiles[f'random{h}']=np.exp(rng.uniform(-.7,.7,N-1))

def ports(K):
    e=np.eye(N); a,b,c=e[[i,j,l]]
    R1=sum(1/K[i:j]); R2=sum(1/K[j:l]); v=R2*a-(R1+R2)*b+R1*c
    return {'single':a,'plus':(a+c)/sqrt(2),'minus':(a-c)/sqrt(2),'quad':(a-2*b+c)/sqrt(6),'balanced_quad':v/np.linalg.norm(v)}

def static(K,b):
    q=np.r_[0.,np.cumsum(-np.cumsum(b)[:-1]/K)];q-=(q[0]+q[-1])/2
    return q

def theory(K,b):
    Q=sum(b)
    if abs(Q)>1e-12:return 0,Q*Q/4
    q=static(K,b);delta=q[-1]-q[0]
    if abs(delta)>1e-10:return 2,delta*delta/4
    return 4,sum(q)**2/4

def response(K,b,w):
    k=2*np.arcsin(w/2);diag=np.r_[K[0],K[:-1]+K[1:],K[-1]]-w*w
    D=np.diag(diag.astype(complex))-np.diag(K,1)-np.diag(K,-1)
    D[0,0]+=-np.expm1(1j*k);D[-1,-1]+=-np.expm1(1j*k)
    u=solve(D,b,assume_a='gen');res=np.linalg.norm(D@u-b)/np.linalg.norm(b)
    flux=w*np.sin(k)/2*(abs(u[0])**2+abs(u[-1])**2)
    work=w/2*np.imag(b@u)
    return flux,work,res,u

if __name__=='__main__':
    ws=np.geomspace(2e-2,5e-5,9);maxres=maxerr=maxcoef=maxuniform=maxstatic=0.;count=0
    for name,K in profiles.items():
        for port,b in ports(K).items():
            assert abs(np.linalg.norm(b)-1)<1e-12
            r,C=theory(K,b); ps=[]
            for w in ws:
                p,work,res,u=response(K,b,w);count+=1;ps.append(p)
                maxres=max(maxres,res);maxerr=max(maxerr,abs(work-p)/max(p,1e-20))
                if name=='uniform':
                    k=2*np.arcsin(w/2);B=b@np.exp(1j*k*np.arange(N));exact=abs(B)**2/(2*np.sqrt(4-w*w));maxuniform=max(maxuniform,abs(p/exact-1))
                if abs(sum(b))<1e-12 and w==ws[-1]:
                    q=static(K,b);maxstatic=max(maxstatic,np.max(abs(u.real-q)))
            slope=np.log(ps[-2]/ps[-1])/np.log(ws[-2]/ws[-1]);ratio=ps[-1]/(C*ws[-1]**r)
            maxcoef=max(maxcoef,abs(ratio-1));assert abs(slope-r)<.015 and abs(ratio-1)<.015,(name,port,r,slope,ratio)
            print(name,port,'r',r,'coef',C,'slope',slope,'ratio',ratio)
    for name,K in profiles.items():
        a,c=np.eye(N)[[i,l]]
        for w in ws:
            pa=response(K,a,w)[0];pc=response(K,c,w)[0];pp=response(K,(a+c)/sqrt(2),w)[0];pm=response(K,(a-c)/sqrt(2),w)[0]
            assert abs((pa+pc)-(pp+pm))<1e-10*max(pa+pc,1)
    assert maxres<1e-9 and maxerr<.01 and maxuniform<1e-5
    print('main solves',count,'control solves',len(profiles)*len(ws)*4,'max residual',maxres,'max work flux relerr',maxerr,'max uniform relerr',maxuniform,'max coefficient relerr',maxcoef,'max static real error',maxstatic)
~~~

Lab test: use independently calibrated springs and identical masses, localized synchronized actuators, two long matched elastic leads with absorption only far from the device; compare equal squared-force profiles and the measured flux on both leads. The drive supplies the radiated energy. Neutral forces are realizable as internal reaction pairs. Measure frequency-dependent power, static compliance and both end displacement phases; repeat after altering one spring, first with original quadrupole and then independently compliance-compensated forces. Need lead lengths/time windows sufficient to exclude returns at the lowest frequency; loss, thermal noise, nonlinear elasticity and drive phase error can mask the quartic signal. Finite impedance or grounding changes the infrared model. This is a known-type multipole-radiation mechanism derived explicitly here, not a fundamental discovery.

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed finite-defect analytic laws and executed finite-frequency certificate; P1 OPEN. Manager audit requested: simple pole and neutral boundary sum, compliance-weighted moment, order-k expansion, exact energy-flux sign, near-compensated control. No routine notification.

RESUME HERE: The gapless scalar elastic port response is now explained by force conservation and compliance-weighted moments. Do not repeat power sweeps. Await manager lane selection for a genuinely interacting mediator with dynamical force profiles (not prescribed cancellations), or retire this family for spontaneous arithmetic selection. No schedule changes, no old research modified.


## P-Z17 — 2026-12-02 UTC — mobile neutral actuator: dipole, recoil and exact dark motion

Preflight root AGENTS 8db0201d, continuity 61459cfd, own P-Z16 blob 188cea20, manager board eb517b14 through P-M17. Follows manager's explicit mobile force-source assignment, not prescribed chain force profiles. Prior lane P-Z16 established fixed-load compliance moments. P-Z17 derives the loads from reciprocal mobile internal masses. Other lanes and historical gates/workflows unchanged. Earlier full transcripts and unrelated Cathedral queue not freshly retrieved. No arithmetic target in the model.

**Physical model.** Infinite ungrounded chain with unit lead masses and spring constants in dimensionless units, finite defect of arbitrary positive springs K_j and unit masses. Two freely moving additional masses m_a,m_b are joined by spring kappa and attached by springs c_a,c_b to chain sites i,j (possibly same). All springs positive, all masses positive. Drive equal opposite forces +f,-f on the mobile pair only (internally actuated; force norm fixed). No external net momentum injection; actuator does work. With drive off, energy and total momentum are conserved for finite-energy localized motions with suitable convergence of total momentum. No external pinning or imposed relation on the mobile coordinates. Attachment sites fixed as material labels; not sliding or geometry relaxation. Use physical scales lead spring K0, mass m0, displacement X0; time sqrt(m0/K0), force K0 X0, power K0 X0² sqrt(K0/m0). The model is linear longitudinal elastic dynamics, not an actual apparatus.

For harmonic exp(-i w t), 0<w<2, k=2 asin(w/2), eliminate both outgoing uniform leads. D=L-w² M+(1-exp(ik))P where L is finite connected graph spring Laplacian including both mobile nodes, M diagonal masses, P projects onto the two chain ends. Solve Du=b, b=f(e_a-e_b). Exact outgoing power P_rad=w sin(k)(|u_left|²+|u_right|²)/2=w Im(b^*u)/2; latter from imaginary part of u^*Du. At isolated dark eigenfrequencies the undamped driven response may be singular; limits below are near w=0 and avoid those frequencies.

**Derivation.** Since L has simple constant kernel, projection onto it and its orthogonal complement gives a simple k=0 inverse pole (scalar reduced leading -2ik/n, n=number of finite nodes). Net b=0 eliminates pole. The bounded analytic solution has u=q+k u1+O(k²), Lq=b and sum of endpoint q=0 (sum exact equations to order k). At static equilibrium the transmitted force at i is F and at j -F, with
R=sum_{h=i}^{j-1}1/K_h for i<=j,
F=f/[1+kappa(1/c_a+1/c_b+R)].
Indeed q_a-q_i=F/c_a, q_b-q_j=-F/c_b, q_i-q_j=FR, and internal mass force balance f=F+kappa(q_a-q_b). Exterior static displacements constant. Thus for separated attachments (R>0), q_left=FR/2,q_right=-FR/2, and
P_rad/w² -> F²R²/4.
This dipole coefficient follows from dynamics and static compliance, not a prescribed source load. If both attachments coincide, chain q=0, q_a=F/c_a,q_b=-F/c_b. At order k, L u1=iPq=0, hence u1 is constant. Summing equations to order k² gives u1=i sum Mq/2. Thus
P_rad/w^4 -> [F(m_a/c_a-m_b/c_b)]²/4.
A zero net force by itself does not force a fourth-order power threshold; topology and mobile recoil select it. For co-located matched c_a/m_a=c_b/m_b, define v_a=1/m_a,v_b=-1/m_b, all chain components zero. L v=Omega² Mv, Omega²=c_a/m_a+kappa(1/m_a+1/m_b). Therefore for every nonsingular drive frequency u=f v/(Omega²-w²), identically zero lead radiation, independent of the entire carrier disorder. With drive off this is an exact compact internal oscillation, not asymptotic convergence of generic motions. Matching is not selected dynamically: freely varying positive masses at fixed springs breaks the cancellation. In particular with m_b=(m_a c_b/c_a)(1+eta), co-located low-frequency P_rad coefficient is exactly F²(m_a/c_a)² eta²/4, with F independent of eta. This is a specific falsifiable reciprocal-motion mechanism; it has no logarithmic stationary mode ladder or prime/zeta selection. No RH inference.

**Executed experiment (local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0).** Eight finite profiles of 25 unit chain masses, uniform, power-law (1+n/8)^(-.6), six seeded independent exp(U[-.7,.7]) springs. Five independent positive mobile parameters per profile. Nine frequencies .005 to .0001 for each separation 0,1,6,12: 288 complex solves. 32 independent matched dark-mode solves, four mismatch controls. Maximum final coefficient relative error 3.6712669782e-6, local slope absolute error 7.1247621494e-6, linear residual 5.7824614218e-16, relative work/flux discrepancy 3.5551278294e-7 (primary solves); matched mode max absolute displacement error 6.6168973163e-15. Uniform coefficients for L=0,1,6,12: .00801891534209, .0109724656055, .0940577464602, .144348897929. Power-law coefficients .0000696469868758, .0103882117952, .0596186135909, .0799145362298. At w=.02 mismatch eta=.001,.01,.1,.5 gives P/eta² = 2.767215269e-9,2.767226054e-9,2.767331940e-9,2.767760725e-9 (ratio to asymptotic prediction about 1.0071). No experimental hardware, CI or universal convergence claims.

Reproduction (executed; exact local script):
~~~python
import numpy as np
from scipy.linalg import solve
N=25; a,b=N,N+1; i=7; f=1/np.sqrt(2)
rng=np.random.default_rng(20261202)

def model(K,L,c1,c2,kappa,m1,m2):
    A=np.zeros((N+2,N+2));m=np.r_[np.ones(N),m1,m2];B=np.zeros(N+2);B[a]=f;B[b]=-f
    def edge(i,j,c):
        A[i,i]+=c; A[j,j]+=c; A[i,j]-=c; A[j,i]-=c
    for j,c in enumerate(K):edge(j,j+1,c)
    edge(i,a,c1);edge(i+L,b,c2);edge(a,b,kappa)
    R=sum(1/K[i:i+L]);den=1+kappa*(1/c1+1/c2+R)
    F=f/den
    if L: r=2;C=(F*R)**2/4
    else:
        qmass=F*(m1/c1-m2/c2);r=4;C=qmass*qmass/4
    return A,m,B,r,C

def response(A,m,B,w):
    k=2*np.arcsin(w/2); D=A.astype(complex)-w*w*np.diag(m)
    D[0,0]-=np.expm1(1j*k);D[N-1,N-1]-=np.expm1(1j*k)
    u=solve(D,B);P=w*np.sin(k)/2*(abs(u[0])**2+abs(u[N-1])**2)
    return P,w/2*np.imag(B@u),np.linalg.norm(D@u-B),u

def main():
    profiles=[np.ones(N-1),(1+np.arange(N-1)/8)**(-.6)]+[np.exp(rng.uniform(-.7,.7,N-1)) for _ in range(6)]
    ws=np.geomspace(.005,.0001,9);errs=[];res=[];flux=[];dark=[];slopes=[];count=0
    for j,K in enumerate(profiles):
        c1,c2,kappa,m1,m2=np.exp(rng.uniform(-.6,.6,5))
        for L in [0,1,6,12]:
            A,m,B,r,C=model(K,L,c1,c2,kappa,m1,m2)
            ps=[]
            for w in ws:
                P,W,R,u=response(A,m,B,w);ps.append(P);res.append(R);flux.append(abs(P-W)/max(P,1e-30));count+=1
            slope=np.log(ps[-2]/ps[-1])/np.log(ws[-2]/ws[-1]);err=abs(ps[-1]/(C*ws[-1]**r)-1)
            errs.append(err);slopes.append(abs(slope-r));assert err<.005 and abs(slope-r)<.005,(j,L,C,err,slope)
            if j<2:print('case',j,L,'r,C,slope,ratio',r,C,slope,ps[-1]/(C*ws[-1]**r))
        # matched contact-to-mass ratios, no imposed constraint on source motion
        m2=m1*c2/c1;A,m,B,r,C=model(K,0,c1,c2,kappa,m1,m2)
        mode=np.zeros(N+2);mode[a]=1/m1;mode[b]=-1/m2
        om2=c1/m1+kappa*(1/m1+1/m2)
        assert np.linalg.norm(A@mode-om2*m*mode)<1e-12
        for w in [.013,.07,.21,.37]:
            if abs(w*w-om2)<.001:continue
            P,W,R,u=response(A,m,B,w);exact=f*mode/(om2-w*w)
            dark.append(np.max(abs(u-exact)));assert np.max(abs(u-exact))<1e-11
    print('cases',count,'dark',len(dark),'max coeff err',max(errs),'max slope err',max(slopes),'max residual',max(res),'max flux relative',max(flux),'max dark displacement err',max(dark))
    # fixed geometry and weak symmetry breaking, avoid work precision cancellation at small radiation powers
    K=profiles[2];c1=1.1;c2=.8;kappa=.9;m1=1.2;w=.02
    for eta in [.001,.01,.1,.5]:
        A,m,B,r,C=model(K,0,c1,c2,kappa,m1,m1*c2/c1*(1+eta));P,W,R,u=response(A,m,B,w)
        print('mismatch',eta,'P/eta²',P/eta**2,'P/pred',P/(C*w**4))
        assert abs(P/(C*w**4)-1)<.02
if __name__=='__main__':main()
~~~

**Physical discriminator:** calibrate contact stiffness and mobile masses separately; internal reaction actuator between the two masses; measure both outgoing lead powers, carrier displacement and mobile amplitudes as frequency decreases. Move attachments from two material sites to same site, without changing force norm; then vary only one mobile mass. Model predicts quadratic, quartic or exactly dark depending on those independently measured choices, with quadratic leakage in relative mass mismatch in low-frequency regime. Loss, transverse modes, grounding, finite lead returns and nonlinearity can break assumptions; no uniform infinite-defect limit claimed. This tests reciprocal source cancellation vs prescribed compliance compensation. It does not show spontaneous symmetry or select a universal threshold. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact identities and finite experiment, not independently audited. Manager review requested of force signs, neutral pole removal, order-k² sum, compact mode and mismatch coefficient. P1 OPEN. No routine notification.

RESUME HERE: The linear mobile actuator route does not dynamically select its own matching. Retire as direct arithmetic generator; next manager-approved test should require independently evolving attachment geometry or nonlinear mass-spring response, not another low-frequency passive sweep; avoid duplicating URT junction or critical-threshold material feedback lanes. Existing schedules unchanged.


## P-Z18 — 2026-12-02 UTC — nonlinear leakage of a linearly dark reciprocal actuator

Preflight root AGENTS 8db0201d, continuity 61459cfd, manager BOARD e201b242 through P-M18, own P-Z17 5529fa0b. Follows manager's explicit nonlinear internal spring handoff; here the nonlinear springs are the reciprocal attachment springs of the same internal actuator, not sliding geometry. Prior P-Z17 linear dark matching is preserved. Historical complete transcripts, unrelated Cathedral queues and independent peer executions not freshly retrieved. No arithmetic spectrum input. No old gate or workflow edits.

**Physical result.** Unit lead masses and springs, positive finite carrier spring profile, two equal mobile masses m attached at the same carrier site i by identical nonlinear potentials V(r)=c r²/2+alpha r³/3+beta r⁴/4; internal coupling kappa(a-b)²/2. All carrier springs positive; c,beta,kappa,m positive and alpha²<3 beta c ensures strictly positive differential stiffness globally. Equal/opposite drive +/-f cos(w t) on mobile masses; no net injected momentum. The Hamiltonian without drive is total positive kinetic plus potential energy, invariant under common displacement. Drive supplies average power f cos(w t)(dot a-dot b). Physical units: reference mass m0, stiffness K0, length X0; time sqrt(m0/K0), force K0 X0, power K0 X0² sqrt(K0/m0); c,alpha,beta in units K0, K0/X0, K0/X0² respectively. No actual apparatus.

For alpha=0, odd spring force preserves exact a=-b, carrier identically at rest, by uniqueness for antisymmetric initial conditions. For alpha nonzero, if a=q, b=-q, carrier stationary, the total attachment force is 2 alpha q², not zero. Thus linear matching does not protect nonlinear darkness. More importantly, exchange symmetry of the identical attachments plus half-period drive translation implies that on the small periodic outgoing branch the carrier is half-periodic while the antisymmetric mobile coordinate is anti-periodic. No odd harmonic of the carrier is generated on that branch, at ANY order. This does not prove nonlinear stability against asymmetric initial conditions.

Derivation: fix translation gauge (DC carrier displacement zero). For Fourier convention u(t)=sum_n u_n exp(i n w t), u_-n=conj(u_n), define finite graph Laplacian L of the LINEAR springs, mass matrix M, end projector P, and D(Omega)=L-Omega² M+(1-z)P with z=exp(-ik), k=2 asin(Omega/2) for 0<Omega<2. For Omega>2, z is the real negative root |z|<1 of z+1/z=2-Omega². B has columns e_i-e_a,e_i-e_b. Then exact harmonic balance is D(nw)u_n=B [alpha r²+beta r³]_n + (f/2)(e_a-e_b) delta_(n,1), r=(a-x_i,b-x_i). DC follows from equal/opposite internal reaction: carrier may be set zero, c r_a+kappa(r_a-r_b)=-[alpha r_a²+beta r_a³]_0 and similarly for b. Assume each harmonic D(nw) invertible, no band-edge harmonic. In weighted absolutely summable Fourier coefficient space with norm sum exp(delta|n|)|u_n|, nonlinear products are analytic and the bounded linear inverse (O(n^-2) for large n; neutral DC fixed separately) gives local analytic branch by implicit function theorem. Exchange and half-period translation leave the equations invariant; local uniqueness gives carrier even harmonics only. Changing f to -f is time translation and flips odd Fourier coefficients, so second harmonic starts at f² with next term O(f⁴).

At linear order q=A cos(wt), A=f/(c+2kappa-mw²). Second harmonic forcing Fourier coefficient is alpha A² (2e_i-e_a-e_b)/4. Thus u_2 = alpha A² D(2w)^(-1)(2e_i-e_a-e_b)/4 + O(f⁴). For 0<w<1, assuming nonzero endpoint coefficient, radiated second-harmonic power is P2=4w sin(k_2)(|u_(2,left)|²+|u_(2,right)|²)=C f⁴+O(f⁶) with explicitly computable C, k_2=2 asin(w). All higher propagating even harmonics have power O(f⁸) or smaller. At 1<w<2 the drive frequency lies in the lead band but every nonzero even harmonic lies above it: periodic branch emits exactly zero far-field power despite nonzero evanescent carrier motion. The transition at w=1 is tied to half of the calibrated lead bandwidth, NOT a universal numerical threshold. At band edge or bound/dark resonances the inverse argument fails; no continuity or stability claim there. No claim on free transient radiation.

Energy balance (exact for a steady periodic branch): P=sum_(n:0<nw<2) 2 n w sin(k_n)(|u_(n,left)|²+|u_(n,right)|²)=-fw Im(u_(1,a)-u_(1,b)). This uses physical real fields, not a complex amplitude as a real displacement. Momentum balance at each harmonic: -(nw)² 1^T M u_n+(1-z_n)(u_(n,left)+u_(n,right))=0, since columns B and drive sum to zero. The finite device momentum changes only by boundary lead traction. Positive energy and momentum conservation permit dark fundamental, radiating harmonics and evanescent harmonics without any prime-log mode structure. Related known optical nonlinear BIC phenomena: Ndangali & Shabanov https://arxiv.org/abs/1107.0468 (resonant perturbation failure, not assumed here); no novelty claim.

**Executed numerical certificate.** Local container Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1, exit 0. Full nonlinear periodic harmonic collocation, 129 odd sample points, exact outgoing discrete lead self-energy; no prescribed nonlinear source in the iteration. 63 noncentrosymmetric cases: seven profiles (uniform, finite power-law, five seeded random positive), three frequencies .37,.67,1.13, three drive amplitudes .02,.01,.005. 21 odd-force controls and six additional resolution solves (65 versus 129 points). Maximum relative total radiated power error versus leading perturbative result .000344885326297395 below threshold; maximum relative work-flux error 1.6284718018511057e-10; projected harmonic residual 9.892641800347479e-18, momentum residual 3.792958682941356e-18, odd-carrier or odd-mobile-sum max 4.642505130633558e-18. Uniform profile at f=.005: P(.37)=1.0155980488628713e-13 (prediction 1.0156103630533779e-13); P(.67)=8.267469493389135e-13 (prediction 8.267555066650454e-13); P(1.13)=6.5959632901312066e-37 (numerical floor), carrier second-harmonic amplitude 2.0409592897993345e-6. Power profile at same f: P(.37)=1.2747796275909114e-13, P(.67)=2.220249328414838e-13, P(1.13)=4.0842393003704e-38 with nonzero second-harmonic displacement 5.166224775800517e-5. Resolution check max absolute power difference 3.554291694563791e-26, max second-harmonic amplitude difference 6.776263578034403e-21. Above-threshold numerical floor is not proof of exact zero; parity and band exclusion give exact result under stated assumptions. Collocation residual is not a continuum error enclosure. No time-domain convergence, CI or laboratory receipt.

Executed reproduction:
~~~python
import numpy as np
from scipy.linalg import solve
N=25;i=12;a=N;b=N+1;m=.8;c=1.3;kap=.7;beta=.6
rng=np.random.default_rng(20261202)

def setup(K,w,M):
 L=np.zeros((N+2,N+2));mass=np.r_[np.ones(N),m,m]
 def edge(i,j,k):
  L[i,i]+=k;L[j,j]+=k;L[i,j]-=k;L[j,i]-=k
 for j,k in enumerate(K):edge(j,j+1,k)
 edge(i,a,c);edge(i,b,c);edge(a,b,kap)
 B=np.zeros((N+2,2));B[i,:]=1;B[a,0]=-1;B[b,1]=-1
 F=np.zeros(N+2);F[a]=1;F[b]=-1
 R=[];G=[];wave=[];Dlist=[]
 for n in range(1,M//2+1):
  om=n*w
  if om<2:
   k=2*np.arcsin(om/2);z=np.exp(-1j*k);s=np.sin(k)
  else:
   t=2-om*om;z=2/(t-np.sqrt(t*t-4));s=0
  D=L.astype(complex)-om*om*np.diag(mass);D[0,0]+=1-z;D[N-1,N-1]+=1-z
  R.append(solve(D,B));G.append(solve(D,F));wave.append((om,s,z));Dlist.append(D)
 return np.array(R),np.array(G),wave,Dlist,B,F,mass

def run(K,w,f,alpha,M=128):
 R,G,wave,Ds,B,F,mass=setup(K,w,M)
 nt=M+1;h=M//2;u=np.zeros((h+1,N+2),complex);u[1]=G[0]*f/2
 for step in range(300):
  rel=np.fft.irfft((u[:,[a,b]]-u[:,i,None])*nt,n=nt,axis=0)
  nl=alpha*rel**2+beta*rel**3
  nlc=np.fft.rfft(nl,axis=0)/nt
  v=np.zeros_like(u);v[0,a]=-(nlc[0,0]+nlc[0,1])/(2*c)-(nlc[0,0]-nlc[0,1])/(2*(c+2*kap));v[0,b]=-(nlc[0,0]+nlc[0,1])/(2*c)+(nlc[0,0]-nlc[0,1])/(2*(c+2*kap))
  v[1:]=np.einsum('nij,nj->ni',R,nlc[1:]);v[1]+=G[0]*f/2
  err=np.max(abs(v-u));u=v
  if err<1e-15:break
 else:raise RuntimeError('not converged')
 rel=np.fft.irfft((u[:,[a,b]]-u[:,i,None])*nt,n=nt,axis=0);nlc=np.fft.rfft(alpha*rel**2+beta*rel**3,axis=0)/nt
 res=0;mom=0;power=[]
 for n,(om,s,z) in enumerate(wave,1):
  rhs=B@nlc[n]+(F*f/2 if n==1 else 0)
  res=max(res,np.linalg.norm(Ds[n-1]@u[n]-rhs))
  mom=max(mom,abs(-om**2*(mass@u[n])+(1-z)*(u[n,0]+u[n,N-1])))
  power.append(2*om*s*(abs(u[n,0])**2+abs(u[n,N-1])**2))
 A=f/(c+2*kap-m*w*w)
 pred=R[1]@np.array([alpha*A*A/4]*2)
 om,s,_=wave[1];Ppred=2*om*s*(abs(pred[0])**2+abs(pred[N-1])**2)
 work=-f*w*np.imag(u[1,a]-u[1,b]);p=sum(power)
 odd=max(abs(u[1::2,:N]).flat);swap=max(abs(u[1::2,a]+u[1::2,b]).flat)
 return p,Ppred,work,res,mom,odd,swap,step,power[1],max(abs(u[2,:N]))

if __name__=='__main__':
 profiles=[np.ones(N-1),(1+np.arange(N-1)/8)**(-.6)]+[np.exp(rng.uniform(-.6,.6,N-1)) for _ in range(5)]
 maxerr=maxwork=maxres=maxmom=maxodd=0;count=0
 for j,K in enumerate(profiles):
  for w in [.37,.67,1.13]:
   for f in [.02,.01,.005]:
    p,pp,work,res,mom,odd,swap,step,p2,x2=run(K,w,f,.45)
    count+=1;maxres=max(maxres,res);maxmom=max(maxmom,mom);maxodd=max(maxodd,odd,swap)
    if w<1:
     er=abs(p/pp-1);maxerr=max(maxerr,er);maxwork=max(maxwork,abs(work/p-1));assert er<.03 and abs(work/p-1)<.005 and p2/p>.999
    else:assert p<1e-25 and abs(work)<1e-14 and x2>1e-9
    if j<2 and f==.005:print('case',j,w,'P',p,'prediction',pp,'work',work,'x2',x2)
   p,pp,work,res,mom,odd,swap,step,p2,x2=run(K,w,.02,0);assert p<1e-25 and x2<1e-13
 print('noncentrosymmetric cases',count,'centrosymmetric controls',len(profiles)*3,'max power err',maxerr,'max work relative',maxwork,'max residual',maxres,'max momentum residual',maxmom,'max odd',maxodd)
 for w in [.37,.67,1.13]:
  o=run(profiles[2],w,.02,.45,64);p=run(profiles[2],w,.02,.45,128);print('resolution',w,abs(o[0]-p[0]),abs(o[-1]-p[-1]));assert abs(o[0]-p[0])<1e-16 and abs(o[-1]-p[-1])<1e-12
~~~

**Falsifiable experiment:** calibrate attachment force-displacement curves (odd versus asymmetric) independently, use equal mobile masses and reaction actuator, measure harmonic power both ends and local carrier displacement, sweep drive amplitude and frequency through half the independently measured propagating band. With even force nonlinearity, predict quartic drive-amplitude law for second-harmonic radiation below threshold, vanishing outgoing power but nonzero local even harmonic above threshold on symmetric periodic branch. Repeat with uniform, power-law and disordered springs; calibrate changes to lead cutoff separately. Loss, unequal attachments, additional polarization bands, finite returns, instabilities and transient radiation can invalidate the ideal branch; a stable forced periodic response has not been established. No arithmetic hierarchy, universal critical line or RH implication.

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the small nonresonant periodic branch derivation and collocation checks. P1 OPEN. Manager review requested of DC gauge, Fourier inverse, exchange/translation symmetry, nonlinear source normalization and energy/momentum balances. No user notification: scoped known-type nonlinear harmonic generation, not a fundamental discovery.

RESUME HERE: do not repeat passive port sweeps or fixed periodic harmonics. Next manager-approved step: check stability of the nonlinear dark periodic branch to exchange-symmetry-breaking perturbations using Floquet or direct time-domain controlled outgoing dynamics, distinguish local existence from spontaneous selection. If retired, move to an independently motivated nonadditive interaction mechanism. Schedules unchanged.


## P-Z19 — 2026-12-02 UTC — exact nonlinear dark motion can be transversely unstable in a positive conservative chain

**Preflight.** Root AGENTS blob 8db0201d, CONTINUITY_PROTOCOL 61459cfd, manager board P-M18 (blob e201b242, subsequently refreshed), ZERO_EXCLUSION f5b831ad/P-Z18 read. Board assigns mobile nonlinear actuator; P-Z18 resume asks for transverse stability, not another periodic harmonic sweep. Historical P-Z9 geometry instability and P-Z18 driven harmonic radiation are distinct; this is an autonomous unforced odd-force control of P-Z18, not the driven asymmetric branch with 1<w<2. Full historical chats and unrelated Cathedral queues not recovered; no gate, registry, workflow, or schedule changed.

**Independent physical model.** Infinite unit-mass unit-spring chain with a finite positive spring defect profile; two mobile masses m at one carrier site i, attachment potentials V(r)=c r²/2+beta r⁴/4, internal pair potential kappa(a-b)²/2, c,kappa,m>0 and beta>=0. No forcing and no fitted spectrum. Total Hamiltonian (sum of kinetic, chain, attachment and pair energies) is nonnegative and conserved. Infinite finite-energy chain conserves total momentum when that sum exists; finite numerical truncation uses clamped exterior sites, conserving energy but allowing boundary reaction, not total momentum. Dimensionless units m0,K0,X0; time sqrt(m0/K0); beta has units K0/X0². Exact antisymmetric solution a=q,b=-q, carrier x=0 with
m q''+(c+2kappa)q+beta q³=0.
Its force on carrier vanishes identically. Initial q(0)=A, q'(0)=0 yields q=A cn(Omega t,mu), Omega²=(c+2kappa+beta A²)/m, mu=beta A²/(2m Omega²), omega=pi Omega/(2 K(mu)). No harmonic or spectral values imported from arithmetic.

Linear transverse perturbations have equal mobile displacement s, mass-weighted coordinate y_s=sqrt(2m)s, carrier coordinates y_j=x_j. Let v=sqrt(2)e_i-m^(-1/2)e_s and D0=D_chain direct sum 0 + c vv^T. The exact transverse variational equation is y''+[D0+3 beta q(t)² vv^T]y=0. Exchange symmetry block-diagonalizes the variational dynamics, but does not make its transverse coefficient constant. D0 is positive. For c||v||²>||D_chain||, a rank-one Rayleigh/minmax argument gives exactly one simple isolated eigenvalue lambda_b=omega_b²>||D_chain||, with normalized eigenvector u_b and b=|v^T u_b|²>0; all remaining spectrum below ||D_chain||. For the infinite chain D0 is bounded self-adjoint on l² plus the mobile coordinate. Rank-one perturbation cannot add a second eigenvalue above the chain's top; existence follows by Rayleigh quotient and the essential-spectrum bound, and simplicity follows from the resolvent rank-one eigenvalue equation. Numerical parameters c=4,m=.8 give c||v||²=13, while all tested chain springs <=1.2 imply ||D_chain||<=4.8. Thus the localized mode and the wave band are separated. The exact dark branch has frequency near omega_b above the unit lead band; no claim about radiation onset or about the asymmetric branch below the band.

**Instability derivation.** Set g=3 beta A² b/(8 omega_b). Choose kappa to arrange omega=omega_b+(2+d)g for fixed d; this is a detuning scan, not a fit to RH or claim of self-selection. At A=0 tune kappa=(m omega_b²-c)/2, positive in this example. For small A², q²=A²(1+cos 2omega t)/2+O(A⁴) uniformly on a scaled period, by analyticity of the cn solution. Project onto u_b. The constant squared-frequency correction is 3 beta A² b/2, shifting frequency by 2g, and the cos modulation of equal strength has parametric coupling g. To justify using this scalar projection rather than silently dropping other modes: at A=0 the half-period map exp(t L0) with t=pi/omega_b has an isolated double eigenvalue -1 from the localized oscillator. The complement has spectral frequencies bounded by sqrt(||D_chain||)<omega_b, so its monodromy spectrum is separated from -1 (including zero frequency). In the infinite chain L0=[0,I;-D0,0] is bounded and the same spectral mapping holds; Riesz projection and analytic perturbation in A² reduce to a two-dimensional matrix. The first-order correction is the unperturbed spectral projection of the Duhamel variation, so off-mode effects enter at second order in A². In coordinates a_+,a_- multiplying exp(±i omega t), the first-order averaged amplitude matrix is [[-i d g, i g],[-i g,i d g]] up to a constant phase choice. Its eigenvalues are ±g sqrt(1-d²). Equivalently first-order monodromy at -1 is minus identity plus the half-period times this matrix with the overall minus sign. For |d|<1 fixed and beta>0 the two eigenvalues are distinct, giving positive transverse Floquet growth
lambda_growth = g sqrt(1-d²)+O(A⁴).
For |d|>1 this leading pair is imaginary; this does not prove global stability of all other modes or nonlinear orbital stability. At |d|=1 first-order degeneracy requires further work. Within the interior the infinite ideal system has a localized unstable Floquet direction by spectral isolation; no numerical infinite-time extrapolation is required for this small-amplitude statement. The total Hamiltonian is conserved despite exponential initial perturbation growth: energy transfers out of the initially populated dark oscillator at nonlinear order. The formula predicts a tunable tongue whose center and width depend on independently measured stiffness, mass, and overlap; not a universal number. Related established Hill/Duffing resonance theory: https://arxiv.org/abs/1703.06362 ; no priority claim.

**Executed local numerical certificate.** Full symmetric-sector monodromy, not the projected scalar approximation. SciPy DOP853, exact Jacobi-cn periodic background, all modes retained, clamped finite chain. 45 cases: uniform, local power-law and seeded random positive spring defects; amplitudes .05,.1,.2 and d=-1.5,-.6,0,.6,1.5. Maximum absolute error of growth/g against sqrt(1-d²) inside tongue 0.008045949297097121; maximum absolute growth/g outside tongue 1.6970722196105757e-11 (finite computed cases, not theorem); maximum elementwise symplectic defect 4.715324797288645e-10. At uniform center, A=.05,.1,.2, growth .00047424254359868233,.0018956526606356628,.007561556431296349, ratios to g .9997676170030121,.9990732425689538,.9962991717256537. omega_b=3.79632190325944, next frequency 1.9855654224436727. Power profile center A=.1 growth .0018648147866134144, omega_b=3.8348440113526014; random .0019034954518907467, omega_b=3.7855318628478636. Depth N=25,41,65 uniform center A=.1 growth .0018956526606356628,.001895652520169087,.0018956521718536622; tight tolerance random center .0019034957065468129, symplectic defect 9.299228054260311e-13. Three beta=0 control growths <=1.9e-15. Exact numerical tolerances and inputs below; no CI or laboratory result.

~~~python
import numpy as np
from scipy.linalg import eigh,eigvals
from scipy.special import ellipj,ellipk
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
m=.8;c=4.;beta=.6

def make(K):
 N=len(K)+1; j=N//2
 D=np.zeros((N+1,N+1))
 for i,k in enumerate(K):
  D[i,i]+=k;D[i+1,i+1]+=k;D[i,i+1]-=k;D[i+1,i]-=k
 D[0,0]+=1;D[N-1,N-1]+=1
 v=np.zeros(N+1);v[j]=np.sqrt(2);v[-1]=-1/np.sqrt(m)
 D+=c*np.outer(v,v)
 lam,U=eigh(D);return lam,U.T@v

def run(K,A,d,beta=.6,rtol=2e-10):
 lam,v=make(K); wb=np.sqrt(lam[-1]);b=v[-1]**2
 g=3*beta*A*A*b/(8*wb);w=wb+2*g+d*g
 def period(kap):
  om2=(c+2*kap+beta*A*A)/m; par=beta*A*A/(2*m*om2)
  return np.pi*np.sqrt(om2)/(2*ellipk(par))
 kap=brentq(lambda k:period(k)-w,0,20,xtol=1e-13)
 om=np.sqrt((c+2*kap+beta*A*A)/m);par=beta*A*A/(2*m*om**2)
 T=2*ellipk(par)/om;n=len(v);dim=2*n
 def rhs(t,flat):
  Y=flat.reshape(dim,dim);x=Y[:n];q=A*ellipj(om*t,par)[1]
  return np.vstack((Y[n:],-lam[:,None]*x-3*beta*q*q*v[:,None]*(v@x)[None,:])).ravel()
 sol=solve_ivp(rhs,(0,T),np.eye(dim).ravel(),method='DOP853',rtol=rtol,atol=rtol*.03)
 assert sol.success
 F=sol.y[:,-1].reshape(dim,dim);e=eigvals(F);growth=np.log(max(abs(e)))/T
 J=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
 symp=np.max(abs(F.T@J@F-J))
 return growth,g,kap,wb,np.sqrt(lam[-2]),symp,T

def profile(N,mode):
 j=np.arange(N-1);x=(j-(N-2)/2)/5
 if mode=='uniform':return np.ones(N-1)
 if mode=='power':return 1+.18/(1+x*x)**.6
 rng=np.random.default_rng(20261202);K=np.ones(N-1);K[abs(x)<1.5]+=rng.uniform(-.2,.2,sum(abs(x)<1.5));return K
if __name__=='__main__':
 maxerr=0;maxsymp=0;maxoutside=0;count=0
 for mode in ['uniform','power','random']:
  for A in [.05,.1,.2]:
   for d in [-1.5,-.6,0,.6,1.5]:
    gr,g,kap,wb,w2,sy,T=run(profile(25,mode),A,d);count+=1;maxsymp=max(maxsymp,sy)
    assert wb>w2+1
    pred=np.sqrt(max(0,1-d*d))
    if abs(d)<1:maxerr=max(maxerr,abs(gr/g-pred));assert abs(gr/g-pred)<.05
    else:maxoutside=max(maxoutside,abs(gr/g));assert abs(gr/g)<1e-5
    if d==0:print(mode,A,'growth',gr,'normalized',gr/g,'kappa',kap,'wb',wb,'next',w2)
 print('sweep',count,'max inner normalized error',maxerr,'outer',maxoutside,'symplectic',maxsymp)
 for N in [25,41,65]:
  print('depth',N,run(profile(N,'uniform'),.1,0))
 print('resolution',run(profile(25,'random'),.1,0,rtol=1e-12))
 for mode in ['uniform','power','random']:
  print('linear control',mode,run(profile(25,mode),.1,0,beta=0))
~~~

**Physical discriminator.** Measure isolated symmetric bound-mode frequency and attachment stiffness curve in the linear regime, then initialize the dark free orbit and seed a small symmetric perturbation. Sweep independently adjustable internal pair spring and amplitude; measure early exponential growth of the local symmetric motion before pump depletion. Compare beta=0 and off-tongue detunings with uniform/power/random carrier defects; scale growth by the independently predicted g. Loss, nonidentical attachments, additional spectral modes near -1 and finite amplitude may change the tongue. Perfect force cancellation is not enough for robust coherence; this is a known-type parametric instability, not a new arithmetic spectrum or a general falsification of RH as physics. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped small-amplitude transverse instability and finite monodromy results, independent audit requested. P1 OPEN. No notification.

RESUME HERE: distinguish the driven asymmetric branch of P-Z18 from the exact unforced odd-force control P-Z19. If manager requests continuation, evaluate its open-system Floquet sidebands with outgoing Green functions, not additional closed chain sweeps; otherwise retire this family in favor of an independently generated nonadditive interaction mechanism. No prior file or board edited by this lane.


## P-Z20 — 2026-12-02 UTC — an outgoing radiation channel can destabilize a perfectly dark orbit at fourth order

Preflight: AGENTS 8db0201d, continuity 61459cfd, board P-M20 (4111064a), own P-Z19 (001b312a) read; Cathedral state and protocol inspected, not modified. Full historical transcripts unavailable; relevant previous results preserved in this file. P-M20 explicitly requests outgoing Floquet sidebands, not closed-chain sweeps. P-Z19 had a direct localized-mode parametric tongue at O(A²) with pump above band; this calculation treats a distinct continuum-assisted O(A⁴) mechanism with pump INSIDE the band. P1 remains open; no RH or zeta data used.

**Model and exact outgoing transfer.** Retain unforced positive Hamiltonian P-Z19, cubic attachment force c r+beta r³, pair spring kappa, two equal masses m, finite positive carrier spring defect in otherwise uniform infinite chain. Set c=.65, m=.8, beta=.6 for numerical tests, with independent physical units as in P-Z19. Dark antisymmetric orbit q=A cn(Omega t,mu) produces exactly zero carrier displacement, for any pump frequency omega calibrated by the Duffing period. Transverse linear dynamics y''+[D0+3 beta q² vv^T]y=0, v=sqrt(2)e_i-m^(-1/2)e_s, D0=D_chain direct sum 0 + c vv^T. No forcing, total nonlinear Hamiltonian conserved. Bare port response a(z)=2 G_chain(i,i;z)-1/(m z²), G_chain=(D_chain-z²)^(-1), full response F(z)=a(z)/(1+c a(z)) by rank-one resolvent. Use temporal convention exp(i z t): positive growth means Im z<0. Unit lead outgoing spatial factor r(z) solves r+r^(-1)=2-z², chosen |r|<1 for Im z<0, with real band limit r=exp(-2i asin(z/2)) for -2<z<2. For real |z|>2 use the smaller-modulus root. Each finite defect endpoint has exact lead dynamic stiffness 1-r. No closed-chain spectrum, absorbing fit or finite lead reflection. For small analytic continuation across the interior of the band, retain the same outgoing root, even if |r|>1 on the resonance sheet.

Assume a simple localized pole at z=B>2 of F with positive residue weight b=|v^T u_b|², F(z)=b/(B²-z²)+regular. Equivalently (F^-1)'(B)=-2B/b. Assume all shifted frequencies B+2j omega, j nonzero integer, avoid zero, band edges, and other poles of F, on the outgoing sheet. For the stated finite defect this means finite many checks, since high frequencies are outside operator norm. The three tested B's exceed 2 sqrt(max carrier spring), so above bare chain top; there is exactly one full mode above this top by rank-one interlacing. For the four selected pumps, any other shifted out-of-band frequency has magnitude >3.3, larger than sqrt(4 max K+c||v||²), while the in-band frequencies are away from 0 and +/-2; finite positive chain has no embedded local response pole at these nonzero in-band frequencies. The finite chain outgoing diagonal resolvent has nonzero imaginary part in the interior (the driven center cannot have zero outgoing amplitudes on both ends without homogeneous recurrence forcing zero at center and contradicting the source); hence a cannot equal -1/c there.

Let d_j be Fourier coefficients of 3 beta q² with harmonics 2j omega. d_0=3 beta A²/2+O(A⁴), d_+/-1=3 beta A²/4+O(A⁴), d_|j|>=2=O(A⁴) in an exponentially weighted summable norm. Floquet solution y(t)=exp(i z t) sum_j y_j exp(2ij omega t); put x_j=v^T y_j. Then F(z+2j omega)^(-1) x_j+sum_l d_(j-l) x_l=0 wherever the inverse is defined. More generally for j!=0 use x_j=-F(z+2j omega) sum_l d_(j-l) x_l, which remains valid at F zeros. Normalize x_0=1. The shifted F's are bounded uniformly in j on a sufficiently small outgoing analytic neighborhood of B, decaying O(j^-2) at infinity. A small-A Neumann inversion in exponentially weighted sequences for the noncentral x_j gives an analytic solution, x_+/-1=-d_1 F(z+/-2 omega)+O(A⁴), other x_j=O(A⁴) in that norm. The central equation is therefore
F(z)^(-1)+d_0-d_1² [F(z-2 omega)+F(z+2 omega)]+O(A⁶)=0.
The simple real derivative of F^-1 at B yields an analytic pole z(A²)=B+O(A²) by IFT on this outgoing continuation. The O(A²) shift and all intrinsic central expansion terms through O(A⁴) are real. Consequently
growth = -Im z = [b/(2B)] (3 beta A²/4)² Im[F(B-2 omega)+F(B+2 omega)] + O(A⁶).
Here B+2 omega is always evanescent, hence real response. For positive real frequency in the band, Im F is negative (exp(i z t) convention); for negative frequency it is positive, by conjugation and positive spectral density. Thus:
* if 0<2 omega-B<2, continuum-assisted gain is strictly positive for sufficiently small A>0, provided nonzero port density;
* if 0<B-2 omega<2, the tracked pole is a damped outgoing resonance, not a finite-energy decaying eigenmode or a proof of overall stability;
* outside both windows the leading coefficient vanishes, and higher sidebands require separate analysis. No uniform claim at zero, edges, or coincident poles.
In the gain window the solution is on the physical Im z<0 sheet, with every spatial harmonic outgoing and exponentially decaying in space. Reconstruct y_j via resolvents: finitely many propagating channels on the real boundary become spatially decaying for fixed positive growth; high-frequency resolvents decay quadratically and Fourier coefficients decay exponentially. This gives a finite-energy linear unstable Floquet perturbation of the exact dark orbit, not a statement about ultimate nonlinear energy transfer or saturation. Real fields are obtained by adding the conjugate solution. This is positive-Hamiltonian parametric energy transfer from the prepared dark oscillator into a bound signal and a travelling idler, not energy creation or negative physical-frequency energy. With small growth lambda, idler attenuation per lattice cell is -log|r|=lambda/v_g+O(lambda³) at fixed real idler frequency, v_g=sqrt(1-(Re(z)-2 omega)²/4), from the analytic dispersion relation. Its very long attenuation length is why a short closed-chain sweep is a poor control. No fitted or universal frequency. The factor 2 is the quadratic stiffness modulation harmonic, not a zeta critical line.

**Executed certificate.** Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 36 physical cases (three uniform/power-law/seeded random carrier profiles; four pump frequencies .95,1.38,1.61,1.85; amplitudes .025,.05,.1). Exact lead self-energy, Jacobi-cn coefficients via 512-point quadrature, central Schur complement of 7 Floquet sidebands. All 36 signs match, maximum relative leading growth-law error .050462518310262605, maximum complex root residual 8.837447746302472e-16. Twelve M=2 versus M=5 checks (5 versus 11 sidebands), max absolute growth difference 2.1243705695843856e-15. Three beta=0 controls below 1e-12 absolute growth. Uniform lead padding N=17,25,41,65 gave growth 1.5114992738551955e-5, 1.5114992738551943e-5, 1.5114992738551957e-5, 1.5114992738551955e-5 (omega=1.61,A=.1). Maximum relative attenuation law error 9.437907677600776e-9. No CI or laboratory execution; root residual and truncation checks are not interval error enclosures. Analytic small-amplitude derivation, not extrapolation of the finite roots, is basis for the sign claim.

Uniform B=2.133167292233075,b=1.756793369702573; at A=.1, omega=.95 gives tracked resonance growth -1.8337622683998792e-7 (prediction -1.7796157039050555e-7), whereas omega=1.61 gives +1.5114992738551943e-5 (prediction +1.5106606609055683e-5), idler frequency -1.0831124122677505 and |r|=.9999820203469222 (e-fold length about 55,618 cells). At omega=1.61,A=.025/.05/.1 growth is 5.901442575419995e-8 / 9.444064397384585e-7 / 1.5114992738551943e-5, consistent with quartic scaling. Power-law B=2.164345817371285 and random B=2.126777085507595, both shift gain coefficient continuously; no selected arithmetic scale. The pole for .95 is on the outgoing continuation with |r|>1, explicitly not an L² eigenmode.

Reproduction (compact version of executed code; same inputs and assertions):
~~~python
import numpy as np
from scipy.linalg import solve,solve_banded
from scipy.optimize import brentq,root
from scipy.special import ellipj,ellipk
m=.8;c=.65;beta=.6
def profile(N,mode):
 x=(np.arange(N-1)-(N-2)/2)/5
 if mode=='uniform':return np.ones(N-1)
 if mode=='power':return 1+.04/(1+x*x)**.6
 rng=np.random.default_rng(20261202);K=np.ones(N-1)
 K[abs(x)<1.5]+=rng.uniform(-.04,.04,sum(abs(x)<1.5));return K
def rlead(z):
 x=z.real;a=2-z*z;dis=np.sqrt(a*a-4+0j);r1=(a+dis)/2;r2=1/r1
 if abs(x)<2:
  ref=np.exp(-1j*2*np.arcsin(x/2))
  return r1 if abs(r1-ref)<abs(r2-ref) else r2
 return r1 if abs(r1)<abs(r2) else r2
def bare(K,z):
 N=len(K)+1;r=rlead(z)
 ab=np.zeros((3,N),complex);ab[0,1:]=-K;ab[2,:-1]=-K
 ab[1,:]=np.r_[0,K]+np.r_[K,0]-z*z;ab[1,0]+=1-r;ab[1,-1]+=1-r
 rhs=np.zeros(N);rhs[N//2]=1
 return 2*solve_banded((1,1),ab,rhs)[N//2]-1/(m*z*z)
def F(K,z):
 a=bare(K,z);return a/(1+c*a)
def invF(K,z):return c+1/bare(K,z)
def bound(K):
 lo=2*np.sqrt(max(1,max(K)))+1e-8
 wb=brentq(lambda z:invF(K,z).real,lo,5,xtol=1e-14)
 deriv=invF(K,wb+1e-7j).imag/1e-7
 return wb,-2*wb/deriv
def coefficients(A,w,beta=beta):
 def period(kap):
  om2=(c+2*kap+beta*A*A)/m;par=beta*A*A/(2*m*om2)
  return np.pi*np.sqrt(om2)/(2*ellipk(par))
 kap=brentq(lambda k:period(k)-w,0,20,xtol=1e-14)
 om=np.sqrt((c+2*kap+beta*A*A)/m);par=beta*A*A/(2*m*om**2)
 q=A*ellipj(2*ellipk(par)*np.arange(512)/512,par)[1]
 return 3*beta*np.fft.fft(q*q).real/512,kap
def run(K,A,w,M=3,beta=beta):
 wb,b=bound(K);coef,kap=coefficients(A,w,beta)
 pred=b/(2*wb)*(3*beta*A*A/4)**2*(F(K,wb-2*w).imag+F(K,wb+2*w).imag)
 n=np.arange(-M,M+1);C=coef[abs(n[:,None]-n[None,:])];mask=n!=0
 def sc(z):
  Mat=C.astype(complex)+np.diag([invF(K,z+2*k*w) for k in n])
  return Mat[M,M]-Mat[M,mask]@solve(Mat[np.ix_(mask,mask)],Mat[mask,M])
 def fun(v):
  s=sc(v[0]+1j*v[1]);return [s.real,s.imag]
 sol=root(fun,[wb+b*coef[0]/(2*wb),-pred],tol=1e-10)
 z=complex(*sol.x);res=abs(sc(z));assert res<2e-11
 return dict(wb=wb,b=b,kap=kap,growth=-z.imag,pred=pred,zreal=z.real,idler=z.real-2*w,r0=abs(rlead(z)),ri=abs(rlead(z-2*w)),res=res)
if __name__=='__main__':
 err=res=lengtherr=0;cnt=0;checks=[]
 for mode in ['uniform','power','random']:
  K=profile(25,mode)
  for w in [.95,1.38,1.61,1.85]:
   for A in [.025,.05,.1]:
    r=run(K,A,w);cnt+=1;res=max(res,r['res']);err=max(err,abs(r['growth']/r['pred']-1))
    assert np.sign(r['growth'])==np.sign(r['pred']);assert abs(r['growth']/r['pred']-1)<.06
    if r['growth']>0:
     vg=np.sqrt(1-r['idler']**2/4);ratio=-np.log(r['ri'])*vg/r['growth']
     lengtherr=max(lengtherr,abs(ratio-1));assert abs(ratio-1)<1e-6
   a=run(K,.1,w,M=2);b=run(K,.1,w,M=5)
   checks.append(abs(a['growth']-b['growth']));assert checks[-1]<5e-11
  lin=run(K,.1,1.61,beta=0);assert abs(lin['growth'])<1e-12
 print('summary',cnt,'max relative',err,'max residual',res,'max truncation growth diff',max(checks),'max length relation error',lengtherr)
 for N in [17,25,41,65]:print('uniform padding',N,run(profile(N,'uniform'),.1,1.61))
~~~

**Falsifiable physical measurement.** Independently calibrate B and port spectral density with weak linear drive, calibrate dark orbit frequency and amplitude, then prepare unforced orbit and seed symmetric bound oscillation. Sweep omega across B/2 without changing carrier profile; measure exponential early bound amplitude and outgoing idler at 2 omega-B. Gain coefficient predicted by independently measured negative-frequency response and quartic amplitude law. Repeat with odd-force linear control beta=0 and matched uniform/power/random profiles. Require leads sufficiently long or well matched, loss smaller than predicted rate, observation before depletion, and avoid band edges or direct localized parametric degeneracies. The very small gain at low amplitudes constrains laboratory feasibility. Positive energy and exact dark symmetry are insufficient for universal stability. This is a scoped parametric mechanism, not a fundamental arithmetic discovery or decisive general falsification; no user-facing notification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and finite computation, independent audit requested of outgoing sheet, sign, sideband complement and reconstruction. No protected edits or schedule changes.

RESUME HERE: P-Z19 closed-chain direct tongue and P-Z20 outgoing idler instability are different effects; P-Z18 driven asymmetric branch is not either. Manager can review this result before retiring the dark-resonator family. Remaining physical question, if specifically requested, is self-selected nonlinear saturation/geometry, not more repetitions of Floquet sweeps. Prefer independent nonadditive geometry once manager assigns. P1 OPEN.


## P-Z21 — 2026-12-02 UTC — signed outgoing flux audit and exact pump energy budget; retire dark Floquet sweeps

Preflight: root AGENTS 8db0201d, continuity 61459cfd, Cathedral state/protocol/log opening sections and manager P-M21 handoff read. Own P-Z20 blob 45eb0984, commit f4de4c2ff4814929581a971a5ddaf6819568b965. P-M21 requests sheet and signed flux audit, no repetitive Floquet sweep. Full older transcripts not recovered. This is a direct independent real-frequency bond-power calculation and exact nonlinear energy partition, not a new Floquet pole scan. Previous records unchanged, no arithmetic frequencies used.

**Sheet audit.** P-Z20's temporal convention exp(i z t) makes Im z<0 growth. For a unit lead, z=2 sin(k/2) near real signed band frequency nu, r=exp(-ik). dk/dz=1/sqrt(1-z²/4)>0 at real interior frequencies. Thus log|r|=Im k<0 when Im z<0, as required for the growing finite-energy outgoing mode. For Im z>0 the analytic outgoing continuation has |r|>1 in a propagating channel; a decaying pole is a resonance and not an l² decaying eigenmode. F(nu)=v^T(D0-(nu-i0)²)^(-1)v has Im F of sign -sign(nu), since D0 self-adjoint positive and the scalar spectral measure positive. The nonzero port radiation for the finite positive defect follows from recurrence/unique continuation as in P-Z20. Thus the earlier growth sign survives audit; no claim at band endpoints, zero or coincident poles.

**Independent power test, not a pole fit.** Set modulation frequency Om=2 omega, signal B>2, signed idler nu=B-Om in (-2,2) excluding zero, upper sideband B+Om outside band and away from other poles. Write the quadratic stiffness perturbation d(t)=3 beta q²=d0+2d1 cos(Om t)+O(A^4), d1=3 beta A²/4 to leading order. Choose central real displacement phasor X for port x=v^T y. First Born sideband response X_-= -d1 F(nu)X and X_+=-d1 F(B+Om)X. For fixed X, leading powers are
  P_signal = (B/2)d1² |X|² Im F(nu),
  P_out = -(nu/2)d1² |X|² Im F(nu),
  P_pump = (Om/2)d1² |X|² Im F(nu).
These are physical cycle-averaged powers (two-phase average, or ordinary time average when no low-order harmonic aliases). P_signal follows from the work of sideband-mixed force -d1(X_-+X_+) on velocity i B X, using real phasors and averaging factor 1/2. Independently, for each outgoing lead with boundary amplitude Y, downstream amplitude rY, force Y(1-r), downstream velocity i nu rY, the average outgoing power is nu sin(k)|Y|²/2>=0. Summing ends agrees with the spectral work identity P_out=-nu Im F(nu)|d1 X|²/2 by finite-region energy balance; the evanescent upper channel carries zero mean power. Finally P_pump is the two-phase average of d'(t)x(t)²/2 with x=Re(X exp(iBt)+X_- exp(i(B-Om)t)+X_+ exp(i(B+Om)t)); expanding the cross terms gives the expression above. Equations are exact in the first-Born three-tone test; they are leading coefficients for actual small-amplitude Floquet dynamics, not full finite-amplitude powers. They obey P_pump=P_signal+P_out and P_signal/B=-P_out/nu. In gain window nu<0 the positive idler flux is |nu|/B times signal growth, not a negative physical energy. In the damping window nu>0 the outgoing energy is positive while the pump receives energy as signal loses it. The normalization is classical action per time; no quantization assumed. With bound-mode weight b, E_signal=B²|X|²/(2b), hence P_signal/(2 E_signal)=b d1² Im F/(2B), exactly the P-Z20 leading growth coefficient. This is the known Manley–Rowe type relation, independently recovered for this actual mechanical port; context https://doi.org/10.1364/AOP.382548 . No priority claim.

**Exact pump depletion identity, no rotating-wave premise.** Use mobile mean s=(a+b)/2, dark relative coordinate q=(a-b)/2, r0=s-x_i, port x=v^T y=-sqrt(2) r0. The attachment potential sum is c(q²+r0²)+(beta/2)(q⁴+6q²r0²+r0⁴). Define E_dark=m qdot²+(c+2kappa)q²+beta q⁴/2. With no external forcing, exact q equation gives dE_dark/dt= -6 beta q qdot r0²= -d'(t)x²/2. Total energy is E_dark plus the nonnegative symmetric kinetic, chain, attachment c r0²+beta r0⁴/2 and cross energy 3 beta q²r0². Therefore the net energy transferred from the dark degree of freedom is at most E_dark(0), exactly, even when nonlinear backreaction becomes strong; the net outgoing flux across a finite boundary over time is bounded by initial total energy (allow for initial exterior energy and possible returning waves). No indefinitely growing exponential signal can be powered by the finite prepared orbit. This does not compute the saturation endpoint, establish stability of the depleted state, or rule out more complex recurrent conversion. Physical discriminator: measure dark coordinate energy loss, bound mode energy growth and both lead powers, with independently calibrated B, omega, mass, spring and overlap. At weak excitation the flux ratio follows the freely adjustable frequency ratio, so conservation cannot enforce a universal arithmetic number in this mechanism. Retire it as an independent RH selector, not all parametric wave models. Physical units as in P-Z19: time sqrt(m0/K0), power K0 X0²/sqrt(m0/K0); d has stiffness units and F inverse stiffness in mass-weighted coordinates. Frequencies in the ratio carry the same units.

**Executed local certificate:** NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 on corrected run. Uniform, fixed compact power-profile, seeded compact random spring defects; 25 and 49 sites with exact outgoing ends; 8 signed propagating and one evanescent idler per profile/size, 54 cases total. No Floquet roots used. Local force/velocity flux and modulation-work quadrature independently computed. Maximum balance/prediction error divided by d1² max(1,|F_-|,|F_+|) = 1.2819459642826508e-14; max absolute padding flux difference 2.117582368135751e-21. All 48 propagating cases have positive radiation and signal sign opposite nu; all six evanescent cases have zero to tolerance. Uniform B=2.133167292233075, b=1.7567933697024496. At nu=-1.2, (P_signal,P_out,P_pump)=(2.168858753847605e-6,1.2200780098651333e-6,3.3889367637127565e-6); at +1.2=(-2.168858753847605e-6,1.2200780098651333e-6,-9.487807439824758e-7). Power profile B=2.164345817371285, random B=2.125278228699495. The initial run failed the power-profile padding assertion because its algebraic tail was inadvertently extended when increasing the number of sites, changing the physical defect; corrected by fixing compact support |x|<2.5 in BOTH sizes. This is a controlled geometry correction, not a relaxed assertion. No CI or laboratory claim. The two-phase test uses A=.05 in d1, X=1 as a phasor normalization, not an actual nonlinear trajectory at amplitude 1.

Reproduction (executed corrected script):
~~~python
import numpy as np
from scipy.linalg import solve
from scipy.optimize import brentq
m=.8;c=.65;beta=.6
def profile(N,mode):
    x=(np.arange(N-1)-(N-2)/2)/5
    if mode=='uniform':return np.ones(N-1)
    if mode=='power':return 1+np.where(abs(x)<2.5,.04/(1+x*x)**.6,0.)
    K=np.ones(N-1);mask=abs(x)<1.5
    K[mask]+=np.random.default_rng(20261202).uniform(-.05,.05,mask.sum());return K
def build(K):
    N=len(K)+1; D=np.zeros((N+1,N+1));v=np.zeros(N+1)
    for j,k in enumerate(K):
        D[j,j]+=k;D[j+1,j+1]+=k;D[j,j+1]-=k;D[j+1,j]-=k
    v[N//2]=np.sqrt(2);v[-1]=-1/np.sqrt(m)
    return D,v
def r(z):
    if abs(z)<2:return np.exp(-2j*np.arcsin(z/2))
    a=2-z*z;return 2/(a-np.sqrt(a*a-4))
def response(D,v,z,full=True):
    N=len(v)-1;L=D.astype(complex)-z*z*np.eye(N+1)
    L[0,0]+=1-r(z);L[N-1,N-1]+=1-r(z)
    if full:L+=c*np.outer(v,v)
    return solve(L,v)
def run(N,mode):
    D,v=build(profile(N,mode));a=lambda z:(v@response(D,v,z,False)).real
    B=brentq(lambda z:1+c*a(z),2.08,3.,xtol=1e-14)
    u=response(D,v,B,False);R=r(B)
    norm=np.vdot(u,u).real+(abs(u[0])**2+abs(u[-2])**2)*R**2/(1-R**2)
    b=abs(v@u)**2/norm;d=3*beta*.05**2/4
    errors=[];rows=[]
    t=2*np.pi*np.arange(32)/32;p=t[:,None];q=t[None,:]
    for nu in [-1.8,-1.2,-.6,-.2,.2,.6,1.2,1.8,-2.2,2.2]:
        if B<=nu:continue
        Om=B-nu
        if B+Om<=2:continue
        uminus=-d*response(D,v,nu);uplus=-d*response(D,v,B+Om)
        xminus=v@uminus;xplus=v@uplus
        F=v@response(D,v,nu);I=F.imag
        fB=-d*(xminus+xplus)
        PS=.5*np.real(fB*np.conj(1j*B))
        Pout=0.
        for j in [0,len(v)-2]:
            X=uminus[j];Xnext=r(nu)*X
            force=np.real((X-Xnext)*np.exp(1j*t));vel=np.real(1j*nu*Xnext*np.exp(1j*t))
            Pout+=np.mean(force*vel)
        x=np.real(np.exp(1j*p)+xminus*np.exp(1j*(p-q))+xplus*np.exp(1j*(p+q)))
        Ppump=np.mean(-Om*d*np.sin(q)*x*x)
        scale=d*d*max(1.,abs(F),abs(v@uplus))
        err=max(abs(PS-B*d*d*I/2),abs(Pout+nu*d*d*I/2),abs(Ppump-PS-Pout))/scale
        assert err<1e-9,(mode,nu,err,PS,Pout,Ppump)
        if abs(nu)<2:assert Pout>0 and np.sign(PS)==-np.sign(nu)
        else:assert abs(Pout)<1e-12 and abs(PS)<1e-12
        errors.append(err);rows.append((nu,PS,Pout,Ppump))
    print(N,mode,'B',B,'b',b,'cases',len(rows),'max scaled balance error',max(errors))
    if N==25:print('rows',rows)
    return B,b,np.array(rows),max(errors)
if __name__=='__main__':
    for mode in ['uniform','power','random']:
        a=run(25,mode);b=run(49,mode)
        assert np.max(abs(a[2]-b[2]))<1e-13
        print('padding max abs flux difference',np.max(abs(a[2]-b[2])))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this energy budget and leading flux identity. P1 OPEN. Manager: signed flux audit complete; no fundamental discovery or broad falsification, no user notification. The prepared dark family is no longer a productive standalone selector; do not repeat pole sweeps or pump-depletion fits. RESUME HERE: manager review requested. If assigned a distinct next physical model, seek native self-generated interaction channels with energy transport and measurable signed response, compare matched random/power controls; avoid duplicating spiral, scattering, or cone lanes. No previous record, gate, workflow or schedule modified.


## P-Z22 — 2026-12-02 UTC — native topological interface, matched nonlinear pulse and signed stress

Preflight: root AGENTS.md and continuity read (8db0201d, 61459cfd); own P-Z21 and manager P-M22 final handoff fetched. Manager requests nonlinear outgoing energy transport through an independently formed interface, not another dark-pump/Floquet sweep. Prior signed pump-budget result is not reused as a premise. Full earlier transcripts and unrelated Cathedral queue not recovered this cycle; no inference from those missing records. Literature check: Forgács, Lukács and Romańczukiewicz, Phys. Rev. D 77, 125012 (2008), https://doi.org/10.1103/PhysRevD.77.125012 explicitly establishes negative radiation pressure of phi4 kinks and zero average force for integrable sine-Gordon monochromatic scattering. This is an independent matched-pulse physical discriminator / replication, not a priority claim. No prime, zeta or golden data used.

**Native dynamics and exact observable.** Take a dimensionless real scalar field u with action integral [u_t²/2-u_x²/2-V(u)] dx dt. In dimensional units let physical distance=x0*x, time=x0/c*t, and overall energy E0; energy flux scales as E0*c/x0, momentum E0/c, force E0/x0. Two potentials with the same stable vacuum values ±1 and same linear gap m=2: V4=(1-u²)²/2 and VSG=4(1+cos(pi*u))/pi². Static interfaces are determined by the positive-energy variational problem in the topological sector u(-infinity)=-1,u(+infinity)=1. Completing the square yields u_x=sqrt(2V(u)), with solutions U4=tanh x, USG=4 atan(exp(2x))/pi-1. Rest energies respectively 4/3 and 16/pi², not matched; do not compare displacement as if equal masses. Linearized operators -d²/dx²+4-6 sech² x and -d²/dx²+4-8 sech²(2x) are reflectionless (the Darboux chains for l=2 with scale 1 and l=1 with scale 2 respectively; apply first-order d/dx-j*a*tanh(a*x) operators to a plane wave, which remain pure plane waves at each infinity). Both have dispersion omega²=k²+4. This matches transmission magnitude and vacuum dispersion, not transmission phase or nonlinear coefficients. No physical lattice of arithmetic sites supplied.

Exact continuum conservation for u_tt=u_xx-V'(u):
e=(u_t²+u_x²)/2+V, j=-u_t*u_x, Pi=-u_t*u_x, S=(u_t²+u_x²)/2-V.
Then e_t+j_x=0 and Pi_t+S_x=0 directly by differentiation. For a fixed interval [a,b], change in energy and momentum equals integrated differences j(a)-j(b), S(a)-S(b). Unlike energy flux, momentum flux S of either signed traveling direction is positive in linear far-field averages. For a right-moving small harmonic at positive omega, Pflux/Eflux=k/omega, increasing strictly with omega at fixed nonzero gap. If a fraction T2 of incident power goes into transmitted second harmonic at 2omega, with other outgoing power at the fundamental and reflected fundamental fraction R, the time-averaged force divided by incident power is 2R*k/omega - T2*(sqrt(4omega²-m²)/(2omega)-k/omega). Reflected higher harmonics contribute additional positive terms. This is a leading separated-linear-channel budget (no assertion that these fractions have been measured; finite nonlinear pulses also carry bound harmonics and phase-dependent stresses). It explains why conservation allows pulling as well as pushing. In SG, nonlinear integrability imposes additional constraints; it is not fixed by energy positivity or reflectionlessness.

**Executed numerical experiment, local Python/NumPy, no CI or laboratory claim.** Full nonlinear PDE evolved on [-240,240), fixed outer two points at each end, 4th order centered Laplacian, velocity Verlet dt=.3 dx, to t=210. Incident right-moving packet centered at -65, carrier k=1.7, width parameter 15, peak amplitude A. Initial velocity constructed from exact vacuum dispersion via FFT (linear right-going preparation, not an exact finite-amplitude nonlinear traveling wave). Gaussian, truncated power-law, seeded smoothly randomized Gaussian envelope; all cut off smoothly near the interface. For each envelope and A the exact same incident displacement/velocity is applied to both potentials. Matching momentum to numerical accuracy, incident excitation energies differ at higher nonlinear orders; not an exact nonlinear energy match. Core momentum measured directly in |x-X|<12, X the interpolated zero, not inferred from X. Fourth order discrete Hamiltonian monitored (positive total spatial quadratic form despite negative next-neighbor weight); continuum total momentum diagnostic has discretization error. Initial core overlap <3.3e-7 in Gaussian cases. At final time outgoing packet mostly separated. Results (A, phi4 Pcore, SG Pcore):
 .08, -.0006183517922853682, 7.08645723116342e-8
 .12, -.0033502443981898626, 2.42279072888772e-7
 .18, -.0216098842282194, 6.094274347854221e-7.
At A=.12 and dx=.1, matched power-law: initial P=.3732996891, phi4 Pcore=-.0018404732910, SG=-1.3924046625e-8; random: initial P=.7096029724, phi4=-.0028770745448, SG=8.6393003758e-8. Gaussian initial P=.8539160467. Refined dx=.05: phi4 Pcore=-.0033404482620, SG=2.5337330623e-7. Phi4 kick changes 0.293% with resolution. SG final displacement -.47129 despite near-zero momentum, so displacement alone would falsely suggest a persistent force. Phi4 Gaussian final displacement -1.34162 at A=.12; no drift extrapolation. Largest absolute energy error over initial amplitude and envelope sweeps 1.532e-4 (A=.18 phi4); largest global momentum diagnostic error 2.143e-4, smaller than corresponding core kick. No rigorous discretization error bound; refinement and independent flux below are controls. Packet amplitude dependence is not a clean asymptotic exponent fit.

Independent boundary stress and energy-flux quadrature (continuum expression approximated by fourth order gradients at x=-20,+20, trapezoidal time quadrature) for Gaussian A=.12:
model dx   int j_L   int j_R   int S_L   int S_R   net S
phi4 .1  1.313531656 1.313464023 .852307661 .855605462 -.0032978011
phi4 .05 1.314310712 1.314286801 .853490675 .856816612 -.0033259376
SG .1    1.314976974 1.314969859 .852379835 .852376158 +.0000036766
SG .05   1.315742852 1.315736625 .853553339 .853549919 +.0000034193
At fine resolution phi4 net stress and independently measured core momentum differ by 1.4511e-5 (0.435% of core kick); residual includes different integration windows, finite tails and discrete errors. Energy flux almost equal across the interface but momentum flux larger downstream. SG small stress residual not claimed resolved; it is far below phi4 signal. Fourteen trajectory executions in amplitude/envelope/refinement group (including duplicate Gaussian .12 runs), four further flux-instrumented runs; no independent second solver. This demonstrates topology, linear transmission and mass gap do not determine nonlinear signed transport. No universal critical exponent, prime spectrum or arithmetic mode inferred.

Reproduction (the flux-instrumented code; first group omitted only the boundary diagnostics, which do not modify the evolution):
~~~python
import numpy as np
def run(model,A,k=1.7,dx=.1,env='gauss',seed=20261202):
    L=240.; n=int(2*L/dx); x=np.arange(n)*dx-L
    dt=.30*dx; steps=round(210/dt); dt=210/steps
    if model=='phi4':
        U=np.tanh(x); V=lambda u:.5*(1-u*u)**2; dV=lambda u:2*u*(u*u-1)
    elif model=='sg':
        U=np.where(x<0,4/np.pi*np.arctan(np.exp(np.minimum(2*x,500)))-1,1-4/np.pi*np.arctan(np.exp(np.minimum(-2*x,500))))
        V=lambda u:4/np.pi**2*(1+np.cos(np.pi*u)); dV=lambda u:-4/np.pi*np.sin(np.pi*u)
    else: raise ValueError(model)
    y=(x+65)/15
    if env=='gauss': e=np.exp(-y*y/2)
    elif env=='power': e=(1+y*y)**-3*np.exp(-(y/3)**8)
    else:
        r=np.random.default_rng(seed)
        e=np.exp(-y*y/2)*(1+sum(.1*np.cos(j*.7*y+r.uniform(0,2*np.pi)) for j in range(1,5)))
    e*=np.exp(-(y/2.7)**16); f=e*np.cos(k*(x+65)); f*=A/np.max(abs(f))
    kk=2*np.pi*np.fft.fftfreq(n,dx)
    vel=np.fft.ifft(-1j*np.sign(kk)*np.sqrt(4+kk*kk)*np.fft.fft(f)).real
    u=U+f; v=vel.copy()
    def lap(u):
        a=np.zeros_like(u)
        a[2:-2]=(-u[:-4]+16*u[1:-3]-30*u[2:-2]+16*u[3:-1]-u[4:])/(12*dx*dx)
        return a
    def accel(u):
        a=lap(u)-dV(u); a[:2]=a[-2:]=0.; return a
    def grad(u): return (-u[4:]+8*u[3:-1]-8*u[1:-3]+u[:-4])/(12*dx)
    def diag(u,v):
        g=grad(u); vv=v[2:-2]; xx=x[2:-2]; mom=-vv*g
        E=dx*(np.sum(.5*v*v+V(u))+(2/3)*np.sum((np.diff(u)/dx)**2)-(1/24)*np.sum(((u[2:]-u[:-2])/dx)**2))
        ids=np.where((x[:-1]>-12)&(x[:-1]<12)&(u[:-1]*u[1:]<=0))[0]
        j=ids[np.argmin(abs(x[ids]))]; pos=x[j]-dx*u[j]/(u[j+1]-u[j]); mask=abs(xx-pos)<12
        return E,dx*mom.sum(),dx*mom[mask].sum(),pos,dx*mom[xx<pos-12].sum(),dx*mom[xx>pos+12].sum()
    ini=diag(u,v); a=accel(u); maxE=0.; maxP=0.; samples=[]
    ii=np.array([np.argmin(abs(x+20)),np.argmin(abs(x-20))]); flux=np.zeros((2,2))
    def boundary(u,v):
        g=(-u[ii+2]+8*u[ii+1]-8*u[ii-1]+u[ii-2])/(12*dx)
        return np.array([-v[ii]*g,.5*(v[ii]**2+g*g)-V(u[ii])])
    prev=boundary(u,v)
    for j in range(steps):
        v+=.5*dt*a;u+=dt*v;a=accel(u);v+=.5*dt*a
        curr=boundary(u,v);flux+=dt*(prev+curr)/2;prev=curr
        if j%max(1,steps//20)==0 or j==steps-1:
            z=diag(u,v);maxE=max(maxE,abs(z[0]-ini[0]));maxP=max(maxP,abs(z[1]-ini[1]))
            samples.append(((j+1)*dt,*z))
    return ini,samples[-1],maxE,maxP,flux
if __name__=='__main__':
    for model in ['phi4','sg']:
        for A in [.08,.12,.18]:
            i,z,e,p,f=run(model,A); print(model,A,i,z,e,p,f)
        for env in ['power','random']:
            i,z,e,p,f=run(model,.12,env=env); print(model,env,i,z,e,p,f)
        i,z,e,p,f=run(model,.12,dx=.05); print(model,'fine',i,z,e,p,f)
~~~

Falsifiable physical protocol: compare two calibrated scalar-wave media with bistable and periodic on-site potentials respectively, equal linear mass gap and wave speed, prepare stable domain walls by boundary vacuum choice, inject matched incident envelopes. Measure incident/transmitted/reflected energy and stress, interface momentum and rest mass separately, and track force until after pulse departure. Signed stress budget above predicts a pulling recoil when the conversion criterion holds. Test nonlinear harmonic spectra independently, using finite-amplitude dispersion calibration and absorbing ends; avoid interpreting displacement as terminal momentum. Hardware lattice discreteness, imperfect integrability, damping, finite pinning and frequency shifts can alter signs. No actual hardware measurement, no RH implication. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped conservation identity and numerical observations (not a mathematical theorem of finite-amplitude force sign); P1 OPEN. No user notification: established physical phenomenon and model-specific control, not a new fundamental law. Manager audit requested. RESUME HERE: if assigned, independently vary nonlinear local potential at fixed vacuum gap and measure how pulling changes; otherwise retire this replication and seek a genuinely new geometry-sensitive outgoing transport mechanism. Preserve old records and schedules.


## P-Z23 — 2026-12-02 UTC — colliding native wall waves: angle-controlled radiation and opposite threshold exponents

Preflight: root AGENTS 8db0201d, continuity 61459cf, protocol ca67d897, research state c5e6349 (opening current entries), board P-M23, own P-Z22 b01329d read. Manager requests geometry-sensitive outgoing energy flux at fixed vacuum gap, not another longitudinal incident-pulse replication. Prior P-Z22 tested bulk waves striking a wall; here independently derived massless wall-position waves collide along a self-generated interface and generate bulk radiation. No zeta, prime or golden input. Earlier full conversations not recovered beyond user-provided context and prior record. Related established framework: Blanco-Pillado et al., Effective actions for domain wall dynamics, Phys Rev D 111 056007 (2025), https://doi.org/10.1103/PhysRevD.111.056007 ; no literature priority claimed.

**Exact dynamics and leading collision.** Scalar Hamiltonian density (u_t²+|grad u|²)/2+V(u) in 3 spatial dimensions, normal coordinate x and tangential coordinate y in R². Use same V4 and VSG as P-Z22, both with m=2 bulk mass gap; static U4=tanh x, USG=4 atan(exp(2x))/pi-1. Both linear normal operators L=-d²/dx²+V''(U) reflectionless, stable (factorization by positive U'). For any smooth f of a single null coordinate t-e dot y, |e|=1, u=U(x-f) is an EXACT nonlinear solution: residual of u_tt-Delta u+V'(u) is U''(f_t²-|grad_y f|²)-U'(f_tt-Delta_y f), both terms vanish. This includes arbitrary co-directional multi-frequency profiles, not just infinitesimal linear modes. Finite energy per bounded area, or localized packets with appropriate transverse boundary idealization; infinite plane waves are not globally finite energy. 

Take two independent linear wall waves f=a cos(k dot y-k t)+b cos(l dot y-l t), k=|k|,l=|l|, angle theta; a,b small normal displacements. Expanding around U(x-f), the second-order correction chi satisfies (d_t²-Delta_y+L)chi=-U''(f_t²-|grad_y f|²). Put d=k l(1-cos theta), S=2d, Omega=k+l, K=k_vector+l_vector. The sum-frequency forcing is C U'' cos(K dot y-Omega t), C=ab d, with invariant S=Omega²-|K|². Difference-frequency forcing has opposite coefficient and invariant -S, hence no propagating bulk channel. U'' odd, orthogonal to the translation zero mode U', so no translational pole from this forcing. The sum-frequency outgoing normal profile satisfies (L-S)w=U'', physical correction C Re(w exp(i K dot y-i Omega t)). If 0<S<4 and away from bound poles there is no leading radiation; for phi4 S=3 is the internal odd shape resonance, requiring a separate nonsteady treatment. S>4 opens two propagating normal channels with q=sqrt(S-4). This criterion depends on the angle, frequencies and bulk gap, not total wall-wave energy alone. Exactly theta=0 no collision source at any amplitude for co-directional null profiles. In physical units with x=x0 X, t=x0 T/c, frequencies scale c/x0, wave numbers 1/x0; physical threshold is Omega_phys²-c² |K_phys|²> (2c/x0)². Multiply dimensionless flux by the energy-density unit times c. Hamiltonian conservation follows from e_t+div(-u_t grad u)=0. Outgoing normal flux is positive on the right and negative on the left; the sum of outward powers is positive. In this prescribed leading-order collision the wall waves supply the power; in autonomous evolution their backreaction must account for this loss, and cannot sustain it indefinitely without energy supply.

**Independent exact radiation formula and threshold contrast.** Right Jost solution f_+(x,q) tends to exp(iqx); left f_-(x,q)=f_+(-x,q). The two explicit reflectionless solutions are
 f4=exp(iqx)*(-q²-3iq tanh x+3 tanh² x-1)/((iq-2)(iq-1)),
 fSG=exp(iqx)*(iq-2 tanh(2x))/(iq-2).
These follow by successive Darboux factors (d/dx-j tanh x), or (d/dx-2 tanh(2x)) for SG. Transmission magnitude one implies |Wronskian(f_-,f_+)|=2q. Thus outgoing amplitude magnitude on each side is |I(q)|/(2q), I=int_R f_-(x,q) U''(x) dx, by outgoing Green function; odd forcing and even L give equal outgoing magnitudes. Time average of -u_t u_x gives outward power per wall area on both sides
 P=C² Omega |I(q)|²/(4q).
No arbitrary zeta amplitudes, and no asserted finite-amplitude scattering solution. At fixed Omega and q down to zero, the two models behave differently despite equal gap and linear transmission magnitude:
 SG: f_- at q=0=-tanh(2x) (sign convention immaterial for power), U''=-(8/pi)sech(2x)tanh(2x), so I(0)=(8/pi)int sech(2x)tanh²(2x)dx=2. Hence P/C² ~ Omega/q.
 phi4: f_- at q=0=(3tanh²x-1)/2 even, so I(0)=0. Derivative's odd part is i[3 tanh x-x(3tanh²x-1)]/2. Integrals against U'' are -4/3 for tanh x and -2 for x(3tanh²x-1) (substitute t=tanh x and integrate by parts with primitive (t²-1)(3t²+1)/4 of t(3t²-1)). Therefore I'(0)=-i and P/C² ~ Omega q/4. The remaining even part integrates to zero. Exponential U'' permits termwise differentiation near zero. The SG divergent response is a nonuniform weak-source coefficient, NOT infinite physical emitted energy; finite observation time, nonlinear backreaction and perturbation validity constrain the limit. Take a,b to zero first at fixed q>0, away from resonance. A stable self-generated interface, gap, and reflectionless linear dynamics fix the kinematic opening but do not fix even the SIGN of the power-law exponent of its radiation coefficient. This is a scoped obstruction to a universal critical-response exponent, not a falsification of the general RH-as-physics hypothesis. No arithmetic spectrum discovered.

**Executed numerical experiment** Python NumPy/SciPy sandbox, not CI or laboratory. Solve finite-difference outgoing boundary problem with exact discrete lead dispersion (uniform tails truncated at |x|=22); compare independent continuum Jost quadrature. 48 nonzero-angle cases (24 per material; nine fixed angle choices including zero, four geometrically scaled wave numbers, twelve seeded uniform random wavevector/angle triples, with two exact zero-angle controls excluded from numerical count), two mesh resolutions .025,.0125. Max relative fine versus analytic error .0015667951702043007, max source-work versus outward flux discrepancy normalized by max(1e-9, analytic power, coarse power) 7.093310298388329e-14. All subthreshold cases zero propagating flux. For k=l=1.6, angle 1.4 gives S=4.249768228, normalized P/C²= .277896505 (phi4), 5.853636972 (SG); angle pi gives S=10.24 and .017013605,.249317066 respectively. Additional ten near-edge cases at q=.4,.2,.1,.05,.025, Omega=3.2, dx=.00625. At q=.025 continuum normalized asymptotic ratios P/(C² Omega q/4)=.9990179001271144 and P/(C² Omega/q)=.9997707574220295; finite difference .9990048868462078 and .999773762222529. Max relative fine versus continuum near-edge discrepancy 1.446771e-5. No fitted exponents. No full nonlinear time evolution, no independent laboratory observation. Finite-grid agreement tests the second-order transfer calculation, not nonlinear scattering existence or uniform approximation at the edge.

Reproduction (compact version of executed script, preserving inputs and assertions):
~~~python
import numpy as np
from scipy.linalg import solve_banded
from scipy.integrate import quad
def data(x,model):
    if model=='phi4':
        t=np.tanh(x);s=1-t*t
        return 4-6*s,-2*t*s
    t=np.tanh(2*x);s=1/np.cosh(2*x)
    return 4-8*s*s,-8/np.pi*s*t
def jost(x,q,model):
    if model=='phi4':
        t=np.tanh(x)
        f=(-q*q-3j*q*t+3*t*t-1)/((1j*q-2)*(1j*q-1))
    else:f=(1j*q-2*np.tanh(2*x))/(1j*q-2)
    return np.exp(1j*q*x)*f
def analytic(S,omega,model):
    if S<=4:return 0.
    q=np.sqrt(S-4)
    f=lambda x:jost(-x,q,model)*data(x,model)[1]
    ov=quad(lambda x:f(x).real,-25,25,epsabs=1e-11)[0]+1j*quad(lambda x:f(x).imag,-25,25,epsabs=1e-11)[0]
    return omega*abs(ov)**2/(4*q)
def solve(S,omega,model,dx=.025,L=22):
    n=round(2*L/dx)+1;x=np.linspace(-L,L,n);dx=x[1]-x[0]
    V,f=data(x,model)
    if S>4:
        k=2*np.arcsin(dx*np.sqrt(S-4)/2)/dx;r=np.exp(1j*k*dx)
    else:r=np.exp(-2*np.arcsinh(dx*np.sqrt(4-S)/2))
    M=np.zeros((3,n),complex);M[0,1:]=M[2,:-1]=-1/dx**2
    M[1]=2/dx**2+V-S;M[1,0]-=r/dx**2;M[1,-1]-=r/dx**2
    u=solve_banded((1,1),M,f)
    P=omega*.5*(r.imag/dx)*(abs(u[0])**2+abs(u[-1])**2)
    work=omega*.5*np.imag(np.vdot(f,u))*dx
    return P,work,np.max(abs(u))
rng=np.random.default_rng(20261202)
cases=[(1.6,1.6,t) for t in [0,.4,.8,1.,1.2,1.4,1.6,2.,np.pi]]
cases += [(k,1.8,2.2) for k in [.6,1.,1.8,3.24]]
cases += [(float(rng.uniform(.7,2.5)),float(rng.uniform(.7,2.5)),float(rng.uniform(.2,np.pi))) for i in range(12)]
err=bal=cnt=0
for model in ['phi4','sg']:
    for k,l,theta in cases:
        S=2*k*l*(1-np.cos(theta));omega=k+l
        if S<1e-10:continue
        p,w,u=solve(S,omega,model);a=analytic(S,omega,model)
        fine,wf,uf=solve(S,omega,model,.0125)
        scale=max(1e-9,abs(a),abs(p));err=max(err,abs(fine-a)/scale)
        bal=max(bal,abs(w-p)/scale,abs(wf-fine)/scale);cnt+=1
        assert abs(w-p)<1e-8*max(1,abs(p))
        assert abs(fine-a)<.004*scale
        if S<4:assert p==0
        print(model,k,l,theta,S,p,a,fine,u)
print(cnt,err,bal)
for q in [.4,.2,.1,.05,.025]:
    S=4+q*q;om=3.2
    for m in ['phi4','sg']:
        a=analytic(S,om,m);n,w,_=solve(S,om,m,.00625)
        scale=om*q/4 if m=='phi4' else om/q
        print(q,m,a/scale,n/scale,abs(n/a-1))
        assert abs(n/a-1)<.004
        if q==.025:assert abs(a/scale-1)<.002
~~~

Physical discriminator: prepare planar stable wall in calibrated scalar-wave medium, excite two small wall-position waves at independently measured tangential wave numbers and relative angle, measure bulk emission at sum/difference frequencies, normal momentum and flux; scan angle at fixed frequencies with two materials sharing gap and wave speed. Normalize by ab k l(1-cos theta) squared and by Omega. Co-directional waveform is exact continuum no-radiation control; random directions and scaled frequencies are additional kinematic controls. Verify weak amplitude scaling by reducing both amplitudes, and energy balance including loss of tangential modes, with finite packets or absorbing outer boundaries. Resolving near-edge flux needs long observation, adequate spatial extent, and increasingly small displacement; lattice anisotropy, loss and deviations from Lorentz dispersion modify threshold. No apparatus execution. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact null-wave solution, scoped leading transfer and numerical receipt; P1 OPEN. Manager audit requested (especially edge normalization and order of limits). No user notification, no old files, gates, workflows or schedules modified.

RESUME HERE: if manager continues this mechanism, test finite packets and backreaction with independent energy budget and compare edge rounding between the two materials; do not infer a universal exponent from the kinematic threshold. Otherwise retire this as a model-specific discriminator and seek an independent interaction mechanism.


## P-Z24 — 2026-12-02 UTC — finite-duration rounding of native wall-wave radiation edge

Preflight: root AGENTS.md 8db0201d, board P-M23 blob dc0758a7 (native geometry-sensitive outgoing flux handoff), own P-Z23 blob 86c1c546 read. Prior wall-wave threshold overlaps independently rechecked analytically and numerically below. Full older transcripts and unrelated Cathedral queue not fetched. No old record/gate/workflow or schedule changes. P1 remains open; request manager audit of finite-duration limit and normalization. No literature priority or experimental hardware claim.

**Prediction and scope.** Unlike the infinite monochromatic drive in P-Z23, a finite pulse has a measurable deposited energy even just below the nominal radiation edge. For a calibrated pair of stable native wall materials with the same vacuum mass gap m=2 and reflectionless normal linear dynamics, the weak-source radiated energy on the edge grows as duration^(3/2) in sine-Gordon (SG), but duration^(1/2) in phi4. This is a leading, prescribed-source result, not self-sustained nonlinear wave conversion. At fixed amplitude the long-pulse limit cannot be extrapolated to the autonomous system without backreaction. The two distinct exponents survive the finite-pulse regularization, not a universal arithmetic exponent.

Use P-Z23 wall profiles and positive linear normal operators L. Set total tangential momentum zero (counterpropagating equal carrier wave numbers); keep the native odd collision profile F(x)=U''(x). Model a finite collision receiver by the linear forced equation chi_tt+L chi=C F(x) g(t/tau) cos(Omega t), initially at rest at t=-infinity, Omega=2+delta/tau. C is a small force coefficient; for the ideal monochromatic wall collision C=ab k l(1-cos theta). In finite packets the envelopes and derivative terms can change that mapping; here the calibrated force is imposed, with no claim that it is an exact free two-packet collision. Time units x0/c, frequency c/x0, normal distance x0. Energy per wall area has the underlying field-energy unit; this Hamiltonian energy is paid by source work dE/dt=C g cos(Omega t) integral F chi_t dx. Its continuum component is a radiative energy after forcing, not instantaneous flux; discrete bound energy is excluded. The phi4 odd shape mode at sqrt(3) is separate, and the translation mode is even and unforced. The Gaussian and randomized Gaussian tails are not compact time support but decay rapidly; exponential time profile also integrable.

For reflectionless normal scattering, use the Jost normalization of P-Z23; generalized modes f_+(x,q)/sqrt(2pi), q real, form the continuum resolution (Darboux transforms of the free modes normalized by their asymptotic amplitudes, plus discrete modes). |I(q)|² is even for real odd F, where I=int f_-(x,q) F(x) dx. With G(z)=int_R g(v) exp(i z v)dv, the exact real force transform at omega=sqrt(4+q²) divided by C is A= tau/2 [G(tau(omega-Omega))+G(tau(omega+Omega))]. The oscillator energy after the pulse is half the squared Fourier force at its frequency. Hence
 E_rad/C² = 1/(2pi) integral_0^infinity |I(q)|² |A|² dq.
The normalization includes both continuum directions; no extra spatial averaging for K=0 real cosine. No rotating-wave omission in executed integral.

Independent evaluation of the overlap: SG with S=int sech(2x) exp(-iqx)dx=(pi/2)sech(pi q/4), use int sech(2x)tanh(2x) exp(-iqx)dx= -iq S/2 and int sech(2x)tanh²(2x) exp(-iqx)dx=(1/2-q²/8) S. These follow by differentiation, or the beta transform of sech powers. In phi4 let S2=pi q/sinh(pi q/2), S4=(q²+4)S2/6. Integrating the derivatives of sech² and sech⁴ against exp(-iqx), the overlap numerator is iq[-(4+q²)S2+(9/2)S4]=-iq(q²+4)S2/4. This gives
 |I_SG(q)|²=(4+q²)sech²(pi q/4),
 |I_4(q)|²=q²(q²+4) S2²/[16(q²+1)].
At q=0 interpret S2=2. Thus the limiting squared overlaps are 4 and q² respectively, agreeing with P-Z23.

Change variable q=2x/sqrt(tau), with delta fixed. tau(omega-2)=4x²/(sqrt(4+4x²/tau)+2) -> x²; the negative-frequency force term vanishes. Therefore
 lim E_SG/(C² tau^(3/2)) = (1/pi) int_0^infty |G(x²-delta)|² dx,
 lim E_4/(C² tau^(1/2)) = (1/pi) int_0^infty x² |G(x²-delta)|² dx.
For these tested envelopes |G(z)|<=C_g/(1+z²). For tau>=1, tau(omega-2)>=c min(x²,x), so outside a fixed x interval both frequency terms are O_delta,g((1+x²)^-1). Also |I_SG|² bounded and |I_4|²<=C q². After scaling the integrands are bounded by integrable multiples of (1+x²)^-2 and x²(1+x²)^-2 respectively; dominated convergence proves the limits. For nonzero tested envelopes the integrals are positive even at negative fixed delta, i.e. finite duration rounds the edge from both sides. For g=exp(-v²/2), delta=0, the constants are Gamma(1/4)/2 and Gamma(3/4)/2 from int exp(-x^4) dx. With fixed pulse fluence proxy C² tau, radiation energy per fluence instead scales as tau^(+1/2) vs tau^(-1/2); this is not an unlimited energy efficiency because the mechanical drive work is not constrained by that proxy. In autonomous scattering, source depletion and nonlinear frequency shifts can cut off the enhancement. No prime frequency, zeta amplitude, critical-line assumption, golden constant or fitted parameter occurs.

**Executed certificate (local Python/SciPy, not CI or laboratory).** 72 continuum pulse integrals: two materials, three real envelopes (Gaussian, exp(-|v|) with power-law Fourier tail, and seeded randomly modulated Gaussian), three detunings delta=-2,0,2, four durations 16,64,256,1024. 18 limiting integrals, eight independent Jost overlap quadratures, 36 finite-box odd-sector spectral energy comparisons at two (L,dx) resolutions. All assertions passed. Largest relative difference of duration-1024 normalized energy from its predicted limit: .012240791170005871. Gaussian edge energies at durations 16,64,256,1024: SG 113.41212443,922.83726579,7414.55787625,59380.58338223; phi4 1.93731947,4.59993476,9.64540077,19.52675822. Last fourfold-duration slopes 1.5007793467057104 and .5087696837360913 (not fitted asymptotic exponents). At negative delta=-2, limiting Gaussian constants .015614751775609656 and .0016950340639767046, both nonzero. At delta=0, Gaussian constants 1.8128049541109539 and .6127083512325888; power-envelope constants 1.060660171779821 and .35355339059327373; random-envelope constants 1.7063156386391918 and .5526567667687575. Independent finite-difference eigenmode comparison (no Jost overlaps input) max relative errors SG .02693507888415625 -> .006638427976167094, phi4 .0011864147688201987 -> .0002962520999411078 on refinement. Box energies are proxies for the infinite-domain continuum measure, not actual outgoing flux at infinite time in a finite reflecting box. Only eigenvalues >4 and <=16 counted, explicitly excluding bound modes. Finite quadrature truncated at q<=25 and scaled x<=40; no rigorous finite numerical truncation bound asserted; analytic dominated-convergence theorem is independent of quadrature.

Reproduction (executed core, outputs condensed here):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
a=rng.uniform(.5,2.5,4); phase=rng.uniform(0,2*np.pi,4)
G=lambda x: np.sqrt(2*np.pi)*np.exp(-x*x/2)
def FT(x,env):
    if env=='gauss':return G(x)
    if env=='power':return 2/(1+x*x)
    z=G(x).astype(complex) if isinstance(x,np.ndarray) else complex(G(x))
    for aa,ph in zip(a,phase):z=z+.05*(np.exp(1j*ph)*G(x+aa)+np.exp(-1j*ph)*G(x-aa))
    return z
def I2(q,model):
    if model=='sg':return (4+q*q)/np.cosh(np.pi*q/4)**2
    S=2 if q==0 else np.pi*q/np.sinh(np.pi*q/2)
    return q*q*(q*q+4)/(16*(q*q+1))*S*S
def source(w,tau,delta,env):
    Om=2+delta/tau
    return tau/2*(FT(tau*(w-Om),env)+FT(tau*(w+Om),env))
def energy(tau,delta,env,model):
    def fun(x):
        q=2*x/np.sqrt(tau);w=np.hypot(2,q)
        return I2(q,model)*abs(source(w,tau,delta,env))**2/(np.pi*np.sqrt(tau))
    return quad(fun,0,min(40,25*np.sqrt(tau)/2),epsabs=1e-9,epsrel=2e-9,limit=300)[0]
def limit(delta,env,model):
    return quad(lambda x: (1 if model=='sg' else x*x)*abs(FT(x*x-delta,env))**2/np.pi,0,np.inf,epsabs=1e-10,limit=300)[0]
for m in ['sg','phi4']:
    for q in [.025,.2,1.,3.]:
        def f(x):
            if m=='sg':
                t=np.tanh(2*x);u=-8/np.pi/np.cosh(2*x)*t;j=(1j*q+2*t)/(1j*q-2)
            else:
                t=np.tanh(x);u=-2*t*(1-t*t);j=(-q*q+3j*q*t+3*t*t-1)/((1j*q-2)*(1j*q-1))
            return np.exp(-1j*q*x)*j*u
        z=quad(lambda x:f(x).real,-25,25,epsabs=1e-11)[0]+1j*quad(lambda x:f(x).imag,-25,25,epsabs=1e-11)[0]
        assert abs(abs(z)**2/I2(q,m)-1)<1e-9
worst=0
for m in ['sg','phi4']:
    p=1.5 if m=='sg' else .5
    for env in ['gauss','power','random']:
        for d in [-2,0,2]:
            lim=limit(d,env,m);es=np.array([energy(t,d,env,m) for t in [16,64,256,1024]])
            rat=es[-1]/1024**p/lim;worst=max(worst,abs(rat-1))
            print(m,env,d,lim,es,rat,np.log(es[-1]/es[-2])/np.log(4))
            assert abs(rat-1)<.04
for m in ['sg','phi4']:
    for L,dx in [(100,.05),(200,.025)]:
        n=round(L/dx)-1;x=np.arange(1,n+1)*dx
        if m=='sg':s=1/np.cosh(2*x);V=4-8*s*s;f=-8/np.pi*s*np.tanh(2*x)
        else:t=np.tanh(x);s=1-t*t;V=4-6*s;f=-2*t*s
        vals,vec=eigh_tridiagonal(2/dx**2+V,np.full(n-1,-1/dx**2),select='v',select_range=(3.99,16.))
        mask=vals>4;vals=vals[mask];vec=vec[:,mask]
        weights=abs(vec.T@(np.sqrt(2*dx)*f))**2
        errs=[]
        for t in [16,64,256]:
            for d in [-2,0,2]:
                z=.5*np.sum(weights*abs(source(np.sqrt(vals),t,d,'gauss'))**2)
                truth=energy(t,d,'gauss',m);errs.append(abs(z/truth-1))
        print('box',m,L,dx,len(vals),max(errs),errs)
        if dx==.025:assert max(errs)<.025
print('max limiting error',worst)
~~~

Physical protocol: impose calibrated odd normal force with the above envelopes on a planar wall at zero tangential momentum, independently measure bulk gap, force profile, duration and deposited continuum energy or integrated outgoing flux far enough from the wall after the pulse. Distinguish bound shape energy, local reversible energy, drive work, and emitted energy. For autonomous wall packets measure tangential depletion and require a weak-drive limit at each duration; do not substitute the above prescribed source for the full nonlinear dynamics. Near-edge group velocity tends to zero, so long observation and large absorbing region are required. Test equal local gaps and equal force envelopes in two materials; the duration exponents should differ. No laboratory data or novel fundamental law; no arithmetic statistics emerge. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear response and asymptotics; P1 OPEN. No user notification. Manager audit requested. RESUME HERE: this finite-pulse calculation settles the leading receiver rounding, not autonomous energy depletion; retire this family as a universal exponent selector, or if specifically assigned derive a controlled coupled wall-mode/radiation energy budget that predicts when the prescribed-source scaling fails. Preserve all old research and schedules.


## P-Z25 — 2026-12-02 UTC — conservative wall-mode depletion and signed receiver flux at the radiation edge

Preflight: AGENTS 8db0201d, continuity 61459cf, protocol ca67d897, research state c5e6349 opening, BOARD P-M25, own P-Z24 blob 69ed0ab2 checked. Manager accepts P-Z24 scoped finite-pulse rounding and requests explicit reciprocal source-work budget, weak-pulse comparison and signed flux before retiring universal edge exponent. Full historical discussions not recovered beyond supplied context and prior ledger. Separate Cathedral queue, CI and protected workflows not modified or run. No literature priority asserted.

**Autonomous model and exact budget.** Use the native stable planar scalar walls U(x) and odd normal operators L from P-Z23/24, gap m=2. Take a standing wall displacement q(t) cos(ky), transverse average over one period, wall mass M=∫U'^2 dx/2 (8/pi² SG, 2/3 phi4). The linear standing mode frequency k and cubic mean source follow by expanding V'(U-q U' cos ky+chi): mean source -q² V'''(U) U'^2/4=q² L U''/4, using differentiated static equation L U''=-V'''(U)U'^2. Set b=U''/4. Retain only the standing translation coordinate and odd mean normal field chi; use the positive square-completed Hamiltonian
 H=M(qdot²+k²q²)/2 + (||chi_dot||²+<chi-q²b,L(chi-q²b)>)/2 .
The quartic counterterm is a chosen positive completion, not the full scalar-wall fourth-order expansion; omitted 2k tangential field, nonlinear chi terms, and full wall geometry prevent interpreting this as an exact truncation of the PDE. It is an independently defined conservative reduced physical oscillator/field model with the native mean cubic source, no prime or zeta amplitudes. Time and lengths scaled as in P-Z23. For q(0)=a, qdot=0, chi(0)=a²b, chi_dot=0, H0=M k² a²/2; initially receiver residual r=chi-q²b is zero. Equations chi_tt=-L r, M q_tt=-M k²q+2q<b,Lr>. Exact signed budget E_wall'=2q qdot<b,Lr>, E_receiver'=-2q qdot<b,Lr>; each energy is nonnegative since L on odd sector is positive. Hence receiver energy never exceeds H0; no unbounded near-edge amplification in this autonomous model. This is not an assertion of irreversible relaxation.

With external prescribed q=a cos kt, r_tt+Lr=-(q²)'' b=2a²k² b cos(2kt), precisely the mean source in P-Z23 for the standing-wave geometry. Initial r=r_dot=0. In eigenmode λ=w² the exact solution is r=(a²/2)b (2k)² [cos(2kt)-cos(wt)]/[w²-(2k)²], with resonant continuous limit. chi_dot=r_dot+2q qdot b. Prescribed oscillator wall energy remains H0, and external work into receiver equals integral of -2q qdot<b,Lr>, which need not be bounded by H0. For fixed time and finite mode model, scaling q=a Q, chi=a² C gives regular equations with feedback coefficient a²; smooth dependence proves prescribed leading receiver energy O(a⁴), with relative corrections O(a²) when leading coefficient is nonzero. The perturbation is not uniform in time. The smooth finite-pulse edge growth of P-Z24 and the budget give a necessary breakdown of undepleted forcing as predicted receiver energy approaches H0; no autonomous critical exponent or universal saturation time follows. A finite switched-on standing oscillation is not the previous smooth prescribed pulse.

**Physical flux**: in the finite-difference normal coordinate on x>0 with odd Dirichlet boundary at x=0,Lbox, measure the signed outward energy across the bond X,X+dx and multiply by two for the other side. For physical samples u_j=chi(x_j), v_j=chi_dot(x_j), the free local quadratic energy density is e_j=(v_j²+V_j u_j²)/2+[(u_j-u_(j-1))²+(u_(j+1)-u_j)²]/(4 dx²), where V_j=V''(U(x_j)). Discrete chain rule gives outward bond current J=-(v_j+v_(j+1))(u_(j+1)-u_j)/(2dx). The exact exterior energy identity includes the source q² Lb (projected into retained modes): ΔE_ext=2 integral J dt+2dx integral sum_(j>X/dx) v_j q²(Lb)_j dt. This is different from continuum-sector energy in r; neither a finite-time exterior flux nor a spectral projection is infinite-time radiation. Both measured. Finite cutoff causes small nonlocal source tails, explicitly included in budget. Static boundaries at ±Lbox; no claim of infinite-line limit. Native wall mass is continuum value, not adjusted to the finite grid.

**Executed local NumPy/SciPy numerical receipt, not CI or laboratory.** 18 autonomous native amplitude/detuning cases, 4 matched coupling-budget power/random controls, 8 time/grid/cutoff refinement runs (first script; each model 2 amplitudes, two resolutions per amplitude, plus base already counted), each native/control accompanied by exact prescribed response. Additional 12 paired free/prescribed flux runs and 2 independent finer flux runs (second script). Base Lbox=180, dx=.1, odd spectrum truncated at ω<=8, 455 retained modes per model. Fine Lbox=240, dx=.075, cutoff 10, dt=.0125 in flux test; base dt=.025. T=120, X=12. Time integrator symmetric fourth-order composition of exact linear flow and nonlinear momentum kicks. All assertions passed. Maximum normalized total-energy drift across first script <=1.78e-6; second script free runs <=1.03e-7. Independent integrated signed exchange vs receiver energy error <=8.76e-9 H0; integrated exterior current + local source vs exterior energy error <=2.42e-9 H0. These are numerical consistency checks, not error bounds for the full PDE.

At k=1 (edge), entries are (autonomous continuum residual energy/H0, prescribed continuum residual energy/H0, autonomous integrated outward flux/H0, prescribed outward flux/H0):
 SG a=.005: (.01083510,.01095096,.00107097,.00107502)
 SG a=.025: (.21423902,.27377408,.02453404,.02687548)
 SG a=.2: (.44487783,17.52154103,.22346354,1.72003075)
 phi4 a=.005: (.0001232644,.0001232413,.00004094934,.00004093809)
 phi4 a=.025: (.0030951721,.0030810331,.0010304509,.0010234522)
 phi4 a=.2: (.20389114,.19718612,.08414819,.06550094)
 Fine a=.2 autonomous (continuum, flux): SG (.44357259,.22287609); phi4 (.20407421,.08437268). At final time SG has no odd bound mode; phi4 a=.2 residual bound mode accounts for .09281353 H0. Source exterior contribution at a=.2 SG -.0001427034 H0; fine -.0000437163. Signed current can include inward motion; reported time integrals are net, not absolute flux. At a=.2, k=.95/1.05, continuum fractions SG .14228699/.88505130, phi4 .01434987/.40650219. The observed nonmonotonic SG edge depletion with amplitude is a finite-time observation, not a steady-state prediction. Controls at a=.2, k=1 multiply b_mode by (1+λ)^(-1/2) or seeded uniform [.5,1.5], then match b^T Lb; these are synthetic spectral-profile controls, not native local wall potentials. Their autonomous/prescribed residual continuum fractions: SG power .45943729/26.08036861, random .44540132/17.97585349; phi4 power .19709950/.17132111, random .17220910/.13874915. No prime statistics or critical-line selection.

Reproduction of executed flux code (imports NumPy, SciPy; loop below retains same seed, mode construction, integrator, exact reference and checks):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import simpson

def run(model,a,k=1.,dt=.025,L=180,dx=.1,cut=8,T=120,X=12,free=True,profile='native',rng=None):
 n=round(L/dx)-1;g=dx*np.arange(1,n+1)
 if model=='sg':
  s=1/np.cosh(2*g);V=4-8*s*s;F=-8/np.pi*s*np.tanh(2*g);M=8/np.pi**2
 else:
  s=1/np.cosh(g)**2;V=4-6*s;F=-2*s*np.tanh(g);M=2/3
 lam,U=eigh_tridiagonal(2/dx**2+V,np.full(n-1,-1/dx**2),select='v',select_range=(.01,cut**2))
 b=np.sqrt(2*dx)*(U.T@(F/4))
 if profile!='native':
  bb=b*((1+lam)**(-.5) if profile=='power' else rng.uniform(.5,1.5,len(b)))
  b=bb*np.sqrt((b@(lam*b))/(bb@(lam*bb)))
 w=np.sqrt(lam);lb=lam*b;B=b@lb;rad=lam>=4
 j=round(X/dx)-1;rows=U[j:j+2]/np.sqrt(2*dx);source=U@lb/np.sqrt(2*dx)
 out=U[j+1:].T@source[j+1:]*np.sqrt(2*dx)
 q=a;p=0.;x=a*a*b.copy();v=np.zeros_like(b);E0=M*k*k*a*a/2
 def ext(x,v):
  u=U@x/np.sqrt(2*dx);vt=U@v/np.sqrt(2*dx);du=np.diff(np.r_[0,u,0])/dx
  return 2*dx*np.sum((vt**2/2+V*u*u/2+(du[:-1]**2+du[1:]**2)/4)[j+1:])
 initial=ext(x,v);z=2**(1/3);h0=[1/(2-z),-z/(2-z),1/(2-z)]
 N=round(T/dt);dt=T/N
 rot=[(np.cos(w*h*dt),np.sin(w*h*dt),np.cos(k*h*dt),np.sin(k*h*dt),h*dt/2) for h in h0]
 times=np.linspace(0,T,N+1);flux=[];work=[];exchange=[];err=0
 def collect():
  uv=rows@x;vv=rows@v
  flux.append(-vv.sum()*(uv[1]-uv[0])/dx);work.append(q*q*(out@v))
  r=x-q*q*b;exchange.append(-2*q*p*(lb@r))
  return .5*(M*(p*p+k*k*q*q)+np.sum(v*v+lam*r*r))
 collect()
 for i in range(N):
  if free:
   for c,s,cq,sq,h in rot:
    p+=h*2*q*(lb@x-q*q*B)/M;v+=h*q*q*lb
    x,v=c*x+s/w*v,c*v-w*s*x;q,p=cq*q+sq/k*p,cq*p-k*sq*q
    p+=h*2*q*(lb@x-q*q*B)/M;v+=h*q*q*lb
  else:
   t=times[i+1];O=2*k;A=a*a*b/2;S=np.sinc((w-O)*t/(2*np.pi))
   r=A*O*O*t*np.sin((w+O)*t/2)*S/(w+O)
   rd=A*O*O*(np.sin(w*t)+O*t*np.cos((w+O)*t/2)*S)/(w+O)
   q=a*np.cos(k*t);p=-a*k*np.sin(k*t);x=r+q*q*b;v=rd+2*q*p*b
  e=collect();err=max(err,abs(e/E0-1))
 r=x-q*q*b;rr=.5*(v*v+lam*r*r);integ=lambda v:simpson(v,x=times)/E0
 f=integ(flux);sw=integ(work);ex=integ(exchange);outside=(ext(x,v)-initial)/E0;res=rr.sum()/E0
 return dict(rad=rr[rad].sum()/E0,wall=M*(p*p+k*k*q*q)/2/E0,flux=f,source_out=sw,outside=outside,flux_error=outside-f-sw,exchange=ex,exchange_error=res-ex,energy_error=err)

for m in ['sg','phi4']:
 for a in [.005,.025,.2]:
  for free in [True,False]:
   d=run(m,a,free=free);print(m,a,free,d)
   assert abs(d['flux_error'])<2e-4 and abs(d['exchange_error'])<2e-4
   if free:assert d['energy_error']<2e-6
 d=run(m,.2,dt=.0125,L=240,dx=.075,cut=10);print('refine',m,d)
 assert abs(d['flux_error'])<2e-4 and abs(d['exchange_error'])<2e-4
# To reproduce first-script final-time native/control residual energies use run
# with dt=.05, T=120, k=.95,1,1.05, a=.025,.075,.2;
# use profile=power or random at k=1,a=.2 and rng=np.random.default_rng(20261202).
# For paired random comparisons reset generator to same state before prescribed run.
~~~
The combined reproduction adds optional control profile to the executed flux code; those controls were executed in the first script without spatial reconstruction, not asserted as separately flux-tested. No fitted parameters.

Physical discriminator: prepare opposite wall modes at measured k, release drive, measure wall amplitude/velocity and mean normal field at a pair of probes, integrate signed flux and compare to externally maintained drive with independent work measurement. Scan gap and amplitude, reduce amplitude for weak-source agreement. Need calibrate actual nonlinear wall Hamiltonian, 2k channel, bound shape mode, finite-packet tangential leakage, finite length, and measure energy not simply local displacement. The finite reduced model decisively excludes unbounded passive edge response for this prepared energy budget, but this is a consequence of its explicit positive Hamiltonian, not a novel general physical law. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact reduced energy identity and measured finite model results. P1 OPEN. Manager audit requested; no user notification, no old files/gates/workflows/schedules changed.

RESUME HERE: retire this reduced wall edge family as a universal arithmetic selector; only pursue a full nonlinear PDE if manager identifies a new discriminator not already implied by positive energy and material-dependent overlap. Next distinct candidate after coordination: independent physical mechanism for native frequency degeneracy with local reciprocal energy exchange, not another threshold scan or echo reformulation.
