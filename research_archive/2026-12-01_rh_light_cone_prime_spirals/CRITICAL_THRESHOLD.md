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


## C5 — 2026-12-01: exact signed-feedback countermodels, including a stable all-pass control

Status: exact analytic derivation, independent audit pending. No numerical or CI execution claimed, no literature-novelty claim. Preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; BOARD M2 809fdef2bc5a986ea7bffa681c156f68173a9b8a; I1/OBLIGATIONS 0aaf8b0fcc5c9be232ed42750d742e473c32727b; Z4/ZERO_EXCLUSION 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62; cone energy c457c368e7ec59c5a7a1e70e322506a230f95bd0; scattering 516b5fc00511ee3507e535e3731a21d30f3c1eed; prior owned C1–C4 1cc0107c9f6a207cd0be67e93e97d7edba4a49c2. Read current spiral lane S5–S7 too. Earlier discussions recovered via the prior report and manager's ledger; raw historical numerical receipts not used. Follow M2's critical-threshold handoff: test the signed feedback, not another RH-equivalent condition. Only the owned file is changed.

### C5a. The previous positive-coefficient control also obeys the exact causal feedback form

Use C3's F, beta in (1/2,1), gamma0>0, b_(p,k)>=0, and the same kernel K in Z1/I1. Let J_F(s)=LK(s)F(s)/F(s+1), and dR_F(u)=sum b_(p,k) delta_(k log p)(du)-e^u du. For Re s>1, F is nonzero there and the Euler series gives

log[F(s)/F(s+1)]=sum_(p,k) [b_(p,k)/(k log p)](1-p^(-k))p^(-ks),

where log means the convergent Euler-series logarithm. Exponentiation yields an absolutely convergent Dirichlet series with nonnegative coefficients a_F(n): locally expand the exponent in the variable p^(-s), all coefficients nonnegative, and then multiply absolutely. Thus j_F(T)=sum_(n<=exp T) a_F(n) K(T-log n) is a real continuous causal receiver of exponential order (e.g. for c>1 use sum a_F(n)n^(-c)<infty and bounded K). Its Laplace transform is J_F.

I1's same logarithmic differentiation, with zeta replaced by F and NO change in K or g, gives exactly

T j_F(T) = (j_F*dM_F)(T),  dM_F=(1-e^-u)dR_F + g(u)du,
g(u)=e^-u[2-1/(1+e^-u)].

This follows by absolute Fubini in Re s>1 and Laplace uniqueness; it is not a formal continuation of the separate forcing. In addition, the change in atomic cumulative weight through log X is O_beta(X^beta): |b_(p,k)-log p|<=2(log p)(p^k)^(beta-1), so Abel summation using psi(X)=O(X) gives the claim. Thus the broad PNT-scale signed centering remains valid for the modified atomic weights, and their diagonal energy has C3's same leading critical singularity.

Yet J_F has a genuine pole at s0=beta-1+i gamma0. Indeed, by the definition of F,
J_F(s)=H(s) prod_(sign=+,-) [zeta_P(s+2-beta+sign i gamma0)/zeta_P(s+1-beta+sign i gamma0)].
At s0 one numerator argument equals 1, the other 1+2i gamma0. The former has a pole; the latter is finite and nonzero by classical line-1 nonvanishing. The denominator arguments 0 and 2i gamma0 are finite values, possibly zero (which only increases the pole order). H(s0) is not zero by xi symmetry and nonvanishing outside its critical strip. So no cancellation of the new pole is possible. Any target tail bound on j_F would imply a holomorphic Laplace extension over this pole, by exactly the Cauchy-Schwarz implication of Z2; impossible. This control preserves the form of the signed feedback, positivity of the Euler coefficients, and broad-scale cancellation, but may have other unstable poles and does not preserve the completed functional equation or the all-pass norm. It is not a counterexample to a theorem using those additional properties.

### C5b. Stronger complementary control: preserve the functional symmetry, stability and exact total energy

Fix arbitrary beta in (1/2,1), gamma0>0, and let a=1-beta. Define the distinct artificial quartet Q={beta+i gamma0,beta-i gamma0,1-beta+i gamma0,1-beta-i gamma0}, P(s)=prod_(r in Q)(s-r). These are freely chosen counterexample parameters, not fits to zeta. P has real coefficients and P(1-s)=P(s). Put Xi_P(s)=xi(s)P(s), H_P(s)=Xi_P(s)/[(s+1)Xi_P(s+1)]=H(s)B_P(s), B_P(s)=P(s)/P(s+1).

The multiplier is a causal stable rational all-pass filter. Precisely, numerator roots are in Re s>0, denominator roots in Re s<0, and P(it)=P(1-it)=conj(P(1+it)), so |B_P(it)|=1. Since the roots are distinct, B_P(s)=1+sum_(r in Q)c_r/(s+1-r), c_r=P(r-1)/P'(r). Its inverse is the unit impulse plus r_P(u)=1_(u>=0) sum c_r exp((r-1)u). The latter is real and in L^1, bounded by C exp(-a u). Set h_P=h+r_P*h. Young's inequality makes it causal in L^2; its Laplace transform is H_P initially on Re s>1 and its Fourier boundary value is H_P(it) in L^2. The symmetry and nonvanishing on the boundary therefore imply, by Plancherel,

int_0^infty |h_P|^2 du = 1/2,    int_R h_P(v)h_P(v+t)dv = exp(-|t|)/2.

These are exactly the original all-pass total energy and autocorrelation. In particular all the second-order stationary Fourier magnitude data are identical, not merely close. The unconditional stretched-exponential tail estimate Z3, if used, also transfers: split the convolution at kernel argument T/2, use Minkowski on the tail and the L^1 norm of r_P on [0,T/2] times ||h 1_[T/2,infty)||_2, and on the complementary piece use ||r_P 1_[T/2,infty)||_1 ||h||_2. Neither estimate entails the target linear exponent.

Nevertheless H_P has a pole at s0=beta-1+i gamma0 (as well as its conjugate): P(s0+1)=0 simply, P(s0)!=0 since its roots have positive real part, and H(s0) is nonzero or itself has a pole. This immediately forbids E_P(T)=O(exp(-(1-epsilon)T)) for any 0<epsilon<2beta-1: choose a<b<(1-epsilon)/2, the claimed tail bound would imply int exp(2bT)|h_P(T)|²dT<infty by Tonelli, and Cauchy-Schwarz would give a holomorphic Laplace transform on Re s>-b. It cannot agree with H_P across the genuine pole at -a+i gamma0. The argument does not assume whether actual zeta zeros lie on the critical line. Thus exact all-pass energy and stability do not constrain the new resonance width to 1/2.

### C5c. Where the signed measure changes, and why broad-resolution estimates cannot distinguish it

The same stable control even preserves the FORM of I1 with the SAME g, by modifying only the continuum part of the signed measure, not a single prime atom. In Re s>1, set

S_Q(u)=sum_(r in Q) exp(r u)=2[exp(beta u)+exp((1-beta)u)] cos(gamma0 u),
dR_P(u)=dR(u)-S_Q(u)du.

Direct log differentiation gives

-H_P'(s)/H_P(s) = -H'(s)/H(s) + sum_(r in Q)[1/(s+1-r)-1/(s-r)].
Thus dM_P=(1-e^-u)dR_P+g(u)du and T h_P=h_P*dM_P exactly.

The last statement uses the same absolute convergence, Laplace differentiation and uniqueness as I1; h_P is continuous and of exponential order by its causal convolution representation. The correction is a signed density, real and O(exp(beta u)), not an additional prime atom. Its unweighted cumulative magnitude through log X is O_beta(X^beta), hence retains ordinary PNT centering and even the classical subexponential relative error bound. The atomic diagonal energy E(sigma) is unchanged exactly.

To quantify the failure of coarse signed estimates, use S3's box/triangle Gram identity with nu=exp(-u/2)1_I dR(u), I=(log X,log(2X)], and width l=1/H0<=1 (H0 denotes resolution, not the transfer function). Let G, G_P denote the two squared Gram norms (with dR or dR_P respectively). The difference of their square roots is bounded by the norm of the difference of the box-window functions. On I the absolute density change of nu is <=C X^(beta-1/2), so each clipped box integral changes by at most C l X^(beta-1/2), uniformly in phase center tau. The centers have support length <=log 2+l. Multiplication by sqrt(H0) yields

|sqrt(G_P)-sqrt(G)| <= C X^(beta-1/2)/sqrt(H0).

Compared with the broad uncentered coherent norm scale sqrt(X/H0) in S2/S6, this is smaller by O(X^(beta-1)), uniformly in H0>=1 and tau. It can be absorbed by a classical PNT-relative-error bound in S6a (enlarge the error parameter by C X^(beta-1)); S6a's derivation works for the perturbed signed primitive as well. Thus the signed coarse-scale estimates in themselves cannot distinguish this deliberately inserted off-line resonance. This is a quantitative perturbation test, not a numerical assertion about zeta.

### Scope and exact indispensable premise

C5a preserves nonnegative prime-power coefficients and the exact feedback mechanism, but not completed symmetry/stability. C5b/c preserves the completed symmetry, stability, all-pass boundary law, exact original prime atoms, and coarse continuum cancellation, but NOT the exact arithmetic forcing: its continuum differs from e^u by S_Q. Equivalently Xi_P is NOT xi of an Euler product with the exact zeta coefficients; P(s) is not an allowable arithmetic Euler factor. These are complementary controls, not a single counterexample satisfying every zeta premise. Neither refutes RH. They refute an inference relying only on the tested structural properties, including coarse signed estimates; a successful proof must exploit additional exact arithmetic constraints, rather than treating continuum centering as interchangeable up to a PNT-scale error. In particular the exact arithmetic I1 forcing and its actual signed receiver have not been disproved as a route. C1's analytic relation to actual zeta is unchanged. No new independent equivalence, no physical identification.

## RESUME HERE — C5

G1 remains OPEN. Send C5b/c to manager and integration as an adversarial test of any proposed uniform signed-feedback or finite-state leakage estimate. Single next mathematical action: seek a scale-resolved estimate on the ACTUAL dR=dpsi(e^u)-e^u du coupled to h which fails quantitatively for C5c's added density, rather than any estimate stable under this O(X^beta) perturbation. In particular, do not assume a bound on the separate forcing in the target half-plane (I1 already rules that out); use the exact arithmetic atomic-continuum relation before estimating the convolved output. Independent audit requested. Preserve previous project and all other lanes.
