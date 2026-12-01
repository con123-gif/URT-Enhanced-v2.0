# Critical threshold — diagonal energy, exact renormalization, and off-line-zero control (2026-12-01)

Independent RH light-cone / logarithmic-time / prime-spiral project; first redirected cycle. Status: exact analytic derivations C1–C4, independent audit pending; G1 OPEN. No numerical/Lean/CI test claimed. Read AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, docs/CONTINUITY_PROTOCOL.md blob 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md blob c3a5883fe802b5178b4b022c49185b0b08c1f13a, SPIRAL_INTERACTIONS.md blob 10545d3a3e4e5332518d8ab3dd07d376ea281efc, ARITHMETIC_SPECTRUM.md blob d35fcc2b56abcd48960d7e37536bce26382a6426, ZERO_EXCLUSION.md blob 32f19f869901d476572b425ea2e1c7f4d9b2757d. Owned file absent at initial directory listing. Recovered dated conversation: 30 Nov 17:46 and 18:23 established unsigned threshold and reported phase-delay variance; 1 Dec 13:17 peer signed window identity and constructive coherence obstruction; no earlier exact renormalization or analytic counterexample recovered. Prior numerical receipts not available and not used. Existing old project files/physical gates/workflows untouched. This project is not the old translation or standalone Mertens route.

## C1. Real critical energy is the leading pole of log-zeta curvature

Use z for the complex continuation variable, not the real spiral damping sigma. Define D(z)=sum_{p,k>=1}(log p)^2 p^(-kz), Re z>1. Then the user's E(sigma)=D(2 sigma) on sigma>1/2. Put L(z)=zeta'(z)/zeta(z). The Euler product gives
L'(z)=sum_{p,k>=1} k(log p)^2 p^(-kz).
Thus exactly
D(z)=L'(z)-Q(z),  Q(z)=sum_p (log p)^2 p^(-2z)/(1-p^(-z))^2.
For every compact set Re z>=a>1/2, |Q term| <= (log p)^2 p^(-2a)/(1-2^(-a))^2. Integer comparison proves normal convergence and holomorphy there, independently of RH. All differentiation on Re z>1 is justified by normal convergence. Q is precisely the higher-power multiplicity correction, not an omitted cross-prime term.

Writing delta=z-1 and zeta(1+delta)=1/delta+gamma-gamma_1 delta+O(delta^2), with gamma Euler constant and gamma_1 first Stieltjes constant in this sign convention, gives L'(z)=delta^(-2)-2gamma_1-gamma^2+O(delta). Consequently
E(sigma) = 1/(2sigma-1)^2 - 2gamma_1 - gamma^2 - Q(1) + O(2sigma-1)
as sigma decreases to 1/2. Q(1)=sum_p (log p)^2/(p-1)^2 finite. The leading pole and finite renormalized limit are unconditional and require neither RH nor PNT. By monotone convergence as sigma decreases to 1/2, the nonnegative series diverges there; for smaller real sigma use the equivalent sum over k of positive terms, which also diverges (at sigma<=0 each prime geometric series diverges; the rational formula is NOT the definition there). This is an exact threshold, not a zero-location conclusion.

A distinction with the manager's normalized cone statistic M1: under squared-amplitude weights P_z(n)=n^(-z)/zeta(z) for real z>1, independent valuations have geometric parameter r=p^(-z), so Var_z(log n)=sum_p (log p)^2 r/(1-r)^2=L'(z). In contrast, finite-prime phase amplitude A(theta)=sum_p log(p) p^(-sigma) exp(-i theta_p)/(1-p^(-sigma) exp(-i theta_p)) has zero mean and E_Haar |A|^2=sum_p (log p)^2 r/(1-r) where r=p^(-2sigma). Indeed the individual geometric harmonic expansions are absolutely convergent for each sigma>0, their harmonics are orthogonal, and distinct prime phases have product Haar measure. Hence Q(2sigma) is the exact difference between log-time variance and diagonal phase variance on sigma>1/2; they have equal leading poles but are different ensembles. Neither entails M1's cone ratio collapsing. For the real part of A, the variance is half the complex energy, since the mean of A^2 is zero. If a physical phase delay is defined as 2 Re A, its Haar variance is 2 E; physical identification is not supplied. For a finite deterministic time window one cannot replace the peer signed cross terms by Haar expectation uniformly in cutoff.

## C2. Where zero information actually resides, and an extra non-zero spectral pole

The continuation
D_ren(z)=D(z)-(z-1)^(-2)=L'(z)-(z-1)^(-2)-Q(z)
is meromorphic on Re z>1/2, holomorphic near z=1. At any zeta zero rho with Re rho>1/2, local factorization zeta(z)=(z-rho)^m g(z), g(rho)!=0, yields D_ren(z)=-m/(z-rho)^2+holomorphic. Q cannot cancel it. Conversely these are the only possible poles on that half-plane. By zeta's functional equation and nontrivial-zero symmetry, RH is equivalent to holomorphy of D_ren throughout Re z>1/2. This is a reformulation, NOT a proof: existence and boundedness of the real-axis finite part at z=1 do not establish holomorphy on this larger complex half-plane. Note the factor 2 in z=2sigma: the continuation's zero-related boundary corresponds to Re sigma=1/4, not the original summability threshold sigma=1/2.

One can even identify an unavoidable next pole that does not come from a zeta zero. Split off the k=2 term of Q by writing
D(z)=L'(z)-L'(2z)-R_3(z),
R_3(z)=sum_p (log p)^2 sum_{j>=3} [(j-1)-1_{2|j} j/2] p^(-jz).
Here L'(2z) means derivative evaluated at 2z, not a chain-rule derivative. For a>1/3 the j-tail in absolute value is bounded by C_a p^(-3a), so R_3 is holomorphic on Re z>1/3. At the real point z=1/2, zeta(1/2)!=0 (for 0<x<1, the alternating Dirichlet eta sum is positive and zeta(x)=eta(x)/(1-2^(1-x))<0). Thus L'(z) is regular there, while L'(2z) has principal part 1/(2z-1)^2. The actual meromorphic continuation of D has principal part -1/[4(z-1/2)^2]. This is a negative double pole generated by prime-square multiplicity removal, not a zero or a physical instability. Any continued-energy model must distinguish these mechanisms. This identity also remains valid on Re z>1/3 as a meromorphic identity, not as an extension of the original nonnegative sum.

## C3. Explicit counterexample with nonnegative prime-power log-derivative weights

Fix arbitrary beta in (1/2,1) and real gamma0>0; no fitting. Choose a finite prime cutoff P so that 2 p^(beta-1)<=1 for all p>P. Define zeta_P(w)=zeta(w) prod_{p<=P}(1-p^(-w)), the Euler product over remaining primes for Re w>1. Define the meromorphic function
F(s)=zeta(s)/[zeta_P(s+1-beta-i gamma0) zeta_P(s+1-beta+i gamma0)].
It has real-conjugate symmetry, a pole at s=1 (both shifted arguments have real part 2-beta>1), and zeros at beta +/- i gamma0: the corresponding shifted factor has a simple pole at 1 with nonzero finite-factor product, the other shifted factor is nonzero and finite on Re w=1 at nonzero height (classical zeta nonvanishing there; finite factors are nonzero). The numerator has no pole at either point. Any numerator zero reinforces the forced zero. F is not asserted to satisfy zeta's completed functional equation or entire-completion properties.

For Re s>1 its logarithmic derivative is a genuine prime-power Dirichlet series
-F'(s)/F(s)=sum_{p,k>=1} b_{p,k} p^(-ks),
b_{p,k}=log p for p<=P,
b_{p,k}=log p [1-2 p^(-k(1-beta)) cos(k gamma0 log p)] for p>P.
All coefficients are real and nonnegative by the cutoff choice. They are at most 2 log p and approach log p in relative size uniformly as p grows. Thus the diagonal energy of this function's OWN logarithmic derivative, not the energy of an unrelated original prime sequence, is D_F(z)=sum b_{p,k}^2 p^(-kz) for Re z>1. Its difference from D has the normally convergent expansion
D_F(z)-D(z)=sum_{p>P,k>=1}(log p)^2[-4p^(-k(1-beta)) cos(k gamma0 log p)+4p^(-2k(1-beta)) cos^2(k gamma0 log p)]p^(-kz).
For Re z>=a>beta the absolute tail is bounded by C_{a,beta} sum_p (log p)^2 p^(-(a+1-beta)), finite by integer comparison. It follows D_F(z)-D(z) holomorphic on Re z>beta, in particular near z=1. D_F has the SAME double-pole coefficient 1 and a finite renormalized real-axis limit there, and its positive-series summability threshold in sigma is exactly 1/2 by monotone convergence and comparison (for sigma>0). Yet F has explicitly off-critical-line complex zeros. This refutes the proposed general inference from critical diagonal threshold, leading asymptotic, real finite renormalized limit and even nonnegative prime-power logarithmic derivative coefficients to zero location. It does not refute RH, or a proof using additional zeta-specific functional equation or signed arithmetic identities. The control explains why an estimate of renormalized diagonal energy only on the real axis cannot pay G1.

## C4. Exact signed log-time content, not a new conjectural closure

With u>=0, dpsi(e^u)=sum_{p,k>=1} log p delta_{k log p}(du) (no atom at u=0), put dq(u)=sum_{p,k>=2}(k-1)(log p)^2 delta_{k log p}(du). Then on Re z>1, absolutely,
D_ren(z)=int_0^infty e^(-zu) u [dpsi(e^u)-e^u du] - int_0^infty e^(-zu) dq(u).
The continuum integral is exactly 1/(z-1)^2. The q transform is Q(z), already controlled in Re z>1/2. Thus after the unsigned energy has been renormalized the only potentially nonholomorphic contribution there is a *signed* prime-minus-continuum log-time measure. It is the same arithmetic residual entering peer S3 and log-time W, with an extra factor u. There is no bound on that signed residual from positivity of D or from the geometric cone identity. This gives a precise receiver for a future phase-sensitive estimate, not a standalone Mertens reduction or a new competing queue.

Sources: NIST DLMF 27.4.3 and logarithmic derivative 27.4.12, https://dlmf.nist.gov/27.4 ; Laurent expansion and zero properties https://dlmf.nist.gov/25.2 and https://dlmf.nist.gov/25.10 ; standard zeta functional equation https://dlmf.nist.gov/25.4 ; peer BOARD M1, S1–S3 and ZERO_EXCLUSION Z1–Z3 at pinned blobs above. C1–C4 are derived analytically, not based on fitted parameters, simulations, native Lean or a CI run. No literature-novelty claim.

## RESUME HERE

Single next mathematical action: use the exact signed log-time measure in C4 and the peer S3 triangular Gram identity to seek a bound on the cross-term after centering, not an estimate of D alone; coordinate with CONE_ENERGY and LOG_TIME, who own their distinct files. In particular determine whether a covariance inequality survives the explicit control F in C3; if it does, it cannot be a general zero-exclusion estimate without additional hypotheses. G1 remains OPEN. Preserve all prior work. No physical or RH closure claimed.
