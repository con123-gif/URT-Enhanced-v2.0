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
