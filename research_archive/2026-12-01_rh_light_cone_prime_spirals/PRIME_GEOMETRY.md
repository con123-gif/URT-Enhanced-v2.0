# Prime geometry — full critical cone partition law
2026-12-01, independent light-cone project. G2 analytic derivation, independent audit pending; no numerical execution or RH closure asserted. Owner: Prime Geometry. AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol and BOARD.md blob c3a5883fe802b5178b4b022c49185b0b08c1f13a read. Peer SPIRAL_INTERACTIONS.md blob 10545d3a3e4e5332518d8ab3dd07d376ea281efc read. Earlier 30 Nov–1 Dec conversation retrieval recovered the cone identity and manager M1 mean/variance but no higher-moment law. This file was absent at preflight. No old project, gates, workflows, or peer files changed.

## G2. All mixed moments, not just mean and variance

Put s=2 sigma>1, delta=s-1, P_s(n)=n^(-s)/zeta(s), T=log n, X_p=v_p(n)log p. For n>1 let w_p=X_p/T, U=sum w_p^2, C=1-U. Set all these to zero at n=1. The weights are grouped by prime (not by repeated individual factors). For an ordered list of positive integers j_1,...,j_r with J=sum j_i, r>=1, define the distinct-prime statistic
F_j(w)=sum_{p_1,...,p_r distinct} product_i w_{p_i}^{j_i}.
It is bounded by 1. Then for every fixed such list,
**lim_{s down to 1} E_s F_j = product_i (j_i-1)! / J!.**
This includes all integer mixed moments of the normalized cone geometry.

Proof: the Euler product implies independent geometric valuations, P_s(v_p=k)=(1-p^(-s))p^(-ks). Write b_j(p,s)=E_s X_p^j. Uniformly for s>=1, b_j(p,s)=(log p)^j[p^(-s)+O_j(p^(-2s))]; the bound follows by summing k^j q^k for q<=1/2. The kth-prime-power terms k>=2 in (-1)^j (log zeta)^(j)(s) are uniformly absolutely summable near 1, bounded by sum_p (log p)^j sum_{k>=2} k^(j-1)p^(-k). Thus A_j(s)=sum_p b_j(p,s)=(j-1)! delta^(-j)+O_j(1) using the simple pole of zeta and analytic logarithm of (s-1)zeta(s) near 1. This needs neither PNT nor RH.

For distinct primes, independence gives the unnormalized expectation B_j(s)=sum_distinct product_i b_{j_i}(p_i,s). The unrestricted sum is product_i A_{j_i}. For each collision p_i=p_l, its contribution is at most [sum_p b_{j_i}(p,s)b_{j_l}(p,s)] product_{k != i,l} A_{j_k}(s). The bracket is uniformly bounded by a constant times sum_{m>=2}(log m)^(j_i+j_l)m^(-2). A finite union bound on collisions therefore proves B_j(1+delta) ~ delta^(-J) product_i (j_i-1)!.

The identity T^(-J)=Gamma(J)^(-1) integral_0^infinity u^(J-1)e^(-uT)du for T>0, Tonelli (nonnegative), and the tilted probability law give the exact integral
E_s F_j = [Gamma(J) zeta(s)]^(-1) integral_0^infinity u^(J-1) zeta(s+u) B_j(s+u) du.
For u>=eta>0, bound zeta(s+u)B_j(s+u) by sum_{n>=2} n^(-s-u)(log n)^J, since the unnormalized statistic <=T^J. Extract n^(-u/2) <= 2^(-u/2) and bound the remaining sum by sum_{n>=2} n^(-1-eta/2)(log n)^J. The tail integral is uniformly finite; division by zeta(s) sends it to zero. For u<=eta, the asymptotic of B_j and zeta uniformly approximates their product by product_i Gamma(j_i)*(delta+u)^(-J-1) with arbitrarily small relative error as eta,delta->0. Substitute u=delta v; the remaining integral is integral_0^infinity v^(J-1)/(1+v)^(J+1) dv =1/J (substitute v/(1+v)). Since delta*zeta(1+delta)->1, the stated formula follows.

## G3. Exact law of the limiting partition: random stick breaking

Let V_i be independent uniform [0,1] variables and W_i=V_i product_{h<i}(1-V_h). Their sum is 1 almost surely: expected remaining mass after k breaks is 2^(-k), and the residual is decreasing. Rank W_i in decreasing order to obtain the classical PD(1) partition.

A self-contained identification: for G_j=E F_j(W), split the distinct-index sum by whether one of its indices is the first stick. Conditional on V=V_1, the remaining partition equals (1-V) times an independent copy. Thus
G_j = G_j/(J+1) + sum_i [integral_0^1 v^(j_i)(1-v)^(J-j_i)dv] G_{j with i removed}.
G_empty=1. The beta integral equals j_i!(J-j_i)!/(J+1)!, so induction on r gives G_j=product_i (j_i-1)!/J!, exactly G2.

For rigor of distributional identification, rank the prime weights and pad with zeros. The decreasing sequence space K={1>=w_1>=w_2>=...>=0, sum w_i<=1} is compact in product topology (closed via all finite partial sums). Power sums P_k=sum_i w_i^k, k>=2, are continuous there because w_i<=1/i and the tail past N is <=(N+1)^(-(k-1)). Their products expand as finite sums of distinct-prime statistics: for each set partition of the factors, assign one distinct prime to each block and sum exponents inside a block. G2 thus determines every joint moment of P_k. These functions separate points of K: the probability measure mu_w=(1-sum w_i)delta_0 + sum_i w_i delta_{w_i} has moments of order k-1 equal to P_k; the moments determine this measure on [0,1] by polynomial approximation; its mass at x>0 divided by x is precisely the multiplicity of x. Stone-Weierstrass now proves weak convergence on K to the ranked stick-breaking law. No assumption about zeros was made.

Consequently C converges in law to C_infty=1-sum W_i^2 (the special value at n=1 has vanishing mass). For integer k>=1,
E U_infty^k = [1/(2k)!] sum_{pi partition of {1,...,k}} product_{B in pi}(2|B|-1)!.
In particular E U=1/2, E U^2=7/24, E U^3=(120+3*6+1)/720=139/720. These reproduce and extend M1. This identifies the entire limiting geometry; not merely a fitted distribution.

## G4. Near-null law and time decoupling

Let L=max_p w_p. Conditional on n>1 draw a prime with probability w_p and denote its mass by Y; set Y=0 at n=1. G2 with r=1 gives E_s Y^k->1/(k+1) for every positive integer k. Polynomial approximation proves Y converges in law to Uniform[0,1]. For x in (1/2,1), at most one w_p>x, hence
P_s(L>x)=E_s[1_{Y>x}/Y] -> integral_x^1 dt/t = -log x.
This also holds for the limiting stick partition by the same calculation. At the limit L>=U, so C<=eps forces r=1-L<=eps. Moreover 0<=sum(other weights)^2<=r^2, hence 2r(1-r)<=C<=2r-r^2. For 0<eps<1/2 use monotonicity on r<=1/2 to get
-log(sqrt(1-eps)) <= P(C_infty<=eps) <= -log((1+sqrt(1-2eps))/2).
The largest-weight law has no atoms above 1/2. The C law itself has no atoms: conditional on the independent residual square sum U', C_infty=1-V^2-(1-V)^2 U', a nonconstant quadratic of uniform V; any level has at most two solutions. Thus for each eps the arithmetic probability converges, and the near-cone fraction is asymptotically eps/2 as eps down to 0 (after s down to 1). Exactly null mass tends to zero: for n>1 it is the prime-power probability, [sum_p p^(-s)/(1-p^(-s))]/zeta(s) ~ delta log(1/delta), by the log Euler product and uniformly summable higher-power terms. The origin adds only 1/zeta(s).

There is also exact time tilting. For bounded continuous f of the ranked weights and v>=0,
E_s[e^(-v delta T) f(w)] = zeta(1+(1+v)delta)/zeta(1+delta) * E_{1+(1+v)delta}[f(w)]
-> (1+v)^(-1) E_PD(1) f.
This proves joint convergence of delta T to independent Exp(1) and ranked weights to PD(1): T marginal Laplace convergence gives tightness, K is compact, and the displayed products determine all joint subsequential laws by Laplace uniqueness and continuous functions on K. The time variable and normalized cone shape decouple in this unsigned critical scaling. It does NOT imply decorrelation of fixed-frequency complex prime phases.

## Scope and provenance
Related known mathematics: Arratia and Kochman, A Simple Direct Proof of Billingsley's Theorem, https://arxiv.org/abs/1401.1553; Arratia, Kochman and Miller, Extensions of Billingsley's Theorem via Multi-Intensities, https://arxiv.org/abs/1401.1555. Their abstracted setting concerns uniform bounded integers, not the exact zeta probability used above. The PD connection is classical; no claim of publication novelty for these results. The derivation here is self-contained for the grouped-prime zeta ensemble and uses only the Euler product and simple pole at 1. No physical spacetime, golden ratio, or RH implication follows. The cone statistics are unsigned, so even this full law cannot establish manager gate G1. It is a precise benchmark for any proposed phase-cancellation model.

## RESUME HERE
Manager/integration handoff: independently check G2 collision/tail proof, G3 moment separation, G4 near-null constants and time independence before integrating. Single next mathematical step for this lane: derive a finite exact transform of the unnormalized cone defect with multiplicative character phases, identify its analytic singularities and isolate the additional signed estimate it would need. Do not infer the estimate from the PD limit. No computation or CI receipt claimed for the present analytic derivation.


## Cycle 2 — 2026-12-01: phase-sensitive cone transform and exact zero-multiplicity detection

Status: analytic derivation G5–G7, independent audit pending. Preflight read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity (61459cfddab270c187cf628ed60b84749d290a0c), BOARD M2 (809fdef2bc5a986ea7bffa681c156f68173a9b8a), this file's previous blob (1d38f748d7cd71d9e0556ef016c3b826498837b4), ARITHMETIC_SPECTRUM (d35fcc2b56abcd48960d7e37536bce26382a6426), SPIRAL_INTERACTIONS (9d03488b621bdc0cf6fc84fcbd94f5e4dda44e71), and OBLIGATIONS/I1 (0aaf8b0fcc5c9be232ed42750d742e473c32727b). Recovered 30 Nov–1 Dec discussions contain the cone defect, the complex prime phase and unsigned law, but no prior complex cone-defect transform or multiplicity detection was found; not an exhaustive novelty search. No duplication of M2 rational frequencies or the signed prime-pair Gram lane.

### G5. The cone defect is an exact zero-sensitive Dirichlet observable

Use complex s=sigma+it (not the real squared-amplitude parameter of G2), X_p=v_p(n)log p and T=log n. Define ordered distinct-prime products
D_r(n)=sum_(p_1,...,p_r distinct) product_i X_(p_i), D_0(n)=1.
D_1=T and D_2=T²-sum X_p² is exactly the arithmetic null-cone defect. Each D_r is nonnegative, at most T^r for r>=1, and positive precisely on integers with at least r distinct prime divisors. In particular prime powers have D_2=0. Define F_r(s)=sum_(n>=1) D_r(n)n^(-s) in Re s>1; n^(-s)=exp(-sigma T)exp(-it T), so the observable uses the actual prime-generated phase, not the unsigned critical distribution.

For each prime let b_p(s)=log(p) p^(-s)/(1-p^(-s)). Finite valuation sums give sum_(k>=0) k log(p) p^(-ks)=(1-p^(-s))^(-1)b_p(s). Absolute convergence (majorize D_r by T^r, and the separated prime sums by their absolute-value versions at Re s) and the Euler product give
F_r(s)=r! zeta(s) sum_(p_1<...<p_r) product_i b_(p_i)(s).
Thus, writing A(s)=-zeta'(s)/zeta(s)=sum_p b_p(s) in Re s>1 and B_j(s)=sum_p b_p(s)^j,
**F_2(s)=zeta'(s)^2/zeta(s)-zeta(s) B_2(s).** (G5)
B_2 is holomorphic on Re s>1/2: for any compact subset with Re s>=a>1/2, |b_p(s)|<= (1-2^(-a))^(-1) log(p)p^(-a) and the square sum converges uniformly, by comparison to the integer series. Same-prime collisions are consequently an analytic correction exactly on the half-plane in which RH must exclude zeros. There is no assumption of RH in the continuation of F_2 as a meromorphic function there. Equivalently B_2=sum_(p,k>=2)(k-1)(log p)^2 p^(-ks); its repeated-prime terms must not be discarded. Direct finite convolution interpretation:
D_2(n)=sum_(d e | n, d=p^k,e=q^l,p!=q) Lambda(d)Lambda(e), k,l>=1 (ordered).
Indeed there are v_p(n)v_q(n) admissible pairs of exponents for each distinct ordered prime pair. This exhibits the precise cross-prime interaction and its arithmetic weights; no golden scale or random phases.

At an arbitrary zero rho of zeta in Re rho>1/2 with order m>=1 and zeta(s)=c(s-rho)^m+O((s-rho)^(m+1)), c!=0, the first term in G5 has leading coefficient m²c(s-rho)^(m-2). The correction vanishes to order at least m. Hence a simple zero gives a simple pole of F_2 with residue c=zeta'(rho), a double zero gives a finite nonzero value 4c, and a higher multiple zero gives a zero of order m-2. The quadratic defect alone is NOT a detector of all possible off-line poles; assuming simplicity would be an illicit extra premise.

### G6. Higher distinct-prime interactions repair the multiplicity blind spot

For a complex marker u define Q(n,u)=product_(p|n)(1+u X_p) (empty product 1). Its coefficient of u^r is D_r(n)/r!. The exact generating function is
**sum_(n>=1) n^(-s) Q(n,u) = zeta(s) exp(-u zeta'(s)/zeta(s)) C(s,u),**
where C(s,u)=product_p (1+u b_p(s)) exp(-u b_p(s)). (G6)
Initially Re s>1, for every fixed u, indeed the left series is absolutely and locally uniformly convergent on compact (s,u) sets there: majorize by n^(-Re s) product_(p|n)(1+|u| X_p), whose sum equals zeta(Re s) product_p(1+|u| b_p(Re s))<infinity by monotone finite Euler products. Factor local sums to get the identity.

C extends holomorphically jointly on Re s>1/2 and all u. On compact subsets the large-p factors equal 1+O(|u b_p|²) uniformly by Taylor expansion, and the square sum is uniformly convergent by G5; finite exceptional factors are entire in u and holomorphic in s. No division by a possibly zero factor occurs. This also proves C(s,0)=1 and its linear u coefficient is identically zero. Write C(s,u)=sum_(j>=0)c_j(s)u^j, c_0=1, c_1=0; the coefficients are holomorphic by Cauchy's formula. Thus every F_r continues meromorphically to Re s>1/2 as
F_r(s)=zeta(s) sum_(j=0)^r [r!/(r-j)!] c_j(s) A(s)^(r-j).
At a zero rho of multiplicity m, A(s)=-m/(s-rho)+O(1). The j=0 term has exact leading coefficient c(-m)^r (s-rho)^(m-r); all j>=2 are at least two powers less singular, and Taylor correction to j=0 can only affect higher powers. For r>=1, this proves:
- r<m: F_r has a zero of exact order m-r;
- r=m: F_r(rho)=c(-m)^m !=0;
- r>m: F_r has a pole of exact order r-m.
In particular the first order with a pole is r=m+1; its residue is c(-m)^(m+1), nonzero without any simplicity assumption. At the main pole s=1, A=1/(s-1)+O(1), so F_r has pole order r+1 with leading coefficient 1. This is separate from nontrivial zeros.

Even a single fixed nonzero u detects every zero in this domain in G6: at rho the factor exp(-u m/(s-rho)) has an essential singularity, while zeta times C is holomorphic with finite vanishing order locally. To exclude C(s,u) being identically zero for fixed u, take s real sufficiently large that sup_p |u b_p(s)|<1/2; then no factor vanishes and the normally convergent product with summable deviations is nonzero. Identity theorem implies finite vanishing order at each rho. Multiplying a function with an essential singularity by a nonzero holomorphic germ cannot remove its essential singularity. This is a detector, not an exclusion argument, and at s=1 the main singularity is also essential for nonzero u. Do not infer a zero-free domain merely from the convergence of C: the essential part is precisely the logarithmic derivative of zeta.

### G7. Normalizing individual logarithmic time does not erase the zero signature

For r>=1 and n>1 define f_r(n)=D_r(n)/T^r in [0,1], f_r(1)=0, and G_r(s)=sum_(n>=2) f_r(n)n^(-s). These are the all-ones mixed moments from G2, now used with complex phase rather than positive probability. For Re s>1, termwise differentiation gives G_r^(r)(s)=(-1)^r F_r(s), by absolute and locally uniform convergence. Equivalently G_r(s)=1/Gamma(r) int_0^infty v^(r-1) F_r(s+v)dv in that region (absolute Fubini via the real-part majorant). This integral is NOT asserted across horizontal paths through singularities. Instead the derivative relation permits local analytic continuation along paths in Re s>1/2 avoiding s=1 and the isolated zeta zeros, by taking successive primitives; branches may differ.

At a zero rho of multiplicity m and r>m, G_r^(r)(s) has leading Laurent term c m^r (s-rho)^(m-r). In a small slit disk write x=s-rho. The r-th derivative of x^m log x is m! (-1)^(r-m-1)(r-m-1)! x^(m-r). The lower Laurent singularities of G_r^(r) produce only log terms x^j log x with j>m after r integrations; holomorphic terms and integration constants are holomorphic. Thus each local branch has a nonzero leading logarithmic term
[c m^r (-1)^(r-m-1)/(m!(r-m-1)!)] x^m log x.
For the first detecting order r=m+1 this coefficient reduces to c m^(m+1)/m!. For simple zeros and the normalized ordinary cone defect r=2 the term is zeta'(rho)(s-rho)log(s-rho). A branch change adds holomorphic terms but cannot eliminate the logarithmic coefficient. Hence even the normalized bounded geometry retains a detectable zero signature when transformed with its true complex phases; its unsigned PD limit does not record it.

### Implications and exact remaining obstruction

The previous unsigned law describes real critical sampling only. G5–G7 are a rigorous bridge from the same prime-coordinate geometry to the nontrivial zeros; they require the infinite phase-weighted Dirichlet transform, not finite tests or a physical interpretation. Repeated-prime factors are holomorphic on the desired half-plane; the cross-prime piece retains the zeta singularities. But this is not a new proof of RH, or a claim of a new independent exclusion criterion: the singular term is still A(s). There is no unconditional estimate here forcing the cross-prime transform (after its main s=1 contribution) to extend regularly into Re s>1/2; claiming regularity from the same formula would be circular. In particular the positive coefficients before twisting only give absolute convergence for Re s>1 (at s=1 the positive F_r for r>=1 diverges by its established real pole). The complex cancellations cannot be inferred from positivity, distinctness, the PD limit or C(s,u). No change to shared G1 echo-tail obligation or proof spine. Handoff: these give the exact geometry-specific singularity orders to preserve in any phase cancellation bound; a quadratic-only pole test cannot silently assume zero simplicity.

External standard inputs: NIST DLMF 25.2.1, 25.2.6–7 and 25.2.11, https://dlmf.nist.gov/25.2 (Dirichlet series, meromorphic continuation, derivatives and Euler product); elementary normally convergent products, local complex integration and unique factorization. No claim of literature novelty. No numerical, native or CI receipt asserted for this analytic work. No physical gate, protected workflow, old project or other owner's file changed.

## RESUME HERE — cycle 2

Manager/integration/audit handoff: verify G5 absolute convergence, G6 normal product and exact zero orders, and G7 logarithmic coefficient (normalization retains, rather than removes, singularities). The single next geometry question is to seek a direct signed cross-prime cancellation estimate for finite logarithmic-time smoothing of D_2 and its higher interactions after subtraction of their actual s=1 main terms, without invoking the desired zeta zero-free region or a known RH-equivalent bound. Compare the resulting receiver with I1, rather than launch another independent criterion or duplicate the Bessel/high-denominator lane. If no bound follows, identify its arithmetic input precisely. G1 remains OPEN.
