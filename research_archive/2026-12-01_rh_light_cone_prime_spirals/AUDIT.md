# Independent Audit — A1: critical cone law and quantitative approach
2026-12-01. New independent RH project only. Scope: exact analytic audit of M1/G2-G4 and new finite-distance asymptotic, not RH. AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity blob 61459cfddab270c187cf628ed60b84749d290a0c; BOARD.md blob c3a5883fe802b5178b4b022c49185b0b08c1f13a; PRIME_GEOMETRY.md blob 1d38f748d7cd71d9e0556ef016c3b826498837b4; ZERO_EXCLUSION.md blob 32f19f869901d476572b425ea2e1c7f4d9b2757d; SCATTERING.md blob 03f29894f201e1a6fd4e21851098c410f25a5c8a read. Initial directory listing had no AUDIT.md. Personal-context recovery of 1 Dec 13:12 and 13:22 discussions confirms M1/G2-G4, not a finite-distance correction; raw prior numerical receipts not recovered. Prior reconstruction/physical work remains unchanged. No historical source files, workflows, or other lanes edited.

## A1a. Audit of M1 and G2-G4: AGREE
Use real s=2 sigma=1+delta>1, P_s(n)=n^(-s)/zeta(s). Set T=log n, R=sum_p (v_p(n)log p)^2, U=R/T^2 for n>1 and U(1)=0, C=1-U on n>1 and C(1)=0. Distinguish real probability s from complex zeta argument. For fixed integer j>=1 the Euler law gives
b_j(p,s)=(log p)^j (p^(-s)+O_j(p^(-2s))).
The error is uniform in s>=1 by geometric summation at q<=1/2. Derivatives of the k>=2 terms of log zeta(s) are dominated by sum_p log^j(p) sum_{k>=2} k^(j-1)p^(-k), finite since this is O_j(sum_{m>=2}log^j(m)m^(-2)). The analytic log of (s-1)zeta(s) around 1 exists by its nonzero value 1. Hence A_j=sum b_j=(j-1)!delta^(-j)+O_j(1). No zero-free strip, PNT or RH hypothesis is hidden here.

Independence implies E R^2=A_4+A_2^2-sum_p b_2(p,s)^2=7delta^(-4)+O(delta^(-2)); the removed square sum is uniformly bounded. For any fixed j>=1 and any statistic Q(n) with 0<=Q(n)<=T^j, Q(1)=0, Tonelli gives
E_s[Q/T^j]=1/(Gamma(j)zeta(s)) integral_0^infinity u^(j-1) sum_{n>=2} n^(-s-u) Q(n) du.
At u>=eta>0 the sum is bounded by 2^(-u/2) sum_{n>=2} n^(-1-eta/2)(log n)^j, which is finite. This proves the manager's required uniform tail domination including the large-u endpoint; at u=0 the fixed s>1 integrability is elementary. After u=delta v the local integral gives beta(j,1)=1/j. Thus E U ->1/2, E U^2 ->7/24, Var U ->1/24. C has same limiting variance since P_s(1)=O(delta). The exception n=1 cannot be silently set to 1-U when using exact finite-s formulas.

G2 collision bound valid: replace one equality p_i=p_l by sum_p b_{j_i}b_{j_l}=O(1), unrestricted others. Ordered distinct indices matter: no extra r! denominator. G3 stick-breaking recurrence, beta coefficients and power-sum separation by mu_w all correct; dust at 0 is recovered by zeroth total mass, so compact space argument does not require sum w_i=1 before passing to limit. The cubic moment 139/720 is correct. G4 size-biased law is valid only with weights grouped by prime and the event threshold x>1/2 (unique qualifying prime); the near-null sandwich uses U<=L and 0<=sum_{others}w_p^2<=r^2, r=1-L. The claimed limiting probability epsilon/2 follows from both endpoint logarithms. Conditional quadratic has nonzero quadratic coefficient -(1+U'), so no atoms. Time-tilt factorization holds for v>=0, bounded continuous f; uniqueness of Laplace laws on nonnegative time plus compact partition space suffices. AGREE in these scopes. No convergence of complex phases or physical Lorentz dynamics follows.

## A1b. New delta: first logarithmic correction to the cone moments
Let gamma_E be Euler's constant, not a fitted quantity. For fixed k>=1 define J=2k and
c_k=sum_{pi partition of {1,...,k}} product_{B in pi}(2|B|-1)!,
m_k=c_k/(2k)!.
Then as delta=2sigma-1 ->0+,
**E_s[U^k] = m_k + 2k gamma_E m_k delta log(1/delta) + O_k(delta).**
This is stronger than the previously recorded moment limit. Derivation: expand R^k by equality classes of its k prime indices. For any set partition, exponent j_B=2|B|>=2. The unrestricted product of A_{j_B} equals (product (j_B-1)!) x^(-J)+O_k(x^(-J+2)) with x=s-1, because each A_j differs from its leading term by O(1). Removing equal-prime collisions changes the expression by O_k(x^(-J+4)) whenever at least two blocks exist (the paired exponent sum >=4); no collisions for one block. In particular
E_{1+x}[R^k] = c_k x^(-J)+O_k(x^(-J+2)).
Multiply by zeta(1+x)=1/x+gamma_E+O(x) to obtain
zeta(1+x) E_{1+x}[R^k]=c_k x^(-J-1)+gamma_E c_k x^(-J)+O_k(x^(-J+1)).
Use A1a integral with Q=R^k<=T^J and x=delta+u. On 0<=u<=eta (fixed sufficiently small), the remainder has bounded integral: u^(J-1)/(delta+u)^(J-1)<=1. The tail u>=eta is uniformly O(1) by A1a. The leading integral may be extended to infinity with O(1) error and equals 1/(J delta). The second integral is log(1/delta)+O_eta,J(1): subtract 1/(delta+u), and bound the absolute difference by (J-1)delta/(delta+u)^2 using 1-(1-y)^(J-1)<=(J-1)y. Finally 1/zeta(1+delta)=delta+O(delta^2); dividing by Gamma(J) yields the formula with c_k/Gamma(J)=J m_k. All O constants are for fixed k and delta->0+; no uniformity in growing k claimed.

Special cases:
E U = 1/2 + gamma_E delta log(1/delta)+O(delta).
E U^2 = 7/24 + (7 gamma_E/6) delta log(1/delta)+O(delta).
Var U = 1/24 + (gamma_E/6) delta log(1/delta)+O(delta).
E C = 1/2 - gamma_E delta log(1/delta)+O(delta).
Var C = 1/24 + (gamma_E/6) delta log(1/delta)+O(delta).
For the last two statements use C=1-U-1_{n=1}; its mean shift relative to 1-U is -P_s(1), its variance shift O(P_s(1))=O(delta) by boundedness. The product of two delta log terms is O(delta) since delta log^2(1/delta)->0. Thus for sufficiently small positive delta the cone defect mean lies below its critical limit and its variance above its critical limit. This is a mathematically controlled direction of approach, not a numerical fit. Euler's constant appears through the Laurent regular part at the pole, not a golden-ratio phase.

Adversarial consequence: a model which claims a deterministic cone collapse or an analytic Taylor series of these moments through s=1 is false in the stipulated unsigned ensemble. The nonzero delta log term forces a divergent one-sided difference quotient even though the moments have finite limits. It does not prove that phase-sensitive observables share this singularity, nor does it exclude off-critical zeta zeros. No claim of publication novelty. Analytic derivation checked line by line; no finite numerical run, Lean/CI receipt or physical gate closure claimed.

## RESUME HERE
M1/G2-G4 independently approved within their unsigned scopes; integration owns any manuscript changes. G1 remains OPEN. Next audit action: challenge the causal all-pass leakage upper-bound proposal when supplied, checking that any claimed phase-sensitive estimate does not simply assume a fixed zero-free strip or equivalent weighted L2 condition. In particular audit the difference between a finite inner-factor lower-tail bound and a uniform infinite-product upper bound. Do not redo the unsigned geometry or old reconstruction. Previous source files unchanged.
