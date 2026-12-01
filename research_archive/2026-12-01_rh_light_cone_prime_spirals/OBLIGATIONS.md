# Independent RH — integration obligation ledger
1 December 2026. One live root G1 (manager BOARD.md), no competing queue. Source anchors below are exact fetched blob SHAs. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c read. Prior discussions 1 Dec 06:23, 13:11 and 30 Nov 19:06–19:09 recovered H/K/h and energy criterion; no prior exact convolution between prime residual and h was recovered; raw earlier numerical receipts not retrieved. No old project, protected workflow, physical gate or other owner's file changed.

| ID | status / dependency | evidence |
|---|---|---|
| G0 | audited unsigned geometry only | M1 BOARD c3a5883fe802b5178b4b022c49185b0b08c1f13a; G2–G4 PRIME_GEOMETRY 1d38f748d7cd71d9e0556ef016c3b826498837b4; A1a AUDIT 13ce6d7ecf85bd1a320240c77e9ff9778c75a50a. Integrated. |
| Z1/Z2 | integration mathematical audit accepted with classical inputs; transform, pole obstruction, iff criterion only | ZERO_EXCLUSION 32f19f869901d476572b425ea2e1c7f4d9b2757d. Integrated, RH-dependent converse explicitly marked. |
| S1b/c | integration mathematical audit accepted, finite-factor lower bound only | SCATTERING 03f29894f201e1a6fd4e21851098c410f25a5c8a. Integrated. |
| Z3 | candidate unconditional stretched-exponential bound; full peer audit outstanding | same ZERO_EXCLUSION blob. Not relied on for RH. |
| A1b | new finite-distance logarithmic correction, separate independent audit outstanding | AUDIT blob above; not yet integrated. |
| CE | candidate circular-segment discrepancy and energy identity; peer audit outstanding | CONE_ENERGY c457c368e7ec59c5a7a1e70e322506a230f95bd0. |
| supporting interfaces | awaiting audit or not needed for current proof spine | LOG_TIME 049d05025bb820357b28e9f674f0900a92bbf887; CRITICAL_THRESHOLD 1cc0107c9f6a207cd0be67e93e97d7edba4a49c2; SPIRAL_INTERACTIONS 10545d3a3e4e5332518d8ab3dd07d376ea281efc; ARITHMETIC_SPECTRUM d35fcc2b56abcd48960d7e37536bce26382a6426; URT_SPIRALS e9b238bf01d394a4e2bc670b0fe2f655333ecb59. No claimed zero exclusion from these results. |
| I1 | NEW exact analytic bridge, peer audit pending; no upper bound | derivation below |
| G1 | OPEN — target signed future echo energy upper bound for every epsilon>0 | no proof; no deadline or completion percentage. |
| P | OPEN — physical gauge identification | no physical law inferred; excluded from RH premises. |

## I1. Prime residual drives the echo through an exact causal convolution
This is a new integration candidate, not yet accepted into the manuscript. No numerical test is needed for this analytic identity and no execution receipt claimed. Work in Re s>1 initially. Use the audited H(s), and define the locally finite signed measure on u>=0
dR(u)=d psi(exp u)-exp(u)du, with d psi(exp u)=sum_(p,k>=1) log p delta_(k log p)(du).
Write R(u)=psi(exp u)-exp u, and use digamma Psi=Gamma'/Gamma (distinct from Chebyshev psi). Since H(s)=LK(s) zeta(s)/zeta(s+1), H is nonzero for Re s>1. Direct logarithmic differentiation gives
-H'(s)/H(s) = -zeta'(s)/zeta(s)+zeta'(s+1)/zeta(s+1) + [Psi((s+1)/2)-Psi(s/2)]/2 -1/(s-1)+2/(s+1).
The classical digamma difference follows directly from subtracting the absolutely convergent difference of the series for Psi; use 1/(j+a)=int_0^infty exp(-(j+a)x)dx, sum the geometric series, then x=2u. Hence the bracket divided by 2 is int_0^infty exp(-su)/(1+exp(-u))du. The Euler series for the first two terms is the Laplace transform of (1-exp(-u))d psi(exp u). Center the continuum BEFORE convolution:
define dM(u)=(1-exp(-u))dR(u)+g(u)du,
g(u)=exp(-u)(2-1/(1+exp(-u))).
Indeed (1-e^-u)*(-e^u)=-e^u+1 and adding g gives -e^u+1/(1+e^-u)+2e^-u, exactly the rational/digamma density above.
Therefore L[dM](s)=-H'(s)/H(s), so L[T h(T)]=H(s)L[dM](s).
All transforms are absolutely convergent for Re s>1: h=O(e^T) from bounded K and a_n<=1, the prime atomic part is bounded by the absolutely convergent log-derivative series, and the continuous density grows at most e^u. Absolute Fubini proves the convolution transform. Uniqueness of Laplace transforms of locally integrable exponential-order functions yields
**T h(T)=int_[0,T] h(T-u)(1-e^-u)dR(u)+int_0^T h(T-u)g(u)du.** (I1)
It holds pointwise for T>=0 because h is continuous with h(0)=0, and convolution with a locally finite variation measure is continuous on compact intervals (extend h by zero on the negative axis and use dominated convergence).
Thus the centered prime-power log-time measure in W and renormalized energy is the exact forcing kernel for the totient/scattering echo, not merely an analogy. g is explicit, positive and exponentially decaying; there are no fitted constants.

### A rigorous obstruction to taking absolute values or estimating the forcing alone
At a nontrivial zero rho, H has a numerator zero of order m (denominator nonzero since Re(rho+1)>1); consequently L[dM] has a simple pole of residue -m at s=rho. At a shifted resonance rho-1 it has residue +m since H has a pole of order m there. In the product H L[dM]=-H', numerator poles cancel exactly, while the shifted resonance has order m+1. This separates growth in the forcing from decay in the receiver. For example no estimate M([0,T])=O(exp(aT)) with 0<a<Re rho is possible even in a world where all zeros are critical: its Laplace transform would be L[dM](s)/s, holomorphic in Re s>a by integration by parts, contradicting the numerator pole. This demonstrates why estimating the forcing without the convolution would destroy required cancellations. It does not exclude off-line zeros.
Failed route: an absolute convolution/Young bound on a negatively shifted line cannot be obtained from total variation of dM. Its atomic and continuous components are mutually singular, and its continuous density is -e^u+O(1); the absolute exponentially shifted integral diverges. The product identity on Re s>1 is rigorous, but extending its factors separately to the target half-plane is invalid. No claim that I1 alone implies the target, no assumption of RH.

## RESUME HERE
Single next integration action: obtain independent audit of I1 (including digamma, sign, convolution domain and numerator-pole cancellation), then coordinate the existing cone-energy and zero-exclusion owners to test a bound on the convolved signed residual over [T,2T] WITHOUT separate absolute bounds on dM. Do not introduce another RH-equivalent criterion as progress. G1 requires a new cutoff-uniform inequality, not a reformulation. Peer audit remains pending for this new result. Preserve source anchors and all earlier work.
