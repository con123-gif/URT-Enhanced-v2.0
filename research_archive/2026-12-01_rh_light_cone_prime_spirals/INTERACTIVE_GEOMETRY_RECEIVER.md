# Interactive geometry–receiver bridge (2026-12-01)
Status: analytic auxiliary derivation, independent audit pending. G1 OPEN; not a competing criterion or RH proof. No physical identification, no fit, no claim of literature novelty, no native/CI execution. Sources read on newtons-cathedral: PRIME_GEOMETRY.md G5–G7 (commit c4695dae0873fa071ae814e94aef60b53da9a93a), BOARD.md M2, ZERO_EXCLUSION.md Z1–Z3, OBLIGATIONS.md I1, ARITHMETIC_SPECTRUM.md A4–A5, SPIRAL_INTERACTIONS.md S5–S7, AGENTS.md and docs/CONTINUITY_PROTOCOL.md. Preserve all owned files.

## Exact quadratic bridge, independent of zero multiplicity
Use H(s)=LK(s) zeta(s)/zeta(s+1), N(s)=LK(s) zeta(s), and h0(T)=sum_{n<=exp(T)} K(T-log n), extended by zero for T<0. Initially Re s>1, L h0=N. Let a= sum_{p,k>=1} (log p)p^(-k) delta_{k log p}, b=sum_{p,k>=2}(k-1)(log p)^2 p^(-k) delta_{k log p}, l=Lebesgue measure on [0,infty), a0=a-l=e^(-u)dR(u) with I1's R. Let d2=sum_n D_2(n)/n delta_{log n}. Then L a=A(s+1)=-zeta'(s+1)/zeta(s+1), L b=B_2(s+1), L l=1/s, L d2=F_2(s+1). G5 gives H F_2(s+1)=N(A(s+1)^2-B_2(s+1)). Define the actual causal response
q=h0*(a0*a0-b)=h*d2-2 h0*(a*l)+h0*(l*l).
All convolutions are locally finite and transforms absolutely converge for Re s>1; equality by uniqueness of Laplace transform. Thus
Q(s)=L q(s)=N(s)[(A(s+1)-1/s)^2-B_2(s+1)].
In -1/2<Re s<0 the function N is holomorphic and nonzero by the gamma ratio and zeta functional equation (no zeros in that strip); B_2(s+1) is holomorphic. At any hypothetical zeta zero rho with Re rho>1/2 and multiplicity m, put s0=rho-1. The centered prime signal is -m/(s-s0)+O(1). Consequently Q has an exact double pole with leading coefficient m^2 N(s0), regardless of m. The receiver cancels the multiplicity blindness of the unreceived F_2. The main pole at s=0 is at most simple: N=1/s+O(1) and A(s+1)-1/s=-gamma_E+O(s), so its residue is gamma_E^2-B_2(1). This Laurent coefficient is NOT an assertion that q tends to that value. This is a bridge to the existing signed forcing, not an independent upper decay estimate for h.

## Unconditional repeated-prime receiver bound, at the critical amplitude exponent
M2's unweighted circular kernel sum with y=exp(T) is h0(T)=S_k(y)=1+sum_{j>=1}[J_1(2pi j y)/j-(1-J_0(2pi j y))/(pi j^2 y)]. Fixed-order Bessel bounds and absolute summation give |h0(T)-1|<=C exp(-T/2) for all T>=0. The finite positive measure b has mass B_2(1). For U>=0,
M(U)=int_[0,U] exp(u/2) db(u)=O((1+U)^2).
Indeed k=2 contributes sum_{p<=exp(U/2)} log^2(p)/p=O((1+U)^2) by partial summation using theta(x)=O(x); all k>=3 contribute a convergent series, bounded by C sum_{n>=2} log^2(n)n^(-3/2). Split the convolution:
(h0*b)(T)-B_2(1)=int_[0,T](h0(T-u)-1) db(u)-b((T,infty)).
The first term is O(exp(-T/2) M(T)). The tail is bounded by sum_{j>=0} exp(-(T+j)/2) M(T+j+1), also O((1+T)^2 exp(-T/2)). Therefore the whole repeated-prime correction, after its known constant, decays unconditionally at the required exponential rate up to a polynomial:
(h0*b)(T)=B_2(1)+O((1+T)^2 exp(-T/2)).
In particular its squared future energy after centering is O((1+T)^4 exp(-T)). This establishes a quantitative result for the auxiliary quadratic response only; it cannot be counted as a bound on the high-denominator sector of h itself.

## RESUME HERE
Audit the bridge and diagonal bound independently. q's remaining contribution is h0*a0*a0, with the known Laurent residue gamma_E^2 at s=0. The diagonal is paid; the signed cross-prime part is not. Seek a cutoff-uniform cancellation estimate for this centered quadratic response or use the bridge to transfer a genuinely independent estimate into the existing I1/M2 G1 lane. Do not infer decay from the analytic identity, assume RH, or replace G1 with another criterion. No owned files or workflows edited.
