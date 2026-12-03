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


## C6 — 2026-12-01: identical local wave statistics can hide a quantitatively slow coherent level

Status: analytic derivation, independent audit pending. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, C2 CONE_ENERGY 25fb19da05c2f663ab73dde13131d3d24ea7bcf9, S8–S10 SPIRAL_INTERACTIONS 8fcffb3976ce3136505401cd759c97c932b81, integration OBLIGATIONS 586eeadae509eb834f3b5cdd0c851b4d07623205 and previous C1–C5 above. Recovered dated 1 Dec discussions: manager 15:18 fixed-radius fluctuation law; cone 14:49 mesoscopic approximation; integration 14:58 proposed full lower bound; previous own 14:41 all-pass control. None of these retrieved records supplied the quantitative pole-to-local-level result below. No raw historical numerical receipts used. No new computational/CI or literature-novelty claim. M3/C2/S9 estimates are used with their stated audit status, not promoted by this note. This is the manager's M3 adversarial handoff, not a new RH criterion.

### C6a. All-pass modification preserves the complete fixed-radius increment law

Take the actual H, h and the C5b polynomial P with beta in (1/2,1), gamma0>0. Put a=1-beta, d=h_P-h=r_P*h (zero-extended causal functions). Here r_P(u)=1_{u>=0} sum_(q in Q) c_q exp((q-1)u) as in C5b. As a distribution r_P'=r_P(0+) delta_0+1_{u>0} sum c_q(q-1) exp((q-1)u). Its regular part belongs to L^1. Thus d belongs to the Sobolev space H^1(R) and
  ||d'||_2 <= (|r_P(0+)|+sum_q |c_q(q-1)|/(1-Re q)) ||h||_2 =: M_P < infinity.
Young's inequality justifies the derivative identity in L^2, without any future-decay assumption. Also r_P(0+)=-4 from P(s)/P(s+1)=1-4/s+O(s^-2); the coefficients c_q sum to -4.

Write f(y)=h(log y), f_P(y)=h_P(log y), D_P(y)=d(log y). For every Y>=1, r>=0, set delta=r/Y. In logarithmic time the shift is log(1+r/y)<=delta on y in [Y,2Y]. Cauchy–Schwarz for the absolutely continuous representative of d gives
  |D_P(y+r)-D_P(y)|² <= delta int_(log y)^(log y+delta) |d'(v)|² dv.
Integration in dy/y and Fubini then give
  int_Y^(2Y) |D_P(y+r)-D_P(y)|² dy/y <= (r/Y)² M_P².       (C6.1)
Consequently the difference of the two normalized increment norms (each multiplied by sqrt Y) is at most r M_P/sqrt Y. For every FIXED r>0, if M3.1 holds for f, it holds for f_P with the EXACT SAME V(r), hence the same small-r limiting coefficient C_* in M3.2. Indeed take the norm difference before passing to the limit. No uniform interchange of the r and Y limits is claimed. The same estimate holds for growing r=o(sqrt Y) in the sense of a vanishing normalized norm difference, without asserting the existence of an increment limit for moving r.

For C2's mesoscopic radius L=sqrt(floor sqrt Y) and averaging A_Y, Minkowski yields ||D_P-A_Y D_P||_(L²(dy/Y,[Y,2Y])) <= sqrt(2) M_P L/Y = O_P(Y^-3/4). Thus C2.5 transfers to f_P with averaged receiver A_Y(R_D+D_P) and the same O(log²Y/Y) squared error. This is NOT a claim that the modified receiver has the same arithmetic divisor formula: D_P is an extra smooth component, exactly the part the averaging estimate alone cannot rule out. All the low-wave terms of the actual C2 split can be kept unchanged; the extra component resides in the coherent remainder.

### C6b. The paid signed time-smoothing error is also insensitive to this modification

Use dM_P=dM-(1-e^-u) S_Q(u)du from C5c. Every actual prime atom and its weight (1-1/n)Lambda(n) is unchanged. The new continuous density on [j,j+1) is still bounded in absolute value by C_P e^j since beta<1. Apply S9's partition and box widths delta_j=exp(-T-j-2) to dM_P instead of dM, and denote the resulting smoothed density by m_(P,T). In S9's proof the zero-mass primitive for each shell has unchanged atomic squared norm delta_j/12 times the sum of squared weights; its continuous squared norm is bounded by C_P delta_j² e^(2j). The overlap argument is unchanged, giving O_P(T² exp(-T)) for the squared total primitive norm. S8c is valid for h_P as well as h, because both have exactly the multiplier magnitude (1+t²)^(-1). Causality and the exact feedback T h_P=h_P*dM_P give
  int_T^(2T) |h_P(u)-(h_P*m_(P,T))(u)/u|² du <= C_P exp(-T).  (C6.2)
All the paid smoothing error, exact global rank-one Gram identity for any fixed finite forcing, and original diagonal energy E(sigma) therefore coexist with artificial off-line poles. The actual signed measure is not preserved, so this is a counterexample only to relying on these coarse properties and approximation estimates, not to a proof of the actual signed projected bound.

### C6c. Quantitative pole obstruction survives both kinds of smoothing

The following elementary local-energy lemma is useful for distinguishing the paid error from the coherent level. Let v be causal and in L², with a Laplace transform V(s) on Re s>0 admitting a meromorphic continuation across s0=-a+i gamma0, 0<a<1/2, on a connected region containing Re s>-a and a neighborhood of s0 (poles elsewhere are allowed). Suppose the pole at s0 has order m>=1 and leading coefficient C_m=lim_(s->s0)(s-s0)^m V(s)!=0. Fix b=log 2. Then
  limsup_(n->infinity) exp(2a n b)/(n b)^(2m-2)
     int_(n b)^((n+1)b) |v(u)|²du >= b exp(-2ab) |C_m|² / Gamma(m)².    (C6.3)

Proof. If the limsup L is infinite there is nothing to prove. Otherwise for any eta>0 all sufficiently late blocks have energy at most (L+eta)(nb)^(2m-2) exp(-2a nb). Cauchy–Schwarz on each block gives, for 0<delta<a,
  int_(nb)^((n+1)b) |v(u)| exp((a-delta)u)du
   <= sqrt(b) exp(ab) sqrt(L+eta) (nb)^(m-1) exp(-delta nb).
This bound also establishes normal convergence of the Laplace integral on Re s>-a, hence agreement with the meromorphic continuation by the identity theorem (any other pole in that open half-plane would already contradict the finite L assumption). The finite initial interval has bounded contribution at s0+delta. Multiply the absolute bound for V(s0+delta) by delta^m and let delta decrease to zero. The elementary Riemann sum delta^m sum_(n>=1)(nb)^(m-1) exp(-delta nb) tends to Gamma(m)/b. This gives |C_m|<=exp(ab) Gamma(m) sqrt((L+eta)/b). Let eta decrease to zero and square. No assertion of a lower bound on every block, and no hypothesis about other resonances.

Apply this lemma both to v=h_P and v=d=h_P-h. In each case the transform contains a genuine pole at s0: H(s0) has no zero because xi(s0)=xi(1-s0) is nonzero for Re(1-s0)>1; it is either finite nonzero or has a pole. The factor B_P or B_P-1 has a simple pole at s0 with the same residue c_(beta+i gamma0). If H has a pole of order k there, m=k+1, otherwise m=1. The same C_m applies to both transforms, since H is of strictly smaller pole order. All functions are meromorphic globally; no RH or zero-simplicity assumption.

Hence there are arbitrarily late dyadic-radius windows with squared norm at least c_P (log Y)^(2m-2) Y^(-2a), for both h_P(log y) and D_P(y) (the subsequences need not coincide). Since 2a<1 this is larger than log²Y/Y by an unbounded factor along those windows. By the triangle inequality, the same lower order along a subsequence survives averaging the modified coherent receiver in C6a. It also survives replacing h_P on [T,T+b] by the smoothed feedback output in C6b, since that short interval is contained in [T,2T] for T>=b and the O(exp(-T)) squared error is negligible relative to the pole scale. More precisely any constant strictly below the square root of the positive right side of C6.3 is a lower bound on the corresponding normalized norm along an infinite subsequence (after shrinking it to absorb the vanishing normalized errors). This is a quantitative obstruction to deducing a level estimate from increment laws, exact all-pass norms and paid approximation errors alone. It strengthens C5's mere incompatibility with an exponential tail upper bound.

### C6d. Exact arithmetic calibration that actually distinguishes the receivers

The modified continuum is not an admissible free choice. On the atom-free initial interval (0,log 2), actual h=K exactly by the totient series. The kernel formula gives K(t)=2 sqrt(2t)+O(t^(3/2)) as t decreases to zero. Since r_P(t)=-4+O_P(t) for t>0 small,
  h_P(t)-h(t)=-(16 sqrt(2)/3) t^(3/2)+O_P(t^(5/2)).
This follows by integrating the leading terms in r_P*h; the coefficient is independent of the locations of the artificial quartet. Also dM_P-dM=-(1-e^-u) S_Q(u)du=(-4u+O_P(u²))du on this interval, whereas the actual dM density is exactly 1-e^u+g(u). Thus the perturbation is distinguished by exact atom-free continuum calibration, not by the critical diagonal threshold or stationary wave spectrum. This local identity disqualifies this rational counterexample in the real arithmetic problem; by itself it does NOT supply the late-time level inequality or rule out actual zeta off-line zeros.

For completeness, within this class, keeping the ENTIRE exact feedback measure while changing H by a rational factor B is impossible: on Re s>1 the two feedback equations give -H'/H=- (HB)'/(HB) wherever both are nonzero; hence B'=0 on an open set and B is constant. Unit high-frequency normalization then forces B=1. This is an identifiability observation, not a stability estimate for approximate feedback or a new RH criterion.

## RESUME HERE — C6

G1 OPEN. C6.1–3 show precisely why the manager's full fixed-radius fluctuation law, C2 mesoscopic error and S9 paid signed smoothing cannot by themselves constrain the coherent late level: all survive an artificial slow pole with quantitatively visible subsequence energy. The missing bound has to use the actual arithmetic density and actual signed coefficient/receiver relation, not just a robust all-pass or local regularity property. Single next action: seek a quantitative estimate for the exact late projected signed feedback that exploits the calibrated atom-minus-continuum measure before taking norms, and explicitly fails for the added density in C5c. Ask independent audit of C6.3 and the C2/S9 transfer. No claim of RH closure, physical correspondence, numerical execution, or literature novelty. Only this owned research note changed; old project, peer files, gates, and workflows left intact.


## C7 — 2026-12-01: the M4 coherent scalar retains the counterfeit resonance, and its exact projected feedback defect detects it

Status: exact analytic derivation, independent audit pending. No numerical/CI execution, no literature novelty or physical identification. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819; integration OBLIGATIONS 666ed1e1453b24e1657a754eb7521577ca451833; peer SPIRAL_INTERACTIONS S11–14 9b727ed12c019df82bf7505d24232656bdf3ef5c; own C1–C6 f7d4ca2421bc82ae26965d7302581811aad904df. Recovered prior discussion in current thread and manager's ledger; historical raw computational receipts not used. M4's frequency truncation is still pending independent audit; only its explicit window and transform, independently checked here, are needed for the new obstruction. This is the manager's M4 critical-threshold handoff, not a separate root criterion.

### C7a. Quantitative obstruction for the actual M4 test, even after all-pass spectral filtering

Write b=log 2, w=M4's compact convolution density, W(s)=int_0^b w(u) exp(su)du. Extend h and h_P by zero before time 0, and define on the entire real line
  G(T)=int_0^b w(u)h(T+u)du,
  G_P(T)=int_0^b w(u)h_P(T+u)du.
Thus G(T)=U(exp T) for T>=0, both functions vanish before -b, and both lie in L² by Young. Their bilateral Laplace transforms on Re s>1 are W(s)H(s) and W(s)H_P(s), respectively. Absolute Fubini follows from compact w and the exponentially weighted L¹ convergence of h and h_P there. This uses the negative-time strip [-b,0] instead of an entire initial-correction term. The exact multiplier is W(s)=prod_j[(exp(s l_j)-1)/(s l_j)], with l_j=b/(zeta(2)j²). The product is nonzero on Re s<0, since each factor is nonzero and their deviations from 1 are summable locally uniformly.

The stable filter r_P from C5b commutes with this whole-line forward average:
  G_P-G = r_P*G.
Indeed w reflected and r_P are in L¹, so convolution is associative on L². The global Fourier magnitudes remain exactly identical AFTER the M4 test: |Ghat_P(t)|²=|Ghat(t)|²=|W(it)|²/(1+t²). In particular their entire stationary autocorrelations coincide (Plancherel), not just the total norm. This does not assert the same positive-time-only autocorrelation.

Let s0=beta-1+i gamma0=-a+i gamma0, 0<a<1/2, be the inserted pole of B_P=P(s)/P(s+1). H(s0) cannot vanish: xi(s0)=xi(1-s0) is nonzero since Re(1-s0)>1. Thus H_P has a pole of order m>=1 there, one higher than any pole of H there. Denote C_m=lim_(s->s0)(s-s0)^m H_P(s)!=0. Both H_P and H_P-H have the same leading pole coefficient. Consequently G_P and G_P-G have transforms with order m pole and coefficient W(s0) C_m.

A useful pointwise Abel lemma: let f be locally integrable on [-b,infinity), zero earlier, have an absolutely convergent Laplace transform for Re s>c and a meromorphic continuation to a connected region including Re s>-a and a neighborhood of s0. If the pole at s0 has order j>=1 and leading coefficient C!=0, then
  limsup_(T->infinity) exp(aT)|f(T)|/T^(j-1) >= |C|/Gamma(j).    (C7.1)
If the limsup L is finite, the bound |f(T)|<=(L+eta)T^(j-1)exp(-aT) holds for large T (for an a.e. representative one may use essential limsup). It makes the defining transform holomorphic for Re s>-a and identical to the given continuation. At s0+delta, delta>0, the compact initial interval contributes O(1) and the late part is bounded by (L+eta)Gamma(j)delta^-j. Multiply by delta^j, let delta decrease to zero, and then eta decrease to zero. Infinite limsup is immediate. The argument needs no separation from other poles. All receivers here are continuous, and all continuations meromorphic globally.

Apply this to both G_P and D=G_P-G to get
  limsup_(T->infinity) exp(aT)|D(T)|/T^(m-1) >= |W(s0)C_m|/Gamma(m)>0,   (C7.2)
and the same lower bound for G_P. Thus the specific M4 scalar preserves the deliberately inserted slow coherent mode quantitatively, even though the global smoothed spectral energy and autocorrelation coincide. The pole rate in radius is Y^(-a)(log Y)^(m-1) along arbitrarily large Y, slower than Y^(-1/2+epsilon) for epsilon<1/2-a.

If M4.1 is accepted, its fast-mode deletion yields G(T)=U_R(exp T)+e(T), R=T^4, e(T)=O_A(exp(-AT)) for every A>0. It follows immediately that G_P(T)=U_R(exp T)+D(T)+e(T) with exactly the same omitted-wave error. This is NOT a claim that G_P has the arithmetic divisor formula; D is an additional coherent component and must be retained. Merely proving the fast-wave error small cannot control it. The actual Z_N plus slow arithmetic weights in M4 are indispensable. Neither the original H nor the actual U is asserted to have an off-line pole.

### C7b. Exact projected signed-feedback defect, including the window derivative

Use I1's actual signed feedback measure M=dM=(1-exp(-u))[dpsi(exp u)-exp(u)du]+g(u)du on u>=0, g(u)=exp(-u)[2-1/(1+exp(-u))]. Write M_P=M+Delta M, Delta M=-(1-exp(-u)) S_Q(u)du, where S_Q=sum_(q in Q) exp(q u) is the exact C5c continuum change. All prime atoms are untouched. Define G_1(T)=int_0^b u w(u)h(T+u)du, and G_(P,1) analogously. Their bilateral transforms are W'(s)H(s) and W'(s)H_P(s).

The actual and perturbed forward projections satisfy exactly
  T G(T)+G_1(T) = (G*M)(T),
  T G_P(T)+G_(P,1)(T) = (G_P*M_P)(T).                          (C7.3)
Convolutions here are well-defined locally since the projected functions vanish before -b, and the measures are locally finite supported on [0,infinity). Derive directly by averaging the causal I1 equation at T+u (valid also at negative times with zero extension), interchange the finite local integrations, and move the u h term to the left. Dropping G_1 would be an incorrect time shift. Equivalently, on Re s>1 the transform of the left side is -W(s)H'(s); the W' H terms cancel exactly before norms. No use of a divergent prime expansion at s0.

Define the defect of the counterfeit when tested against the ACTUAL calibrated measure:
  J_P(T)=T G_P(T)+G_(P,1)(T)-(G_P*M)(T) = (G_P*Delta M)(T).
The corresponding defect of the genuine G is identically zero. On Re s>1,
  L_bilateral J_P(s)= W(s)H_P(s) [-B_P'(s)/B_P(s)].
This follows from -H'/H=L M and -H_P'/H_P=L M_P, or by directly transforming Delta M. At the inserted s0, B_P has a simple pole, so -B_P'/B_P=1/(s-s0)+holomorphic. The projected defect therefore has pole order m+1 and leading coefficient W(s0) C_m. Applying C7.1 once more,
  limsup_(T->infinity) exp(aT)|J_P(T)|/T^m >= |W(s0)C_m|/Gamma(m+1)>0.    (C7.4)
Even AFTER division by T this exact defect has the same slow exponential scale as the artificial resonance. It cannot be a harmless O_epsilon(exp(-(1/2-epsilon)T)) projected error for epsilon<1/2-a. These are subsequence lower bounds, not pointwise asymptotics or lower bounds in every interval. They identify a concrete obstruction to treating continuum calibration errors as negligible after the M4 projection merely because their relative PNT size is small. It is an analytic result, not a simulation.

A local check of the same exact distinction: for T=-b+v with v>0 sufficiently small, 0<T+u<=v on the active portion of the window. C6d gives h_P(t)-h(t)=-(16 sqrt(2)/3)t^(3/2)+O_P(t^(5/2)), and h_P(t)=2sqrt(2t)+O_P(t^(3/2))>0 there. Hence G_P(T)<G(T) and G_P(T)>0 for such T, since w is nonnegative and its support reaches b (the uniform convolution puts positive mass arbitrarily close to b by taking finitely many summands near their upper endpoints, leaving a tail of arbitrarily small total width). Likewise J_P(T)<0: for positive delay z<=v the density of Delta M is -4z+O_P(z²), and the convolution integrates strictly positive G_P(T-z) for 0<z<v. Thus the exact projected arithmetic calibration distinguishes the countermodel already at arrival, and C7.4 shows its late defect is not washed out. This excludes the rational modification as a valid receiver of the actual M, not the possibility of a genuine off-line zeta zero obeying the exact original equation. In particular J=0 for true H does not by itself bound its resonance; the unpaid step must be a quantitative estimate using the true atomic-continuum weights together.

### C7c. Caution about pruning before memory propagation

A separate consequence of C7a: even a superalgebraically small late-time scalar approximation error can acquire slow memory under the stable all-pass filter. Assume M4.1 and define e(T)=G(T)-U_(T^4)(exp T) for T>=T0 sufficiently large, e(T)=0 earlier. For lambda_q=q-1, q in Q, write r_P(t)=1_(t>=0) sum c_q exp(lambda_q t). Absolute integrability of e against every exp(-lambda_q t) follows from its superexponential-in-T bound, plus local boundedness on finite T windows. Then for T>=T0,
  (r_P*e)(T)=sum_q c_q exp(lambda_q T) E_q + O_A(exp(-AT)),
  E_q=int_(T0)^infinity exp(-lambda_q v)e(v)dv.                    (C7.5)
This follows by adding and subtracting the infinite integral from the exact convolution and choosing a stronger exponent for the tail. The coefficients E_q are not claimed nonzero for the actual M4 error, nor are they measured. But the estimate on e alone does not force them zero: e.g. a nonnegative nonzero smooth error supported in a sufficiently short interval with phase rotation <pi/2 has a nonzero such moment even though it vanishes identically at late times. Thus pruning before propagation through a memory operator needs the coherent moment bookkeeping, not just a bound on omitted fast waves. This is a scoped warning for dynamic URT/feedback reductions, not an impossibility result for exact arithmetic pruning.

## RESUME HERE — C7

G1 remains OPEN. M4's compact scalar preserves the artificial slow pole (C7.2) and even its global smoothed autocorrelation; exact original signed feedback detects a stronger order-m+1 defect (C7.4). The continuum calibration premise is now isolated directly in the manager's projected receiver, including the necessary window derivative. Next single action: independently audit C7.3–4, then seek a quantitative bound exploiting the joint actual Z_N and macroscopic Bessel coefficients in M4, rather than bounding either separately or allowing an arbitrary O(exp(beta u)) continuum correction. Keep any omitted-wave moments when propagating through causal memory. No native Lean/CI, no numerical execution or RH proof claimed. Previous files, physical gates, workflows, peer ownership and schedule unchanged.


## C8 — 2026-12-01: actual M5 pruning is pole-safe in amplitude but needs Mellin moment bookkeeping in signed feedback

Status: analytical derivation, independent audit pending. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager M5, A7 ARITHMETIC_SPECTRUM 142793f09e0f08e9e9afc2c7f72459d921b68d5e, AUDIT 63088e46a6b56561c76ed7c4b16211d2198f52cd, MANUSCRIPT dc698d502f6e2c17d122aa33b2863beefc6d3b16, OBLIGATIONS 8c0c5643de728703fae133331daff68475b7fde1 and C7 above. Recovered conversation search confirmed manager's 17:19 M5 amplitude bound and prior 16:40 C7 calibration; no prior result on the actual omitted-column moments was found. Full historical raw records not newly recovered. A7 and M4 audited; M5 pending independent audit, its Rankin argument is reproduced below. The new result concerns the actual M5 arithmetic deletion, not the artificial all-pass model. No numerical or CI execution, no literature novelty claim.

### C8a. Carry the same arithmetic deletion into the window-derivative receiver

Keep C7's bilateral G(T), G1(T), signed M and fixed w on [0,b0], b0=log 2. For j=0,1 define V_j exactly as A7's V, but replace w(u) by u^j w(u) in both F and the scaled floor reference. Thus V_0=V, both bounded, supported in [0,2], and flat at 0 by A7's proof (multiplication by u preserves the fixed Gevrey class). For T>=2 the finite null identity gives
  G_j(T)=W^(j)(-1)/(r exp T)+sum_(d<=2 exp T) mu(d)V_j(d exp(-T))/d,       (C8.1)
where G_0=G, G_1 is the original C7 window correction, and r=3/pi. The reference constant uses W'(-1) for j=1, not W(-1). No normalization of u w to a probability is needed since the identity is linear.

For squarefree d let a_T(d)=prod_(p|d,p<=T) p. For T>=2 define the exact omitted high-small-prime-product component at M5's theta=1/2:
  D_j(T)=sum_(d<=2 exp T, a_T(d)>=exp(T/2)) mu(d)V_j(d exp(-T))/d.
Set D_j=0 for T<2; nonsquarefree d contribute zero. This is precisely the M5 deletion in both windows, with the same frozen divisor grouping at each T. Let Q_j=G_j-D_j, so the full negative-time prehistory is retained. No derivatives of an indicator with a moving T cutoff are taken; all these functions are locally bounded and measurable.

For every eps>0 and j=0,1,
  |D_j(T)|=O_eps(exp(-(1/2-eps)T)).                                  (C8.2)
Indeed bounded V_j and unique d=ab with a|P_T=prod_(p<=T)p and (b,P_T)=1 give an absolute upper bound C(1+log(2 exp T)) sum_(a|P_T,a>=exp(T/2))1/a. For 0<delta<1, the latter sum is at most exp(-(1-delta)T/2) prod_(p<=T)(1+p^-delta). The product is exp(O_delta(T^(1-delta))) by comparison with all integers. Choose delta/2<eps and absorb the remaining subexponential and polynomial factors. This proves the M5 amplitude bound for both windows independently of prime distribution. The estimate bounds each absolute sum and never substitutes arbitrary signs for actual mu.

Write Dhat_j(s)=int_2^infinity exp(-sT)D_j(T)dT. Both transforms are holomorphic on Re s>-1/2, with all derivatives from dominated differentiation. Hence Q_0 retains EVERY genuine shifted zero pole in that open half-plane, unchanged including principal coefficients: subtraction of Dhat_0 is holomorphic there. The same M5 removal is legitimate for the direct scalar amplitude target, and does not create or hide off-line poles of that scalar. No existence of such poles is assumed.

### C8b. Exact calibration derivative, and the additional constraint after a middle/late input deletion

Define the feedback residual of the retained receiver against the ACTUAL original M:
  J_Q(T)=T Q_0(T)+Q_1(T)-(Q_0*M)(T)
        =(D_0*M)(T)-T D_0(T)-D_1(T).                                (C8.3)
The second equality is the exact C7.3 identity for G. On Re s>1 all transforms and convolutions are absolutely justified, and -H'/H=Mhat(s) by I1. Consequently
  Jhat_Q(s)=Mhat(s) Dhat_0(s)+Dhat_0'(s)-Dhat_1(s)
           =Dhat_0'(s)-Dhat_1(s)-(H'(s)/H(s))Dhat_0(s).               (C8.4)
This is the exact derivative constraint, not an assumption that a small pointwise discarded amplitude yields small feedback. It also applies to a common restriction of both D_j to any fixed measurable input-time set I subset [2,infinity), in particular the late-input interval [L,infinity) or any finite input shell in the middle-feedback decomposition. C7's window derivative term is essential. It must not be confused with the logarithmic derivative of V or with a derivative of the variable cutoff.

Conditionally, suppose rho=beta+i gamma is an actual zero with 1/2<beta<1, multiplicity m, s0=rho-1. H has a genuine pole of order m there (numerator nonvanishing as in M4). Thus Mhat=m/(s-s0)+holomorphic. The derivative and correction terms in C8.4 are holomorphic at s0, and the ONLY possible principal part of the feedback defect is
  Res_(s=s0) Jhat_Q = m Dhat_0(s0).                                  (C8.5)
In particular the feedback defect is holomorphic at s0 if and only if the deleted signed Mellin moment Dhat_0(s0) vanishes. The condition is on the sum of actual discarded columns, not on every individual atom. If that moment is nonzero, C7.1 (with j=1, using essential limsup for the piecewise cutoff) yields
  ess limsup_(T->infinity) exp((1-beta)T)|J_Q(T)| >= m |Dhat_0(s0)|.
Even after division by T, this prohibits a feedback bound O_eps(exp(-(1/2-eps)T)) for eps<beta-1/2. The simple pole statement does not claim the original scalar has a pole of order one; its order remains m. This is a conditional obstruction to propagating the discarded part as a negligible signed feedback error, not to using M5 in the direct scalar or to RH itself.

More quantitatively, for a=1-beta, choose eps with 0<eps<1/2-a and eta=1/2-a-eps. A late-input deletion from L>=2 has
  |Dhat_(0,[L,infinity))(s0)| <= C_eps exp(-eta L)/eta,
  |Dhat'_(0,[L,infinity))(s0)| <= C_eps exp(-eta L)(L/eta+1/eta²).    (C8.6)
The same zeroth-moment estimate holds for D1; on [L,L+B] it improves by the factor 1-exp(-eta B). This follows directly from C8.2, with no use of the prime series outside its convergence region. Hence the residue calibration for the actual middle/late-input blocks has exponentially small tails in the INPUT starting time, but a nonzero finite value can still feed a slower mode in the OUTPUT. For fixed L the estimates do not establish zero residue, nor do they bound the whole time-dependent middle-delay interaction where the limits move with output T. Keeping that distinction prevents replacing the exact feedback by a short-memory equation with an unsupported error estimate.

### C8c. Actual discarded prime-product columns are not individually moment-neutral

An exact formula makes the missing arithmetic cancellation explicit. For each squarefree d let
  I_d={T>=2: d<=2 exp T, a_T(d)>=exp(T/2)}.
Then, throughout Re s>-1/2,
  Dhat_0(s)=sum_(squarefree d) mu(d)/d int_(I_d) exp(-sT)V(d exp(-T))dT
           =sum_(squarefree d) mu(d)d^(-s-1) int_(d exp(-I_d)) x^(s-1)V(x)dx.    (C8.7)
The second integral is over the image of I_d under x=d exp(-T), with positive orientation on each component. Fubini for absolute values follows from the absolute version of C8.2, not from a conditionally convergent Euler series. For fixed d, I_d is a finite union of intervals: a_T(d) changes only at prime factors p of d (at T=p, NOT T=log p), and between changes the threshold is T<=2 log a_T(d). Also T<=2 log d always, so each integral is finite.

There is an explicit actual column that violates individual moment neutrality. Take d=1770=2*3*5*59, a=30. Support requires T>=log 885; on [log 885,59) the small-prime part is 30, and it passes the threshold exactly when T<=log 900. At T>=59, even the whole d is too small to pass exp(T/2). Earlier times are inactive by support. Hence I_1770=[log 885,log 900] up to endpoint conventions. Throughout its interior x=d exp(-T) lies in (59/30,2), inside (2r,2). The floor reference vanishes there; only m=1 in F contributes and k(t)=4t acos(t)-2sqrt(1-t²)>0 for 1/2<t<1 (write sqrt(1-t²)=sin theta<=theta=acos(t)). The fixed w has support reaching log 2, so V(x)>0 there. mu(1770)=+1. For any s with |Im s|<=100, the phase variation over I_1770 is at most 100 log(60/59)<100/59<pi. Rotation to the midpoint of the phase interval gives strictly positive real part of the integrated column, hence its complex moment is nonzero, independent of Re s. No numerical evaluation or zero location is used.

More generally for ANY fixed s, infinitely many actual discarded columns have nonzero individual moment. Choose a=prod_(p<=z)p for arbitrarily large z (classical unconditional PNT in the form log a~z, already used in M5a), and a prime b in ((2-delta)a,2a), with fixed 0<delta<2-2r chosen sufficiently small that |Im s| log(2/(2-delta))<pi. PNT on this fixed multiplicative interval ensures such b for sufficiently large a. For d=ab, log(d/2)=2log a+log(b/(2a))>z for large z, and b>2log d. Therefore I_d=[log(ab/2),2log a] up to endpoints, with no reactivation at T=b. On its interior x in (b/a,2) implies V(x)>0 as above and the phase range is strictly less than pi; since mu(d)=+/-1, the moment cannot vanish. This does NOT show the total Dhat_0(s) is nonzero at any particular zeta zero. It shows that no independent column-neutral pruning rule, even for the actual M5 columns, can enforce C8.5: only cross-column signed cancellation or an explicit correction of the full moment could do so.

### Scope / RESUME HERE — C8

G1 remains OPEN. The actual M5 deletion is rigorously safe at the direct coherent amplitude level, including the exact derivative-window error (C8.1–2). In the feedback representation its complete conditional pole defect is now quantified (C8.4–6), and actual discarded columns have explicit nonzero individual moments (C8.7); no collective nonzero moment, actual off-line zero or RH-scale cancellation asserted. This advances C7's generic memory warning to the genuine arithmetic prune, without introducing a counterfeit zeta system or a competing RH criterion. Single next action: in the retained actual middle-feedback block, use C8.7's signed grouping to test cancellation of the aggregate moment rather than bounding independent fixed prime-product families; alternatively keep the defect exactly in a projected estimate until its contribution is paid. Request independent audit of the bilateral transform/sign, variable-cutoff support, and conditional residue. No numerical/CI run, physical identification or changes to peer files, old research, gates, workflows or schedules.

## PCT1 — 2026-12-01 19:40 UTC: conservative radial log-potential oscillator chain, trace crossover versus actual transport

Status: model-specific analytical result and executed sandbox numerical experiment, physical identification OPEN; independent audit pending. Physics-first directive supersedes C8's action; all arithmetic evidence above retained. Preflight AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity blob 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD.md blob cb3bdd4483349350bda917e54c671865cfdcf591 (P-M1, P1). Board assigns this lane a conservative locally coupled chain with polynomial vs exponential spectral density and independent spectral weight. P-M1's cat-map lattice obstruction is distinct; no claim of novelty or experimental laboratory verification. No full historical conversation retrieval this cycle; user corrections and board ledger used. Old Cathedral gates/workflows and peer files untouched.

### Physical hypothesis and controls (specified before calculation)

Can the electrostatic logarithmic potential of a straight charged line generate an exponential density of locally coupled oscillator modes, a half-amplitude crossover, and a physical transport transition from one and the same conservative system? No primes, zeros, golden frequencies or zeta weights enter the model. Gauss law outside an ideal infinite line of charge gives E_r=lambda/(2*pi*epsilon*r); the potential-energy difference for charge q between r and r0 is -q lambda log(r/r0)/(2*pi*epsilon). Choose opposite signs and g=-q lambda/(2*pi*epsilon)>0, sample sites r_j=j r0 and local hopping energy J>0. This is a proposed externally sustained electrostatic potential, not a self-generated log law, and assumes the idealized line geometry and constant hopping. A tight-binding single-excitation system (or a coupled-mode rotating-wave oscillator array) with dimensionless Hamiltonian

 H_N = diag(V_j) + kappa L_path,  V_j=log j,  kappa=J/g,  i d psi/d tau=H_N psi, tau=g t/hbar

has open boundaries and L_path the graph Laplacian, not a periodic chain. Physical energy is g<psi,H_N psi>. No physical logarithmic time is assumed: log j is a dimensionless radial potential, tau ordinary scaled laboratory time. Classical coupled-mode amplitudes have the same Hermitian dynamics, though their thermodynamic ensemble need not be the single-excitation Gibbs ensemble below.

Controls at the same hopping: V_j=j-1 (linear density), sqrt(j)-1 (quadratic integrated density), and randomly permuted log potentials with V_1=0 (exact finite uncoupled density match; seed 715; one realization per N, not a thermodynamic disorder ensemble). Probe parameters kappa=0.25,1 are arbitrary illustrative controls, not fit to RH. Use actual canonical single-excitation trace Z_N(b)=Tr exp(-b H_N), b=g/(k_B temperature)>0; squared Gibbs amplitudes would correspond to b=2 sigma. Thus 1/2 in sigma is an amplitude convention, while b is physical inverse temperature in units of g.

### Analytic predictions (no asymptotic inference from numerics)

0 <= kappa L_path <=4 kappa I, by sum |psi_(j+1)-psi_j|^2 <=4 sum |psi_j|^2. The min-max principle gives sorted V_j <= eigenvalues <= sorted V_j+4 kappa. Thus for log potential, including every finite permutation,

 exp(-4 b kappa) sum_(j<=N) j^(-b) <= Z_N(b) <= sum_(j<=N) j^(-b).

It follows uniformly in those permutations that the trace grows as Theta(N^(1-b)) for 0<b<1, Theta(log N) for b=1, and remains bounded for b>1. For the monotone log chain the infinite positive self-adjoint operator is the real diagonal log j plus bounded hopping on l2, with compact resolvent since the diagonal resolvent is compact; the same eigenvalue bounds prove trace class iff b>1. For linear and square-root controls the trace is uniformly bounded for every b>0. If V_j=a log j with a>0, critical b is 1/a, NOT universal in fixed physical energy units g. This is a density phenomenon, not an identification of the zeta energy or of its complex zeros; even the divergence order differs from the prime-energy double pole. No statistical mechanics of interacting many-body oscillators follows from the one-excitation trace.

The same Hermitian dynamics conserves norm and energy exactly. Launch psi(0)=e_1. Its energy is kappa in every model. For the monotone log model,

 sum_(j>=R) |psi_j(tau)|^2 <= kappa/log R (R>1),

at ALL times, since the kinetic form is nonnegative. Thus the system can have an infinite global Gibbs trace at b<=1 yet a confined finite-energy local pulse. The finite local susceptibility chi=<e_1,(1+H_N)^(-1)e_1> is <=1 regardless of spectral density, and does not use b. No dynamic phase transition is implied by failure to normalize a global Gibbs state. This does not exclude thermal-ensemble-dependent observables or transitions in other models. Randomly shuffling the potential leaves the trace threshold unchanged but can alter local transport. The distinction is a concrete falsifiable comparison: build arrays with the same uncoupled onsite histogram, shuffle sites at identical coupling, and compare boundary pulse survival and static susceptibility separately from the trace crossover. No independent lab apparatus or empirical data.

### Executed local reproduction (Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0; no CI)

The following code is the executed calculation, including assertions for min-max, norm/energy and tail bound. Run it as a standalone Python script.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import logsumexp

def model(n,kappa,profile):
    j=np.arange(1,n+1,dtype=float)
    v={'log':np.log(j),'linear':j-1,'sqrt':np.sqrt(j)-1}[profile] if profile!='shuffle' else np.log(j)
    if profile=='shuffle':
        v[1:]=np.random.default_rng(715).permutation(v[1:])
    d=v+2*kappa;d[0]-=kappa;d[-1]-=kappa
    e=np.full(n-1,-kappa)
    return v,d,e

def run():
    for profile in ['log','linear','sqrt','shuffle']:
      for kappa in [.25,1.0]:
        traces=[]
        for n in [256,512,1024,2048,4096]:
            v,d,e=model(n,kappa,profile)
            ev=eigh_tridiagonal(d,e,eigvals_only=True)
            assert np.min(ev)>-1e-10
            assert np.all(ev>=np.sort(v)-1e-9) and np.all(ev<=np.sort(v)+4*kappa+1e-9)
            traces.append(np.exp([logsumexp(-b*ev) for b in [.7,1.,1.3]]))
        a=np.array(traces)
        print('TRACE',profile,kappa,'Z4096',np.round(a[-1],6),'shell ratio',np.round((a[-1]-a[-2])/np.maximum(a[-2]-a[-3],1e-300),6) if profile=='log' else 'n/a')
        for n in [256,512]:
            v,d,e=model(n,kappa,profile)
            ev,u=eigh_tridiagonal(d,e)
            q=np.arange(1,n+1)
            times=np.linspace(0,100,201)
            psi=u@(u[0,:,None]*np.exp(-1j*ev[:,None]*times))
            norm=np.sum(abs(psi)**2,axis=0)
            energy=np.sum(v[:,None]*abs(psi)**2,axis=0)+kappa*np.sum(abs(np.diff(psi,axis=0))**2,axis=0)
            local=np.sum(u[0,:]**2/(1+ev))
            tail=np.max(np.sum(abs(psi[31:])**2,axis=0))
            bound=kappa/min(v[31:]) if min(v[31:])>0 else np.inf
            assert np.max(abs(norm-1))<1e-9 and np.max(abs(energy-kappa))<1e-8
            assert tail<=bound+1e-9
            print('LOCAL',profile,kappa,n,'chi',round(local,8),'mean survival',round(np.mean(abs(psi[0])**2),8),'max radius>=32',round(tail,8),'bound',round(bound,8),'norm drift',f'{np.max(abs(norm-1)):.2e}','energy drift',f'{np.max(abs(energy-kappa)):.2e}')
if __name__=='__main__':run()
```

Actual results (rounded stdout, N=4096 for trace, N=512 for local pulse; b columns 0.7,1,1.3):

| Profile | kappa | Z_N(0.7), Z_N(1), Z_N(1.3) | chi | mean site-1 survival | max P(j>=32) |
|---|---:|---|---:|---:|---:|
| log | .25 | 27.470064, 5.893263, 2.292573 | .81887779 | .87619488 | 0 (rounded) |
| log | 1 | 14.644304, 2.963712, 1.167272 | .58520921 | .54321597 | .04000298 |
| linear | .25 | 1.567225, 1.173986, .968230 | .81644688 | .92761012 | 0 (rounded) |
| linear | 1 | .977209, .692056, .541661 | .57592032 | .67568553 | 0 (rounded) |
| sqrt | .25 | 5.549902, 3.085341, 2.073201 | .82178777 | .78190071 | 0 (rounded) |
| sqrt | 1 | 3.088499, 1.629523, 1.082508 | .59521470 | .43766931 | .00095208 |
| shuffle | .25 | 27.338915, 5.765388, 2.179171 | .80593491 | .99596572 | 0 (rounded) |
| shuffle | 1 | 13.766478, 2.316261, .702942 | .53253659 | .95099599 | .00034595 |

Log chain shell increment ratios (Z_4096-Z_2048)/(Z_2048-Z_1024): kappa .25 [1.231346,1.000262,.812559], kappa 1 [1.231478,1.000457,.812796]. Consistent with uncoupled harmonic sum ratios 2^(1-b), but no proof of the exact coupled ratio from these finite data. N=256 monotone local values equal N=512 values to displayed precision; shuffled controls differ because independent N-dependent permutations (at kappa 1, survival .87921818, .95099599 respectively, not convergence). Across 40 trace diagonalizations and 16 finite evolutions (201 time points each), all scripted assertions succeeded; max norm drift 2.44e-15 and max energy drift 2.66e-15. Zero in table means rounded to eight decimals, not proved zero. The finite interval does not measure eventual diffusion; the all-time probability bound is analytic. Shuffled realization is only a control, not a disorder average. No CI or independent replication claimed.

### Interpretation and RESUME HERE

To manager: the same half-amplitude threshold is compatible with large differences in physical dynamics; in particular the ordered versus density-matched shuffled array at kappa=1 has finite-window mean site survival .5432 vs .9510, while both have the same proven trace crossover. The half threshold in this model arises from the supplied geometry and Gibbs amplitude convention, not a self-organized phase transition. This is a scoped negative control of the density/transport identification, not a new physical law or decisive universal falsification of RH-as-physics. No user alert recommended. P1 remains OPEN. Next concrete lane action: replace the externally imposed log onsite profile by a self-consistent dynamical field sourced by a conserved local charge, and test whether stable radial log potential and independently generated nonlattice return correlations survive its backreaction; alternatively audit the current model against an ensemble of density-matched permutations before treating survival differences as typical. Do not encode target prime frequencies or use this trace as RH evidence. No changes to board, schedules, gates, or previous research.

## PCT2 — 2026-12-01 20:42 UTC: self-consistent neutral Gauss field screens the log trap

Status: model-specific exact obstruction and executed sandbox simulation; physical identification OPEN, independent audit pending. Resume PCT1, following manager P-M2 BOARD blob 0c6a06e0ce52d043476fe82101604c65c40ab082; AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity blob 61459cfddab270c187cf628ed60b84749d290a0c read. Prior arithmetic and PCT1 evidence preserved. No new claim about RH.

Hypothesis: a logarithmic trap might be generated autonomously by a conserved charge distribution rather than imposed externally. Test an electroquasistatic model of opposite signed radial shell charges (per unit axial length in dimension 2), each with separately conserved total magnitude 1. Gauss law fixes the field shell energy, with dimensionless radii j=1..N and weights w_j=log((j+1)/j) in cylindrical symmetry. Compare planar and spherical Gauss weights 1 and 1/j-1/(j+1) respectively, no field coupling, frozen positive species, and exactly coincident initial distributions. This is a coupled-mode ring lattice with constant nearest-neighbor hopping, not the continuum radial kinetic operator, and the instantaneous field is a quasistatic approximation, not causal Maxwell propagation. Physical shell energies per axial length are in units of a reference hopping energy with line-charge scale absorbed into dimensionless g; for planar and spherical controls the corresponding charge/energy scales differ. Time is ordinary time scaled by hbar/hopping energy. No target critical exponent or arithmetic frequencies in the dynamics.

Let p,m be complex unit vectors, Q_j=sum_(i<=j)(|p_i|²-|m_i|²), and V_i=sum_(j>=i) w_j Q_j (V_N=0). The exact conserved Hamiltonian in scaled units is
  E=sum_i |p_(i+1)-p_i|² + sum_i |m_(i+1)-m_i|² + g/2 sum_j w_j Q_j².
Differentiation with respect to the conjugate amplitudes gives i p_dot=L_path p+g V p and i m_dot=L_path m-g V m. Norms separately conserved by real diagonal field and Hermitian hopping; E conserved by autonomous Hamilton equations. Frozen p removes its kinetic evolution but gives a static Hamiltonian for m (constant p hopping term harmless). No claim that this is a full electromagnetic field theory.

**Exact obstruction:** in the infinite cylindrical model, finite field energy at g>0 forces the octave potential drop to vanish for any fixed finite-energy state, since
  |V_R-V_(2R)| <= [sum_(j=R)^(2R-1) w_j Q_j²]^(1/2) (log 2)^(1/2) -> 0.
Only potential differences are needed; an infinite absolute V_i need not exist. A persistent nonzero log slope on all sufficiently distant octaves has infinite energy. For finite total signed charge q_inf, Q_j -> q_inf, so q_inf!=0 also forces infinite field energy (log divergence), whereas neutrality alone does not guarantee finite field energy for arbitrary slow tails. For compact neutral shell distributions the exterior is exactly field-free. A point + charge at shell 1, - at shell 8 has field energy g/2 log 8; an isolated + charge with cutoff N costs g/2 log N. Thus the externally imposed infinite line source in PCT1 is not a self-contained finite-energy log trap. This obstruction uses Gauss energy, not zeta.

Further exact counterexample to confinement: p=m initially implies Q=0 and p=m for all time by uniqueness of finite Hamilton dynamics; the common amplitude evolves under the free path Laplacian even for arbitrarily large g. Neutral paired localized packets can be placed at arbitrarily large radii with the same field and kinetic energy (interior single-site energy 4 total). Hence no global confining energy barrier in this neutral configuration space. A nonlinear Gibbs trace is not the single-particle trace of PCT1. These exact statements exclude the specified finite-energy electrostatic mechanism as a source of an asymptotically nonzero logarithmic trap, not general emergent log spectra, other physical mechanisms or RH-as-physics.

### Executed local reproduction (Python, NumPy, SciPy; OPENBLAS_NUM_THREADS=1, exit 0; no CI)

Strang split: free open path kinetic half-step exactly via orthonormal DCT-II, then nonlinear field phase exactly since densities fixed during this subflow, then kinetic half-step. No fitted parameters. Initial single shell 1 and 8; coincident control both at 1. g=0,1,4, dimension controls at g=4. N=256 dt=.02 and N=512 dt=.01; observe every 1 through time 40. Code executed:

```python
import numpy as np
from scipy.fft import dct,idct

def weights(n,d):
    r=np.arange(1,n,dtype=float)
    return {1:np.ones(n-1),2:np.log1p(1/r),3:1/r-1/(r+1)}[d]

def run(n,dt,d,g,freeze=False,coincident=False):
    w=weights(n,d); p=np.zeros(n,complex); m=p.copy();p[0]=1;m[0 if coincident else 7]=1
    k=2-2*np.cos(np.pi*np.arange(n)/n); U=np.exp(-.5j*dt*k)
    def kin(x):return idct(U*dct(x,norm='ortho'),norm='ortho')
    def field(p,m):
        Q=np.cumsum(abs(p)**2-abs(m)**2)[:-1]; v=np.r_[np.cumsum((w*Q)[::-1])[::-1],0.]
        return Q,v
    def obs(p,m):
        Q,v=field(p,m); a=abs(p)**2;b=abs(m)**2
        E=np.sum(abs(np.diff(p))**2)+np.sum(abs(np.diff(m))**2)+g/2*np.dot(w,Q*Q)
        return np.array([E,a.sum(),b.sum(), np.dot(a,b),np.dot(np.arange(1,n+1),a),np.dot(np.arange(1,n+1),b),np.max(abs(Q)),abs(v[63]-v[127]),abs(v[127]-v[255])])
    o0=obs(p,m); out=[o0]; steps=round(40/dt); stride=round(1/dt)
    for i in range(steps):
        if not freeze:p=kin(p)
        m=kin(m); Q,v=field(p,m)
        if not freeze:p*=np.exp(-1j*dt*g*v)
        m*=np.exp(1j*dt*g*v)
        if not freeze:p=kin(p)
        m=kin(m)
        if (i+1)%stride==0:out.append(obs(p,m))
    a=np.array(out);drift=np.max(abs(a[:,0]-o0[0]));norm=np.max(abs(a[:,1:3]-1));assert norm<1e-9 and drift<.02
    print(n,dt,d,g,freeze,coincident,'E0',round(o0[0],8),'drift',f'{drift:.3g}','norm',f'{norm:.3g}','overlapmean',round(a[:,3].mean(),7),'radii40',np.round(a[-1,4:6],5),'Qmax40',round(a[-1,6],6),'drop64-128 max',f'{a[:,7].max():.7g}','drop128-256 max',f'{a[:,8].max():.7g}')
    return a
if __name__=='__main__':
    for d,g,freeze,co in [(2,0,False,False),(2,1,False,False),(2,4,False,False),(2,4,True,False),(1,4,False,False),(3,4,False,False),(2,4,False,True)]:
        a=run(256,.02,d,g,freeze,co);b=run(512,.01,d,g,freeze,co)
        print('refinement max overlap/radii',np.max(abs(a[:,3:6]-b[:,3:6]),axis=0))
    for n in [64,128,256,512,1024,2048]:
        print('field energy single/neutral',n, .5*weights(n,2).sum(), .5*weights(n,2)[:7].sum())
```

Measured fine-run results, all in dimensionless units; overlap is time mean sum_i |p_i|² |m_i|²; drops are |V_64-V_128| and |V_128-V_256| maxima over sampled times, unmultiplied by g:

| Model | E_initial | mean overlap | radii at 40 (+,-) | max drop 64–128 | max drop 128–256 |
|---|---:|---:|---|---:|---:|
| cylindrical g=0 | 3 | .0222408 | 51.43056,51.65372 | .0130237 | 6.99e-14 |
| cylindrical g=1 | 4.03972077 | .0206380 | 56.09555,50.11926 | .01374997 | 5.05e-14 |
| cylindrical g=4 | 7.15888308 | .0266334 | 2.36082,40.37022 | .09216722 | 3.11e-14 |
| cylindrical g=4 frozen + | 7.15888308 | .0001470 | 1,40.25760 | .09216779 | 7.54e-14 |
| planar g=4 | 17 | 0 rounded | 1.20191,10.49553 | .1749872 | 5.40e-12 |
| spherical g=4 | 4.75 | .0218224 | 61.33778,48.86501 | .0002086595 | 9.46e-16 |
| cylindrical g=4 coincident | 2 | .0805980 | 51.43056,51.43056 | 0 | 0 |

14 evolutions executed, all assertions succeeded. Max norm deviation 1.23e-12; max energy deviation across coarse runs .000609, fine .000152; factor ~4 under simultaneous time-step halving and domain doubling. Max refinement discrepancy in sampled radii .00137808, mean-overlap time series pointwise max discrepancy .00010657. No formal error enclosure or infinite-time conclusion. Near-zero exterior drops at fixed time are not evidence of asymptotic decay rates; finite propagation tails and roundoff contribute. Finite isolated unit-charge field energy at g=1 for N=64,128,256,512,1024,2048: 2.07944154,2.42601513,2.77258872,3.11916231,3.46573590,3.81230949; neutral initial energy always 1.03972077.

### Manager handoff / RESUME HERE

The self-consistent neutral charge mechanism cannot maintain a nonzero log slope to arbitrarily large radii at finite total field energy; exact common-mode transport also defeats universal confinement. The finite simulation quantifies intermediate screening and phase-sensitive backreaction but is not evidence of fundamental RH physics. A falsifiable prediction within this model: increasing the outer boundary with fixed compact neutral initial charges leaves their field energy unchanged, while isolated charge costs (g/2)log 2 per radius doubling; co-located equal species remain field-free and propagate independently of g. No half-amplitude threshold was inserted or observed as a dynamical transition. This is a standard Gauss-law consequence in a specific model, not a broad novel falsification; no user alert recommended. Next concrete lane action: test a conservative waveguide whose logarithmic density is generated by geometry rather than long-range charged field, but coordinate against manager's PM2 trap and integration/scattering lanes first; candidate is finite-energy neutral vortex–antivortex relative-coordinate dynamics with independent center-of-mass and relative spectral counting, keeping infrared regularization explicit. Prior project and peer files unchanged; no protected workflow, schedule or gate edits; no independent audit/CI yet.

## PCT3 — 2026-12-01 21:42 UTC: autonomous vortex dipole log dispersion, relative motion and scattering controls

Status: model-specific exact derivation and locally executed numerical certificate; physical identification OPEN, independent audit pending. Preflight AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity blob 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M3 BOARD blob 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b and latest SCATTERING/CONE_ENERGY tails read. Resume PCT2; this does not duplicate horn dispersion or rotor networks. Source for ordinary point-vortex equations and existing dipole scattering physics: Lydon, Nazarenko, Laurie, J Phys A 55 (2022) 385702, https://doi.org/10.1088/1751-8121/ac89bc, section 1.1; Skipp, Laurie, Nazarenko, https://arxiv.org/abs/2208.10412 (point-vortex limit from NLS, well separated subsonic vortices). No novelty claim for standard vortex dynamics.

Hypothesis: relative-coordinate logarithmic energy can arise from a neutral, freely moving finite-energy fluid configuration without an imposed radial log trap. Unlike PCT2's individual radial charges, opposite vortices translate perpendicular to their separation, rather than accelerating toward each other. Does this create an independently distinguished thermal threshold or a spectral signature? Use an unbounded 2D incompressible point-vortex model, fixed absolute circulation Gamma, areal fluid mass density rho (or 3D density and energy per axial length), core length a, A=rho Gamma^2/(2 pi) as energy scale, dimensionless coordinates x=r/a and time tau=t A/(rho Gamma a^2). No target prime modes or critical exponent used. Use phenomenological smooth core Hamiltonian H/A=-sum_(i<j) q_i q_j f_nu(|x_i-x_j|^2), q_i=+-1, f_0(s)=log(1+s)/2; generic power controls f_nu(s)=((1+s)^(nu/2)-1)/nu, nu=+-1. Only nu=0 has the physical 2D vortex far field. Core regularization is illustrative, not derived from microscopic NLS; controls are Hamiltonian kernels, not proposed Euler fluids. J(x,y)=(y,-x). The scaled equations are dot x_i=-sum_j q_j J(x_i-x_j)(1+|x_i-x_j|^2)^(nu/2-1). Conserved H, J sum q_i x_i (translation impulse) and sum q_i |x_i|^2 (rotation invariant) follow from pair symmetry and Hamilton equations.

For an isolated neutral pair set d=x_+-x_-, C=(x_++x_-)/2, P=Jd. The vortex Poisson structure gives {C_i,P_j}=delta_ij and {C_i,C_j}={P_i,P_j}=0 in scaled units. Direct differentiation gives dot d=0 and dot C=P(1+|P|^2)^(nu/2-1). Thus H(P)=A log(1+|P|^2)/2 for log kernel, with no center-of-mass potential. The actual dimensional momentum is rho Gamma a P; group velocity is A/(rho Gamma a) times the scaled velocity. For E=H/A>=0 the prediction is |dot C|=exp(-E)sqrt(1-exp(-2E)); in the large separation regime, doubling pair radius halves speed, unlike generic power controls. A separated neutral pair has dipolar O(R^-2) velocity far from the pair, so the exterior kinetic energy converges at infinity; the core must be regularized to keep total energy finite. At fixed finite energy the separation is fixed but C moves without bound, so the log interaction is NOT an external log trap. This does not contradict PCT2's bound on persistent exterior electrostatic slope. Neither a causal microscopic wave speed nor dissipation is modeled here.

The canonical impulse phase-space measure per unit C area is d^2P (constant normalization immaterial). With b=beta A, the isolated-pair classical integral Z_R(b)=pi integral_0^(R^2) (1+s)^(-b/2) ds equals pi[((1+R^2)^(1-b/2)-1)/(1-b/2)] for b!=2, pi log(1+R^2) at b=2. Infinite-impulse normalization exists iff b>2. The density per dimensionless energy is 2pi exp(2E), derived from the dynamics and TWO-dimensional impulse geometry, not an integer log spectrum. The log critical pole in Z_infty is simple, not the prime energy double pole. If one artificially calls exp(-sigma E) an amplitude, squaring gives b=2sigma and the crossover is sigma=1, NOT 1/2; a one-dimensional slice has a different threshold and is not the same phase space. Generic nu>0 yields a convergent integral at every b>0; nu<0 yields divergence at all finite b. A physical beta is inverse temperature in inverse energy units; no universal temperature value is selected, and this is a one-pair ensemble, not a BKT many-vortex transition or quantized spectrum. No thermal bath, quantum level statistics, prime statistics or RH prediction established.

### Executed certificate (local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0, no CI)

The following is the executed code. Random orientations and center offsets for isolated pairs; common random impact parameters for collisions. DOP853 is not symplectic; compare invariants and endpoint refinement for 12 fixed-geometry collisions. The collision initial radius is 2 core units, so collision measurements describe the softened model, not the asymptotic point-vortex or NLS limit. Compare equal free-flight distance rather than equal raw time across kernels.

```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import logsumexp

def f(s,nu):
    return .5*np.log1p(s) if nu==0 else np.expm1(.5*nu*np.log1p(s))/nu

def J(x):return x[...,::-1]*np.array([1.,-1.])

def run(x0,q,nu,T,rtol=2e-10):
    q=np.asarray(q); n=len(q); ii,jj=np.triu_indices(n,1)
    def rhs(t,y):
        x=y.reshape(n,2); d=x[:,None]-x[None,:]; s=np.sum(d*d,axis=2)
        return (-np.sum(q[None,:,None]*J(d)*(1+s[...,None])**(.5*nu-1),axis=1)).ravel()
    def obs(x):
        d=x[ii]-x[jj]; H=-np.sum(q[ii]*q[jj]*f(np.sum(d*d,axis=1),nu)); P=J(q@x); I=q@np.sum(x*x,axis=1)
        return np.r_[H,P,I]
    sol=solve_ivp(rhs,[0,T],np.asarray(x0).ravel(),rtol=rtol,atol=rtol*.01,method='DOP853',t_eval=np.linspace(0,T,501)); assert sol.success
    X=sol.y.T.reshape(-1,n,2); z=np.array([obs(x) for x in X]); err=np.max(abs(z-z[0]),axis=0); assert max(err)<3e-5,err
    return X,err

def pair():
    rng=np.random.default_rng(20261201); maxerr=0; maxpred=0
    for nu in [-1,0,1]:
        speed=[]
        for r in [2.,4.,8.,16.,32.]:
            theta=rng.uniform(0,2*np.pi); d=r*np.array([np.cos(theta),np.sin(theta)]); c=rng.normal(size=2); x0=c+np.array([d,-d])/2
            X,err=run(x0,[1,-1],nu,40); v=(X[-1].mean(0)-c)/40; pred=J(d)*(1+r*r)**(.5*nu-1)
            assert np.linalg.norm(v-pred)<1e-9
            maxerr=max(maxerr,max(err));maxpred=max(maxpred,np.linalg.norm(v-pred));speed.append(np.linalg.norm(v))
        print('pair',nu,'speeds',np.round(speed,9),'last doubling',speed[-1]/speed[-2])
    print('pair maximum conservation, prediction errors',maxerr,maxpred)
    X,err=run([[0,1],[0,-1]],[1,1],0,40); print('same-sign control CM drift',np.max(abs(X.mean(1))), 'separation drift',np.max(abs(np.linalg.norm(X[:,0]-X[:,1],axis=1)-2)))

def collisions():
    for nu in [-1,0,1]:
        for b in [0.,2.,6.,10.]:
            x0=[[-16,1],[-16,-1],[16,b-1],[16,b+1]]
            v=2*5**(.5*nu-1); T=48/v
            X,err=run(x0,[1,-1,1,-1],nu,T)
            Y,er2=run(x0,[1,-1,1,-1],nu,T,2e-12)
            x=Y[-1]; ds=np.array([np.linalg.norm(x[0]-x[1]),np.linalg.norm(x[2]-x[3]),np.linalg.norm(x[0]-x[3]),np.linalg.norm(x[2]-x[1])]); delta=np.max(abs(X[-1]-x))
            print('collision',nu,b,'T',round(T,4),'dist',np.round(ds,6),'max invariant drift',max(max(err),max(er2)),'refinement endpoint',delta)
            assert delta<1e-4

def count():
    for nu in [-1,0,1]:
        for b in [1.,2.,3.]:
            vals=[]
            for R in [16.,32.,64.,128.,256.]:
                u=np.linspace(0,np.log1p(R*R),10001); s=np.expm1(u); y=np.exp(u-b*f(s,nu)); z=np.pi*np.trapz(y,u); vals.append(z)
                if nu==0:
                    a=1-b/2; exact=np.pi*(u[-1] if a==0 else np.expm1(a*u[-1])/a)
                    assert abs(z/exact-1)<1e-6
            print('count',nu,b,'Z256',vals[-1],'last shell ratio',(vals[-1]-vals[-2])/(vals[-2]-vals[-3]) if vals[-2]>vals[-3] else 'unresolved')

def random_impacts():
    rng=np.random.default_rng(17); B=rng.uniform(0,10,24)
    for nu in [-1,0,1]:
        v=2*5**(.5*nu-1); hits=[]; maxerr=0
        for b in B:
            X,err=run([[-16,1],[-16,-1],[16,b-1],[16,b+1]],[1,-1,1,-1],nu,48/v)
            x=X[-1]; orig=np.linalg.norm(x[0]-x[1])+np.linalg.norm(x[2]-x[3]); cross=np.linalg.norm(x[0]-x[3])+np.linalg.norm(x[2]-x[1]); hits.append(cross<orig);maxerr=max(maxerr,max(err))
        print('random impacts',nu,sum(hits),len(B),'max invariant drift',maxerr,'max exchange b',max(B[hits]))
if __name__=='__main__':pair();collisions();count();random_impacts()
```

Executed outputs (rounded):
```
nu       speeds at separation 2,4,8,16,32              last doubling
-1  .17888544 .05706721 .01526581 .00388347 .00097513   .25109836
 0  .40000000 .23529412 .12307692 .06225681 .03121951   .50146341
 1  .89442719 .97014250 .99227788 .99805258 .99951208  1.00146235
pair max invariant drift 1.251e-12, prediction error 3.533e-15
same-sign center drift 0, separation drift 2.867e-9

nu   impact b       original pairing distances       cross pairing distances
-1    0           66.432160,66.432160               1.999698,1.999698
-1    2            1.999712,1.999712               62.235569,62.235569
-1    6            1.999749,1.999749               65.452958,65.452958
-1   10            1.999820,1.999820               65.344277,65.344277
 0    0           64.422409,64.422409               1.996333,1.996333
 0    2           59.807244,59.807244               1.996578,1.996578
 0    6            1.996806,1.996806               64.101022,64.101022
 0   10            1.997472,1.997472               65.021581,65.021581
 1    0           54.411042,54.411042               1.970033,1.970033
 1    2           51.760537,51.760537               1.972526,1.972526
 1    6            1.974484,1.974484               52.700771,52.700771
 1   10            1.976574,1.976574               56.641983,56.641983
nu  random exchange count/24   max exchanged impact in sample
-1           6                    1.64922214
 0           7                    1.79083874
 1           9                    2.54040914

nu   Z_R at R=256, b=1,2,3             last shell ratio
-1  76338.028777,28308.452917,10499.907346    3.979217,3.958528,3.937935
 0   1602.224566,34.841425,6.258642           2.000092,1.000099,.500081
 1   12.566370,4.712389,2.792527             numerical shell differences unresolved
```
112 evolutions in final complete run (15 neutral pair, one same-sign, 24 fixed-geometry including refinements, 72 randomized); all executed assertions succeeded. Maximum absolute invariant drift across randomized and fixed collision runs 3.910e-8, max fixed collision endpoint refinement difference 7.520e-9. The 45 quadratures include 15 log checks against exact integral; all relative errors <1e-6. The finite saturated nu=1 shell differences are dominated by quadrature errors and not used. The random-control counts are finite paired samples, no confidence interval or sharp exchange cross section claimed; the endpoint matching is a finite-time diagnostic only. No remote CI, no infinite-time numerical conclusion.

### Manager handoff / RESUME HERE

A neutral fluid dipole provides a genuine physically motivated autonomous logarithmic relative Hamiltonian, unlike the imposed trap in PCT1. It generates exponential phase volume and a speed-energy law, but the two-dimensional impulse phase measure produces b=2, not b=1. Finite energy and logarithmic interaction do not create absolute confinement, and generic Hamiltonian controls also exhibit vortex partner exchange; no arithmetic-specific resonance or fundamental RH law discovered. The distinctive observable is speed versus pair separation or energy, not a zeta frequency. Existing literature already establishes ordinary point-vortex dipole translation; the scoped numerical controls are supplementary, not a substantial new discovery for user notification. Manager can independently audit. P1 OPEN. Next concrete action: test a neutral many-vortex gas at fixed areal vortex density in a periodic domain with correctly periodic Green function, quantify whether screening and pair exchange destroy the independent log-dispersion density law; compare dilute and dense regimes and core-size controls. Avoid unregularized infinite-density or independent-pair assumptions. No changes to other lanes, board, previous research, protected workflows, schedules or gates.

## PCT4 — 2026-12-01: periodic neutral many-vortex screening and dynamical control

Status: internal model-specific derivation and executed local simulation, independent audit pending, physical identification OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M4 BOARD 0518986a9902be448477ca10f61f3b86c1d25380, PCT3 and relevant peer tails read. This is the manager-assigned neutral many-vortex experiment, not a return to RH criteria or a competing queue. Background screening literature: L. Samaj, https://arxiv.org/abs/0705.1416 (jellium, distinct model); standard point-vortex dynamics reference in PCT3. No novelty claim for Coulomb screening.

Hypothesis: collective neutral vortex dynamics might retain the isolated-pair logarithmic scale law while generating a distinguished temporal spectrum. Use square torus side L, N/2 circulations of each sign, fixed areal number density d=N/L², no imposed dipoles. Length is measured in a fixed reference length l, energy A=rho_fluid Gamma²/(2 pi), time rho_fluid Gamma l²/A; b=A/(k_B temperature) is the positive dimensionless canonical inverse temperature (only a sampling parameter, not a dynamical damping rate). Regularization length a is dimensionless. The neutral periodic Green function is specified via the zero-mean Fourier inverse of -Delta+kap², smoothed by exp(-a² k²/2); kap=0 is the periodic Poisson Green function with Gaussian core, kap=1 is a screened Yukawa-like control with finite-range far field, not a second Euler-fluid law. Truncate at |k|a<=4.5; use exactly one of each +/- k pair. For q_i=+-1, z_i(k)=exp(i k.x_i), R_k=sum_i q_i z_i(k), set w_k=2 pi exp(-a² k²/2)/(L²(k²+kap²)). The pair Hamiltonian is H/A=sum_k w_k(|R_k|²-N); self term is a constant. Physical field-energy version adds the constant N sum w_k and is nonnegative. Periodic kernel rather than minimum-image log used in dynamics. In local coordinates the exact equations are xdot_i=q_i J grad_i(H/A), J(x,y)=(y,-x), giving xdot_i=-2 J sum_k w_k k Im(z_i conj R_k). Hamiltonian and translation impulse sum q_i x_i on a continuously unwrapped trajectory are conserved; flow is volume preserving. Rotation is not a torus symmetry. No prime frequencies, target exponent, imposed log clock or independent pair assignment in the model. Instantaneous point-vortex dynamics is an incompressible approximation, not a relativistic causal wave model.

**Exact physical diagnostic:** S(k)=<|R_k|²>/N. At b=0 all positions are independently uniform, so S=1 for each nonzero reciprocal vector and Cov(|R_k|²,|R_j|²)=0 for distinct representatives k,j. Indeed the nonconstant expansion is sum over ordered i!=l q_i q_l exp(i k.(x_i-x_l)); products survive uniform integration only for reversed particle indices with the same k, or identical indices with opposite k (excluded in half-plane). The same-k variance is N(N-1). Thus the exact initial Gibbs response is dS/db at b=0=-(N-1)w_k. It grows in magnitude with N for the lowest unscreened k at fixed density, while it stays bounded for kap>0. This is an observable distinguishing long-range vs short-range interactions without a fitted exponent. The Gaussian independent-mode approximation (not asserted exact beyond first-order asymptotics at large N) predicts S(k)~1/(1+b N w_k); it gives quadratic low-k suppression for kap=0 and finite low-k limit for kap>0. For kap=0 the field energy per area is proportional to an integral of S(k) dk/k in a continuum approximation: the uncorrelated model has infrared log divergence, whereas S~k² makes it integrable. The actual ensemble's infinite-volume scaling is not proved by this finite test. No special value 1/2 of b or time-decay exponent follows.

Executed local code (NumPy, SciPy; OPENBLAS_NUM_THREADS=1; 600 Metropolis sweeps, 60 sampled configurations per chain; symmetric random-walk/global uniform mixture proposals, detailed balance for the specified finite Gibbs law; this is equilibrium sampling, not physical evolution. Then independent autonomous microcanonical trajectories from the final configurations of selected chains). First command timed out during final two small-core cases; those two deterministic seed cases were rerun separately to exit 0. All 44 distinct MC cases and six selected dynamical trajectories completed; all corresponding assertions executed successfully. This code reproduces the complete set:
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import welch

def run(N,density,a,kap,b,seed,sweeps=600,dyn=False,cut=4.5):
    L=np.sqrt(N/density); m=int(np.ceil(cut*L/(2*np.pi*a)))
    j=np.array([(i,j) for i in range(m+1) for j in range(-m,m+1) if (i>0 or j>0)])
    k=2*np.pi*j/L; k2=np.sum(k*k,axis=1); keep=k2<=(cut/a)**2; k=k[keep]; k2=k2[keep]
    w=2*np.pi/L**2*np.exp(-a*a*k2/2)/(k2+kap**2)
    q=np.r_[np.ones(N//2),-np.ones(N//2)]
    rng=np.random.default_rng(seed); x=rng.uniform(0,L,(N,2)); z=np.exp(1j*x@k.T); rho=q@z
    shells=[np.isclose(k2,k2.min()*j) for j in [1,2,4,5,8]]
    def stat(x,rho):
        d=x[:N//2,None,:]-x[None,N//2:,:]; d-=L*np.rint(d/L); d2=np.sum(d*d,axis=2)
        return np.r_[np.dot(w,abs(rho)**2-N)/N,[np.mean(abs(rho[s])**2)/N for s in shells],np.sqrt(d2.min(axis=1)).mean()]
    out=[]; acc=0
    for t in range(sweeps):
        for i in rng.permutation(N):
            xp=(x[i]+rng.normal(0,0.7,2))%L if rng.random()<.9 else rng.uniform(0,L,2)
            zp=np.exp(1j*(xp@k.T)); dr=q[i]*(zp-z[i]); dH=np.dot(w,2*np.real(rho.conj()*dr)+abs(dr)**2)
            if np.log(rng.random()) < -b*dH:
                x[i]=xp; z[i]=zp;rho+=dr;acc+=1
        if t>=sweeps//2 and t%5==0:out.append(stat(x,rho))
    assert np.max(abs(rho-q@np.exp(1j*x@k.T)))<1e-9
    out=np.array(out); diff=out[:len(out)//2].mean(0)-out[len(out)//2:].mean(0)
    print('MC',N,density,a,kap,b,seed,'accept',round(acc/(sweeps*N),4),'mean',np.round(out.mean(0),5),'half diff',np.round(diff,4),flush=True)
    if dyn:
        def rhs(t,flat):
            y=flat.reshape(N,2); zz=np.exp(1j*y@k.T); rr=q@zz; g=-2*(np.imag(zz*rr.conj())*w)@k
            return (g[:,[1,0]]*[1,-1]).ravel()
        def invariants(X):
            zz=np.exp(1j*X@k.T);rr=q@zz; return np.dot(w,abs(rr)**2-N),q@X
        v=rhs(0,x.ravel()).reshape(N,2); eps=1e-5
        for i in [0,N-1]:
            grad=[]
            for j in range(2):
                dd=np.zeros_like(x);dd[i,j]=eps
                grad.append((invariants(x+dd)[0]-invariants(x-dd)[0])/(2*eps))
            assert np.max(abs(v[i]-q[i]*np.array([grad[1],-grad[0]])))<1e-7
        ti=np.linspace(0,40,401); sol=solve_ivp(rhs,(0,40),x.ravel(),t_eval=ti,rtol=2e-9,atol=2e-10,method='DOP853');assert sol.success
        X=sol.y.T.reshape(-1,N,2); En,Imp=zip(*(invariants(y) for y in X)); err=max(abs(np.array(En)-En[0])); ierr=np.max(abs(np.array(Imp)-Imp[0]));assert err<1e-5 and ierr<1e-8
        d=X[:,:N//2,None,:]-X[:,None,N//2:,:];d-=L*np.rint(d/L); d2=np.sum(d*d,axis=-1); near=d2.argmin(axis=2);changes=(near[1:]!=near[:-1]).sum(axis=0)/40
        sv=np.array([rhs(t,y.ravel()).reshape(N,2) for t,y in zip(ti,X)]); f,ps=welch(sv,fs=10,nperseg=200,axis=0); spec=ps.mean(axis=(1,2)); cf=np.cumsum(spec); med=f[np.searchsorted(cf,cf[-1]/2)]
        print('DYN',N,density,a,kap,b,seed,'drift',err,ierr,'rms v',np.sqrt(np.mean(sv**2)),'exchange rate',changes.mean(),'end survival',np.mean(near[-1]==near[0]),'median frequency',med,'peak frequency',f[spec.argmax()],flush=True)
    return out.mean(0)
if __name__=='__main__':
    for N in [16,32,64]:
        for kap in [0.,1.]:
            for b in [0.,1.,4.]:
                for seed in [21,22]:run(N,.5,.45,kap,b,seed,dyn=(N==32 and seed==21 and b in [0.,4.]))
    for density,a in [(.125,.45),(.5,.25)]:
        for b in [1.,4.]:
            for seed in [21,22]:run(32,density,a,0.,b,seed,dyn=(seed==21 and b==4.))
```

Measured S at first reciprocal shell, averaging the two chain means (not independent sample error bars):
| N | kap=0, b=0 | kap=0, b=1 | kap=0, b=4 | kap=1, b=1 | kap=1, b=4 |
|---:|---:|---:|---:|---:|---:|
|16|1.052785|.338520|.100430|.428310|.194970|
|32|.942625|.160030|.052585|.340275|.115335|
|64|1.078055|.091310|.025045|.299645|.093720|

Random b=0 positions are identical between kernels for each seed, by construction. At b=4 and kap=0 the product N*S1 is 1.6069,1.6827,1.6029, whereas the screened control's N*S1 is 3.1195,3.6907,5.9981. At fixed N=32 lowering density to .125 gives S1=.039855 at b=4; decreasing a to .25 at density .5 gives .040245. For N=64,b=4 the log S on shells k²/kmin²=1,2,4,5,8 is .025045,.046895,.09689,.10821,.168855, consistent with approximate quadratic suppression over these few shells. At b=0 it stays near unity. The screened kernel still produces local opposite-sign correlation. The separate nearest-opposite mean distance at N=32, density .5, core .45 falls from .97320 at b=0 to .52581 at b=4 for log, and .581565 for screened. These are finite-size MC estimates; half-chain differences often exceed .1 for higher shells at warm b, and two short chains do not establish mixing or phase boundaries. No thermodynamic limit, vortex unbinding transition or infinite-time spectral law established.

Dynamics (one seed per configuration; velocity RMS per Cartesian component, nearest-opposite identity changes per positive vortex per unit scaled time; endpoint survival is fraction matching initial nearest opposite, not continuous survival; spectral frequency cycles per time):
|d|a|kap|b|v RMS|identity changes|endpoint survival|median frequency|
|---:|---:|---:|---:|---:|---:|---:|---:|
|.5|.45|0|0|1.79032|1.053125|0|.20|
|.5|.45|0|4|.503969|.260938|.0625|.15|
|.5|.45|1|0|.975974|.992188|.125|.25|
|.5|.45|1|4|.424649|.232813|0|.10|
|.125|.45|0|4|.470997|.117188|.25|.05|
|.5|.25|0|4|.925608|.442187|.0625|.10|

Maximum sampled absolute energy drift 2.7041e-6 and translation impulse drift 1.2790e-13; finite-difference gradient checks and incremental density checks also succeeded. No time-step convergence or Fourier cutoff convergence certificate this run. Frequency resolution .05 and duration 40 are too short to infer individual modes, and the Welch spectrum is of a velocity observable, not a quantum Hamiltonian spectrum. A nearest-neighbor identity change does not necessarily indicate a clean two-body scattering event.

### Manager handoff / RESUME HERE

PCT4 supports a finite-volume, physically discriminating prediction: at fixed density, positive b and the stated smooth core, the lowest charge structure factor of the log-interacting gas decreases approximately inversely with system area, in contrast to the slower finite-size variation of a screened short-range control. This is consistent with ordinary Coulomb screening, not a new fundamental law. It does not require RH and does not by itself generate a distinguished logarithmic temporal spectrum. At b=4, neighbor identity changes persist even with suppressed low-k fluctuations and change strongly under core/density controls. Thus the isolated-pair energy law cannot simply be treated as a collection of fixed independent pair oscillators. No user notification recommended: model-specific screening and limited temporal spectra, no decisive broad falsification or substantial new discovery. P1 OPEN. Next action: derive linearized collective modes around a neutral periodic vortex crystal with an independently specified configuration; test whether the sign-indefinite symplectic dynamics can be stable, compare random and short-range controls and actual density of frequencies, without assuming Gibbs screening implies dynamic stability. Manager may audit; no previous project, peer file, schedule, workflow or physical gate changed; no CI or external lab receipt.


## PCT5 — neutral periodic vortex crystal: screening does not guarantee dynamical stability (2026-12-01 23:37 UTC)

Manager P-M5 handoff, BOARD blob 3520c09cd7f586845a98c8ce035ad5ca864e4c39; root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c read. Prior PCT4 in this file blob f68c99b752dbd922b420714cd02246382e45ff74. Independent physics lane, no old queues or physical gates touched. PCT4 measured finite-gas screening, not crystalline stability. The new hypothesis is that a neutral ordered vortex population might support stable, distinct log-generated collective frequencies, rather than the freely translating dipoles or gas fluctuations of PCT3/4. This calculation uses the same physically scaled periodic Hamiltonian as PCT4. Status: local executed model-specific result, independent audit pending, physical identification OPEN. No novel universal law asserted.

Take an even n by n periodic lattice, spacing sqrt(2) in PCT4 length units, L=n sqrt(2), density 1/2; assign q_i=(-1)^(i_x+i_y) (checker) or (-1)^i_x (stripe). Each site is an inversion center for the charge distribution, so every force vanishes by pair cancellation in the even Fourier kernel. This remains exact for anisotropic Fourier weights respecting k -> -k. Use half-plane reciprocal vectors, w=2pi/L² exp(-a² k²/2)/(k²+kap²)^(p/2). p=2, kap=0 is PCT4 regularized Poisson; p=2 kap=1 is screened; p=1,3 are dimensionless spectral-power controls, not Euler-fluid interactions. For p controls physical units can be restored with the same reference length and energy as PCT4; no fitted parameters. Random control multiplies each independent Fourier weight by positive iid uniform [.25,1.75], then divides factors by their mean within each exact reciprocal shell, preserving total shell weights and inversion, hence equilibrium. These are anisotropic Hamiltonian controls, not random stationary vortex positions.

With R_k=sum_i q_i exp(i k.x_i), H=sum_k w_k (|R_k|²-N), and J=diag(q_i) tensor [[0,1],[-1,0]], xdot=J grad H. Energy and translation impulse sum_i q_i x_i (on lifted coordinates) are conserved. Hessian offdiagonal blocks B_ij=2 q_i q_j sum_k w_k cos(k.(x_i-x_j)) k k^T, B_ii=-sum_{j!=i} B_ij. Linearized dynamical generator D=J B. In particular D^T B+B D=0 exactly; growth modes can have zero quadratic energy when B indefinite. This distinguishes energetic positivity from conservative spectral stability. Positive real part of an eigenvalue predicts exponential instability of the equilibrium; purely imaginary eigenvalues alone do not certify bounded dynamics in the presence of zero-mode Jordan blocks. No RH, prime phases or 1/2 damping threshold inserted; density 1/2 is a freely chosen computational density, not a result or exponent. Frequencies and growth rates are in inverse PCT4 dimensionless time (physical rate multiplied by A/(rho_fluid Gamma l²)). Instantaneous incompressible model, not causal relativistic waves.

Executed local NumPy/SciPy with OPENBLAS_NUM_THREADS=1 python /tmp/pct5.py, exit 0. 37 distinct Hessian eigencases plus one repeated baseline for nonlinear trajectory, all equilibrium, symmetry, translation, directional finite-difference assertions succeeded. One nonlinear DOP853 trajectory tested the fastest baseline unstable mode. Code exactly reproduces the execution:

```python
import numpy as np
from scipy.linalg import eig, expm
from scipy.integrate import solve_ivp

def build(n,a=.45,kap=0,p=2,pattern='checker',seed=None,cut=5.5):
    L=n*np.sqrt(2.); N=n*n
    ij=np.indices((n,n)).reshape(2,-1).T
    x=ij*np.sqrt(2.)
    q=(-1.)**(ij.sum(1) if pattern=='checker' else ij[:,0])
    m=int(np.ceil(cut*L/(2*np.pi*a)))
    j=np.array([(i,j) for i in range(m+1) for j in range(-m,m+1) if i>0 or j>0]); k=2*np.pi*j/L; k2=np.sum(k*k,axis=1); take=k2<=(cut/a)**2
    j,k,k2=j[take],k[take],k2[take]
    w=2*np.pi/L**2*np.exp(-a*a*k2/2)/(k2+kap**2)**(p/2)
    if seed is not None:
        rng=np.random.default_rng(seed); shell=np.sum(j*j,axis=1); fac=rng.uniform(.25,1.75,len(w))
        for s in np.unique(shell):
            ids=shell==s; fac[ids]/=fac[ids].mean()
        w*=fac
    def energy_grad(x):
        z=np.exp(1j*x@k.T); r=q@z
        return np.dot(w,abs(r)**2-N),-2*q[:,None]*((np.imag(z*r.conj())*w)@k)
    J=np.kron(np.diag(q),np.array([[0.,1.],[-1.,0.]]))
    phase=(x[:,None,:]-x[None,:,:])@k.T; co=np.cos(phase)
    B=2*np.einsum('ijk,k,ka,kb->ijab',co,w,k,k,optimize=True)*q[:,None,None,None]*q[None,:,None,None]
    B[np.arange(N),np.arange(N)]=0
    B[np.arange(N),np.arange(N)]=-B.sum(axis=1)
    H=B.transpose(0,2,1,3).reshape(2*N,2*N); D=J@H
    assert np.max(abs(energy_grad(x)[1]))<1e-10
    assert np.max(abs(H-H.T))<1e-11
    assert np.max(abs(H@np.tile([1.,0.],N)))<1e-10
    rng=np.random.default_rng(881); u=rng.normal(size=x.shape); u/=np.linalg.norm(u); h=1e-5
    fd=(energy_grad(x+h*u)[1]-energy_grad(x-h*u)[1]).ravel()/(2*h)
    assert np.max(abs(fd-H@u.ravel()))<1e-7
    ev,V=eig(D); growth=ev.real.max(); tol=1e-6; osc=np.sort(ev.imag[(abs(ev.real)<tol)&(ev.imag>tol)]); unstable=np.sum(ev.real>tol)
    print(n,a,kap,p,pattern,seed,cut,'growth',round(growth,8),'unstable',unstable,'osc',len(osc),'minmax',np.round(osc[[0,-1]],7) if len(osc) else [],'Hnegative',sum(np.linalg.eigvalsh(H)<-tol),flush=True)
    return x,q,J,energy_grad,D,ev,V

if __name__=='__main__':
    for n in [4,6,8]:
        for kap,p in [(0,2),(1,2),(0,1),(0,3)]:
            for pat in ['checker','stripe']:build(n,kap=kap,p=p,pattern=pat)
    for a in [.25,.65,.9]:
        for pat in ['checker','stripe']:build(6,a=a,pattern=pat)
    for seed in range(4):build(6,seed=seed)
    for cut in [4.5,6.5,7.5]:build(6,cut=cut)
    x,q,J,eg,D,ev,V=build(6); N=len(q); idx=ev.real.argmax(); u=V[:,idx].real; u/=np.linalg.norm(u); eps=1e-6; T=min(12.,4/ev[idx].real); times=np.linspace(0,T,61)
    def rhs(t,y):return J@eg(y.reshape(N,2))[1].ravel()
    y0=x.ravel()+eps*u; sol=solve_ivp(rhs,[0,T],y0,t_eval=times,rtol=2e-11,atol=2e-12,method='DOP853'); assert sol.success
    delta=sol.y.T-x.ravel(); pred=np.array([expm(t*D)@(eps*u) for t in times]);
    Hs=np.array([eg(y.reshape(N,2))[0] for y in sol.y.T]); impulse=sol.y.T.reshape(-1,N,2).transpose(0,2,1)@q
    print('DYN',T,'growth measured',np.log(np.linalg.norm(delta[-1])/eps)/T,'pred',ev[idx], 'relative error',np.linalg.norm(delta[-1]-pred[-1])/np.linalg.norm(pred[-1]),'energy drift',np.ptp(Hs),'impulse drift',np.max(abs(impulse-impulse[0])))
    assert np.linalg.norm(delta[-1]-pred[-1])/np.linalg.norm(pred[-1])<.01
```

Measured maximum positive real eigenvalue and counts (multiplicity, tolerance 1e-6); default core .45, cutoff 5.5. Format growth / unstable count / positive purely imaginary count:

| n | log checker | log stripe | screened checker | screened stripe | p=1 checker | p=3 checker |
|---:|---:|---:|---:|---:|---:|---:|
|4|.85595972/4/10|2.37653585/12/2|.51817074/4/10|1.94071792/14/0|2e-8/0/14|.56145281/4/10|
|6|.74503288/16/18|2.38384340/30/4|.52200839/20/14|1.94383804/34/0|.64964171/8/26|.59945816/16/18|
|8|.85595972/36/26|2.37753169/56/6|.51817074/36/26|1.94071792/62/0|.65800094/8/54|.57116019/36/26|

p=1 stripe growth 4.66704188 at all three sizes, p=3 stripe growth 1.27939630,1.28141880,1.28408925. Even the small p=1 checker case with no resolved exponential instability is unstable at larger sizes; finite-size stability is not a thermodynamic certificate. For n=6 log checker a=.25,.65,.9 the rates are .74494541,.63790074,.30491482; stripe rates 2.48634308,1.77463143,.91086474. For n=6 random shell-preserving checker weights (seeds 0..3) rates are 2.22605003,1.94775771,1.28948403,1.24919241; counts 32,24,13,18. These are selected finite controls, not an ensemble confidence interval. The isotropic kernel reduces growth in these four comparisons but does not stabilize. For n=6 baseline cutoff 4.5,5.5,6.5,7.5 rates .74506529,.74503288,.74503283,.74503283, all unstable counts 16 and negative Hessian counts 36. Positive imaginary band at cutoff 5.5 is [.7031966,1.7034484]; n=4 and n=8 bands [1.0296154,1.7034484] and [.5306013,1.7034484]. No spectrum matching was done because the stipulated stable-wave tower premise fails in these configurations. The exact finite model is Hamiltonian; this is instability, not dissipative linewidth.

Nonlinear validation baseline n=6, initial amplitude 1e-6, duration 5.368890579678485, 61 samples: measured growth .7450323247297986 versus eigenvalue .745032877954376; final perturbation vector relative error 5.746765240032841e-6 versus full linear propagator, energy peak-to-peak drift 1.4210854715202004e-14, lifted impulse drift 5.063101537488191e-15. This verifies the small-amplitude physical growth prediction for one trajectory, not long-time nonlinear fate, rigorous eigenvalue enclosures, all configurations, or laboratory realization. No fitted spectral exponent, zeta comparison or external CI claim.

### Manager handoff / RESUME HERE
PCT5: all 6 tested isotropic Poisson checker/stripe baselines are exponentially unstable, despite exact stationarity, conserved energy, and earlier gas screening. Screening controls also unstable. Increasing core smoothness weakens but does not remove growth in tested interval; random shell-preserving anisotropy increases baseline checker growth in four seeded cases. Concrete discriminant: measure perturbation growth versus stripe/checker ordering, core radius and independent screening; compare to the computed conservative linear generator, not a Gibbs temperature criterion. Finite Fourier refinement and one nonlinear trajectory support this narrow model result. No substantial new fundamental discovery or general falsification of RH-as-physics; no routine notification. Next action: test physically allowed travelling neutral dipole lattices (relative equilibria) rather than static ionic checkerboards, derive co-moving stability and compare against isolated dipoles and shell controls; if no stable collective branch, retire simple vortex-crystal route. Preserve all previous results, no peer paths, gates, workflows or schedules changed.


## PCT6 — travelling neutral dipole lattices: co-moving stability and exact zero-mode shear (2026-12-02)

Manager P-M6 board blob db3069dbc314f467ddf9502c6384aca9370c0433; root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c and old research state/protocol inspected. Prior PCT5 blob bb92c11e789596fcd27ddb32651bff34c802abb7. Physics-first separate lane, prior Cathedral queues and protected gates not altered. Hypothesis: neutral periodic vortex dipoles might support an independently generated stable wave spectrum in a uniformly moving frame even though static checkerboards failed. This is a finite regularized conservative incompressible vortex model, not relativistic causal propagation, a physical experiment, or an arithmetic law. Adjacent literature context (not the source of this calculation): Lydon, Nazarenko and Laurie, Dipole dynamics in the point vortex model, https://doi.org/10.1088/1751-8121/ac89bc ; Franzoi, Hmidi and Montalto, https://arxiv.org/abs/2607.07613 (vortex patches, not the present periodic point model).

### Dynamics and independent controls

Use PCT4/5 Hamiltonian H=sum_k w_k(|rho_k|²-N), rho_k=sum_i q_i exp(i k.x_i), w_k=2pi/(Lx Ly) exp(-a² k²/2)/(k²+kap²)^(p/2) on one half of nonzero reciprocal modes. xdot_i=q_i J0 grad_i H, J0=[[0,1],[-1,0]], q_i=+/-1. Units as PCT5; p!=2 are reference-unit-normalized power-law controls rather than alternative Euler fluids. Rectangular n by n Bravais cells with sides 2 sqrt(r), 2/sqrt(r), area 4, vortex density 1/2, two sites b_+=0 and b_-=(offset_x cell_x,offset_y cell_y). No prime frequencies, zeta coefficients, or chosen RH exponent in the generator. For every offset, equal-sign forces vanish by lattice inversion; opposite-sign contributions to velocities are equal because q signs cancel in the velocity equation and the odd kernel reverses under exchanging the two sublattices. Thus all cells translate at exactly common velocity v(b_-), not just at one tuned separation. The co-moving frame subtracts constant v; the linear generator is unchanged. It preserves energy (translation invariance) and lifted impulse sum_i q_i x_i (neutrality). The finite energy and impulse conservation do not impose imaginary spectrum.

Let C(R) be the 4x4 Hessian row block from cell 0 to cell R. Off-diagonal site blocks are 2 q_i q_j sum_k w_k cos(k.(b_i-b_j-R)) k k^T; self blocks are minus the sum of all other site blocks in that row. Bloch reduction is exact on the finite torus: F(theta)=sum_R C(R) exp(-i theta.R_cell), D(theta)=diag(J0,-J0) F(theta), with conjugate blocks paired by opposite theta. Fourier sign only permutes sectors. F is Hermitian; growth is Re eigenvalue of D. The zero Bloch sector has an exact additional property: write uniform perturbations as centre shift c and separation perturbation d. Since both sublattices move at v(d), d_dot=0 and c_dot=(dv/dd)d in a reference co-moving frame. Therefore D(0)^2=0, and when dv/dd!=0 there is secular shear, not an internal harmonic mode. Quotienting global translation removes that drift; no claim of instability based solely on numerical near-zero eigenvalues. Nonzero Bloch sectors distinguish genuine collective instability from that drift. For one isolated Gaussian-smoothed pair on the plane, the radial Poisson equation gives |v(d)|=(1-exp(-d²/(2a²)))/d; d remains fixed and the pair has no internal nonzero linear frequency. This rules out treating the isolated translating relative coordinate as a logarithmic harmonic oscillator in this specific model.

### Executed local calculation

OPENBLAS_NUM_THREADS=1 python /tmp/pct6.py, exit 0. 27 grid eigencases (three ratios, nine offsets; two offsets are stationary by symmetry in each ratio), 15 size refinements, 7 kernel controls, 3 cutoff refinements, 3 isolated cases, and one repeated baseline for a direct-force trajectory, i.e. 55 distinct input cases plus repeated validation. Assertions for equal drift, Hermitian Fourier Hessian, translation nulls, zero-sector nilpotence, direct-force finite differences, full generator versus Bloch and nonlinear response all executed. The following is the locally executed script:

~~~python
import numpy as np
from scipy.linalg import eigvals
from scipy.integrate import solve_ivp
J0=np.array([[0.,1.],[-1.,0.]])
q=np.array([1.,-1.]); J=np.kron(np.diag(q),J0)
def model(n,ratio=1.,offset=(0.,.25),a=.45,kap=0.,p=2.,seed=None,cut=5.5,scale=1.):
    cell=2*scale*np.array([np.sqrt(ratio),1/np.sqrt(ratio)]); L=n*cell
    R=np.indices((n,n)).reshape(2,-1).T*cell; b=np.array([[0.,0.],np.array(offset)*cell]); M=len(R)
    m=np.ceil(cut*L/(2*np.pi*a)).astype(int)
    ij=np.array([(i,j) for i in range(m[0]+1) for j in range(-m[1],m[1]+1) if i>0 or j>0]); k=2*np.pi*ij/L; k2=np.sum(k*k,axis=1); take=k2<=(cut/a)**2; k,k2,ij=k[take],k2[take],ij[take]
    w=2*np.pi/np.prod(L)*np.exp(-a*a*k2/2)/(k2+kap**2)**(p/2)
    if seed is not None:
        rng=np.random.default_rng(seed); f=rng.uniform(.25,1.75,len(w)); shell=np.round(k2,10)
        for s in np.unique(shell):
            z=shell==s; f[z]/=f[z].mean()
        w*=f
    C=np.zeros((M,4,4)); v=np.zeros((2,2)); kk=np.einsum('ki,kj->kij',k,k).reshape(-1,4)*w[:,None]
    for i in range(2):
        for j in range(2):
            phase=(b[i]-b[j]-R)@k.T
            B=(2*q[i]*q[j]*(np.cos(phase)@kk)).reshape(M,2,2)
            if i==j:B[0]=0
            C[:,2*i:2*i+2,2*j:2*j+2]+=B
            C[0,2*i:2*i+2,2*i:2*i+2]-=B.sum(axis=0)
            v[i]+=-2*q[j]*J0@(np.sin(phase).sum(axis=0)*w@k)
    assert np.max(abs(v[0]-v[1]))<1e-10
    F=np.fft.fftn(C.reshape(n,n,4,4),axes=(0,1)); D=J@F
    assert np.max(abs(F-F.conj().swapaxes(-1,-2)))<1e-10
    assert np.max(abs(F[0,0]@np.tile(np.eye(2),(2,1))))<1e-10
    ev=np.linalg.eigvals(D); growth=ev.real.copy(); growth[0,0]=0
    idx=np.unravel_index(growth.argmax(),growth.shape); g=growth[idx]; count=np.sum(growth>1e-7); osc=np.sum((np.abs(ev.real)<1e-7)&(ev.imag>1e-7))
    assert np.max(abs(D[0,0]@D[0,0]))<1e-9
    return g,count,osc,np.linalg.norm(v[0]),idx,ev,(R,b,k,w,C,D,v)
if __name__=='__main__':
    best=[]
    for r in [.5,1.,2.]:
        for x,y in [(0,.125),(0,.25),(0,.375),(0,.5),(.25,.25),(.5,.125),(.5,.25),(.5,.375),(.5,.5)]:
            z=model(6,r,(x,y));best.append((z[0],r,x,y));print('grid',r,x,y,z[:5])
    for g,r,x,y in sorted(best)[:5]:
        for n in [4,8,12]: print('refine',n,r,x,y,model(n,r,(x,y))[:5])
    for kap,p,seed in [(1,2,None),(0,1,None),(0,3,None)]+[(0,2,s) for s in range(4)]:
        print('control',kap,p,seed,model(6,1,(0,.25),kap=kap,p=p,seed=seed)[:5])
    for cut in [4.5,6.5,7.5]: print('cut',cut,model(6,1,(0,.25),cut=cut)[:5])
    for s in [2,4,8]:
        z=model(1,offset=(0,.5/(2*s)),scale=s);print('isolated',s,z[:5], 'infinite',2*(-np.expm1(-.5**2/(2*.45**2))))
    n=4;g,_,_,_,idx,ev,aux=model(n);R,b,k,w,C,D,v=aux
    X=(R[:,None,:]+b[None,:,:]).reshape(-1,2); Q=np.tile(q,len(R)); N=len(Q)
    def eg(y):
        z=np.exp(1j*y.reshape(N,2)@k.T);rho=Q@z
        grad=-2*Q[:,None]*((np.imag(z*rho.conj())*w)@k)
        return np.dot(w,abs(rho)**2-N), (grad@J0.T*Q[:,None]).ravel()
    assert np.max(abs(eg(X.ravel())[1]-np.tile(v,(len(R),1)).ravel()))<1e-10
    B=np.zeros((4*n*n,4*n*n)); ij=np.indices((n,n)).reshape(2,-1).T
    for i,ii in enumerate(ij):
        for j,jj in enumerate(ij):
            d=(jj-ii)%n;B[4*i:4*i+4,4*j:4*j+4]=C[d[0]*n+d[1]]
    Dfull=np.kron(np.eye(n*n),J)@B
    assert abs(eigvals(Dfull).real.max()-g)<1e-8
    rng=np.random.default_rng(90); u=rng.normal(size=4*n*n);u/=np.linalg.norm(u); h=1e-5
    assert np.max(abs((eg(X.ravel()+h*u)[1]-eg(X.ravel()-h*u)[1])/(2*h)-Dfull@u))<1e-7
    e,V=np.linalg.eig(Dfull);ii=e.real.argmax();u=V[:,ii].real;u/=np.linalg.norm(u);eps=1e-6; t=3/g
    drift=np.tile(v,(len(R),1)).ravel(); y0=X.ravel()+eps*u
    sol=solve_ivp(lambda t,y:eg(y)[1]-drift,(0,t),y0,t_eval=np.linspace(0,t,41),rtol=1e-11,atol=1e-12,method='DOP853');assert sol.success
    from scipy.linalg import expm
    pred=expm(t*Dfull)@(eps*u);obs=sol.y[:,-1]-X.ravel();err=np.linalg.norm(obs-pred)/np.linalg.norm(pred);en=np.ptp([eg(y)[0] for y in sol.y.T]);imp=np.max(abs((sol.y.T.reshape(-1,N,2).transpose(0,2,1)@Q)-(X.T@Q)))
    print('DYN',g,np.log(np.linalg.norm(obs)/eps)/t,err,en,imp);assert err<.01 and en<1e-8 and imp<1e-8
~~~

Maximum nonzero-sector growth rate at n=6 (72 vortices); columns aspect r=.5,1,2, a=.45, cutoff 5.5. All cases exhibit positive real part; rate in inverse scaled time:

| offset | .5 | 1 | 2 |
|---|---:|---:|---:|
|0,.125|1.399517|.632882|.150533|
|0,.25|2.169746|1.094946|.223093|
|0,.375|2.389526|1.262491|.179689|
|0,.5|2.383843|1.051760|.099387|
|.25,.25|1.647644|.311243|1.647644|
|.5,.125|.243801|.897007|2.369663|
|.5,.25|1.596330|.869713|2.355306|
|.5,.375|2.193718|.880710|2.346680|
|.5,.5|2.330727|.855960|2.330727|

All five least unstable choices remained unstable at n=4,8,12 (32,128,288 vortices). Growth in order n=4,6,8,12:
r=2,offset=(0,.5): [.064450,.099387,.212928,.193046] (stationary).
r=2,(0,.125): [.113214,.150533,.136295,.150533], drift .143487.
r=2,(0,.375): [.059910,.179689,.227903,.194284], drift .142921.
r=2,(0,.25): [.046521,.223093,.218509,.223093], drift .202521.
r=.5,(.5,.125): [.280428,.243801,.280428,.280428], drift .659751.
Size refinement detects larger unstable rates missed by smaller boxes; these finite samples cannot bound an entire continuous parameter family.

Baseline n=6,r=1,offset=(0,.25): drift .50630749, growth 1.09494604, 40 positive real eigenvalues at tolerance 1e-7 excluding uniform sector. Positive imaginary counts from the script can include numerically split uniform-sector zeros; they are not used to infer an oscillator tower. Screened (kap=1,p=2) growth 1.00031651; p=1 growth 3.04398349; p=3 growth .36992130. Four seeded shell-weight random controls (positive anisotropy preserving mean weight per shell) growth 2.62160259,1.36447184,2.78151765,1.91488307. They preserve translation symmetry, not arbitrary disordered positions. Baseline cutoff 4.5,5.5,6.5,7.5 growth 1.09495928,1.09494604,1.094946037,1.094946037. Isolated d=.5, boxes 4,8,16 speed .82147107,.89654515,.91504307 vs plane .92118499; no nonzero sector for single pair, no internal oscillatory eigenvalues. The isolated limit is not a stable harmonic spectrum.

Direct nonlinear n=4 baseline: predicted maximum growth 1.0949460408909948; measured 1.094945491266104 for initial amplitude 1e-6 over t=3/g; perturbation vector relative error vs full linear propagator 2.81785e-6, energy peak-to-peak 7.10543e-15, lifted impulse maximum drift 1.38926e-14. Finite numerical result, not a proof of stability for all parameters or exact interval certificate. No damping, no physical dissipation rate or critical exponent established. No spectral comparison with zeta because stable-wave prerequisite failed; no significance search or fitted constants.

### Manager handoff / RESUME HERE

All 27 sampled neutral relative-equilibrium lattice configurations fail the stable-spectrum test; 15 refinements and one nonlinear trajectory support a physically discriminating prediction of exponential distortion even in a translating frame. The exact uniform-mode result explains why an isolated dipole is not an internal logarithmic oscillator, and finite-density collective coupling causes real growth rather than producing a stable frequency tower in these cases. Retire the tested simple free periodic vortex crystal mechanism as a candidate, not all vortices or the RH-as-physics hypothesis. No user notification warranted: finite parameter sweep and standard symmetry mechanism, no new fundamental law or broad decisive falsification. P1 OPEN. Next action proposed for manager: test confined neutral dipole dynamics with an independently derived strip Green function and actual periodic transverse motion, then compare against generic smooth confinement and amplitude dephasing; this introduces a physically meaningful boundary rather than more unconfined lattice sweeps. No old project, peer file, workflow, physical gate or schedule altered. Local execution only; external CI and independent audit not claimed.


## PCT7 — exact no-oscillation theorem for a neutral point-vortex pair in a straight strip (2026-12-02)

Physics-first lane; root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, manager board blob 2100a17d0be461ab72791ab14ecd9a8feb80a28a, PCT6 read from lane blob 789ed2b885ea82476d86e14325d4ead0de94305a. The dedicated AGENTS file was absent (404); root rules apply. Hypothesis: the physical no-normal-flow boundaries of a straight channel could turn the free neutral pair's relative shear into a stable periodic internal oscillator. Unlike PCT5/6 finite lattice sweeps, we can decide the entire two-point-vortex strip family analytically. Related literature: Arratia, Caulfield & Chomaz, Phys Rev Fluids 3 053901 (2018), https://doi.org/10.1103/PhysRevFluids.3.053901 (different, equal-sign vortex rows). No priority or novelty claim. The present result is for ideal 2D incompressible inviscid point vortices, not finite-core fluids, laboratory measurement, quantum vacuum, or RH.

### Independently derived boundary dynamics

Strip 0<y<W, infinite in x, circulations +Gamma and -Gamma, Gamma>0. Put a=pi/W. The Dirichlet Green function for -Laplacian is (1/(4pi)) log[(cosh(a(x1-x2))-cos(a(y1+y2)))/(cosh(a(x1-x2))-cos(a(y1-y2)))]. This follows by mapping z to exp(a z) in the upper half-plane and using the opposite image; it vanishes on both walls, has singularity -log(distance)/(2pi), and its regular diagonal is log(2 sin(ay)/a)/(2pi). The physical Hamiltonian per unit fluid density is Gamma^2/(2pi) times the dimensionless H below, up to an additive constant. The point-vortex symplectic convention is q_i xdot_i=(Gamma/(2pi)) H_yi, q_i ydot_i=-(Gamma/(2pi)) H_xi with q_i=+1,-1. Translation invariance conserves delta=y1-y2 (horizontal impulse/Gamma). Define x=x1-x2, Y=(y1+y2)/2, u=a x, v=a(Y-W/2), b=a delta/2, c=sin^2 b, S=cos^2 v, r=sinh^2(u/2). Reduced domain S>c, |v|<pi/2-|b|; remove collision u=0 when b=0. Exact reduced Hamiltonian and evolution, with time tau=a^2 Gamma t/(2pi):

H(u,v)=.5 log(S-c)+.5 log[(r+c)/(r+S)],
du/dtau=H_v, dv/dtau=-H_u.

H_u=.5 sinh(u)[1/(2(r+c))-1/(2(r+S))] has strict sign u for u!=0. Consequently any fixed point requires u=0. For nonzero delta, H(0,v)=.5 log[c(1-c/S)], and its derivative has strict sign -v; hence the unique reduced fixed point is (0,0), i.e. the symmetric transverse pair translating along the channel. Its physical centre speed is Gamma/(2W) cot(pi delta/W), derived by differentiating H(0,0)=.5 log[c(1-c)] in delta. At delta=W/2 it is stationary. Its reduced Hessian has diagonal A=(1-c)/(4c), B=-c/(1-c), zero off-diagonal. Thus AB=-1/4 exactly for every 0<|delta|<W. The dimensionless eigenvalues are +1/2 and -1/2. In dimensional units the positive linear growth rate is **lambda=pi Gamma/(4 W^2)**, independent of pair spacing at fixed circulation and width. This is a conservative saddle, not a frequency or damping coefficient. Gamma has units length^2/time. The isolated-plane limit W->infty at fixed delta recovers vanishing growth and the free shear of PCT6. Doubling channel width at fixed Gamma reduces growth by four. Neither prime input nor RH exponent appears in this derivation; the dimensionless 1/2 is a normalization-dependent instability rate, not a zeta critical line.

### Global obstruction (not merely linear or sampled)

For 0<|delta|<W, the reduced domain is an open simply connected strip with a smooth nonvanishing vector field except its unique saddle of index -1. A nonconstant periodic orbit of a smooth autonomous planar flow is a simple closed trajectory (taking its minimal period) of index +1. Its interior is contained in the strip and can contain either no equilibrium (index 0) or only the saddle (index -1), contradiction. For delta=0 the removed collision line u=0 splits the domain into two components; on either, dv/dtau has fixed nonzero sign, directly excluding any nonconstant periodic orbit. Thus no regular internal periodic orbit or elliptic equilibrium exists anywhere in the ideal neutral strip pair. This is stronger than PCT6 finite parameter exclusion, but it does not exclude multiple pairs, curved boundaries, finite core effects, external flow, or higher-dimensional waves. No zeta spectral fit is appropriate because the hypothesized stable oscillator is absent.

### Controls and independent discriminants

Add a smooth external conservative shear Hamiltonian k v^2/2, k>=0 (realizable for the fixed-delta reduced problem via a quadratic streamfunction difference; e.g. a cubic background streamfunction for nonzero delta, with strength depending on delta if k is held fixed). This is a generic reduced confinement control, not a self-generated field. B becomes k-c/(1-c); the saddle persists for k<kcrit=c/(1-c), an elliptic linear mode appears for k>kcrit with angular frequency sqrt(A*(k-kcrit)) in tau units, and the equality case is degenerate, not asserted stable. At fixed dimensionless k=.3 and 3 the stable-to-unstable spacing fractions are 0.31900572004 and 0.66666666667 respectively, from (2/pi) atan(sqrt(k)); no universal spacing threshold. Fixed k across delta is a mathematical control, not a single fixed background flow. At k=2kcrit the linear frequency equals the magnitude of the original growth rate; at k=.5kcrit the growth is reduced to 1/sqrt(8). This explicitly distinguishes a numerical half from a physical stability mechanism. No arbitrary fit to arithmetic targets.

### Executed local certificate

Executed the following equivalent JS functions in the tool's V8 runtime, using 15 distinct initial parameter cases and 3 step-size refinements. Finite difference Hessian/linear-generator checks, nonlinear RK4 evolution, rate checks and Hamiltonian drift assertions all succeeded. No external CI claim. Code below reproduces the run in Node.js (prints results); h and tolerances are numerical controls, not physical constants.

~~~js
const add=(x,y,h)=>x.map((v,i)=>v+h*y[i]);
const norm=x=>Math.hypot(...x);
function evalH(u,v,b,k=0){
  const c=Math.sin(b)**2,S=Math.cos(v)**2,sh=Math.sinh(u/2)**2;
  const A=2*(sh+c),B=2*(sh+S);
  if(!(S>c && A>0)) throw Error("outside strip or collision");
  const H=.5*Math.log(S-c)+.5*Math.log(A/B)+.5*k*v*v;
  const Hu=.5*Math.sinh(u)*(1/A-1/B);
  const Hv=-.5*Math.sin(2*v)/(S-c)+Math.sin(2*v)/B+k*v;
  return [H,[Hv,-Hu]];
}
function rk4(f,y,h){
  const a=f(...y),b=f(...add(y,a,h/2)),c=f(...add(y,b,h/2)),d=f(...add(y,c,h));
  return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
}
function run(frac,mult,h=.002){
  const b=Math.PI*frac/2,c=Math.sin(b)**2;
  const A=(1-c)/(4*c),B=(mult-1)*c/(1-c),k=mult*c/(1-c);
  const ev=Math.sqrt(Math.abs(A*B));
  const f=(u,v)=>evalH(u,v,b,k)[1];
  const d=1e-6, J1=f(d,0).map((v,i)=>(v-f(-d,0)[i])/(2*d)),J2=f(0,d).map((v,i)=>(v-f(0,-d)[i])/(2*d));
  const err=Math.max(Math.abs(J1[0]),Math.abs(J1[1]+A),Math.abs(J2[0]-B),Math.abs(J2[1]));
  if(err>1e-7)throw Error("Jacobian check");
  const eps=1e-6, unstable=B<0, y0=unstable?[eps,-A/ev*eps]:[eps,0];
  const T=unstable?4/ev:10*2*Math.PI/ev, N=Math.ceil(T/h);h=T/N;
  let y=y0.slice(), H0=evalH(...y,b,k)[0], drift=0,phase=0;
  function angle(y){return Math.atan2(Math.sqrt(Math.abs(B))*y[1],Math.sqrt(A)*y[0]);}
  for(let i=0;i<N;i++){
    const old=angle(y);y=rk4(f,y,h);const a=angle(y)-old;
    phase+=Math.atan2(Math.sin(a),Math.cos(a));
    drift=Math.max(drift,Math.abs(evalH(...y,b,k)[0]-H0));
  }
  const measured=unstable?Math.log(norm(y)/norm(y0))/T:Math.abs(phase)/T;
  if(Math.abs(measured/ev-1)>2e-5 || drift>1e-10)throw Error("dynamics check");
  return {frac,mult,ev,measured,err,drift};
}
const results=[];
for(const frac of [.1,.25,.5,.75,.9])for(const mult of [0,.5,2])results.push(run(frac,mult));
for(const frac of [.1,.5,.9])results.push(run(frac,0,.001));
const physical=[1,2,4,8].map(W=>({W,growth:Math.PI/(4*W*W)}));
console.log(JSON.stringify({results,physical},null,2));
~~~

Measured positive growth in tau units for baseline k=0, intermediate control k=.5kcrit, and stable angular frequency for k=2kcrit, respectively:

| delta/W | baseline | intermediate | stable control |
|---:|---:|---:|---:|
|.10|.5000000228854572|.35355345949413447|.49999999989559674|
|.25|.5000000003806121|.3535533921221871|.49999999999691735|
|.50|.5000000000465735|.3535533907515067|.5000000000004119|
|.75|.49999999999349204|.35355339060664187|.5000000000004639|
|.90|.4999999999856731|.3535533905854744|.5000000000004706|

Maximum absolute finite difference Jacobian error 1.642391112e-9; maximum energy drift 4.440892099e-15; maximum absolute rate deviation 6.89008607e-8. Refining h to .001 gave baseline rates .5000000228854613, .5000000000465765, .49999999998567674 for fractions .1,.5,.9, showing small finite-amplitude deviations dominate integration error here. Predicted physical rates for Gamma=1 and W=1,2,4,8 in consistent units: .7853981634,.1963495408,.04908738521,.01227184630. These dimensional numbers are analytic evaluations, not independent laboratory observations. The code only integrates the reduced ODE near equilibria; the global periodic-orbit exclusion is the analytic index argument. No prime statistics or zeta modes derived.

### Manager handoff / RESUME HERE

PCT7 rigorously excludes all noncolliding regular periodic internal motion for the entire ideal opposite-circulation two-point-vortex straight-strip model. It predicts a universal separation-independent dimensional growth rate and a movable stability threshold under externally imposed shear. A rate of 1/2 alone cannot be interpreted as the RH critical exponent. The proof is model-specific and not claimed new to vortex literature. No routine user notification: this is an exact narrowing of one hypothesis, not evidence for RH-as-physics or a broad falsification. Recommend retire simple free and straight-channel point dipoles as autonomous harmonic generators; next try an independently generated bounded curved geometry (e.g. disk Green function, check equilibrium and stability before comparing spectra), or shift to compressible causal wave fields if the manager prioritizes that. Independent audit pending. No old project, physical gate, peer-owned file, schedule or protected workflow altered.


## PCT8 — curved confinement selects a golden-ratio vortex equilibrium, but not arithmetic spectral structure (2026-12-02)

Physics-first lane; prior PCT7 read, root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; manager BOARD blob 9b179049b18b19544a0de88bc3c0f664dc9ff40b, P-M8 assigns bounded curved-domain Green function explicitly; lane pre-write blob 97ead0ab75ec16d8611fbd15af1b06bb53fd00c2. Prior straight-strip saddle/no-periodic-orbit theorem is the geometric control, not rerun. User's current independent physics directive supersedes the old Cathedral research queue; no native operator, gate, protected workflow, peer file, or schedule altered. Status: model-specific exact derivation and executed numerical experiment; PHYSICAL IDENTIFICATION PENDING, independent audit pending. No novel-to-literature claim. Related known work: Pensive Billiards, Point Vortices, And The Silver Ratio, https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/pensive-billiards-point-vortices-and-the-silver-ratio/760C9A9533AF05E8FCE0F8DDCCD27A37 , section 4.4 describes integrable disk dipoles, and section 4.3.3 discusses golden/silver ratios in a DIFFERENT half-plane problem. Our disk result should be compared with prior disk bifurcation literature before any priority claim.

### Physical hypothesis and exact independently derived geometry

Can a curved no-normal-flow boundary (without externally prescribed harmonic restoring forces) reverse the PCT7 saddle, generate a stable oscillator, and select a nonarbitrary numerical ratio or critical energy threshold? Use two ideal opposite point circulations +/-Gamma in an inviscid 2D incompressible fluid in a rigid circular disk of radius R. All lengths below scaled by R; tau=Gamma*t/(2*pi*R^2), Gamma>0 with units length^2/time. No primes, zeta amplitudes, golden angle or phi input. The disk boundary is externally specified geometry; it is not dynamically generated. The Green function for -Laplacian, G(z,w)=log(|1-z conj(w)|/|z-w|)/(2*pi), follows from inversion, vanishes for |z|=1, and has regular diagonal log(1-|z|^2)/(2*pi). Let D=|z1-z2| and A=(1-|z1|^2)(1-|z2|^2)>0. The image identity |1-z1 conj(z2)|^2=D^2+A gives dimensionless renormalized Hamiltonian

    H = (1/2) log[D^2 A/(D^2+A)] = -(1/2) log(D^(-2)+A^(-1)).

Physical Hamiltonian per unit density and depth is Gamma^2 H/(2*pi) up to an additive constant. The two symplectic signs are opposite: xdot_i=q_i H_yi, ydot_i=-q_i H_xi in tau units, q1=1,q2=-1. This conserves H and rotational impulse J=|z1|^2-|z2|^2. The zero-impulse manifold has equal radii, so after a fixed rotation one can write z1=(a,b), z2=(-a,b), a>0, a^2+b^2<1. This symmetry is invariant (verified directly by full gradient below); the diameter orientation is fixed at J=0. Put u=1-a^2-b^2. Then

    H(a,b) = -1/2 log[(2a)^(-2)+u^(-2)],
    adot=H_b/2, bdot=-H_a/2.

The reduced Liouville measure is a constant multiple of da db (pullback of signed vortex symplectic form to this slice is 2 da wedge db, up to overall convention). H_b has strict sign -b for b!=0. On b=0, H(a,0)=log[2a(1-a^2)/(1+a^2)]. Its derivative vanishes exactly at 1-a^4=4a^2, i.e. a0^2=sqrt(5)-2=phi^(-3), a0=phi^(-3/2). The last expression is an algebraic consequence, not an input. H(a,0) tends to -infinity at both endpoints and has just one maximum. The Hessian at (a0,0) is diagonal with Haa=-1/a0^2-2(1+a0^2)/(1-a0^2)^2-2(1-a0^2)/(1+a0^2)^2 and Hbb=-2/(1-a0^2)+2(1-a0^2)/(1+a0^2)^2, both strictly negative. Thus the exact small-amplitude angular frequency is omega0=sqrt(Haa Hbb)/2 in tau units. Compare PCT7 strip: a saddle with positive growth pi Gamma/(4 W^2) instead, despite logarithmic image interactions in both systems. At matched diameter W=2R, disk oscillation and strip instability have distinct physical rates. Doubling R reduces disk frequency by four at fixed Gamma; equilibrium radius ratio is unchanged.

The equilibrium is orbitally Lyapunov stable even allowing small perturbations with nonzero J: write relative vector z1-z2=2a e and midpoint C=c e+b e_perp. Then A=(1-a^2-b^2-c^2)^2-4a^2c^2, with both wall distances positive. For fixed a, A is maximized strictly at b=c=0, and H increases strictly with A. Maximizing in a yields precisely the rotational orbit of (a0,-a0). Collision or wall approach sends H to -infinity uniformly, so superlevel sets are compact inside the collision-free domain. Strict maximality modulo rotations and conservation of H prove Lyapunov stability of this equilibrium orbit, not attraction or stability of every individual orientation under J!=0. On J=0 every nonmaximal level consists of one regular simple closed curve: H(a,b) strictly decreases with |b|, H(a,0) has one maximum and crosses each lower energy twice, and H tends to -infinity at the wall and a=0. There are no other critical points. Smooth nonzero tangent flow on each compact closed level is periodic. This is exact, not inferred from the finite simulation.

This is a constructive reversal of the prior strip no-go: geometry alone can generate stable internal periodic dipole motion and an exact golden-ratio radius. However every observable along a single J=0 periodic orbit has Fourier lines only at integer multiples of its one fundamental frequency (in the usual L2 sense for square-integrable time observables). In particular this entire sector cannot generate the incommensurate family log(p), since log(2)/log(3) is irrational by unique factorization. Nor does the small-amplitude frequency establish any link to zeta zeros; none were fitted or used. Across initial energies the period is measured below to vary continuously (local analytic regular-level dependence away from the equilibrium); a population of initial conditions is not a universal fixed arithmetic spectrum.

### Critical energy test: the apparent half depends on phase-space conditioning

For a dimensionless inverse temperature beta>=0, use the unmodified point-vortex Gibbs factor exp(-beta H). Beta includes the energy scale Gamma^2/(2*pi) with density/depth as appropriate. For nonnegative beta, the weight (D^(-2)+A^(-1))^(beta/2) is bounded above and below by positive constants times D^(-beta)+A^(-beta/2) (beta fixed). In the full disk product measure d^2z1 d^2z2, the collision singularity is locally two-dimensional and requires beta<2; the wall factor is the product of two integrals of (1-|z|^2)^(-beta/2), finite exactly for beta<2. Divergence at beta>=2 follows already from a collision patch away from walls, or one vortex near a wall and the other fixed away. Hence full canonical integral finite iff beta<2. On the zero-impulse reduced half disk, D=2a, A=u^2; the same comparison reduces to a^(-beta)+u^(-beta). Both integrable for beta<1: for a term integrate bounded transverse length in b, and for u use planar polar coordinates on the half disk. At beta>=1 a fixed interior b interval and a->0 already diverges, as does a regular wall patch. The reduced threshold is beta=1. If one merely writes beta=2*sigma, reduced and full thresholds are respectively sigma=1/2 and sigma=1; this is a convention, NOT a physically derived map to zeta. Moreover divergence occurs on the high-beta side, opposite to prime energy as sigma increases. Negative beta weights are integrable because H is bounded above and the disk measure finite. A finite vortex core would regularize these singularities, removing the finite-domain divergence; no thermodynamic-limit transition established. The same dynamics, different measure, different threshold. This is not an RH law.

Controls: replace the inverse-square sum in the reduced H by H_p=-(1/p)log[(2a)^(-p)+u^(-p)], p=1,4, keeping reduced canonical equations. These are deliberately generic power-mean controls, not actual Green functions. Add six small bounded seeded random smooth conservative perturbations r0*a^2+r1*b^2+r2*a^2*b^2 to H_2. The same reduced beta threshold holds for all such controls by comparison with a^(-beta)+u^(-beta), but equilibrium radius and period move (see receipt). A separate exact generic inverse-power energy control K=-exp(-p H) for p>0 preserves every phase curve and rescales the vector field by the positive factor p exp(-p H), constant along each orbit. It has the identical golden equilibrium and orbital stability, yet exp(-beta K) diverges for every beta>0 on a collision patch (integral exp(const*a^(-p)) da). This last control is an analytic Hamiltonian comparison, not a fluid Green function and not independently simulated. Thus neither a numerical golden equilibrium nor conservative stability determines the Gibbs threshold.

### Executed local certificate (V8 JS; no external CI or independent execution claimed)

Code below reproduces all executed results in Node.js. The first local attempt failed the asymptotic-shell assertion at the coarser radii 1e-4,1e-6 for the p=1 control; refined both to 1e-5,1e-7 with unchanged error tolerance before rerunning. This is numerical refinement of a local power-law limit, not a fit of physical parameters. The final run succeeded. Seven physical reduced amplitudes, three time-step refinements, 18 reduced control integrations (including duplicate p=2 baseline control), three full four-coordinate trajectories of 30 linear periods each, four gradient consistency points, and 36 local shell exponent tests. The shell tests use b=0 and d=1 or 2 radial measure, not a full Gibbs numerical integral; the full and reduced global thresholds are proved analytically above. Physical geometry, initial amplitudes and control coefficients are not calibrated to any arithmetic values.

~~~js
function certificate(){
 const pi=Math.PI,a0=Math.sqrt(Math.sqrt(5)-2);
 const add=(x,y,h)=>x.map((v,i)=>v+h*y[i]);
 function rk(f,x,h){const a=f(x),b=f(add(x,a,h/2)),c=f(add(x,b,h/2)),d=f(add(x,c,h));return x.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 function reduced(a,b,p=2,r=[0,0,0]){
  const u=1-a*a-b*b,D=2*a;
  if(!(a>0&&u>0))throw Error("out of domain");
  const f=D**(-p),g=u**(-p),w=f/(f+g);
  const H=-Math.log(f+g)/p+r[0]*a*a+r[1]*b*b+r[2]*a*a*b*b;
  const Ha=w/a-2*a*(1-w)/u+2*r[0]*a+2*r[2]*a*b*b;
  const Hb=-2*b*(1-w)/u+2*r[1]*b+2*r[2]*a*a*b;
  return [H,[Hb/2,-Ha/2]];
 }
 function eq(p,r){let a=.01,b=.99;for(let k=0;k<70;k++){const m=(a+b)/2;if(reduced(m,0,p,r)[1][1]<0)a=m;else b=m}return(a+b)/2}
 function period(a,p=2,r=[0,0,0],h=.0005){
  const f=x=>reduced(...x,p,r)[1], H=x=>reduced(...x,p,r)[0], x0=[a,0], H0=H(x0),dir=Math.sign(f(x0)[1]);
  let x=x0,drift=0,last=0,periods=[];
  for(let i=0;i<Math.ceil(30/h);i++){
   const y=rk(f,x,h);drift=Math.max(drift,Math.abs(H(y)-H0));
   if(dir*x[1]<0&&dir*y[1]>=0){const t=(i-x[1]/(y[1]-x[1]))*h;periods.push(t-last);last=t;if(periods.length===3)break}
   x=y;
  }
  if(periods.length!==3||drift>2e-8||Math.max(...periods)-Math.min(...periods)>1e-6)throw Error("period check "+JSON.stringify({a,p,r,drift,periods}));
  return {a,p,r,h,period:periods.reduce((s,v)=>s+v,0)/3,drift};
 }
 const u=1-a0*a0;
 const Haa=-1/a0**2-2*(1+a0*a0)/u**2-2*u/(1+a0*a0)**2;
 const Hbb=-2/u+2*u/(1+a0*a0)**2;
 const omega=.5*Math.sqrt(Haa*Hbb),T0=2*pi/omega;
 let runs=[];
 for(const da of [-.30,-.15,-.05,.0001,.05,.15,.30])runs.push(period(a0+da));
 for(const da of [-.30,.0001,.30])runs.push(period(a0+da,2,[0,0,0],.00025));
 if(Math.abs(runs[3].period/T0-1)>1e-6)throw Error("small amplitude limit");
 for(let i=0;i<3;i++)if(Math.abs(runs[7+i].period-runs[[0,3,6][i]].period)>1e-6)throw Error("refinement");
 let controls=[];
 for(const p of [1,2,4]){let a=eq(p,[0,0,0]);controls.push({p,a,small:period(a+.0001,p),large:period(a+.15,p)})}
 let seed=20261202;
 function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/2**32}
 for(let i=0;i<6;i++){const r=Array.from({length:3},()=>.4*(rand()-.5)),a=eq(2,r);controls.push({p:2,a,r,small:period(a+.0001,2,r),large:period(a+.15,2,r)})}
 function full(x){
  const [a,b,c,d]=x, dx=a-c,dy=b-d,D=dx*dx+dy*dy, U=1-a*a-b*b,V=1-c*c-d*d,A=U*V;
  if(!(D>0&&U>0&&V>0))throw Error("full outside domain");
  const w=A/(D+A),q=D/(D+A);
  const H=.5*Math.log(D*A/(D+A)),g1=[w*dx/D-q*a/U,w*dy/D-q*b/U],g2=[-w*dx/D-q*c/V,-w*dy/D-q*d/V];
  return [H,[g1[1],-g1[0],-g2[1],g2[0]],a*a+b*b-c*c-d*d];
 }
 function orbitDist(x){let [a,b,c,d]=x,dx=(a-c)/2,dy=(b-d)/2;return Math.hypot(Math.hypot(dx,dy)-a0,(a+c)/2,(b+d)/2)}
 let maxMismatch=0;
 for(const [a,b] of [[.3,.1],[.6,.2],[.2,-.5],[.7,-.1]]){const rr=reduced(a,b)[1],ff=full([a,b,-a,b])[1];maxMismatch=Math.max(maxMismatch,...ff.map((v,i)=>Math.abs(v-[rr[0],rr[1],-rr[0],rr[1]][i])))}
 if(maxMismatch>1e-13)throw Error("full-reduced mismatch");
 let fullRuns=[];
 for(const eps of [.001,.003,.01]){
  const x0=[a0+eps,eps,-a0,.5*eps],H0=full(x0)[0],J0=full(x0)[2],d0=orbitDist(x0);let x=x0,errH=0,errJ=0,maxD=d0;
  const h=.001,N=Math.ceil(30*T0/h),f=x=>full(x)[1];
  for(let i=0;i<N;i++){x=rk(f,x,h);const [H,_,J]=full(x);errH=Math.max(errH,Math.abs(H-H0));errJ=Math.max(errJ,Math.abs(J-J0));maxD=Math.max(maxD,orbitDist(x));}
  if(errH>1e-10||errJ>1e-10||maxD>5*d0)throw Error("full orbit stability check");
  fullRuns.push({eps,d0,maxD,errH,errJ});
 }
 function shell(e,beta,dim,p){let v=0;const N=2000;for(let j=0;j<N;j++){const a=e*(1+(j+.5)/N);v+=a**(dim-1)*Math.exp(-beta*reduced(a,0,p)[0])*e/N}return v}
 let exponents=[];
 for(const p of [1,2,4])for(const dim of [1,2])for(const beta of [.8,1,1.2,1.8,2,2.2]){
   let slope=Math.log(shell(1e-7,beta,dim,p)/shell(1e-5,beta,dim,p))/Math.log(.01);
   if(Math.abs(slope-(dim-beta))>1e-4)throw Error("shell exponent "+JSON.stringify({p,dim,beta,slope}));
   exponents.push({p,dim,beta,slope});
 }
 return {a0,phiRelation:a0-((1+Math.sqrt(5))/2)**(-1.5),Haa,Hbb,omega,T0,runs,controls,maxMismatch,fullRuns,exponents};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Exact numeric receipt (compact JSON; periods in tau units; all values measured/computed by code above):

~~~json
{
 "a0": 0.48586827175664576,
 "phiRelation": 1.1102230246251565e-16,
 "Haa": -9.47213595499958,
 "Hbb": -1.6180339887498958,
 "omega": 1.9574369671364436,
 "T0": 3.2099042843618757,
 "runs": [
  {
   "a": 0.18586827175664578,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 1.8194489426954883,
   "drift": 3.6926017799032707e-13
  },
  {
   "a": 0.3358682717566458,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 2.8487343587713507,
   "drift": 4.440892098500626e-15
  },
  {
   "a": 0.4358682717566458,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 3.169889423596212,
   "drift": 9.992007221626409e-16
  },
  {
   "a": 0.48596827175664575,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 3.2099041256911627,
   "drift": 2.220446049250313e-16
  },
  {
   "a": 0.5358682717566458,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 3.170743885538945,
   "drift": 1.1102230246251565e-15
  },
  {
   "a": 0.6358682717566457,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 2.87022150469879,
   "drift": 6.217248937900877e-15
  },
  {
   "a": 0.7858682717566458,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.0005,
   "period": 1.9523881210275806,
   "drift": 1.6409096303959814e-13
  },
  {
   "a": 0.18586827175664578,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.00025,
   "period": 1.8194489426980514,
   "drift": 2.3314683517128287e-14
  },
  {
   "a": 0.48596827175664575,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.00025,
   "period": 3.2099041256915566,
   "drift": 2.220446049250313e-16
  },
  {
   "a": 0.7858682717566458,
   "p": 2,
   "r": [
    0,
    0,
    0
   ],
   "h": 0.00025,
   "period": 1.952388121022441,
   "drift": 2.298161660974074e-14
  }
 ],
 "controls": [
  {
   "p": 1,
   "a": 0.5136198295638312,
   "small": {
    "a": 0.5137198295638312,
    "p": 1,
    "r": [
     0,
     0,
     0
    ],
    "h": 0.0005,
    "period": 3.7713274538640857,
    "drift": 2.220446049250313e-16
   },
   "large": {
    "a": 0.6636198295638313,
    "p": 1,
    "r": [
     0,
     0,
     0
    ],
    "h": 0.0005,
    "period": 3.3867448768193307,
    "drift": 2.4424906541753444e-15
   }
  },
  {
   "p": 2,
   "a": 0.4858682717566456,
   "small": {
    "a": 0.4859682717566456,
    "p": 2,
    "r": [
     0,
     0,
     0
    ],
    "h": 0.0005,
    "period": 3.209904125691574,
    "drift": 2.220446049250313e-16
   },
   "large": {
    "a": 0.6358682717566456,
    "p": 2,
    "r": [
     0,
     0,
     0
    ],
    "h": 0.0005,
    "period": 2.8702215046987885,
    "drift": 6.772360450213455e-15
   }
  },
  {
   "p": 4,
   "a": 0.4602483615155798,
   "small": {
    "a": 0.4603483615155798,
    "p": 4,
    "r": [
     0,
     0,
     0
    ],
    "h": 0.0005,
    "period": 2.5832786389875704,
    "drift": 1.6653345369377348e-16
   },
   "large": {
    "a": 0.6102483615155798,
    "p": 4,
    "r": [
     0,
     0,
     0
    ],
    "h": 0.0005,
    "period": 2.3853729559170334,
    "drift": 1.27675647831893e-14
   }
  },
  {
   "p": 2,
   "a": 0.4864468328739957,
   "r": [
    0.005631841067224742,
    0.034679611399769786,
    -0.025407609064131975
   ],
   "small": {
    "a": 0.4865468328739957,
    "p": 2,
    "r": [
     0.005631841067224742,
     0.034679611399769786,
     -0.025407609064131975
    ],
    "h": 0.0005,
    "period": 3.26715035251976,
    "drift": 3.3306690738754696e-16
   },
   "large": {
    "a": 0.6364468328739957,
    "p": 2,
    "r": [
     0.005631841067224742,
     0.034679611399769786,
     -0.025407609064131975
    ],
    "h": 0.0005,
    "period": 2.9103989683315103,
    "drift": 5.440092820663267e-15
   }
  },
  {
   "p": 2,
   "a": 0.49573050228919413,
   "r": [
    0.09394971486181021,
    0.1435575437732041,
    0.01497628167271614
   ],
   "small": {
    "a": 0.4958305022891941,
    "p": 2,
    "r": [
     0.09394971486181021,
     0.1435575437732041,
     0.01497628167271614
    ],
    "h": 0.0005,
    "period": 3.5139686175128535,
    "drift": 2.7755575615628914e-16
   },
   "large": {
    "a": 0.6457305022891942,
    "p": 2,
    "r": [
     0.09394971486181021,
     0.1435575437732041,
     0.01497628167271614
    ],
    "h": 0.0005,
    "period": 3.074669514353163,
    "drift": 4.773959005888173e-15
   }
  },
  {
   "p": 2,
   "a": 0.4952723122201673,
   "r": [
    0.08967846697196365,
    0.14466369692236186,
    0.034546883497387174
   ],
   "small": {
    "a": 0.4953723122201673,
    "p": 2,
    "r": [
     0.08967846697196365,
     0.14466369692236186,
     0.034546883497387174
    ],
    "h": 0.0005,
    "period": 3.5307433370526335,
    "drift": 2.220446049250313e-16
   },
   "large": {
    "a": 0.6452723122201673,
    "p": 2,
    "r": [
     0.08967846697196365,
     0.14466369692236186,
     0.034546883497387174
    ],
    "h": 0.0005,
    "period": 3.0824065539316567,
    "drift": 4.773959005888173e-15
   }
  },
  {
   "p": 2,
   "a": 0.4706216915161068,
   "r": [
    -0.15431932248175145,
    0.12417325181886554,
    -0.02358901370316744
   ],
   "small": {
    "a": 0.47072169151610677,
    "p": 2,
    "r": [
     -0.15431932248175145,
     0.12417325181886554,
     -0.02358901370316744
    ],
    "h": 0.0005,
    "period": 3.5201378523912283,
    "drift": 3.3306690738754696e-16
   },
   "large": {
    "a": 0.6206216915161068,
    "p": 2,
    "r": [
     -0.15431932248175145,
     0.12417325181886554,
     -0.02358901370316744
    ],
    "h": 0.0005,
    "period": 3.039772709962016,
    "drift": 6.328271240363392e-15
   }
  },
  {
   "p": 2,
   "a": 0.4849871375926085,
   "r": [
    -0.00860707564279437,
    -0.19815713316202166,
    0.192350675072521
   ],
   "small": {
    "a": 0.48508713759260846,
    "p": 2,
    "r": [
     -0.00860707564279437,
     -0.19815713316202166,
     0.192350675072521
    ],
    "h": 0.0005,
    "period": 2.9443730850089036,
    "drift": 3.3306690738754696e-16
   },
   "large": {
    "a": 0.6349871375926085,
    "p": 2,
    "r": [
     -0.00860707564279437,
     -0.19815713316202166,
     0.192350675072521
    ],
    "h": 0.0005,
    "period": 2.675705197678074,
    "drift": 9.658940314238862e-15
   }
  },
  {
   "p": 2,
   "a": 0.46649848636758506,
   "r": [
    -0.1981477228924632,
    -0.14402038818225266,
    0.15778812505304815
   ],
   "small": {
    "a": 0.46659848636758505,
    "p": 2,
    "r": [
     -0.1981477228924632,
     -0.14402038818225266,
     0.15778812505304815
    ],
    "h": 0.0005,
    "period": 3.0259780378646366,
    "drift": 3.3306690738754696e-16
   },
   "large": {
    "a": 0.6164984863675851,
    "p": 2,
    "r": [
     -0.1981477228924632,
     -0.14402038818225266,
     0.15778812505304815
    ],
    "h": 0.0005,
    "period": 2.7179895372058094,
    "drift": 4.218847493575595e-15
   }
  }
 ],
 "maxMismatch": 4.440892098500626e-16,
 "fullRuns": [
  {
   "eps": 0.001,
   "d0": 0.0010308075745977877,
   "maxD": 0.0015093667975668405,
   "errH": 3.3306690738754696e-16,
   "errJ": 8.819984673169579e-15
  },
  {
   "eps": 0.003,
   "d0": 0.0030926091846572184,
   "maxD": 0.004532407372009836,
   "errH": 2.220446049250313e-16,
   "errJ": 8.046948524187414e-15
  },
  {
   "eps": 0.01,
   "d0": 0.010310853641527942,
   "maxD": 0.015158540968133278,
   "errH": 3.3306690738754696e-16,
   "errJ": 6.768891003261501e-15
  }
 ],
 "exponents": [
  {
   "p": 1,
   "dim": 1,
   "beta": 0.8,
   "slope": 0.20000500170929034
  },
  {
   "p": 1,
   "dim": 1,
   "beta": 1,
   "slope": 0.000006202799193819526
  },
  {
   "p": 1,
   "dim": 1,
   "beta": 1.2,
   "slope": -0.1999926156572329
  },
  {
   "p": 1,
   "dim": 1,
   "beta": 1.8,
   "slope": -0.7999891856911354
  },
  {
   "p": 1,
   "dim": 1,
   "beta": 2,
   "slope": -0.9999880793719846
  },
  {
   "p": 1,
   "dim": 1,
   "beta": 2.2,
   "slope": -1.1999869907853842
  },
  {
   "p": 1,
   "dim": 2,
   "beta": 0.8,
   "slope": 1.2000051983142
  },
  {
   "p": 1,
   "dim": 2,
   "beta": 1,
   "slope": 1.0000064491753535
  },
  {
   "p": 1,
   "dim": 2,
   "beta": 1.2,
   "slope": 0.8000076801808474
  },
  {
   "p": 1,
   "dim": 2,
   "beta": 1.8,
   "slope": 0.2000112538524003
  },
  {
   "p": 1,
   "dim": 2,
   "beta": 2,
   "slope": 0.000012405605566757408
  },
  {
   "p": 1,
   "dim": 2,
   "beta": 2.2,
   "slope": -0.19998646203042073
  },
  {
   "p": 2,
   "dim": 1,
   "beta": 0.8,
   "slope": 0.2000000000763493
  },
  {
   "p": 2,
   "dim": 1,
   "beta": 1,
   "slope": 9.397351877045871e-11
  },
  {
   "p": 2,
   "dim": 1,
   "beta": 1.2,
   "slope": -0.19999999988897632
  },
  {
   "p": 2,
   "dim": 1,
   "beta": 1.8,
   "slope": -0.7999999998411663
  },
  {
   "p": 2,
   "dim": 1,
   "beta": 2,
   "slope": -0.9999999998262997
  },
  {
   "p": 2,
   "dim": 1,
   "beta": 2.2,
   "slope": -1.199999999811941
  },
  {
   "p": 2,
   "dim": 2,
   "beta": 0.8,
   "slope": 1.2000000000822348
  },
  {
   "p": 2,
   "dim": 2,
   "beta": 1,
   "slope": 1.000000000101323
  },
  {
   "p": 2,
   "dim": 2,
   "beta": 1.2,
   "slope": 0.8000000001198243
  },
  {
   "p": 2,
   "dim": 2,
   "beta": 1.8,
   "slope": 0.20000000017178618
  },
  {
   "p": 2,
   "dim": 2,
   "beta": 2,
   "slope": 1.879474715289461e-10
  },
  {
   "p": 2,
   "dim": 2,
   "beta": 2.2,
   "slope": -0.1999999997964564
  },
  {
   "p": 4,
   "dim": 1,
   "beta": 0.8,
   "slope": 0.20000000000000023
  },
  {
   "p": 4,
   "dim": 1,
   "beta": 1,
   "slope": 2.410818666383218e-17
  },
  {
   "p": 4,
   "dim": 1,
   "beta": 1.2,
   "slope": -0.19999999999999998
  },
  {
   "p": 4,
   "dim": 1,
   "beta": 1.8,
   "slope": -0.7999999999999996
  },
  {
   "p": 4,
   "dim": 1,
   "beta": 2,
   "slope": -1.0000000000000004
  },
  {
   "p": 4,
   "dim": 1,
   "beta": 2.2,
   "slope": -1.2000000000000004
  },
  {
   "p": 4,
   "dim": 2,
   "beta": 0.8,
   "slope": 1.2
  },
  {
   "p": 4,
   "dim": 2,
   "beta": 1,
   "slope": 1.0000000000000038
  },
  {
   "p": 4,
   "dim": 2,
   "beta": 1.2,
   "slope": 0.8000000000000006
  },
  {
   "p": 4,
   "dim": 2,
   "beta": 1.8,
   "slope": 0.20000000000000037
  },
  {
   "p": 4,
   "dim": 2,
   "beta": 2,
   "slope": 7.232455999149655e-17
  },
  {
   "p": 4,
   "dim": 2,
   "beta": 2.2,
   "slope": -0.20000000000000032
  }
 ]
}
~~~

### Manager handoff / RESUME HERE

P1 OPEN. This resolves the prescribed curved-confinement stability question positively: the zero-impulse circular dipole has a stable periodic sector and exact a/R=phi^(-3/2), while the full equilibrium is stable modulo rotations. The geometry is imposed by a rigid disk, not emergent vacuum structure. No evidence for prime/zeta selection: fixed-energy J=0 orbits are harmonic towers, not prime-log towers, and the critical Gibbs exponent is measure-dependent. Do not promote an isolated golden ratio or half-threshold to a physical law. The literature already establishes integrable disk dipoles; novelty of the specific radius/measure statements not certified, hence no routine user notification. Next distinct action: investigate whether a self-consistent dynamical boundary or multiple interacting confined dipoles can generate robust nonharmonic frequencies rather than merely geometry-dependent normal modes; first demand conservation, stable background and full-dimensional measure, compare generic confinement and random controls. If manager redirects to compressible causal wave dynamics, preserve this result and follow that lane. No RH proof, physical gate closure or laboratory validation claimed.


## PCT9 — 2026-12-02 — compliant radial image boundary: opposite-energy resonance

Physics-first; scoped effective Hamiltonian result, physical identification pending. PCT8 preflight blob 9dcf85d58aee688b42d4f03b8e3ec10dadbab4bf; manager P-M9 BOARD.md blob 4dc838a31eb7c98e4e7b644fe98684870863676f; root AGENTS.md, continuity/research protocols and Cathedral state/log heads read. Separate lane, no old queues or gates modified. Earlier chats not fully independently recovered. Hypothesis: the rigid disk's stable golden-radius mode persists if its boundary can exchange energy reciprocally.

Model: reference radius R0, time tau=Gamma t/(2 pi R0^2), energy E0=rho_2D Gamma^2/(2 pi) for areal mass density, or energy per unit depth with volumetric density. Symmetry sector z1=(a,b), z2=(-a,b). Set U=R^2-a^2-b^2, Dp=4a^2. Effective radial image-potential range R, soft pair core e (wall singularity not regularized):
h=(1/2) log[(Dp+e^2) U^2/(R^2 Dp+U^2)].
H=h+P^2/(2M)+V_p(R)-f(R-1), V_p=K[R^p-1-p(R-1)]/[p(p-1)].
The autonomous equations a'=h_b/2,b'=-h_a/2,R'=P/M,P'=-h_R-V_p'+f conserve H identically. Effective M,K positive, dimensional inertia M E0 t0^2/R0^2 and stiffness K E0/R0^2, t0=2 pi R0^2/Gamma. Constant preload f balances equilibrium at R=1. This is NOT a derived moving-wall Euler system: a closed incompressible fixed-depth disk cannot change area; actual implementation needs reservoir, compressibility, variable depth or effective force actuator, plus omitted fluid inertia and causal response. Related but different moving rigid-body Hamiltonian: https://arxiv.org/abs/nlin/0502029. No full angular/fluid mode claim.

Point core e=0: h(a,b,R)=log R+h(a/R,b/R,1). a0=phi^(-3/2), b=P=0, f=1. A=h_aa=-(5+2sqrt(5)), B=h_bb=-phi, C=h_aR=-a0 A, D0=h_RR=-1+a0^2 A=-1-sqrt(5). Mixed b derivatives vanish by evenness. A,B<0: isolated stable vortex mode has negative quadratic energy. Define D=K+D0>0, v=AB/4,w=D/M. Linearized x=a-a0,r=R-1 obey x''=-v x-(BC/4)r, r''=-(C/M)x-wr. Squared normal-frequency discriminant Delta=(v-w)^2+B C^2/M. For B<0,C!=0,D>0, Delta<0 exactly between two positive roots of (v M-D)^2+B C^2 M=0: quadratic positive at zero and infinity, negative at M=D/v. Thus every exact bare resonance destabilizes under nonzero reciprocal coupling, despite conservation. Outside closed interval trace v+w>0, determinant vw-B C^2/(4M)>0, distinct real positive squared frequencies. Endpoints defective (nonzero off-diagonal), algebraic growth. In band lambda=±alpha±i beta, alpha=sqrt((hypot(X,Y)-X)/2), beta=sqrt((hypot(X,Y)+X)/2), X=(v+w)/2,Y=sqrt(-Delta)/2. Standard Hamiltonian/Krein instability, not a novel universal law. No nonlinear stability guarantee off-band. At fixed M rigid K→infinity recovers low mode sqrt(v); material-dependent frequencies and stability bands do not select arithmetic. Positive-energy sign reversal control is abstract, not a physical vortex sign change.

Executed two equivalent local JS runs, each 46 nonlinear RK4 trajectories (27 core/stiffness/band samples, 7 power-law/sign/refinement/amplitude controls including one baseline duplicate, 12 seeded random material draws). Predicted mode initialized, growth measured stroboscopically after integer periods; targeted validation rather than blind spectrum inference. For e=0,K=20 band (2.1400997603,8.9447173092), Mres=4.3752242651, alpha=.35181047427, measured .35181046213, step halved .35181045865, tenfold amplitude .35181031407. Positive-energy control measured -8.47e-10. e=.08 shifts band to (2.1756791969,9.0713290776). All 9 resonance cases unstable, all 18 off-band sampled modes oscillatory; random draws 3 unstable, 9 oscillatory. Overall 18 unstable includes duplicate/refinement runs. Max absolute H drift 4.9960036108132044e-15 (not relative to tiny perturbation energy), max growth discrepancy 1.601973651510491e-7, max Hessian change on halving difference step 2.5091040356528538e-9. Physical test: calibrate material inertia and stiffness independently, sweep M across predicted band, measure mode splitting and growth envelope alpha Gamma/(2 pi R0^2). No zeta, primes, golden factor or half-threshold encoded. Higher restoring powers p=2,3,4,6 intentionally matched at quadratic stiffness; not arbitrary potential universality. No lab or CI claim. Exact executable reproduction below.

~~~javascript
function certificate(){
 const pi=Math.PI;
 function hg(a,b,R,e){
  let D=4*a*a,U=R*R-a*a-b*b,Q=R*R*D+U*U;
  if(!(U>0&&D+e*e>0))throw Error("domain");
  return [.5*Math.log((D+e*e)*U*U/Q),4*a/(D+e*e)-2*a/U-(4*R*R*a-2*a*U)/Q,-2*b/U+2*b*U/Q,2*R/U-(R*D+2*R*U)/Q];
 }
 function base(e,sg=1,h=1e-5){
  let l=.25,r=.7;
  for(let i=0;i<60;i++){let a=(l+r)/2;if(hg(a,0,1,e)[1]>0)l=a;else r=a}
  let a=(l+r)/2,f=sg*hg(a,0,1,e)[3];
  const der=(j,i)=>{let x=[a,0,1],y=x.slice();x[i]+=h;y[i]-=h;return sg*(hg(...x,e)[j]-hg(...y,e)[j])/(2*h)};
  let A=der(1,0),B=der(2,1),C=der(1,2),D0=der(3,2);
  if(Math.abs(C-der(3,0))>1e-7||Math.abs(hg(a,0,1,e)[1])>1e-12)throw Error("Hessian");
  return {e,sg,a,f,A,B,C,D0};
 }
 function params(b,K,M){
  let {A,B,C,D0}=b,D=K+D0,v=A*B/4,w=D/M,disc=(v-w)**2+B*C*C/M;
  if(D<=0||v<=0)throw Error("unphysical mechanical baseline");
  let alpha=0,beta=0;
  if(disc<0){let x=(v+w)/2,y=Math.sqrt(-disc)/2,R=Math.hypot(x,y);alpha=Math.sqrt((R-x)/2);beta=Math.sqrt((R+x)/2)}
  else {let x=(v+w-Math.sqrt(disc))/2;if(!(x>0))throw Error("nonoscillatory root");beta=Math.sqrt(x)}
  return {D,v,w,disc,alpha,beta};
 }
 function band(b,K){
  let {A,B,C,D0}=b,D=K+D0,v=A*B/4,q=B*C*C-2*v*D;
  let delta=q*q-4*v*v*D*D;
  return delta>0?[(-q-Math.sqrt(delta))/(2*v*v),(-q+Math.sqrt(delta))/(2*v*v)]:null;
 }
 function rk(f,x,h){let add=(x,k,s)=>x.map((v,i)=>v+s*k[i]),a=f(x),b=f(add(x,a,h/2)),c=f(add(x,b,h/2)),d=f(add(x,c,h));return x.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 function run(b,K,M,p=2,step=.002,amp=1e-7){
  let z=params(b,K,M),{alpha,beta,v}=z,{A,B,C,sg,e,a,f}=b;
  let Lr=alpha*alpha-beta*beta,Li=2*alpha*beta;
  let rr=-(Lr+v)/(B*C/4),ri=-Li/(B*C/4);
  let u=[1,2*alpha/B,rr,M*(alpha*rr-beta*ri)];
  let norm=x=>Math.hypot(...x),n=norm(u);u=u.map(x=>x/n);
  let x0=[a,0,1,0],x=x0.map((v,i)=>v+amp*u[i]);
  function V(R){return K*(R**p-1-p*(R-1))/(p*(p-1))}
  function force(R){return K*(R**(p-1)-1)/(p-1)}
  function F(x){let [a,b,R,P]=x,[_,ha,hb,hR]=hg(a,b,R,e);return [sg*hb/2,-sg*ha/2,P/M,-sg*hR-force(R)+f]}
  function H(x){let [a,b,R,P]=x;return sg*hg(a,b,R,e)[0]+P*P/(2*M)+V(R)-f*(R-1)}
  let period=2*pi/beta,cycles=alpha?Math.max(1,Math.min(6,Math.floor(5/(alpha*period)))):8,T=period*cycles,N=Math.ceil(T/step),dt=T/N,H0=H(x),dr=0,maxAmp=0;
  for(let j=0;j<N;j++){x=rk(F,x,dt);dr=Math.max(dr,Math.abs(H(x)-H0));maxAmp=Math.max(maxAmp,norm(x.map((v,i)=>v-x0[i])))}
  let final=norm(x.map((v,i)=>v-x0[i])),meas=Math.log(final/amp)/T;
  if(Math.abs(meas-alpha)>2e-4||dr>1e-9)throw Error("dynamics "+JSON.stringify({e,K,M,p,alpha,meas,dr}));
  return {e,sg,K,M,p,step,amp,alpha,beta,meas,dr,cycles,final,maxAmp};
 }
 let bases=[0,.02,.08].map(e=>base(e)),rows=[],random=[],controls=[];
 let b=bases[0],phi=(1+Math.sqrt(5))/2;
 if(Math.abs(b.a-phi**(-1.5))>1e-12||Math.abs(b.C+b.a*b.A)>1e-7||Math.abs(b.D0+1-b.a*b.a*b.A)>1e-7)throw Error("scaling identities");
 let maxHessianRefine=0;
 for(let b of bases){
  let fine=base(b.e,1,5e-6);for(let k of ["A","B","C","D0"])maxHessianRefine=Math.max(maxHessianRefine,Math.abs(b[k]-fine[k]));
  for(let K of [10,20,60]){
   let [lo,hi]=band(b,K),Mres=(K+b.D0)/(b.A*b.B/4);
   for(let M of [.8*lo,Mres,1.2*hi])rows.push(run(b,K,M));
  }
 }
 let K=20,Mres=(K+b.D0)/(b.A*b.B/4);
 for(let p of [2,3,4,6])controls.push(run(b,K,Mres,p));
 controls.push(run(b,K,Mres,2,.001),run(b,K,Mres,2,.002,1e-6));
 let pos=base(0,-1);controls.push(run(pos,K,(K+pos.D0)/(pos.A*pos.B/4)));
 let seed=20261202;
 function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/2**32}
 for(let j=0;j<12;j++){let K=10+50*rand(),M=(K+b.D0)/(b.A*b.B/4)*Math.exp((2*rand()-1)*Math.log(5));random.push(run(b,K,M))}
 let all=[...rows,...controls,...random];
 return {bases,bands:bases.map(b=>({e:b.e,bands:[10,20,60].map(K=>({K,limits:band(b,K),res:(K+b.D0)/(b.A*b.B/4)}))})),rows,controls,random,maxHessianRefine,maxEnergyDrift:Math.max(...all.map(x=>x.dr)),maxGrowthError:Math.max(...all.map(x=>Math.abs(x.meas-x.alpha))),n:all.length,unstable:all.filter(x=>x.alpha>0).length};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

### Manager handoff / RESUME HERE
P1 OPEN. Rigid disk stability fails in a nonempty interval when a negative-energy vortex mode exchanges energy with positive boundary motion. No universal arithmetic threshold or new law; no notification warranted. The surrogate is not a physical moving-wall derivation. Next distinct test: multiple confined dipoles in a fixed disk with regularized cores, or a genuinely energy-conserving compressible wave-vortex model with independently calibrated mode energies and backreaction. No fitted prime spectrum; avoid soliton and optical orbital lanes. Preserve previous results and all gates.


## PCT10 — 2026-12-02 — neutral vortex necklace: high-frequency instability at large population

P1 OPEN; model-specific analytic derivation and executed local numerical certificate, physical identification pending. Follow manager P-M10 BOARD.md blob c587efd534f8c7af18ef78d7f5d66f929ea09b6b. Root AGENTS.md, continuity/research protocols and Cathedral state/log heads checked; dedicated project AGENTS.md absent (404). Preserve all old records, gates and workflows. PCT8 isolated rigid disk dipole and PCT9 compliant-boundary surrogate are the relevant priors; this run returns to fixed boundary and tests many interacting neutral dipoles. Full historical conversation transcripts not independently recovered. Literature preflight: Cawte, Reeves and Bradley, "Neutral vortex necklace in a trapped planar superfluid", arXiv:2009.03424, https://arxiv.org/abs/2009.03424, already establishes the exact stationary alternating necklace and investigates point-vortex and GP instability. Do not claim discovery of that equilibrium or of vortex necklace instability; the following asymptotic calculation is a scoped independent derivation, novelty not certified.

### Physical hypothesis and exact prediction

Can multiple neutral dipoles organize in a stationary disk, supporting an indefinitely expanding stable nonharmonic collective spectrum without fitted frequencies? Use 2m equal-magnitude alternating circulation vortices q_i=(-1)^i, i=0,...,2m-1, radius-one disk, time tau=Gamma*t_phys/(2*pi*R^2), energy scale E0=rho_2D Gamma^2/(2*pi). z_i in unit disk; J=diag_i(q_i^(-1) J0), J0=[[0,1],[-1,0]]. Hamiltonian
H = (1/2) sum_i q_i^2 log(1-|z_i|^2) + (1/2) sum_{i<j} q_i q_j [log Q_ij - F_p(D_ij)],
Q_ij=|1-z_i conjugate(z_j)|^2, D_ij=|z_i-z_j|^2+epsilon^2,
F_0(D)=log D, F_p(D)=(D^p-1)/p otherwise.
The point-core p=0, epsilon=0 case follows from disk Dirichlet image Green function and its regular part. The epsilon>0 and p!=0 variants are conservative regularizations/controls, not exact finite-core Euler flows. Optional external radial control sum_i [c|z_i|^2/2+d|z_i|^4/4]. H and I=(1/2) sum_i q_i |z_i|^2 exactly conserved under z'=J grad H, since J skew and H rotation invariant. No primes, golden constant or RH weighting enters. This incompressible idealization does not establish relativistic causal propagation.

For unmodified point cores let z_j=r exp(i*pi*j/m). Cyclic symmetry of H (cyclic relabeling changes every sign but preserves products), and reflection imply gradient radial and identical radial components. Pair distance scaling gives -sum_{i<j} q_i q_j=m. Image sum including self terms reduces by root-of-unity products to m log[(1-r^(2m))/(1+r^(2m))]. Hence H(r)=const+m[log r+log((1-r^(2m))/(1+r^(2m)))]. Put x=r^(2m). Unique stationary radius satisfies 1-x^2=4m x, i.e. r=(sqrt(4m^2+1)+2m)^(-1/(2m)); for m=1 recovers phi^(-3/2), for larger m no fixed golden factor. In particular 1-r^2~log(4m)/m and adjacent spacing ~pi/m. Geometry is imposed by disk and ring ansatz, not autonomously selected from arbitrary initial conditions.

**Analytic large-m instability.** Write small Cartesian displacements in each vortex's radial/tangential frame R_j. Hessian K in these coordinates is block circulant (sign products depend only on difference), with Fourier symbol Khat(k)=sum_{j=0}^{2m-1} K_0j exp(i*pi*k*j/m), Hermitian. Rotation leaves J0 unchanged; alternating q_i multiplies by (-1)^i, thus the linear Hamiltonian matrix on the paired Fourier sectors k,k+m is
A_k=[[0,J0 Khat(k+m)],[J0 Khat(k),0]].
All these matrices describe a complex Fourier representation of a real linear system; conjugate sectors ensure real perturbations. For k=floor(m/2) the point-pair part has a simple limit. For each fixed signed nonzero offset j (represent residues by -m<j<=m), displacement z_j-z_0 is asymptotically tangential, magnitude pi |j|/m. The pair diagonal Hessian at site 0 is -(-1)^j [I/|v|^2-2 vv^T/|v|^4], and the cross Cartesian block its negative, multiplied by R_j for local coordinates. Dividing by m^2 and taking m→∞ gives diagonal/cross limits -/+ (-1)^j diag(1,-1)/(pi^2 j^2). For all offsets the norms divided by m^2 are bounded by C/j^2 because sin(pi |j|/(2m))>=|j|/m, r→1. Dominated convergence applies to the pair contribution including the summed diagonal. The phase exp(i*pi*k*j/m) tends to exp(i*pi*j/2); for k+m the limit is exp(3i*pi*j/2). Both yield the same real Fourier sum:
(1/pi^2) sum_{j!=0} (-1)^j [exp(i*pi*j/2)-1]/j^2 = 1/8,
using sum_{j!=0} cos(j theta)/j^2 = pi^2/3-pi*theta+theta^2/2 on [0,2pi]; the partner value is identical by symmetry.

Image terms are lower order: each second derivative of log|1-z_i conjugate(z_j)| is bounded by C/|1-r^2 exp(i*pi*j/m)|^2 uniformly for r<1 near 1, by differentiating the complex log locally (first derivatives of the complex argument bounded, second derivatives bounded). With delta=1-r^2~log(4m)/m, denominator squared=delta^2+4r^2 sin^2(pi*j/(2m)) >=delta^2+C j^2/m^2. Summed absolute block norms including the diagonal pair sum are O(delta^-2+m/delta)=o(m^2), by monotonic integral comparison; self-image second derivative is O(delta^-2). Hence both Khat(k)/m^2 and Khat(k+m)/m^2 converge to diag(1,-1)/8. The limiting A_k/m^2 has eigenvalues +1/8 and -1/8 each twice (J0 diag(1,-1) has eigenvalues ±1). By continuity of roots, the actual model necessarily has eigenvalues with real part asymptotic to +m^2/8. This proves exponential linear instability for every sufficiently large integer m, not merely a finite sweep. It is a particular short-wavelength branch, not an asserted maximum growth law. Physical prediction in ideal limit: its rate approaches Gamma*m^2/(16*pi*R^2) with fixed individual circulation magnitude and disk radius. At fixed core size the limit eventually invalidates point vortices; a real fluid requires core/spacing small, and this is not a full GP or lab prediction. No conclusion for all arrangements or other geometries. This excludes an indefinitely stable hierarchy of stationary alternating point-vortex necklaces, independently of RH. No spectral selection of primes or zeros follows.

### Executed controls and measurements

Local Python/NumPy/SciPy; 20 dense point-core linearizations (m=1..20), 42 core/power variants, 36 seeded random radial controls, 12 Fourier branch computations up to m=5120, four repeated dense crosschecks, two nonlinear DOP853 validation trajectories, one derivative consistency check. Root search detects sign-changing roots in [.02,.98], chooses largest, not exhaustive for arbitrary controls; each sampled variant had a bracketed root. Rotation zero and stationarity checked. Initial crosscheck incorrectly compared a real growth rate with complex eigenvalues even for oscillatory modes; corrected to compare real parts, reran complete certificate, exit 0. This is a weaker crosscheck than equality of full complex spectra, explicitly noted. No CI/lab run.

m=1,2,3: r=.485868272,.592337837,.660144425, maximum numerical real parts <=6.8e-8 (rotational zero mode roundoff). Constrained Hessian projected perpendicular to rotation and grad I had respectively 2,6,10 negative eigenvalues and no positive ones; largest eigenvalues -.809017,-.866499,-.817021. This is numerical evidence of strict local constrained energy maximum, hence candidate nonlinear orbital stability on I=0; no interval-certified finite-m definiteness claim. m=4..20 all exponentially unstable. For m=4,6,10,20 maximal rates 1.350817304,3.669583031,11.680536074,50.265835005. The first two targeted nonlinear trajectories measured 1.350817278 and 3.669553322 over four e-folds, max absolute energy drift 7.11e-15, impulse drift 2.17e-15. Perturbations initialized in predicted growing eigenvector, not random blind discovery. Derivative consistency errors 1.44e-10 (gradient), 1.11e-9 (Hessian), Hessian exactly symmetric in test.

Specific high-frequency branch normalized real growth alpha_k/m^2:
m=4,6: zero to numerical precision; 10:.0883776904; 20:.1215313513; 40:.1271252235; 80:.1274958266; 160:.1268662501; 320:.1262208341; 640:.1257494478; 1280:.1254431596; 2560:.1252555625; 5120:.1251447240. Last symbol entrywise error relative to limiting diagonal: .0036459026. Numerical convergence corroborates but does not prove the above asymptotic. No tuned constants.

Core regularization e=.02,.08,.16 retains instability at m=4,5,6,8,12; reduces rates (m=12 from 17.3053 to 7.41274 at e=.16). Power p=-.25,.25,.5: m=4,5,6,8,12 all remain unstable, but rate changes substantially; at m=12 rates 45.2798,6.58528,3.12445. p=.5 destabilizes previously neutral m=2,3 (rates .435498,.183140). Random radial potentials c,d independently uniform[-2,2] with seed 20261202 produce 3/12,8/12,11/12 unstable at m=3,4,6; the other samples have max real part below numerical cutoff 1e-5. Thus stability threshold is not immutable across physical interactions. These controls are deliberately changed Hamiltonians, not random arithmetic matrices or matched physical superfluid experiments.

### Executable reproduction

~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import null_space
from scipy.integrate import solve_ivp

def model(x,q,eps=0,p=0,wall=(0.,0.)):
    z=x.reshape(-1,2); n=len(z); E=0.; g=np.zeros_like(z); H=np.zeros((2*n,2*n)); I=np.eye(2)
    for i,a in enumerate(z):
        s=slice(2*i,2*i+2); u=1-a@a
        if u<=0: raise ValueError('outside disk')
        c,d=wall
        E+=q[i]**2*.5*np.log(u)+c*(a@a)/2+d*(a@a)**2/4
        g[i]+=-q[i]**2*a/u+(c+d*(a@a))*a
        H[s,s]+=-q[i]**2*(I/u+2*np.outer(a,a)/u**2)+(c+d*(a@a))*I+2*d*np.outer(a,a)
        for j in range(i):
            b=z[j]; t=slice(2*j,2*j+2); v=a-b; D=v@v+eps**2; Q=1-2*a@b+(a@a)*(b@b)
            w=q[i]*q[j]/2; uD=np.r_[2*v,-2*v]; uQ=np.r_[2*((b@b)*a-b),2*((a@a)*b-a)]
            HD=2*np.block([[I,-I],[-I,I]]); C=-2*I+4*np.outer(a,b)
            HQ=np.block([[2*(b@b)*I,C],[C.T,2*(a@a)*I]])
            F=np.log(D) if p==0 else (D**p-1)/p
            E+=w*(np.log(Q)-F)
            grad=w*(uQ/Q-D**(p-1)*uD); hess=w*(HQ/Q-np.outer(uQ,uQ)/Q**2-D**(p-1)*HD-(p-1)*D**(p-2)*np.outer(uD,uD))
            g[i]+=grad[:2];g[j]+=grad[2:];ix=np.r_[np.arange(s.start,s.stop),np.arange(t.start,t.stop)];H[np.ix_(ix,ix)]+=hess
    return E,g.ravel(),H

def ring(m,eps=0,p=0,wall=(0.,0.)):
    n=2*m; theta=2*np.pi*np.arange(n)/n; v=np.column_stack((np.cos(theta),np.sin(theta))).ravel();q=(-1.)**np.arange(n)
    ct=np.cos(theta[1:]); sg=q[1:]; c,d=wall
    def radial(r):
        D=2*r*r*(1-ct)+eps*eps; Q=1-2*r*r*ct+r**4
        return -n*r/(1-r*r)+n*(c+d*r*r)*r+n/4*np.sum(sg*((-4*r*ct+4*r**3)/Q-D**(p-1)*4*r*(1-ct)))
    rr=np.linspace(.02,.98,120); roots=[brentq(radial,a,b,xtol=1e-14) for a,b in zip(rr[:-1],rr[1:]) if radial(a)*radial(b)<0]
    if not roots:return None
    r=roots[-1];x=r*v;E,g,H=model(x,q,eps,p,wall); J=np.kron(np.diag(1/q),[[0,1],[-1,0]])
    assert np.linalg.norm(g,np.inf)<1e-9
    rot=np.column_stack((-x.reshape(-1,2)[:,1],x.reshape(-1,2)[:,0])).ravel()
    assert np.linalg.norm(H@rot,np.inf)<1e-8
    ev=np.linalg.eigvals(J@H); return r,max(ev.real),ev,x,q,J,H,roots

def reduced(x,q,H):
    rot=np.column_stack((-x.reshape(-1,2)[:,1],x.reshape(-1,2)[:,0])).ravel()
    impulse=np.repeat(q,2)*x
    B=null_space(np.stack([rot,impulse])); return np.linalg.eigvalsh(B.T@H@B)

def trajectory(row,amp=1e-6):
    r,alpha,ev,x,q,J,H,roots=row
    vals,vecs=np.linalg.eig(J@H); i=np.argmax(vals.real); u=vecs[:,i].real;u/=np.linalg.norm(u)
    e0,_,_=model(x,q); L0=np.dot(np.repeat(q,2),x*x)/2
    T=4/alpha
    def rhs(t,y):return J@model(y,q)[1]
    sol=solve_ivp(rhs,[0,T],x+amp*u,rtol=2e-11,atol=2e-13,t_eval=np.linspace(0,T,81),method='DOP853')
    assert sol.success
    drift=max(abs(model(y,q)[0]-e0) for y in sol.y.T); ld=max(abs(np.dot(np.repeat(q,2),y*y)/2-L0) for y in sol.y.T)
    growth=np.log(np.linalg.norm(sol.y[:,-1]-x)/amp)/T
    return growth,drift,ld

def block_mode(m):
    n=2*m;r=(1/(np.sqrt(4*m*m+1)+2*m))**(1/(2*m)); theta=2*np.pi*np.arange(n)/n;z=r*np.column_stack([np.cos(theta),np.sin(theta)]);a=z[0];b=z[1:];q=(-1.)**np.arange(1,n);v=a-b;D=np.sum(v*v,axis=1);Q=1-2*b@a+r**4;I=np.eye(2);uA=2*(r*r*a-b);uB=2*(r*r*b-a);outer=lambda x,y:x[:,:,None]*y[:,None,:]
    AA=-I[None]/D[:,None,None]+2*outer(v,v)/D[:,None,None]**2
    AB=-AA
    AAw=r*r*I[None]/Q[:,None,None]-.5*outer(uA,uA)/Q[:,None,None]**2
    ABw=(-I[None]+2*np.outer(a,np.ones(2))[None]*b[:,None,:])/Q[:,None,None]-.5*outer(uA,uB)/Q[:,None,None]**2
    rot=np.array([[np.cos(theta[1:]),-np.sin(theta[1:])],[np.sin(theta[1:]),np.cos(theta[1:])]]).transpose(2,0,1)
    diag=-I/(1-r*r)-2*np.outer(a,a)/(1-r*r)**2+np.sum(q[:,None,None]*(AA+AAw),axis=0)
    cross=q[:,None,None]*(AB+ABw)@rot
    k=m//2
    J=np.array([[0.,1.],[-1.,0.]])
    def f(k):return diag+np.sum(cross*np.exp(1j*k*theta[1:])[:,None,None],axis=0)
    h=f(k);g=f(k+m);zero=np.zeros((2,2));A=np.block([[zero,J@g],[J@h,zero]]);ev=np.linalg.eigvals(A)
    assert max(np.max(abs(h-h.conj().T)),np.max(abs(g-g.conj().T)))/m**2<1e-10
    return max(ev.real),h/m**2,g/m**2

if __name__=='__main__':
    for m in range(1,21):
        row=ring(m);r,a,ev,x,q,J,H,roots=row;exact=(1/(np.sqrt(4*m*m+1)+2*m))**(1/(2*m)); re=reduced(x,q,H);print(m,r,a,np.sum(ev.real>1e-5),np.sum(re<-1e-8),np.sum(re>1e-8),re.min(),re.max());assert abs(r-exact)<1e-12
        if m in (4,6):
            tr=trajectory(row);print('trajectory',m,tr);assert abs(tr[0]-a)<1e-4 and tr[1]<1e-9 and tr[2]<1e-9
    for m in [2,3,4,5,6,8,12]:
        for e,p in [(0.02,0),(0.08,0),(0.16,0),(0,-.25),(0,.25),(0,.5)]:
            row=ring(m,e,p)
            if row is None:print(m,e,p,'no bracketed root');continue
            r,a,ev,x,q,J,H,roots=row;re=reduced(x,q,H);print(m,e,p,r,a,np.sum(re<-1e-8),np.sum(re>1e-8),len(roots))
    rng=np.random.default_rng(20261202)
    for m in [3,4,6]:
        out=[]
        for c,d in rng.uniform(-2,2,(12,2)):
            row=ring(m,wall=(c,d))
            if row is not None:out.append(row[1])
        print('random',m,len(out),sum(a>1e-5 for a in out),min(out),np.median(out),max(out))
    row=ring(3,.08,.25,wall=(.2,-.1));r,a,ev,x,q,J,H,roots=row;v=rng.normal(size=len(x));v/=np.linalg.norm(v);x=x+.01*v
    E,g,H=model(x,q,.08,.25,(.2,-.1));step=1e-5
    ep,gp,_=model(x+step*v,q,.08,.25,(.2,-.1));em,gm,_=model(x-step*v,q,.08,.25,(.2,-.1))
    print('derivatives',abs((ep-em)/(2*step)-g@v),np.max(abs((gp-gm)/(2*step)-H@v)),np.max(abs(H-H.T)))
    assert abs((ep-em)/(2*step)-g@v)<1e-7 and np.max(abs((gp-gm)/(2*step)-H@v))<1e-6
    for m in [4,6,10,20,40,80,160,320,640,1280,2560,5120]:
        a,h,g=block_mode(m);print('Fourier',m,a,a/m**2,np.max(abs(h-np.diag([.125,-.125]))))
        if m<=20:
            ev=ring(m)[2];assert min(abs(ev.real-a))<1e-7
~~~

### Manager handoff / RESUME HERE

P1 OPEN. Fixed disk necklace has a finite small-population candidate stable sector but an analytically unavoidable high-frequency instability in the large-population ideal point-core limit. Literature already reports necklace equilibrium and instability; novelty of the asymptotic branch coefficient not independently certified. No new fundamental physical law, no decisive broad falsification, no user notification. Recommend retiring the simple stationary necklace as a source of an unlimited stable spectrum. Next distinct lane action: test a compressible positive-energy field with vortical background and intrinsic sound propagation, separating vortex collective modes from sound and using matched no-vortex controls. If no stable compressible background can be independently constructed, report the exact obstruction rather than fitting a spectrum. Preserve earlier work. No physical gate or RH closure.


## PCT11 — 2026-12-02 — compressible wave response on neutral vortical backgrounds

P1 OPEN. Manager P-M11 BOARD blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4 assigns compressible positive-energy vortex background versus sound and vortex-free controls. Root AGENTS, RESEARCH_STATE/LOG heads, research/continuity protocols and latest PCT10 read; project AGENTS absent (404). Prior point-vortex PCT10 instability is not transferable to compressible fields. Physical hypothesis: neutral quantized circulation in a compressible fluid may autonomously produce collective frequencies distinct from ordinary sound, with no arithmetic forcing. The following is a finite-time discrimination experiment, not a proof of stability or a new physical law. No RH input.

Use defocusing Gross–Pitaevskii field on a periodic square of side L=32, nondimensional i psi_t = -(1/2) Laplacian psi + g (|psi|^2-1) psi, g>0. In physical units time scale m l0^2/hbar, length l0, density n0 and g = g_phys n0 m l0^2/hbar^2. Conserved mean mass and nonnegative energy density E=<|grad psi|^2/2+g(|psi|^2-1)^2/2>; time and global phase invariance. Translation invariance also conserves momentum in the continuum (not measured). Nonrelativistic dispersive field, not a finite speed relativistic causal model. For homogeneous psi=1, linear density perturbation obeys density_tt = g Laplacian density - (1/4) Laplacian^2 density, giving omega(k)=k sqrt(g+k^2/4), obtained by linearizing the real and imaginary components. Hence independent ordinary acoustic/free-particle branches (linear and quadratic powers), no log spectrum. A density probe cos(k x) with zero initial phase perturbation predicts density(t)=density(0)cos(omega t); this is an independently calibrated null, not a fit. The four-vortex background is prepared from a periodic sin(x)+i sin(y) field, not claimed to be an equilibrium or spontaneously selected arrangement; core amplitude tanh(r sqrt(g)), normalized to unit mass. Random smooth phase control with exactly matched mean energy and mass, flat control for dispersion. Both perturbed and unperturbed trajectories are evolved under identical GP dynamics; difference divided by 1e-4 is a finite-amplitude response estimate. This does not isolate all vortex eigenmodes or prove a linear response limit. A single spatial Fourier probe may miss vortex motions. No claim of universal absence.

Executed local CPU NumPy/SciPy four completed configurations, 24 trajectories total, all per-configuration assertions succeeded. A larger six-configuration batch timed out after fourth config; g=2 and second random seed not completed, no whole-batch PASS. Each row below lists N,dt,g; energy of vortex and random controls (flat zero), independently predicted omega; dominant positive-frequency bin (all 3 controls); fraction of non-DC Hann-windowed real density response power within two bins of predicted omega (flat/vortex/random); max absolute energy drift and mass drift. T=60, mode=3, seed=142.
- 64,.04,1: E=.03692284, omega=.6140657631, bin=.62664747, fractions .99961489/.99727283/.99910176, energy drift 1.79058524e-5, mass drift 3.8658e-13.
- 96,.025,1: E=.03692285, omega=.6140657631, bin=.62727308, fractions .99957541/.99721132/.99735242, drift 7.81557641e-6, mass drift 1.09424e-12.
- 96,.0125,1: E=.03692285, omega=.6140657631, bin=.62779537, fractions .99954181/.99719270/.99733304, drift 1.95291146e-6, mass drift 1.29852e-12.
- 96,.025,.5: E=.03305682, omega=.4512068500, bin=.41818205, fractions .99874835/.98711863/.99843380, drift 4.03180959e-6, mass drift 1.09190e-12.
Frequency resolution ~.105 in all cases, so equal bins do NOT imply identical frequencies. Fraction window broad (~.21 either side). Flat time-domain error against analytic solution .00076859/.00029974/.00007437/.00010251; time step halving gives expected roughly fourfold improvement. At all sampled times 0,5,...,60 the backgrounds retained vortex counts 0/4/0 and total winding zero. This is persistence at sampled times, not stationarity or all-time stability. Random field matched initial energy but not vorticity, kinetic/potential partition or spatial correlations. No randomized ensemble yet. No evidence of distinctive arithmetic mode, no prime/zeta statistical test appropriate from one broad spectral peak. Scope: sound-dominated selected mode of these preparations and duration. Physical prediction: in a weakly perturbed condensate at fixed density varying g_phys changes the bulk sound peak as sqrt(g_phys) at small k, while vortices need not shift it beyond the present resolution. Test narrower frequency windows and a vortex-sensitive transverse probe before assigning novel spectra; control density/healing-length dependence separately. Ordinary Bogoliubov dispersion is established physics, no novelty claim.

Reproduction (same four completed configurations; two uncompleted calls omitted; no CI):
~~~python
import numpy as np
from scipy.optimize import brentq
def run(n=96,dt=.025,T=60,g=1.,mode=3,seed=142):
    L=32.; dx=L/n; x=np.arange(n)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(n,d=dx); K2=k[:,None]**2+k[None,:]**2; q=2*np.pi*mode/L
    fft=lambda a:np.fft.fft2(a,axes=(-2,-1)); ifft=lambda a:np.fft.ifft2(a,axes=(-2,-1)); norm=lambda a:np.mean(abs(a)**2,axis=(-2,-1)); normalize=lambda a:a/np.sqrt(norm(a))[...,None,None]
    def energy(a):return .5*np.mean(K2*abs(fft(a))**2,axis=(-2,-1))/n**2+.5*g*np.mean((abs(a)**2-1)**2,axis=(-2,-1))
    z=np.sin(2*np.pi*(X-.37*dx)/L)+1j*np.sin(2*np.pi*(Y-.41*dx)/L); r=abs(z)*L/(2*np.pi); v=normalize(z/abs(z)*np.tanh(r*np.sqrt(g)))
    rng=np.random.default_rng(seed); phase=ifft(fft(rng.normal(size=(n,n)))*np.exp(-K2/2)).real; phase/=phase.std()
    a=brentq(lambda a:energy(np.exp(1j*a*phase))-energy(v),0,3); rand=np.exp(1j*a*phase)
    def count(a):
        p=np.angle(a); ax=np.angle(np.exp(1j*(np.roll(p,-1,axis=-2)-p))); ay=np.angle(np.exp(1j*(np.roll(p,-1,axis=-1)-p))); w=np.rint((ax+np.roll(ay,-1,axis=-2)-np.roll(ax,-1,axis=-1)-ay)/(2*np.pi));return int(np.sum(abs(w))),int(np.sum(w))
    init=np.stack([np.ones_like(v),v,rand]); eps=1e-4; probe=np.cos(q*X); states=np.concatenate([init,normalize(init*(1+eps*probe))]); E0=energy(states); N0=norm(states); phaseK=np.exp(-.5j*dt*K2); stride=4; steps=round(T/dt); records=[]; counts=[]; drift=0.; nd=0.
    for i in range(steps+1):
        if i%stride==0:
            dr=(abs(states[3:])**2-abs(states[:3])**2)/eps; f=fft(dr)/n**2; records.append(f[:,mode,0])
        if i%round(5/dt)==0:
            counts.append([count(s) for s in states[:3]]); drift=max(drift,np.max(abs(energy(states)-E0)));nd=max(nd,np.max(abs(norm(states)-N0)))
        if i==steps:break
        states*=np.exp(-.5j*dt*g*(abs(states)**2-1)); states=ifft(phaseK*fft(states)); states*=np.exp(-.5j*dt*g*(abs(states)**2-1))
    arr=np.array(records); w=np.hanning(len(arr)); freqs=2*np.pi*np.fft.rfftfreq(len(arr),d=dt*stride); spec=abs(np.fft.rfft((arr.real-arr.real.mean(axis=0))*w[:,None],axis=0))**2; om=q*np.sqrt(g+q*q/4); idx=np.argmax(spec[1:],axis=0)+1; near=abs(freqs-om)<=2*freqs[1]; fractions=spec[near].sum(axis=0)/spec[1:].sum(axis=0)
    tt=np.arange(len(arr))*dt*stride; err=np.max(abs(arr[:,0].real-arr[0,0].real*np.cos(om*tt))); print('config',n,dt,T,g,mode,seed,'energy',E0[:3], 'phase_amp',a,'omega',om,'resolution',freqs[1],'peaks',freqs[idx], 'near_fraction',fractions,'flat_response_error',err,'drift',drift,'norm',nd,'counts',counts,flush=True)
    assert nd<1e-9 and drift<.004 and err<.003 and abs(E0[1]-E0[2])<1e-10 and counts[0]==[(0,0),(4,0),(0,0)]
    return fractions
if __name__=='__main__':
    run(64,.04,60);run(96,.025,60);run(96,.0125,60);run(96,.025,60,g=.5)
~~~

Manager handoff / RESUME HERE: P1 OPEN. Finite compressible simulations yield no distinctive response in selected longitudinal mode; do not confuse common sound dispersion with arithmetic spectrum. Next targeted experiment: vortex-coordinate displacement response under independent transverse/phase perturbation, with matched sound probe, check perturbation-amplitude convergence and time-window limits; use smaller grids/limited batch for timely reproducibility. No need to rerun point-core necklaces. No routine notification. No physical gate closure. Historical records preserved.


## PCT12 — 2026-12-02 — phase versus density gradient: slow transverse vortex displacement, not an arithmetic frequency

P1 OPEN. Read root AGENTS.md, PCT11 and latest manager P-M12 board (blob 7b17a2e90ceea8d3722d742a3ea8949e73d852e7). The lane-specific task is a transverse displacement probe with matched sound and amplitude/window controls. Prior PCT11 had only longitudinal density response, and its conclusion did not exclude vortex motion. No RH inputs or fitted frequency scale.

Physical hypothesis: a compressible neutral vortex population may carry an independently observable slow response, distinguishable from longitudinal acoustic waves. Use the same periodic defocusing Gross–Pitaevskii field i psi_t=-Delta psi/2+g(|psi|^2-1)psi, L=32, mean mass one. Fixed physical grid offsets x0=.185,y0=.205 for all resolutions. Initial four-vortex field prepared, not stationary. Energy and mass conserved by continuum equation; numerical drift measured. Physical units as PCT11. Positive-energy field, no imposed log ladder or zeta amplitudes.

Exact initial velocity identities: at a simple zero r, write D psi(v)=v dot grad psi as an invertible real-linear map R^2 to C. Moving zero obeys D psi(v)=-psi_t=-i Delta psi/2 at the core. Under a phase kick psi→exp(i eps f)psi, the Laplacian at a zero gains 2i eps D psi(grad f) in addition to the rescaled original Laplacian. Thus the vortex velocity increment is exactly eps grad f, independent of circulation sign and g. For an amplitude kick psi→C exp(eps f)psi, with constant normalization C, the increment satisfies D psi(delta v)=-i eps D psi(grad f). For the prepared isotropic cores with circulation sign s=±1, D psi(v) is a nonzero complex scalar times vx+i s vy, so delta v=eps s (f_y,-f_x). This is transverse to the gradient, unlike the phase kick. In physical units the phase and isotropic density-gradient increments acquire hbar/m (amplitude logarithm = half log density away from core). Identity holds at t=0, not a closed equation for subsequent vortex motion. Existing general vortex-velocity theory: Groszek et al., Phys Rev A 97,023617 (2018), https://doi.org/10.1103/PhysRevA.97.023617 ; no novelty claim.

Choose f=sin(q(x-x0)), q=2pi mode/L, odd modes 1 and 3. At each initial zero, cos(q(x-x0))=±1. The phase kick therefore drives x displacement, the amplitude kick drives signed y displacement. Project displacement relative to unperturbed trajectory onto these patterns and divide by eps; compare eps=.005 and .0025. This is genuinely transverse for the density kick, not a purported transverse plane-wave velocity. Independent flat phase-kick density projection predicts q² sin(omega t)/(2 omega), omega=q sqrt(g+q²/4), by linearized continuity/GP. Random smooth phase background with exactly matched initial energy and mass is a longitudinal control, not a transverse-vortex control (it lacks initially prepared cores). Additional exact Galilean control: for b=2pi/L, periodic boost exp(i b x)psi0 evolves as exp(i(bx-b²t/2))psi(x-bt,y,t). Tests numerical propagation without fitting.

### Executed measurements (local Python/NumPy/SciPy, not CI)

Seven completed nine-trajectory configurations (63 total; preliminary shorter runs also executed but not counted). First batch timed out during the 96-grid long run; it was rerun separately and completed. The subsequent g=.5 long run timed out before output and is NOT counted; mode 3 long not attempted. All assertions in the seven completed runs succeeded. A preliminary diagnostic included the DC bin in the near-sound numerator but not denominator, producing fractions >1; fixed and all reported configurations rerun. Fractions below exclude DC. Vortex positions obtained by plaquette winding and bilinear complex zero interpolation, matched by sign and nearest periodic distance. Each record had four matched cores in base and four kicked vortex states. This is sampled persistence, not all-time stability. Near fraction = non-DC Hann-window power within 1.5 FFT bins of predicted sound frequency. Finite windows and nonstationary background preclude eigenmode identification.

Rows: N,dt,T,g,mode; sound prediction; peak bins for phase-displacement / density-kick transverse displacement / flat phase density; corresponding near fractions:
- 64,.04,40,1,1: .19729351; .155524/.155524/.155524; .993328/.897143/.996398.
- 96,.025,40,1,1: .19729351; .155524/.155524/.155524; .993189/.897336/.996398.
- 64,.04,40,1,3: .61406576; .622098/.622098/.622098; .810833/.626985/.999863.
- 64,.04,40,.5,1: .14017188; .155524/.311049/.155524; .994008/.725502/.999829.
- 64,.04,80,1,1: .19729351; .234447/.078149/.234447; .981547/.375365/.998308.
- 64,.04,160,1,1: .19729351; .195860/.039172/.195860; .969997/.291379/.999943.
- 96,.025,160,1,1: .19729351; .195860/.039172/.195860; .968692/.299579/.999943.

At 96-grid T=160, vortex phase kick density near fraction .994786, amplitude kick density .996980, matched random phase density .990597. Thus the selected density measurement alone misses the slow transverse component. Its apparent peak moves from .1555 to .0781 to .03917 as duration increases 40→80→160, exactly the lowest nonzero FFT bin. This is NOT evidence of a stationary low-frequency resonance, much less a zeta line. The normalized transverse displacement at t=40,80,160 is -5.88543,-7.46916,-12.90428 at N=96 (last two from T=160); actual last displacement projection is -.06452 length units at eps=.005. The phase displacement remains bounded in this window (max normalized 1.31357). Relative L² difference between full- and half-amplitude normalized displacement histories at T=160 is 3.19e-5 for phase and .003644 for density kick (N=96), indicating approximate linear response over this tested amplitude interval, not proof of linear limit. At N=96, initial phase and density velocity projections divided by eps are .192659 and -.192687 versus exact continuum ±.196350. At N=64 they are .189650 and -.186725. Initial finite-step plus interpolation error decreases on combined grid/time refinement; not separated. Maximum across completed configurations: mass drift 2.92e-12, energy drift 2.287e-5, exact Galilean field rms error 2.433e-5 (N=96 long 7.53e-8), flat linear density-response absolute error 9.92e-5 (normalized by eps). Energy-matched random and vortex preparations agree initially within 1e-10; no assertion of matched mode weights or late-time absence of random vortices. No lab or CI validation.

Interpretation: the slow transverse response is reproducible at both grid sizes, and persists while the longitudinal channel remains acoustic. Its lowest-bin drift strongly cautions against interpreting finite-window Fourier peaks as physical lines. A possible near-neutral rearrangement or secular response must be distinguished from a very slow oscillation or instability using a truly stationary field and its linearization. No arithmetic spectrum, universal critical energy, fundamental discovery or broad falsification. The existing exact vortex velocity theory accounts for initial motion, and no novelty beyond this particular numerical comparison is established. No user notification.

### Executable reproduction (completed configurations only)

~~~python
import numpy as np
from scipy.optimize import brentq, linear_sum_assignment
L=32.; x0=.185; y0=.205
def vort(a,dx):
    p=np.angle(a); ax=np.angle(np.exp(1j*(np.roll(p,-1,0)-p))); ay=np.angle(np.exp(1j*(np.roll(p,-1,1)-p)))
    w=np.rint((ax+np.roll(ay,-1,0)-np.roll(ax,-1,1)-ay)/(2*np.pi)).astype(int)
    ids=np.argwhere(w!=0); i,j=ids.T; s=w[i,j]; n=len(a)
    z=a[i,j]; b=a[(i+1)%n,j]-z; c=a[i,(j+1)%n]-z; d=a[(i+1)%n,(j+1)%n]-z-b-c
    u=np.full(len(i),.5); v=u.copy()
    for _ in range(8):
        f=z+b*u+c*v+d*u*v; bu=b+d*v; cv=c+d*u; det=bu.real*cv.imag-bu.imag*cv.real
        u-=(cv.imag*f.real-cv.real*f.imag)/det; v-=(-bu.imag*f.real+bu.real*f.imag)/det
    assert np.all((u>=-1e-7)&(u<=1+1e-7)&(v>=-1e-7)&(v<=1+1e-7))
    return np.column_stack(((i+u)*dx,(j+v)*dx)),s
def wrap(x):return (x+L/2)%L-L/2
def match(a,s,ref,rs):
    assert len(a)==len(ref)==4
    c=np.sum(wrap(a[None]-ref[:,None])**2,axis=2)+1e6*(rs[:,None]!=s[None]); ii,jj=linear_sum_assignment(c)
    assert np.all(s[jj]==rs)
    return a[jj]
def run(n,dt,T,g,mode,seed=142,eps=.005):
    dx=L/n; x=np.arange(n)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(n,d=dx); K2=k[:,None]**2+k[None,:]**2; q=2*np.pi*mode/L
    fft=lambda a:np.fft.fft2(a,axes=(-2,-1)); ifft=lambda a:np.fft.ifft2(a,axes=(-2,-1)); norm=lambda a:np.mean(abs(a)**2,axis=(-2,-1)); normalize=lambda a:a/np.sqrt(norm(a))[...,None,None]
    def energy(a):return .5*np.mean(K2*abs(fft(a))**2,axis=(-2,-1))/n**2+.5*g*np.mean((abs(a)**2-1)**2,axis=(-2,-1))
    z=np.sin(2*np.pi*(X-x0)/L)+1j*np.sin(2*np.pi*(Y-y0)/L); r=abs(z)*L/(2*np.pi); v=normalize(z/abs(z)*np.tanh(r*np.sqrt(g)))
    rng=np.random.default_rng(seed); ph=ifft(fft(rng.normal(size=(n,n)))*np.exp(-K2/2)).real;ph/=ph.std(); a=brentq(lambda a:energy(np.exp(1j*a*ph))-energy(v),0,3); rnd=np.exp(1j*a*ph)
    f=np.sin(q*(X-x0)); pk=lambda v,e:v*np.exp(1j*e*f); boost=2*np.pi/L
    states=np.stack([v,pk(v,eps),pk(v,eps/2),normalize(v*np.exp(eps*f)),pk(np.ones_like(v),eps),rnd,pk(rnd,eps),v*np.exp(1j*boost*X),normalize(v*np.exp(eps*f/2))])
    E0=energy(states); N0=norm(states); K=np.exp(-.5j*dt*K2); steps=round(T/dt); stride=round(.4/dt); rows=[]; ref,rs=vort(v,dx); prev=ref; expected=np.cos(q*(ref[:,0]-x0)); signs=rs*expected; energyerr=masserr=0.; boosterr=0.; initial=None
    for i in range(steps+1):
        if i%stride==0 or i==1:
            t=i*dt; p,s=vort(states[0],dx); p=match(p,s,prev,rs);prev=p
            pos=[]
            for j in (1,2,3,8):
                a,s=vort(states[j],dx);pos.append(match(a,s,p,rs))
            d=wrap(np.array(pos)-p[None]); disp=np.array([np.mean(d[0,:,0]*expected)/eps,np.mean(d[1,:,0]*expected)/(eps/2),np.mean(d[2,:,1]*signs)/eps,np.mean(d[3,:,1]*signs)/(eps/2)])
            den=np.array([np.mean((abs(states[j])**2-abs(states[b])**2)*f)/eps for j,b in [(1,0),(2,0),(3,0),(6,5)]]); den[1]*=2; den=np.r_[den,np.mean((abs(states[4])**2-1)*f)/eps]
            if i==1:initial=disp/dt
            elif i%stride==0:rows.append(np.r_[t,disp,den])
            if i%stride==0:
                energyerr=max(energyerr,np.max(abs(energy(states)-E0)));masserr=max(masserr,np.max(abs(norm(states)-N0)))
                target=ifft(fft(states[0])*np.exp(-1j*k[:,None]*boost*t))*np.exp(1j*(boost*X-.5*boost**2*t));boosterr=max(boosterr,np.sqrt(np.mean(abs(target-states[7])**2)))
        if i==steps:break
        states*=np.exp(-.5j*dt*g*(abs(states)**2-1));states=ifft(K*fft(states));states*=np.exp(-.5j*dt*g*(abs(states)**2-1))
    R=np.array(rows); t=R[:,0]; h=t[1]-t[0]; freq=2*np.pi*np.fft.rfftfreq(len(t),h); w=np.hanning(len(t)); sig=R[:,1:]; sp=abs(np.fft.rfft((sig-sig.mean(0))*w[:,None],axis=0))**2; peaks=freq[np.argmax(sp[1:],axis=0)+1]; om=q*np.sqrt(g+q*q/4); near=(abs(freq-om)<=1.5*freq[1])&(freq>0);frac=sp[near].sum(0)/sp[1:].sum(0)
    flaterr=np.max(abs(sig[:,-1]-q*q/(2*om)*np.sin(om*t)))
    half=np.linalg.norm(sig[:,0]-sig[:,1])/np.linalg.norm(sig[:,1]); maxdisp=np.max(abs(sig[:,:4]),axis=0); halfd=np.linalg.norm(sig[:,2]-sig[:,3])/np.linalg.norm(sig[:,3]); sample=R[np.arange(0,len(R),max(1,round(10/h))),:5]
    print('CONFIG',n,dt,T,g,mode,'E',E0[[0,5]],'q',q,'omega',om,'df',freq[1],'initial',initial,'peak',peaks,'near',frac,'halfamp',half,halfd,'sample',sample.tolist(),'maxdisp',maxdisp,'flaterr',flaterr,'drift',energyerr,'mass',masserr,'boost',boosterr,flush=True)
    assert abs(E0[0]-E0[5])<1e-10 and energyerr<.003 and masserr<1e-9 and flaterr<.005 and boosterr<.01
    assert np.max(abs(initial-np.array([q,q,-q,-q])))<.08*q
    return R
if __name__=='__main__':
    import sys
    args=[(64,.04,40,1.,1),(96,.025,40,1.,1),(64,.04,40,1.,3),(64,.04,40,.5,1),(64,.04,80,1.,1),(64,.04,160,1.,1),(96,.025,160,1.,1)]
    for i in map(int,sys.argv[1:]):run(*args[i])
~~~

Run with OPENBLAS_NUM_THREADS=1 python pct12.py 0 (then indices 1 through 6 separately to respect execution timeouts). Removed unused local variable and uncompleted cases from executed script; dynamics and diagnostics unchanged.

Manager handoff / RESUME HERE: P1 OPEN. Distinguish slow vortex displacement from stationary resonance; do not interpret lowest-bin peak as a new frequency. Next distinct experiment: construct a stationary GP neutral checkerboard via symmetry-constrained imaginary-time relaxation or elliptic solve, explicitly measure stationary residual, then derive its Bogoliubov linearization in the transverse sector. Compare near-zero modes and their response with point-core predictions and no-vortex acoustic control. If only generic symmetry/shear modes survive, retire this branch as an arithmetic-line candidate. No physical gate closure. Previous work preserved.


## PCT13 — 2026-12-02 — stationary compressible checkerboard: resolved slow transverse mode

P1 OPEN. Follow manager P-M13 BOARD blob 8d91a45ee059771b97ceab1ae0c8c9796df54a91 and PCT12 blob 54a9562f8fff336188ea5494406367cd73db9f21. Root AGENTS, state/log heads, protocol/continuity preflight checked. Dedicated project AGENTS absent. PCT12 moving-background finite-window lowest-bin drift did not establish a line. This run tests a stationary field instead; no imposed primes, zeta, golden parameter or critical exponent. Existing GP vortex tracking literature e.g. https://doi.org/10.1088/1751-8113/49/41/415502; novelty of this specific spectrum not established.

### Model and prediction
Dimensionless periodic square L=32, mean density 1. i psi_t=-Delta psi/2 + F(d)psi, d=|psi|², F(d)=g(d^p-1)/p, p=1 GP and p=2 generic defocusing quintic control with the same bulk compressibility F'(1)=g. Conserved norm and energy E=mean[|grad psi|²/2 + g/p (d^(p+1)/(p+1)-d+p/(p+1))]. Units t=m ell²/hbar, lengths ell; physical angular frequencies hbar/(m ell²) times dimensionless. Stationary ansatz psi=e^(-i mu t)(u+i v), v(x,y)=u(y,x), u odd x/even y, anti-periodic under half x translation, periodic under half y translation. These symmetries are invariant for stationary equation; solve preconditioned projected residual and normalize, verify full collocation residual and four plaquette windings, net zero. Arrangement is prepared by symmetry, not selected from generic initial data.

Linearization in rotating frame for real perturbation (a,b): A=[[C,L2],[-L1,-C]], Lj=-Delta/2 + F(d)-mu+2F'(d)*[u² or v²], C=2F'(d)uv. A=J S, S=[[L1,C],[C,L2]], J=[[0,I],[-I,0]]; quadratic energy proportional to z^T S z conserved exactly in Galerkin linear dynamics. A nonzero imaginary eigenpair can have negative energy curvature; imaginary eigenvalues alone do not imply nonlinear or dissipative stability. Simultaneous half translation in x,y preserves coefficients; even/odd total Fourier parity are invariant, span full Galerkin space. Flat control has omega(k)=k sqrt(g+k²/4), independent of p, derived by linearizing at psi=1. At q=2pi/L=.19634954, flat omega=.19729351 (g=1) or .14017188 (g=.5). Phase/number and translations give continuum neutral modes by differentiating symmetries. Finite collocation and truncated Galerkin matrices break exact continuous translation; treat small numerical gaps cautiously.

Probe: f=sin(qx); density/amplitude kick delta psi=f psi; phase kick delta psi=i f psi. Core displacements linearized by evaluating perturbation at each zero and dividing by its signed local derivative. Average signed y displacement for density kick and signed x displacement for phase kick reduce to -mean_core b/du_dx(0,0) and -mean_core a/du_dx(0,0), respectively. Exact initial slopes -q and +q (PCT12 core identity), used as independent calibration. Project each kick into full even sector, eigen-expand, multiply coefficients by output projection; report actual response residues, not just eigenvalue presence.

### Executed local numerical results
Preliminary collocation spectra N=24,32,48 (two half-translation sectors each) all imaginary up to spurious phase splitting ~1.6e-7. Low modes varied substantially with grid; phase-symmetry residual small but translation residual at 48 was .0277. Do not use those grids for converged frequencies. Replaced with fine stationary grids and separate trigonometric Galerkin cutoff M, retaining both sine/cosine for each |k| <= M per direction. Code below is final refined experiment. Initial 64/M16 even run failed strict 3% slope tolerance (density slope -.208476); report failure rather than claim pass. At 96/M24 slope errors <1%; 96/M28 <.4%. M28 odd-sector run timed out; no receipt, not counted. Final completed configurations: 96/M24 both sectors, 96/M28 even, 96/M20 even for g=.5,p=1 and g=1,p=2. Five refined spectral calculations plus six preliminary collocation calculations. All final completed assertions succeeded; no CI or actual experiment. Max completed refined eigenvector residual 7.18e-13 (absolute); stationary collocation residual <=2.84e-12, not a rigorous continuum enclosure. At N=96 g=1 p=1 translation residual 4.16e-5, phase 2.83e-12; p=2 translation 1.68e-5; g=.5 translation 8.60e-8. Mean density normalized; four winding counts and net zero asserted. No nonlinear time integration this run; linear quadratic conservation follows algebraically, not from a nonlinear energy-drift measurement.

At N=96,g=1,p=1, mu=.041762618739, E=.036261131200, even M24 lowest frequencies .01322512145 and .01369055168; M28 .01324330928 and .01366066288. The first branch negative quadratic energy for unit Euclidean eigenvector (-.00355313 at M28), second positive (+.00767165). M28 first branch shifts .138% relative to M24; second .218%. No positive real parts beyond 1.4e-14 in even sectors. At M24 odd sector tiny gaps .0002390 and .0006380 (doubly degenerate) consistent with unresolved phase and translations, no extrapolated finite frequencies. No proof of full continuum spectral stability; no M28 odd result.

Density-kick output at M28 slow-mode residue magnitude 4.82527 per member of the conjugate pair, versus .112461 phase-kick residue at same mode: 42.9-fold selectivity in these equally specified amplitude/phase logarithmic kicks. Slow mode predicts signed transverse displacement contribution -9.65054 sin(.01324330928 t) per unit kick; period ~474.4, much longer than PCT12 T=160. Thus low-bin drift in PCT12 does NOT exclude a real slow line in a stationary preparation; do not retroactively identify the nonstationary trajectory with this eigenmode. Acoustic-like density/phase residues at .20412445 and .20760225 also substantial. Initial slopes -.19703794,+.19626446, independent target +/- .19634954. No fit to zeta or to PCT12 time traces.

Generic controls at N96 M20: g=.5,p=1 slow .01313796354, other .01382615948, energy curvature -.00393722, density residue 4.64925, phase .185046, flat sound .14017188; g=1,p=2 slow .01319545024, other .01371706758, curvature -.00364184, residues 4.81091/.124659, same flat sound .19729351. These support a slow vortex rearrangement scale distinct from ordinary acoustic scale, not an arithmetic law. Changes small and may partly reflect unequal cutoffs; no exact invariance claimed. Randomized stationary topology and point-vortex quantitative comparator not completed; do not assert exclusion or selection from them. No statistically meaningful prime/zeta comparison for two low modes. No emergent critical 1/2 threshold. Independent audit needed. No user notification.

Physical discriminator: prepare stationary neutral vortex checkerboard, apply weak amplitude and phase gradients of equal dimensionless magnitude, monitor signed transverse/longitudinal core displacement for several predicted periods and compare with vortex-free sound. Vary g independently; test whether slow mode scales with circulation and lattice spacing rather than sound speed. Negative-energy branch could be destabilized by coupling to positive-energy modes or a bath, but this must be measured/derived, not inferred from its sign alone.

### Reproduction (final refined code, local)
~~~python
import numpy as np
from scipy.linalg import eig, solve
from scipy.fft import fft2, ifft2
L=32.
def stationary(n,g,power=1):
 x=(np.arange(n)+.5)*L/n; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(n,L/n); K=k[:,None]**2+k[None,:]**2
 def proj(u):
  u=(u-u[::-1,:]+u[:,::-1]-u[::-1,::-1])/4
  u=(u-np.roll(u,n//2,axis=0))/2;return (u+np.roll(u,n//2,axis=1))/2
 def norm(u):return u/np.sqrt(2*np.mean(u*u))
 sx,sy=np.sin(2*np.pi*X/L),np.sin(2*np.pi*Y/L);r=np.hypot(sx,sy)
 u=norm(proj(sx/r*np.tanh(np.sqrt(g)*L/(2*np.pi)*r)))
 lap=lambda a:ifft2(K*fft2(a)).real/2
 for j in range(15001):
  v=u.T;d=u*u+v*v;f=lap(u)+g/power*(d**power-1)*u;mu=2*np.mean(u*f);res=f-mu*u
  if np.sqrt(2*np.mean(res*res))<3e-12:break
  u=norm(proj(u-.7*ifft2(fft2(res)/(1+.7*K/2)).real))
 E=np.mean(u*lap(u)+v*lap(v)+g/power*(d**(power+1)/(power+1)-d+power/(power+1)))
 print('stationary',n,g,mu,E,np.sqrt(2*np.mean(res*res)),j,flush=True);assert j<15000
 dx=lambda a:ifft2(1j*k[:,None]*fft2(a)).real
 dy=lambda a:ifft2(1j*k[None,:]*fft2(a)).real
 A=lambda a,b:(2*g*d**(power-1)*u*v*a+lap(b)+(g/power*(d**power-1)-mu+2*g*d**(power-1)*v*v)*b,-lap(a)-(g/power*(d**power-1)-mu+2*g*d**(power-1)*u*u)*a-2*g*d**(power-1)*u*v*b)
 for a,b in [(-v,u),(dx(u),dx(v)),(dy(u),dy(v))]:
  z=A(a,b);print('symmetry residual',np.sqrt(np.mean(z[0]**2+z[1]**2))/np.sqrt(np.mean(a*a+b*b)),flush=True)
 psi=u+1j*v;ph=np.angle(psi);ax=np.angle(np.exp(1j*(np.roll(ph,-1,0)-ph)));ay=np.angle(np.exp(1j*(np.roll(ph,-1,1)-ph)));w=np.rint((ax+np.roll(ay,-1,0)-np.roll(ax,-1,1)-ay)/(2*np.pi));assert np.sum(abs(w))==4 and np.sum(w)==0
 return x,u,v,mu

def spectrum(x,u,v,mu,g,M,sector,power=1):
 n=len(x);k=2*np.pi/L;freq=np.r_[0,np.repeat(np.arange(1,M+1),2)];F=np.column_stack([np.ones(n)]+[f(i*k*x)*np.sqrt(2) for i in range(1,M+1) for f in (np.cos,np.sin)])
 parity=(freq[:,None]+freq[None,:])%2;ii,jj=np.where(parity==sector);B=(F[:,None,ii]*F[None,:,jj]).reshape(n*n,-1)/n;q=len(ii)
 d=u*u+v*v;local=(g/power*(d**power-1)-mu).ravel();diag=lambda a:B.T@(a.ravel()[:,None]*B)
 H=np.diag(k*k*(freq[ii]**2+freq[jj]**2)/2);L1=H+diag(local+2*g*(d**(power-1)).ravel()*u.ravel()**2);L2=H+diag(local+2*g*(d**(power-1)).ravel()*v.ravel()**2);C=diag(2*g*d**(power-1)*u*v);A=np.block([[C,L2],[-L1,-C]])
 assert np.max(abs(B.T@B-np.eye(q)))<1e-12
 w,V=eig(A);idx=np.argsort(abs(w))[:10];i=np.argmax(w.real);z=V[:,i];err=np.linalg.norm(A@z-w[i]*z);assert err<1e-8
 print('spectrum',n,g,M,sector,'maxgrowth',w[i], 'low',w[idx], 'res',err,flush=True)
 if sector==0:
  f=np.sin(k*x)[:,None];dprobe=np.r_[B.T@(u*f).ravel(),B.T@(v*f).ravel()];pprobe=np.r_[B.T@(-v*f).ravel(),B.T@(u*f).ravel()]
  fac=np.r_[1,np.tile([np.sqrt(2),0],M)];fac[freq%2==1]=0;W=fac[ii]*fac[jj]/n
  grad=np.real(np.sum(1j*2*np.pi*np.fft.fftfreq(n,L/n)[:,None]*fft2(u)*np.exp(-1j*np.pi*(np.fft.fftfreq(n)*1)[:,None]-1j*np.pi*np.fft.fftfreq(n)[None,:]))/n**2)
  assert grad>0
  coef=solve(V,np.column_stack([dprobe,pprobe])); obs=np.stack([np.r_[np.zeros(q),-W/grad],np.r_[-W/grad,np.zeros(q)]])@V
  residue=obs*coef.T;order=np.argsort(-abs(residue),axis=1)[:,:6]
  for j in range(2):print('probe',j,'modes',[(complex(w[l]),complex(residue[j,l])) for l in order[j]],'initial derivative',np.sum(w*residue[j]),flush=True)
  S=np.block([[L1,C],[C,L2]]);print('slow energies',[(complex(w[l]),float(np.vdot(V[:,l],S@V[:,l]).real)) for l in idx[:4]],flush=True)
  assert abs(np.sum(w*residue[0]).real+k)<.1*k and abs(np.sum(w*residue[1]).real-k)<.1*k
if __name__=='__main__':
 import sys
 n,g,M=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]);power=int(sys.argv[4]) if len(sys.argv)>4 else 1;x,u,v,mu=stationary(n,g,power)
 for s in ([0] if len(sys.argv)>5 else [0,1]):spectrum(x,u,v,mu,g,M,s,power)
~~~
Run separately with OPENBLAS_NUM_THREADS=1 python pct13.py 96 1 24; 96 1 28 1 only; 96 .5 20 1 only; 96 1 20 2 only. In the second command the 'only' flag skips the previously timed-out odd sector; the completed even computation is unchanged. No claim of all-mode continuum verification.

Manager handoff / RESUME HERE: P1 OPEN. A real candidate slow transverse mode now resolved in stationary Galerkin model, with opposite energy signatures for neighboring branches. Not a fundamental discovery or arithmetic spectrum. Next independent discrimination: derive torus point-vortex Green-function prediction of the two low branches, compare GP with physical size at fixed core scale, and test the negative-energy mode under independently specified energy-dissipating dynamics at fixed norm. Retire vortex line as arithmetic candidate if ordinary geometric scaling accounts for it. Avoid further nonstationary traces unless validating stationary-mode prediction. Preserve all prior records and gates.


## PCT14 — 2026-12-02 — fixed-norm dissipative instability of the slow compressible vortex mode

P1 OPEN. Manager handoff P-M14 BOARD blob 724c5791033872bf825afee08a34f04711cafcd1; PCT13 CRITICAL_THRESHOLD blob d6ebc5b5d67cf61c7e30ed5d24e5265616991fbf. Root AGENTS, state/log/protocol/continuity heads checked; CI summary 7b5c167fbbd73f42d67e8805a83309d560c01038 reports PASS on 2c08891, not this experiment. This independent physics lane does not change Cathedral gates or workflows. PCT13 slow branch had negative quadratic energy. Hypothesis: ordinary energy dissipation destabilizes this branch even while attenuating its nearby positive-energy mode. This would exclude the tested slow mode as a robust passive equilibrium oscillator, not exclude a conservative or actively sustained oscillator.

### Physical derivation
Use PCT13 GP and quintic energies and norm, h=delta E/delta psi* in complex convention, real inner product <x,y>=Re mean(x* y). At fixed norm define P_psi=I-psi <psi,.>/<psi,psi>. In the rotating frame with fixed stationary mu0, use dot psi=-i(h-mu0 psi)-gamma P_psi R P_psi h, where gamma>=0 dimensionless and R is a positive scalar spatial mobility (constant 1 or smooth positive function). This is a phenomenological gradient bath, not derived microscopic dissipation. Norm is exactly preserved, dE/dt=-2 gamma <P_psi h,R P_psi h><=0; Hamiltonian contribution vanishes because E is phase invariant. Since h0=mu0 psi0, the linearized P_psi h is P_0 S z, with S the Hessian of the constrained energy in PCT13 convention. The even total Fourier parity sector is orthogonal to psi0 and i psi0 (odd parity), and R commutes with simultaneous half translation. Thus in the even Galerkin sector the linear generator is A_gamma=(J-gamma R)S, S real symmetric, J real skew, R symmetric positive; the quadratic energy obeys d(z^T S z)/dt=-2 gamma (Sz)^T R (Sz). For a simple imaginary eigenvalue A_0 v=i omega v, with v* S v nonzero, A_0^* S=-S A_0, so v* S is the left eigenvector at i omega. The exact first-order eigenvalue derivative is

d lambda/d gamma at 0 = -(Sv)*R(Sv)/(v*Sv).

Consequently any such negative-energy mode with omega nonzero gains positive real part for sufficiently small positive gamma, independently of the positive mobility profile; positive-energy modes lose amplitude. This is standard dissipation-induced instability, not a claim of novel universal physics. The relevant threshold is gamma=0, not 1/2. This deduction is conditional on the simple nonzero eigenvalue and nonzero Krein energy; the continuum hypotheses have not been rigorously certified. In the finite tested model, eigenvalues are resolved. Dimensionless rates convert to physical inverse time via hbar/(m ell^2), gamma dimensionless. Flat no-vortex control for nonzero spatial wave vector q has S=diag(q²/2+2g,q²/2), hence both mode energies positive and Re lambda=-gamma(g+q²/2) while underdamped.

### Local execution
Four stationary configurations, 28 full even-sector eigensolves (one undamped plus three uniform and three random positive-mobility damping strengths each), 12 two-dimensional flat control eigensolves (repeated across configurations), 32 random-vector energy sign assertions. All assertions succeeded in local Python. The coarse 64/M12 low frequency .0017621 is underresolved (previous PCT13 refinement already warned of this); do not use for quantitative prediction. Fine N96/M20 and M24 GP, N96/M20 quintic control matched bulk compressibility g=1. Stationary residual <=2.835e-12, four windings net zero, basis orthogonality and norm tangency asserted. No nonlinear trajectories or continuum enclosure; these are linear stability spectra, not measured nonlinear dissipation.

Results (omega negative-energy, omega positive-energy; uniform derivative growth/damping; random derivative growth/damping):
- GP M20: .01305843144, .01395438140; +.04866581579, -.02484875879; +.04577711033, -.02138916580.
- GP M24: .01322512145, .01369055168; +.04929246504, -.02437838768; +.04636540838, -.02098372883.
- Quintic M20: .01319545024, .01371706758; +.04781092976, -.02326945175; +.04511020103, -.02007485160.
- GP M24 gamma=.001: actual uniform real parts +.00004929157470 and -.00002437834045; random +.00004636434435 and -.00002098343517. For gamma=1e-5 the uniform growth/gamma .04929246490 agrees with analytical .04929246504. Random mobility range [.4,1.5959061] constructed before spectrum comparison. Flat no-vortex q=2pi/32 control gamma=.001 gives real part -.001019276571, imaginary .197290973906. Negative-energy branch was the maximum-growth eigenvalue in each sampled finite case. M20-to-M24 derivative shifts ~1.29% (growth), ~1.89% (damping magnitude); numerical values not extrapolated. At gamma=.001, predicted negative-mode doubling time ln2/.00004929157 ~14062 dimensionless units, versus positive-mode amplitude half-life ~28433 and flat half-life ~680. Equal weak mode preparation and physical rate calibration could distinguish these opposite responses; observation needs a bath reasonably described by the stated norm-preserving mobility and small perturbations long enough to resolve the slow envelope. Neither primes nor zeta amplitudes entered the dynamics. No logarithmic spectrum or arithmetic-specific threshold emerged. Status: finite model internal result, physical identification pending, not a fundamental discovery; no notification.

### Executed reproduction (pct14.py)
~~~python
import numpy as np
from scipy.linalg import eig
from scipy.fft import fft2, ifft2
import argparse

def run(n,M,g=1.,power=1,L=32.,seed=614):
 x=(np.arange(n)+.5)*L/n; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(n,L/n); K=k[:,None]**2+k[None,:]**2
 def proj(u):
  u=(u-u[::-1,:]+u[:,::-1]-u[::-1,::-1])/4
  u=(u-np.roll(u,n//2,axis=0))/2;return (u+np.roll(u,n//2,axis=1))/2
 def norm(u):return u/np.sqrt(2*np.mean(u*u))
 sx,sy=np.sin(2*np.pi*X/L),np.sin(2*np.pi*Y/L);r=np.hypot(sx,sy)
 u=norm(proj(sx/r*np.tanh(np.sqrt(g)*L/(2*np.pi)*r)))
 lap=lambda a:ifft2(K*fft2(a)).real/2
 for j in range(15001):
  v=u.T;d=u*u+v*v;f=lap(u)+g/power*(d**power-1)*u;mu=2*np.mean(u*f);res=f-mu*u
  err=np.sqrt(2*np.mean(res*res))
  if err<3e-12:break
  u=norm(proj(u-.7*ifft2(fft2(res)/(1+.7*K/2)).real))
 assert err<3e-12
 psi=u+1j*v;ph=np.angle(psi);ax=np.angle(np.exp(1j*(np.roll(ph,-1,0)-ph)));ay=np.angle(np.exp(1j*(np.roll(ph,-1,1)-ph)));w=np.rint((ax+np.roll(ay,-1,0)-np.roll(ax,-1,1)-ay)/(2*np.pi));assert np.sum(abs(w))==4 and np.sum(w)==0
 print('case',n,M,g,power,L,'mu',mu,'res',err,'iterations',j,flush=True)
 q=2*np.pi/L;freq=np.r_[0,np.repeat(np.arange(1,M+1),2)];F=np.column_stack([np.ones(n)]+[f(i*q*x)*np.sqrt(2) for i in range(1,M+1) for f in (np.cos,np.sin)])
 ii,jj=np.where((freq[:,None]+freq[None,:])%2==0);B=(F[:,None,ii]*F[None,:,jj]).reshape(n*n,-1)/n;D=len(ii)
 d=u*u+v*v;local=(g/power*(d**power-1)-mu).ravel();diag=lambda a:B.T@(a.ravel()[:,None]*B)
 H=np.diag(q*q*(freq[ii]**2+freq[jj]**2)/2);L1=H+diag(local+2*g*(d**(power-1)).ravel()*u.ravel()**2);L2=H+diag(local+2*g*(d**(power-1)).ravel()*v.ravel()**2);C=diag(2*g*d**(power-1)*u*v);S=np.block([[L1,C],[C,L2]]);A=np.block([[C,L2],[-L1,-C]])
 assert np.max(abs(B.T@B-np.eye(D)))<1e-12
 assert np.linalg.norm(B.T@u.ravel())<1e-10 and np.linalg.norm(B.T@v.ravel())<1e-10
 vals,V=eig(A); inds=np.where(vals.imag>1e-6)[0];inds=inds[np.argsort(vals[inds].imag)][:2]; assert max(abs(vals[inds].real))<1e-8
 rng=np.random.default_rng(seed);profile=np.zeros_like(X)
 for a,b in [(2,0),(0,2),(1,1),(1,-1),(3,1),(1,3)]:
  profile+=rng.normal()*np.cos(q*(a*X+b*Y)+rng.uniform(0,2*np.pi))
 mobility=1+.6*profile/np.max(abs(profile)); R=diag(mobility);RS=np.block([[R@L1,R@C],[R@C,R@L2]])
 print('random mobility range',mobility.min(),mobility.max(),flush=True)
 for i in inds:
  z=V[:,i];Sz=S@z;energy=np.vdot(z,Sz).real;assert abs(energy)>1e-5
  print('mode',vals[i], 'energy',energy,'uniform derivative',-np.vdot(Sz,Sz).real/energy,'random derivative',-np.vdot(Sz,np.r_[R@Sz[:D],R@Sz[D:]]).real/energy,flush=True)
  assert np.linalg.norm(A@z-vals[i]*z)<1e-8
 for label,DS in [('uniform',S),('random',RS)]:
  for gamma in [1e-5,1e-4,1e-3]:
   ww=eig(A-gamma*DS,right=False)
   out=[]
   for i in inds:
    z=V[:,i];Sz=S@z;energy=np.vdot(z,Sz).real
    pred=-np.vdot(Sz,Sz if label=='uniform' else np.r_[R@Sz[:D],R@Sz[D:]]).real/energy
    v=ww[np.argmin(abs(ww-vals[i]-gamma*pred))];out.append((v,v.real/gamma,pred))
    if gamma==1e-5:assert abs(v.real/gamma-pred)<.01*abs(pred)
   print(label,gamma,out,'maxgrowth',max(ww.real),flush=True)
 for gamma in [1e-5,1e-4,1e-3]:
  e=q*q/2; Sh=np.diag([e+2*g,e]);Ah=np.array([[0.,e],[-e-2*g,0.]])-gamma*Sh; ev=eig(Ah,right=False);assert max(ev.real)<0
  print('flat',gamma,ev[0],flush=True)
 for DS in (S,RS):
  for _ in range(4):
   z=rng.normal(size=2*D);der=2*z@S@(A-.001*DS)@z
   assert der<0
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=64);p.add_argument('--M',type=int,default=16);p.add_argument('--g',type=float,default=1);p.add_argument('--power',type=int,default=1);p.add_argument('--L',type=float,default=32);a=p.parse_args();run(a.n,a.M,a.g,a.power,a.L)
~~~
Run OPENBLAS_NUM_THREADS=1 python pct14.py --n 64 --M 12; repeat with --n 96 --M 20, --n 96 --M 20 --power 2, --n 96 --M 24. Code comments stripped only. No CI execution claimed.

Manager handoff / RESUME HERE: P1 OPEN. Negative-energy branch loses passive equilibrium under generic positive gradient dissipation at arbitrarily small gamma in this resolved finite model; both random mobility and alternative EOS support ordinary energy-sign mechanism. Next: outstanding torus point-vortex Green-function comparator, evaluate four-vortex linearization at half-period checkerboard and compare the independently predicted L^-2 low frequencies with GP size scaling at fixed core scale. If geometric mechanism accounts for these two branches, retire this lane's vortex line as an arithmetic candidate while retaining physical results. Do not keep repeating dissipation scans or notify absent substantial discovery. Preserve prior notes.


## PCT15 — 2026-12-02 — ordinary torus hydrodynamics quantitatively accounts for slow branches

P1 OPEN. Manager P-M15 BOARD blob 565121609261572d8018e5bf9b829c254583e284; PCT14 previous blob e5416eddb6dfbd2eb8c8126c0211fd0a64ec3064. Root AGENTS, state/log heads, protocol and continuity checked; CI summary 21fd2d14d5f71552fbb38f58b807bd0f35f2f0f8 reports PASS for 1ce1822, not this run. Distinct independent RH-as-physics lane; no Cathedral gates touched. Prior results PCT13/PCT14 established two nearby slow compressible modes of opposite energy signatures and generic dissipation-induced growth. Hypothesis: ordinary neutral vortex motion predicts both frequencies and energy signs without any arithmetic input. If confirmed, retire this particular candidate. Literature context: standard torus Green-function vortex dynamics, https://doi.org/10.1007/s00332-025-10236-6 and https://arxiv.org/abs/2604.07373 ; not a novelty claim.

### Independent physical prediction
Let G on unit square torus solve -Delta G=2pi(delta-1), G~-log r. The half-period checkerboard r=(0,0),(1/2,0),(0,1/2),(1/2,1/2), circulation signs s=(+,-,-,+), is a stationary point of the pair interaction H=sum_(i<j) s_i s_j G(r_i-r_j), because gradients vanish at half-periods by inversion symmetry. With clockwise J=[[0,1],[-1,0]], linearized generator A=diag(s) tensor J times Hess H in GP dimensionless circulation 2pi. At physical square side L, multiply by |Gamma|/(2pi L²). This uses quantized circulation |Gamma|=2pi hbar/m, not a fitted scale.

Periodize the cylinder Green function -log|2sin(pi(x+iy))| in y (subtract constants for convergence and add quadratic correction giving Delta G=2pi off the source). Its second x derivative is the absolutely convergent series Re pi² sum_n csc²(pi(x+i(y+n))). Mixed derivatives vanish at the three half-periods by reflection; the trace is 2pi; diagonal half-period isotropy follows from square symmetry. Thus D²G(1/2,0)=diag(h,2pi-h), D²G(0,1/2)=diag(2pi-h,h), D²G(1/2,1/2)=pi I, where h=pi² sum_(n in Z) sech²(pi n). The series tail for N>=1 is bounded by 8pi² exp(-2pi(N+1))/(1-exp(-2pi)).

Use the four displacement characters 1, X=(-1)^i, Y=(-1)^j, XY on sites (i/2,j/2). In X and Y sectors Hess H blocks are diag(-a,a), diag(a,-a) respectively, a=2(h-pi). Multiplication by s swaps X and Y. Therefore the coordinate pair (X_x,Y_y) has negative definite quadratic energy and the pair (X_y,Y_x) positive definite energy, each with angular frequency a. Translation character has zero Hessian; XY couples only to translations, giving zero eigenvalues (possible shear, not oscillators). Thus the nonzero oscillatory spectrum is exactly two equal frequencies:

omega= (|Gamma|/(2pi L²)) * 2[pi² sum_n sech²(pi n)-pi].

Numerically a=13.75037163604. At L=32 the predicted GP frequency is .01342809730 with no fit. Uniform harmonic flow imposed by fixed torus winding adds a common velocity proportional to J sum_i s_i delta r_i; it maps XY to translation and cannot alter X/Y frequencies. In a local position chart with no crossing of the winding reference, the derivative of mean velocity is 2pi J sum_i s_i delta r_i (unit torus, quantized circulation). This correction was tested in the 8x8 linear model. The repeated frequency has opposite energy signs, so mere imaginary spectrum does not imply robust Hamiltonian stability against arbitrary perturbations, or passive dissipative stability (PCT14).

### Executed experiment
Four 8x8 series refinements N=1,3,5,8 with and without harmonic-flow derivative; h converged from 10.01650260885 to 10.01677847161. GP independently solved at L=24,32,40, fixed g=1 and mean density=1, thus fixed healing scale; stationary residual <3e-12, four unit windings net zero. Used reflection + half-translation invariant subblocks of PCT13 Galerkin basis: each mode is cos for even frequency and sin for odd (block 0), or the converse (block 1), with total frequency parity even. C flips both reflection parities and both individual translation parities; L1,L2 preserve each. Block 0 contains negative-energy mode, block 1 positive-energy mode. These are exact invariant subspaces of the stated discrete symmetry, not full-spectrum coverage. Low positive imaginary modes compared only after independently computing point prediction. All completed GP assertions succeeded (orthonormal basis, stationary residual, vortex topology, eigenvector residual). No time trajectory, continuum error bound or CI execution claimed.

Measured L² times slow angular frequency, negative / positive:
- L=24, N80 M18: 13.46316343 / 14.14345047; vortex-free acoustic omega=.2640327921.
- L=32, N96 M24: 13.54252437 / 14.01912492; flat omega=.1972935082.
- L=32 refinement M28: 13.56114870 / 13.98851879; agrees with prior full even block PCT13 values. Refinement shifts .14%/.22%.
- L=40, N120 M30: 13.58258569 / 13.96237496; flat omega=.1575633609. Deviations from independent prediction -1.22%/+1.54%, reduced from -2.09%/+2.86% at L24.
- Quintic EOS controls p=2 at matched bulk compressibility: L24 13.43882123 /14.16390130; L32 13.53514623 /14.01806681. Opposite energy signs persist. All 12 completed GP subblock eigensolves preserve signs; maximal stationary residual 2.952e-12. L48 high-cutoff attempt timed out and is NOT counted or used.

Random geometric controls: seed 20261202, six independently drawn rectangular aspect ratios uniform [.7,1.4], fixed area=1, same four half-period sites rescaled by sides. Rectangle Hessian from same cylinder series with x period lx, y images ly, trace 2pi/(lx ly); no adjustment to match frequencies. Ratios .9645554,.8117539,.7535076,1.2708938,.9580288,1.0202709 yield doubly repeated positive frequencies 13.7244772,12.9106523,12.2425892,12.6516418,13.7138312,13.7423591. Square 13.7503716. Thus geometry changes coefficient despite fixed area and circulation. This is a matched geometric null, not arbitrary random GP topology.

Physical prediction: vary square side at fixed circulation and core scale, and resolve two opposite-energy signed-displacement modes around 13.75037 hbar/(m L_physical²). The acoustic branch instead scales as sound speed/L. Vary aspect ratio independently at fixed area to shift the hydrodynamic coefficient; a calibrated bath distinguishes growth and decay as in PCT14. No primes, zeta amplitudes, half-line thresholds or target frequency inserted. Ordinary vortex geometry explains the measured slow scale and energy signs to a few percent; no proof of the GP point-core limit here. The remaining small splitting is compatible with finite core/compressibility or truncation; not evidence of arithmetic. Two frequencies do not establish any spectral statistics. Known hydrodynamic theory and numerical confirmation, not new fundamental physics. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped point-model result; RETIRED / SUPERSEDED as an arithmetic-spectrum candidate for this specific checkerboard family; general vortex and RH-as-physics hypotheses not excluded. No notification.

### Reproduction (local Python; code equivalent to executed GP/PV commands, with unused imports and preliminary repeated printing removed)
~~~python
import numpy as np
from scipy.linalg import eig
from scipy.fft import fft2, ifft2
J=np.array([[0,1],[-1,0]])
r=np.array([[0,0],[.5,0],[0,.5],[.5,.5]])
s=np.array([1,-1,-1,1])
def pv(N):
    h=np.pi**2*sum(1/np.cosh(np.pi*k)**2 for k in range(-N,N+1))
    H=np.zeros((8,8))
    for i in range(4):
        for j in range(i):
            d=abs(r[i]-r[j])
            D=np.diag([h,2*np.pi-h] if d[1]==0 else [2*np.pi-h,h] if d[0]==0 else [np.pi,np.pi])*s[i]*s[j]
            a,b=slice(2*i,2*i+2),slice(2*j,2*j+2)
            H[a,a]+=D;H[b,b]+=D;H[a,b]-=D;H[b,a]-=D
    A=np.kron(np.diag(s),J)@H
    U=np.kron(np.ones((4,1))@s[None,:],2*np.pi*J)
    print('PV',N,h,np.linalg.eigvals(A),np.linalg.eigvals(A+U))
def rectangles():
    rng=np.random.default_rng(20261202)
    for a in [1,*rng.uniform(.7,1.4,6)]:
        lx=np.sqrt(a);ly=1/lx;H=np.zeros((8,8))
        for i in range(4):
            for j in range(i):
                x,y=abs(r[i]-r[j])*[lx,ly]
                z=x+1j*(y+ly*np.arange(-16,17))
                h=(np.pi/lx)**2*np.sum(1/np.sin(np.pi*z/lx)**2).real
                D=s[i]*s[j]*np.diag([h,2*np.pi-h])
                u,v=slice(2*i,2*i+2),slice(2*j,2*j+2)
                H[u,u]+=D;H[v,v]+=D;H[u,v]-=D;H[v,u]-=D
        vals=np.linalg.eigvals(np.kron(np.diag(s),J)@H)
        print(a,[(round(z.real,7),round(z.imag,7)) for z in vals if abs(z)>1e-5])
def gp(n,M,L,g=1,power=1,branch=0):
    x=(np.arange(n)+.5)*L/n; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(n,L/n); K=k[:,None]**2+k[None,:]**2
    def proj(u):
        u=(u-u[::-1,:]+u[:,::-1]-u[::-1,::-1])/4
        u=(u-np.roll(u,n//2,axis=0))/2
        return (u+np.roll(u,n//2,axis=1))/2
    def norm(u):return u/np.sqrt(2*np.mean(u*u))
    sx,sy=np.sin(2*np.pi*X/L),np.sin(2*np.pi*Y/L);rr=np.hypot(sx,sy)
    u=norm(proj(sx/rr*np.tanh(np.sqrt(g)*L/(2*np.pi)*rr)))
    lap=lambda a:ifft2(K*fft2(a)).real/2
    for j in range(15001):
        v=u.T;d=u*u+v*v;f=lap(u)+g/power*(d**power-1)*u;mu=2*np.mean(u*f);res=f-mu*u
        err=np.sqrt(2*np.mean(res*res))
        if err<3e-12:break
        u=norm(proj(u-.7*ifft2(fft2(res)/(1+.7*K/2)).real))
    assert err<3e-12
    psi=u+1j*v;ph=np.angle(psi);ax=np.angle(np.exp(1j*(np.roll(ph,-1,0)-ph)));ay=np.angle(np.exp(1j*(np.roll(ph,-1,1)-ph)));w=np.rint((ax+np.roll(ay,-1,0)-np.roll(ax,-1,1)-ay)/(2*np.pi));assert np.sum(abs(w))==4 and np.sum(w)==0
    q=2*np.pi/L;freq=np.r_[0,np.repeat(np.arange(1,M+1),2)];odd=np.r_[0,np.tile([0,1],M)]
    F=np.column_stack([np.ones(n)]+[f(i*q*x)*np.sqrt(2) for i in range(1,M+1) for f in (np.cos,np.sin)])
    good=(odd==((freq%2)^branch))
    ii,jj=np.where(good[:,None]&good[None,:]&((freq[:,None]+freq[None,:])%2==0))
    B=(F[:,None,ii]*F[None,:,jj]).reshape(n*n,-1)/n;D=len(ii)
    d=u*u+v*v;local=(g/power*(d**power-1)-mu).ravel();diag=lambda a:B.T@(a.ravel()[:,None]*B)
    H=np.diag(q*q*(freq[ii]**2+freq[jj]**2)/2)
    L1=H+diag(local+2*g*(d**(power-1)).ravel()*u.ravel()**2)
    L2=H+diag(local+2*g*(d**(power-1)).ravel()*v.ravel()**2)
    C=diag(2*g*d**(power-1)*u*v);S=np.block([[L1,C],[C,L2]]);A=np.block([[C,L2],[-L1,-C]])
    assert np.max(abs(B.T@B-np.eye(D)))<1e-12
    vals,V=eig(A);inds=np.where(vals.imag>1e-6)[0];inds=inds[np.argsort(vals[inds].imag)][:2]
    for i in inds:assert np.linalg.norm(A@V[:,i]-vals[i]*V[:,i])<1e-8
    en=[np.vdot(V[:,i],S@V[:,i]).real for i in inds]
    print('GP',n,M,L,g,power,'mu',mu,'res',err,'iters',j,'D',D,'branch',branch,'vals',vals[inds],'scaled',vals[inds].imag*L**2,'energy',en,'flat',q*np.sqrt(g+q*q/4),'maxgrowth',max(vals.real),flush=True)
if __name__=='__main__':
    import sys
    if len(sys.argv)==1:
        for N in (1,3,5,8):pv(N)
        rectangles()
    else:
        gp(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]))
~~~
Run OPENBLAS_NUM_THREADS=1 python pct15.py; separately run each of (80 18 24 1 1), (96 24 32 1 1), (96 28 32 1 1), (120 30 40 1 1), (80 18 24 1 2), (96 24 32 1 2) with trailing branch 0 and 1.

Manager handoff / RESUME HERE: P1 OPEN. Retire simple neutral GP checkerboard slow-line arithmetic candidate: quantitative parameter-free classical comparator accounts for both modes and opposite energy signs, plus generic instability in PCT14. Preserve all results; no further vortex size sweeps absent a distinct physical discriminator. Move critical-threshold lane to a genuinely different candidate: derive the fluctuation spectrum and energy flux of a scale-invariant radial wave medium with independently specified local conservation, test the finite-band onset of dissipation against non-scale-invariant and random impedance controls. Coordinate with manager to avoid overlap with URT conformal cone or scattering lanes; focus on local energy transport and stability, not geometric zeta scattering. Do not insert a critical exponent or claim arithmetic specificity from a generic threshold. Independent audit of PCT15 pending.


## PCT16 — 2026-12-02 — radial conservative transport: material-dependent cutoff, not arithmetic threshold

P1 OPEN. Manager P-M16 BOARD blob 2445f8e96324b9986f550cc2f02538c27bae54c6 assigns local conserved radial flux, not moving-cone or cusp scattering. PCT15 prior blob 1fed0d417b5b7baa0cce5c39d8f1a4639cf7ad6a retired the neutral checkerboard. Root AGENTS, state/log heads, protocol and continuity checked; unrelated Cathedral gates untouched. No new CI run or laboratory claim. Hypothesis: a static scale-free radial wave medium may intrinsically select a logarithmic transport threshold. Test changing constitutive laws with fixed optical travel time, then positive local dissipation and fixed-endpoint random impedance.

### Independent derivation
Consider a scalar elastic-wave surrogate with positive density rho(r), stiffness rho c², radial area A proportional to r^(d-1), and local viscous rate gamma>=0. Its equation is A rho u_tt = partial_r(A rho c² u_r) - gamma A rho u_t. Physical energy integral is (1/2) integral A rho (u_t²+c²u_r²) dr; outward flux is -A rho c² u_t u_r. Define optical coordinate x=integral dr/c, with units of time, and q=A rho c (positive). Exact transformed equation q u_tt=(q u_x)_x-gamma q u_t. Local energy e=q(u_t²+u_x²)/2, F=-q u_t u_x obey partial_t e+partial_x F=-gamma q u_t². Thus passive damping always dissipates energy independent of the frequency cutoff. With v=sqrt(q)u, v_tt=v_xx-V v-gamma v_t, V=(sqrt(q))''/sqrt(q). The underlying Dirichlet operator is nonnegative by the original positive stiffness form, even when V is locally negative. No RH or spectral data used.

Take c=c0(r/r0)^a, rho=rho0(r/r0)^b and use dimensionless x and time in units r0/c0, r in units r0. For a=1, r=exp(x) and q/q0=exp((d+b)x). Then V=(d+b)²/4 and exact bulk dispersion omega²=k²+(d+b)²/4. Angular cutoff in physical units is |d+b|c0/(2r0), not a universal half. A lossless propagating traveling wave has u amplitude proportional to r^(-(d+b)/2) because flux is omega*k*|v|²/2. In particular the geometric half factor in one dimension at constant density is simply square-root impedance normalization. A matched material control b=-d removes BOTH amplitude exponent and cutoff without changing the log optical coordinate or positive energy. The fixed-end normal modes are sqrt((n*pi/L)²+V), asymptotically evenly spaced, NOT logarithmically spaced. For a finite classical canonical ensemble with fixed ends and mass-normalized modes, equipartition gives variance k_B T/omega_n²; no arithmetic weights. This is an analytic equilibrium prediction, not a simulated heat bath. With gamma>0 and real drive omega>0, the bulk spatial attenuation is Im sqrt(omega²+i gamma omega-V), positive for every omega. Frequency cutoff is distinct from dissipative onset and temporal stability.

For a!=1, r=[1+(1-a)x]^(1/(1-a)), q/q0=r^(d-1+b+a). V(x)=m(m-2(1-a))/(4[1+(1-a)x]²), m=d-1+b+a. For a<1 this tends to zero at large x, so no positive asymptotic uniform bulk cutoff; for a>1 optical distance to infinity is finite and boundary behavior matters. Thus changing the independent local material law changes the result without choosing any exponent to match zeta. Conventional exponential horn cutoff is a known analogue (https://ecs.syr.edu/faculty/zigunov/teaching/MAE600_Acoustics/Horns.html ; https://www.grc.com/acoustics/An-Introduction-to-Horn-Theory.pdf); not a novelty claim. Scalar model is not claimed to be full inhomogeneous vector elasticity or fluid acoustics.

### Executed local experiment
Finite-volume positive spring/mass chain in optical x: stiffness q_face/h, node mass q_node*h, last half-cell, prescribe complex amplitude 1 at x=0, terminate with passive dashpot q(L). Harmonic convention exp(-i omega t). Input mean power = omega*k0*Im(u1)/2; load power = omega² q(L)|uN|²/2; distributed loss = gamma omega² sum M|u|²/2. Left drive node excluded from dynamical system; no unaccounted input mass loss. Check exact discrete energy balance, not just amplitude. Normalize output by reference q0 omega²/2 (NOT incident power; ratio can exceed 1 with fixed displacement driving). Closed cavity separately fixes both endpoints, giving positive generalized eigenvalues.

Executed 372 driven solves (180 scale-free, 45 power-law, 120 randomized, 27 refinements), 33 closed-cavity eigensolves (12 scale-free at two meshes, 9 power-law, 12 random). All assertions succeeded in local Python NumPy/SciPy, command exit 0. Maximum relative mean-power balance residual 3.4996e-12. At L=16, h=.02, first closed-cavity frequencies for (d,b)=(1,0),(2,0),(3,0),(2,-2),(1,.6),(1,-.4) respectively .53717332,1.01911061,1.51285222,.19634941,.82375163,.35854339. Across six families first 12 eigenvalues at h=.02 agree with independent closed formula within 9.26e-5 relative. The lossless attenuation extracted from L=8 vs 16 (minus log power ratio /16) for d=1,b=0,omega=.2 is .458414 vs .458258 predicted; d=2,b=0,omega=.4 .916521 vs .916515; d=3,b=0,omega=.7 1.326675 vs 1.326650. Finite termination ripples above cutoff mean two-length slopes are not reliable estimates there. At d=1,b=0,omega=.4,gamma=.08, L16 normalized output 9.20311e-5, fraction lost .999294. At same omega with b=-2,d=2, lossless output .99999978, damping .08 output .28472476, fraction lost .718645. Hence log optical time alone supplies no threshold and loss is not uniquely tied to a band edge.

Power-law c controls at matched optical L=16 (physical radial spans differ): a=0,d=1/2/3 first closed frequencies .19634941/.18297302/.19634986; a=.7 first .20115680/.28871389/.39253561; a=1.03 first .68688781/1.22049525/1.74488460. Twelve smooth random log-impedance perturbations at d=1,a=1, amplitude .8, seeds 0..11, same endpoint q as baseline and same c, first closed frequency ranges .38567004 to .53428256; all below the clean first frequency, some below clean bulk cutoff .5. At omega=.7, gamma=0 normalized load power ranges .00085616 to 6.68543032 (driving source supplies more power at resonance). Fixed endpoint contrast does not fix spectral behavior. Refinements h=.04,.02,.01 for three materials and three frequencies with damping all met .003 final fractional output change criterion. This is finite-resolution evidence, not a stochastic asymptotic theorem or a measured physical spectrum.

Physical discriminator: vary density gradient independently of measured radial wave speed c proportional r. With b=-d, the lossless impedance-matched scalar radial medium has no cutoff; with b=0, angular cutoff changes with dimension. For a local resistive medium measure attenuation even well above the cutoff. This falsifies the proposed universal log-coordinate-only critical threshold within the stated constitutive class by an exact positive-energy counterexample; it does not exclude other microscopic constraints that might select a particular constitutive law. No arithmetic-specific physics, prime statistics or new fundamental law established. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and simulation; retire the bare radial cutoff as arithmetic candidate. No notification.

### Reproduction (executed code, local Python)
~~~python
import numpy as np
from scipy.linalg import solve_banded,eigh_tridiagonal
def logq(x,d=1,b=0,a=1,dis=0,seed=0):
    lr=x if a==1 else np.log1p((1-a)*x)/(1-a)
    v=(d-1+b+a)*lr
    if dis:
        rng=np.random.default_rng(seed)
        for k in range(1,9):
            v+=dis*rng.normal()*np.sin(k*np.pi*x/16)/np.sqrt(8)
    return v
def mesh(L,h,pars):
    n=round(L/h);h=L/n;x=np.linspace(0,L,n+1)
    q=np.exp(logq(x,**pars));k=np.exp(logq(x[:-1]+h/2,**pars))/h
    m=q[1:]*h;m[-1]*=.5
    return q,k,m
def drive(L,h,w,gamma,pars):
    q,k,m=mesh(L,h,pars);n=len(m)
    diag=np.r_[k[:-1]+k[1:],k[-1]]/m-w*w-1j*gamma*w
    diag[-1]-=1j*w*q[-1]/m[-1]
    off=-k[1:]/np.sqrt(m[:-1]*m[1:])
    ab=np.zeros((3,n),complex);ab[1]=diag;ab[0,1:]=off;ab[2,:-1]=off
    rhs=np.zeros(n,complex);rhs[0]=k[0]/np.sqrt(m[0])
    z=solve_banded((1,1),ab,rhs);u=z/np.sqrt(m)
    pin=.5*w*k[0]*u[0].imag
    pout=.5*w*w*q[-1]*abs(u[-1])**2
    loss=.5*gamma*w*w*np.vdot(z,z).real
    err=abs(pin-pout-loss)/max(pin,pout+loss,1e-280)
    assert err<1e-7 and pin>0 and pout>0
    return pout/(.5*w*w*q[0]),loss/pin,err
def spectrum(L,h,pars,nm=12):
    q,k,m=mesh(L,h,pars);m=m[:-1]
    diag=(k[:-1]+k[1:])/m;off=-k[1:-1]/np.sqrt(m[:-1]*m[1:])
    e=eigh_tridiagonal(diag,off,select='i',select_range=(0,nm-1),eigvals_only=True)
    assert min(e)>0
    return np.sqrt(e)
if __name__=='__main__':
    err=[];n=0
    for d,b in [(1,0),(2,0),(3,0),(2,-2),(1,.6),(1,-.4)]:
        p=dict(d=d,b=b);g=abs(d+b)/2
        for h in [.04,.02]:
            s=spectrum(16,h,p);exact=np.sqrt(g*g+(np.arange(1,13)*np.pi/16)**2)
            rel=max(abs(s/exact-1));assert rel<.002
            print('spec',d,b,h,'first',s[0],'rel',rel,'highspacing',s[-1]-s[-2])
        for w in [.2,.4,.7,1.1,1.8]:
            for gamma in [0,.08]:
                vals=[drive(L,.02,w,gamma,p) for L in (8,12,16)];n+=len(vals);err.extend(v[2] for v in vals)
                slope=-np.log(vals[-1][0]/vals[0][0])/16
                pred=np.sqrt(complex(w*w-g*g,gamma*w)).imag
                print('flux',d,b,w,gamma,'out',*(round(v[0],10) for v in vals),'slope',round(slope,6),'pred',round(pred,6),'loss',round(vals[-1][1],6))
    for d in [1,2,3]:
        for a in [0,.7,1.03]:
            p=dict(d=d,a=a)
            s=spectrum(16,.02,p)
            vs=[drive(16,.02,w,0,p) for w in [.2,.4,.7,1.1,1.8]];n+=len(vs);err.extend(v[2] for v in vs)
            print('power',d,a,'first',s[0],'out',*[round(v[0],8) for v in vs])
    for seed in range(12):
        p=dict(d=1,dis=.8,seed=seed)
        s=spectrum(16,.02,p)
        vs=[drive(16,.02,w,gamma,p) for gamma in [0,.08] for w in [.2,.4,.7,1.1,1.8]];n+=len(vs);err.extend(v[2] for v in vs)
        print('random',seed,'first',s[0],'out',*[round(v[0],8) for v in vs])
    for p in [dict(d=1),dict(d=3),dict(d=1,dis=.8,seed=3)]:
        for w in [.4,.7,1.8]:
            vs=[drive(16,h,w,.08,p) for h in [.04,.02,.01]];n+=len(vs);err.extend(v[2] for v in vs)
            print('refine',p,w,'out',*[v[0] for v in vs]);assert abs(vs[-1][0]/vs[-2][0]-1)<.003
    print('drive count',n,'max relative energy balance error',max(err))
~~~
Run OPENBLAS_NUM_THREADS=1 python pct16.py. Note printed rounded zeros are small positive outputs, not exact zero.

Manager handoff / RESUME HERE: P1 OPEN. Distinguish amplitude normalization, geometric propagation cutoff, and passive loss: neither log travel time nor positivity selects one dimensionless threshold. Retire fixed constitutive radial family as direct arithmetic generator. Next distinct physical question: can local reciprocal constitutive dynamics autonomously select an impedance profile? Derive a bounded-below strain/material field plus wave action with actual energy exchange, check equilibrium and stability against generic power-law and random controls, rather than imposing exponential coefficients or a golden target. Coordinate with U13 mobile junction and LOG_TIME clock lanes; focus on static material feedback and local dissipation, no duplication of moving boundaries. Independent audit pending.


## PCT17 — 2026-12-02 — reciprocal material-wave dynamics: null travelling source and nonuniversal instability

P1 OPEN. Manager P-M17 BOARD blob eb517b145b73c80b2300e113dc270b75429112ae assigns reciprocal material feedback, no moving junction. PCT16 prior commit 20d5fd612a5d4d50fbd728dee4815816d7beacb2 retired imposed impedance gradients. Root AGENTS, state/log heads, protocol and continuity inspected; separate RH mission supersedes Cathedral queue; no protected or unrelated files changed. Hypothesis: a positive-energy reciprocal material field driven by waves might autonomously develop impedance gradients and a universal critical threshold. No arithmetic input.

### Independent dynamics and exact discriminator

Use periodic 1D scalar medium (also local optical-coordinate surrogate, not full radial elasticity). In units where carrier wave speed is one, Lagrangian density is q(s)(u_t^2-u_x^2)/2 + (s_t^2-v^2 s_x^2)/2 - V(s), q>0, V=mu^2 s^2/2+s^4/4, mu>0, v>0. Physical dimensionalization: take length L0, time L0/c, positive reference energy density and field scales; v is material/carrier speed ratio, mu is physical restoring angular frequency times L0/c, and g is dimensionless strain sensitivity. q=exp(g s) or positive polynomial 1+g s+(g s)^2. The latter never falls below 3/4. These are phenomenological local constitutive hypotheses, not derived microscopic materials. Equal changes of inertial and elastic coefficients keep carrier speed fixed.

Canonical p=q u_t,w=s_t. Equations u_t=p/q, p_t=(q u_x)_x, s_t=w, w_t=v^2 s_xx - V'(s)+q'(s)(u_t^2-u_x^2)/2. Total E=integral [p^2/(2q)+q u_x^2/2+w^2/2+v^2 s_x^2/2+V] is nonnegative and conserved; separate wave and material energies exchange at opposite rates integral q'(s) w (u_t^2-u_x^2)/2. Translation invariance conserves P=-integral(p u_x+w s_x). For passive material damping -gamma w, E_dot=-gamma integral w^2, no fixed energy threshold. Static periodic equilibrium with no winding or imposed strain has q u_x=constant, hence u_x=0; multiply static strain equation by s and integrate to get integral(v^2 s_x^2+mu^2 s^2+s^4)=0, so s=0 uniquely.

For ANY smooth right-moving pulse u=f(x-t), s=0 is an exact solution for either constitutive law, arbitrary amplitude and shape. The material source vanishes pointwise because u_t^2=u_x^2. Thus local reciprocity by itself cannot force a logarithmic impedance ramp. Stronger nonlinear result: conserved E-P=integral [q(u_t+u_x)^2/2+(s_t+s_x)^2/2+(v^2-1)s_x^2/2+V]. For v>=1 and mu>0 this bounds integral s^2 by 2(E-P)/mu^2 for all smooth solutions. Exact chiral wave has E-P=0 and cannot generate strain from zero, and small perturbations cannot grow to finite material RMS at fixed mu. This does NOT claim full norm stability of u or regularity; v>1 means faster than carrier, not necessarily superluminal (carrier need not be light). For v<1 this moving-frame energy is indefinite, so exchange instability is possible despite positive lab energy.

Test background u=A sin(x-t), s=0. In comoving y=x-t let U,S be perturbations. With C=g A cos y, linear equations U_tt-2U_ty=C S_t, S_tt-2S_ty+(1-v^2)S_yy+mu^2 S=-C U_t, derivatives now at fixed y. Passive damping adds -gamma(S_t-S_y) to the latter. Fourier truncation N modes each side gives first-order matrix in U,S,U_t,S_t. No critical exponent inserted. Dispersion at g=0 is conventional wave plus massive elastic branches. A contrasting falsifiable small-amplitude standing-wave prediction: u=A cos x cos t produces time-averaged source g A^2 cos(2x)/4; static mean strain at leading order is g A^2 cos(2x)/[4(4v^2+mu^2)], rather than a selected ramp. This is a perturbative prediction for a maintained small-amplitude standing wave; oscillatory strain and backreaction remain, not a full equilibrium or a simulated measurement.

### Executed controls and measurements

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 84 Fourier configurations (7 speed ratios, 3 restoring frequencies, 4 coupling-amplitudes), 20 refinement solves (N=8,12,18,28,40), 15 damping solves, and 18 full nonlinear pseudospectral trajectories including 12 random initial perturbation controls. No zeta frequencies/prime labels. At v=.25, mu=.15, gA=.4, growth .119746448433; changing mu to .4 eliminates resolved growth at same gA, increasing gA to 1 gives .437345201. At v=.5, mu=.15, gA=1 growth .083806765, while at v=.75, mu=.4, gA=1 growth .128913345. At v=.9, mu=.4, gA=1 growth .057919571793 stable to all five truncations within 2e-15. At v>=1 no resolved growth above roundoff in the 36 sampled conservative settings; at g=0 all 21 cases neutral. These are finite periodic perturbations, not exhaustive Bloch or continuum stability results for v<1. With passive lab-frame material damping gamma=0,.01,.1,.4,1, growth at v=.25,mu=.15,A=.4 is .11974645,.11697412,.10199190,.09151142,.08293470; at v=.9,mu=.4,A=1 it is .05791957,.05280516,.00875383,0,0 (resolved). Damping threshold is therefore not universal even in this family. No nonlinear damped trajectory asserted.

Nonlinear DOP853 integration of the canonical field equations at v=.25,mu=.15,A=.4,g=1 using a real eigenmode seed of strain RMS 1e-6, N=49,65,97, t=35: exponential law fitted growth .11974762416, polynomial law .11974751196; final RMS amplification 66.28715 / 66.28608. Material energy gain .85915e-9 matches carrier loss in absolute normalized energy units (initial E about .08); finest exponential drift 4.61e-11 relative, finest polynomial 5.68e-11. Across all 18 trajectories maximum relative E and P drift below 7.40e-10. Note momentum is not an exact invariant of aliased finite pseudospectral dynamics; the measured drift is reported, not assumed. At random strain seeds 0..2, t=55, v=.25,g=1, RMS amplification 133.113,78.056,61.494; uncoupled same v controls .639,.542,.404; equal-speed coupled controls .887,.568,.366 and equal-speed uncoupled .908,.488,.374. Fitted random unstable growth .1152-.1185, limited by mixed modes. Seed amplitudes small, so linear exchange corroborated, no nonlinear saturation or selected stationary profile claimed. Absolute exchange is small by design and finest energy drift is smaller than exchange.

Conclusion: exact null-source and conserved moving-energy bound exclude mandatory self-induced impedance growth for chiral waves in this reciprocal class; counterpropagating interference can source material strain but its strength and stability depend on independent material parameters. The numerical instability is conventional coupled-wave energy transfer, not an arithmetic signature. No new fundamental law, RH proof or general no-go. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact statements and simulations. No user notification.

### Reproduction (executed local Python; damping block was separate script)

~~~python
import numpy as np
from scipy.linalg import eigvals,eig
from scipy.integrate import solve_ivp
def growth(N,v,mu,gak,k=1,shift=0):
    n=np.arange(-N,N+1)+shift; D=1j*np.diag(n); I=np.eye(len(n)); Z=np.zeros_like(I)
    C=gak/2*(np.eye(len(n),k=k)+np.eye(len(n),k=-k))
    M=np.block([[Z,Z,I,Z],[Z,Z,Z,I],[Z,Z,2*D,C],[Z,-((1-v*v)*D@D+mu*mu*I),-C,2*D]])
    ev=eigvals(M); return max(ev.real),ev
def nonlinear(v,mu,A,g=1,law='exp',N=65,seed=None,eps=1e-6,tmax=35):
    n=np.fft.fftfreq(N,1/N); x=2*np.pi*np.arange(N)/N
    def D(x):return np.fft.ifft(1j*n*np.fft.fft(x)).real
    def coeff(s):
        if law=='exp':
            q=np.exp(g*s);return q,g*q
        return 1+g*s+(g*s)**2,g+2*g*g*s
    def rhs(t,z):
        u,p,s,w=z.reshape(4,N);q,dq=coeff(s);ux=D(u);ut=p/q
        return np.r_[ut,D(q*ux),w,v*v*D(D(s))-mu*mu*s-s**3+.5*dq*(ut**2-ux**2)]
    if seed is None:
        K=12; j=np.arange(-K,K+1); B=1j*np.diag(j); I=np.eye(len(j)); Z=np.zeros_like(I); C=g*A/2*(np.eye(len(j),k=1)+np.eye(len(j),k=-1))
        M=np.block([[Z,Z,I,Z],[Z,Z,Z,I],[Z,Z,2*B,C],[Z,-((1-v*v)*B@B+mu*mu*I),-C,2*B]])
        ev,vec=eig(M); idx=ev.real.argmax(); lam=ev[idx]; f=(vec[:,idx].reshape(4,-1)@np.exp(1j*np.outer(j,x))).real
        f*=eps/np.sqrt(np.mean(f[1]**2));du,ds,ut,st=f
        u=A*np.sin(x)+du;s=ds;p=coeff(s)[0]*(-A*np.cos(x)+ut-D(du));w=st-D(ds)
    else:
        rng=np.random.default_rng(seed);s=sum(rng.normal()*np.cos(i*x+rng.uniform(0,2*np.pi)) for i in range(1,5));s*=eps/np.sqrt(np.mean(s*s));u=A*np.sin(x);p=coeff(s)[0]*(-A*np.cos(x));w=np.zeros(N);lam=complex('nan')
    t=np.linspace(0,tmax,141); sol=solve_ivp(rhs,(0,tmax),np.r_[u,p,s,w],t_eval=t,method='DOP853',rtol=2e-10,atol=2e-12);assert sol.success
    energies=[]; amps=[]
    for z in sol.y.T:
        u,p,s,w=z.reshape(4,N);q,dq=coeff(s);ux=D(u);sx=D(s)
        ew=np.mean(.5*(p*p/q+q*ux*ux));es=np.mean(.5*(w*w+v*v*sx*sx+mu*mu*s*s)+.25*s**4);mom=-np.mean(p*ux+w*sx)
        energies.append((ew,es,mom));amps.append(np.sqrt(np.mean(s*s)))
    en=np.array(energies);total=en[:,:2].sum(1);err=np.max(abs(total-total[0]))/total[0];pe=np.max(abs(en[:,2]-en[0,2]))/total[0];fit=np.polyfit(t[t>tmax/3],np.log(np.array(amps)[t>tmax/3]),1)[0]
    assert err<1e-6 and pe<1e-6
    return lam,fit,err,pe,amps[-1]/amps[0],en[-1,1]-en[0,1],en[-1,0]-en[0,0]
if __name__=='__main__':
    for v in [.25,.5,.75,.9,1,1.25,1.5]:
        for mu in [.15,.4,1.1]:
            for a in [0,.1,.4,1]:
                r,_=growth(18,v,mu,a); print(v,mu,a,round(r,9))
    for v,mu,a in [(0.5,.4,.4),(.75,.15,.4),(.9,.4,1),(1.25,.4,1)]:
        print(v,mu,a,[growth(N,v,mu,a)[0] for N in [8,12,18,28,40]])
    for law in ['exp','poly']:
        for N in [49,65,97]:
            print(law,N,nonlinear(.25,.15,.4,law=law,N=N))
    for v,g in [(.25,1),(.25,0),(1,1),(1,0)]:
        for seed in [0,1,2]:print('random',v,g,seed,nonlinear(v,.15,.4,g=g,seed=seed,N=65,tmax=55))
    for v,mu,A in [(.25,.15,.4),(.9,.4,1),(1,.15,.4)]:
        N=18;n=np.arange(-N,N+1);D=1j*np.diag(n);I=np.eye(len(n));Z=np.zeros_like(I);C=A/2*(np.eye(len(n),k=1)+np.eye(len(n),k=-1))
        for gamma in [0,.01,.1,.4,1]:
            M=np.block([[Z,Z,I,Z],[Z,Z,Z,I],[Z,Z,2*D,C],[Z,-((1-v*v)*D@D+mu*mu*I)+gamma*D,-C,2*D-gamma*I]])
            print(v,mu,A,gamma,max(eigvals(M).real))
~~~

Manager handoff / RESUME HERE: P1 OPEN. Retire mandatory chiral strain/ramp generation and universal damping threshold in this local constitutive class. Next physical candidate: independent two-dimensional radial geometry with conserved material mass and reciprocal standing-wave pressure (not a fitted impedance or moving junction); test whether finite-radius material redistribution has any equilibrium scaling beyond ordinary elastic susceptibility. Alternative if manager directs: independently generated thermal material fluctuations, compare canonical equilibrium energy transport to random constitutive null. Do not treat the above instability as evidence for RH. Independent audit pending.


## PCT18 — 2026-12-02 — mass-conserving radial wave pressure and susceptibility

P1 OPEN. Manager P-M18 BOARD blob e201b242f3872ab4eba4e0a10494e64860e64f37 assigns radial standing-wave material redistribution. Prior PCT17 commit a54a50879a6b5a2876962128c516bf1e9dc99988 excludes mandatory chiral strain in its reciprocal class. PCT16 retired imposed radial impedance gradients. Read root AGENTS, continuity and research protocol, state/log heads and relevant lane/board. Separate independent physics-first mission, no Cathedral operator or old proof reconstruction. Hypothesis: closed mass redistribution under an independently generated standing wave might produce a selected logarithmic profile or threshold without imposing one.

### Independently specified physical model and falsifiable prediction

A disk of radius R contains a positive mobile areal density rho_phys with fixed total mass pi R^2 rho0. A scalar transverse membrane displacement has positive uniform tension T, and carrier speed c0=sqrt(T/rho0). This is a phenomenological membrane with independently mobile inertial loading, not a compressible-fluid microscopic derivation. Its fast-wave Lagrangian is integral (rho_phys u_t^2-T|grad u|^2)/2 dA. At fixed density the radial modes solve -(x U')'=Omega^2 x rho U with x=r/R, rho=rho_phys/rho0, regular center and U(1)=0. Normalize integral U^2 rho dnu=1, dnu=2x dx. Physical frequency omega=(c0/R) Omega.

Assume slow material motion, fixed action J=E_wave/omega of a single simple radial mode, no mode transitions. The adiabatically averaged energy divided by pi R^2 K is
 F[rho]= integral [b(x)(rho-1)^2+kappa rho_x^2]/2 dnu + j Omega[rho],
 j=J c0/(pi K R^3), kappa=G/(K R^2).
K is a positive areal bulk energy scale, G a positive gradient energy coefficient with units K*length^2, b a positive dimensionless stiffness. This is an independently specified positive energy; no prime or zeta input. Fixed wave action is an adiabatic approximation (not exact full wave-fluid conservation). At fixed mass and J the conservative material dynamics generated by this energy plus a positive material kinetic term conserves total averaged energy. For diffusive passive relaxation rho_tau=(1/x) d_x(x d_x mu), mu=delta F/delta rho per dnu, no material flux at either boundary, natural rho_x=0 when kappa>0, mass is constant and F_tau=-integral |mu_x|^2 dnu <=0, provided rho remains positive. This is a local constant-mobility phenomenological model; no positivity theorem or global convergence claimed.

Differentiate the generalized eigenproblem at fixed normalized U: delta Omega=-(Omega/2) integral U^2 delta rho dnu. Thus
 mu=b(x)(rho-1)-kappa (x rho_x)'/x-j Omega U^2/2.
The wave force points toward high mode intensity because more inertia decreases fixed-action energy. No-wave equilibrium is uniquely uniform by positive quadratic energy. Independent uniform-pressure control adds a constant times integral rho dnu and hence does not change the equilibrium. For b=1, kappa=0 and interior density, exact equilibrium rho=1+j Omega/2 (U^2-integral U^2 dnu). With a density lower obstacle, the equivalent condition is rho=max(rho_min, C+j Omega U^2/2), C selected by mass. The ground U may be chosen strictly positive on the interior, and x U'=-Omega^2 integral_0^x t rho(t) U(t) dt<0 for x>0. For bounded positive density, U is regular with U'(0)=0. Hence this ground-mode pressure selects a finite center-loaded smooth interior shape (possibly clipped near boundary), not a nonzero logarithmic density gradient throughout the disk. This argument does not rule out a log-like intermediate region in other constitutive models or geometries.

At j=0 the Hessian of the material energy on the fixed-mass tangent is positive definite. In each finite discretization a smooth simple mode therefore gives a unique nearby locally stable stationary branch for sufficiently small j by the implicit function theorem; no nonzero onset threshold is required for nonuniform forcing. More precisely, with B the positive material Hessian, w cell masses, g=gradient Omega at uniform density,
 rho-1=j[-B^(-1)g+B^(-1)w (w^T B^(-1)g)/(w^T B^(-1)w)]+O(j^2).
For uniform continuum bulk, kappa=0, ground Omega0=a=first positive zero of J0, U0=J0(a x)/|J1(a)| (Bessel functions, not zeta), so the first-order density response is j*a/2*(U0^2-1). Falsifiable physical prediction: at independently fixed J,K,c0, for negligible gradient penalty and small loading, doubling radius reduces fractional RMS redistribution eightfold, while unloaded frequency halves. At non-negligible gradient penalty kappa itself changes with R, so this scaling must be corrected using measured G. Uniform pressure gives zero response and higher radial modes produce other spatial shapes. The coefficient depends on constitutive response and geometry, not a universal half-threshold.

### Executed experiment

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Cell-centered finite-volume radial wave eigenproblem, radial gradient penalty with natural material boundary, fixed mass and density floor .05. 49 constrained equilibrium solves (including repetitions at refinement), three independent Bessel convergence checks, three uniform-pressure tangent positivity controls and five additional equilibrium/relaxation comparisons from seeded nonuniform density. No fitted arithmetic target. At N=96 unloaded frequency 2.40478442486, relative Bessel error 1.71043e-5; discrete susceptibility relative to Bessel 2.85486e-5. At N=48 and kappa=0, j=.001, observed RMS .0012583194 and relative linear-response error .0015479; kappa=.02 gives .0009727372 and .0011700, kappa=.2 gives .0003199451 and .0003811. At j=.08 these RMS values are .09074534, .07160377, .02486148; changing the bulk power-law gives .07687420 (kappa=.02); four random bulk profiles yield .06339686 to .07320708. Zero-action solutions uniform to numerical tolerance. At j=.08, kappa=.02, N=24,48,96 RMS .07163149,.07160377,.07159686, frequency 2.31756922,2.31809798,2.31823012. Second and third radial modes at j=.08 give different RMS .11323843 and .14594150. Best weighted log-density fit has relative shape residual .263 to .405 for nonzero ground/excited cases (minimum ground .25969808 in power control; overall min .25969808). Log fit is a diagnostic, not an imposed constitutive profile. Maximum free-cell stationarity residual .0002393785; every tested density remained above floor. Numerical minimization establishes stationary candidates, not global minima at arbitrary action.

Five local mass-conserving gradient-flow simulations (N=24, BDF, time interval 0..2, 101 samples) converge to same stationary densities from random perturbations, maximum weighted RMS difference 8.635e-8, maximum mass error 1.444e-15, largest apparent upward energy step 7.328e-15 (roundoff). At j=.08 uniform material, kappa=0,.02,.2, normalized energy drops .00369268145,.00278802335,.00091986922; random material .00286295238; no-wave control .00013574795 from initial nonuniformity. These are passive material relaxation dynamics at fixed adiabatic action, not actual fast-wave time-domain verification or proof of action conservation through mode crossing.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped response derivation and finite executed certificate. A self-induced density profile exists, but conventional wave pressure and material susceptibility explain it; no independent arithmetic spectrum, log profile or universal critical energy appears. No literature novelty claim, no RH proof, no substantial fundamental discovery. No user notification.

### Reproduction (local executed Python)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, solve, null_space
from scipy.optimize import minimize
from scipy.special import jn_zeros, j0, j1

def model(n,kappa,mode=0,material='uniform',seed=0):
    h=1/n; x=(np.arange(n)+.5)*h; w=2*x*h
    face=2*np.arange(1,n)*h/h
    off=-face; d=np.r_[face,0]+np.r_[0,face]; d[-1]+=4/h
    G=np.diag(np.r_[face,0]+np.r_[0,face])+np.diag(off,1)+np.diag(off,-1)
    if material=='uniform': bulk=np.ones(n)
    elif material=='power': bulk=.5+1.5*x*x
    else:
        rng=np.random.default_rng(seed); bulk=np.exp(.4*sum(rng.normal()*np.cos(i*np.pi*x)/i for i in range(1,5)))
    B=np.diag(w*bulk)+kappa*G
    def wave(rho):
        m=w*rho; lam,z=eigh_tridiagonal(d/m,off/np.sqrt(m[:-1]*m[1:]),select='i',select_range=(mode,mode))
        omega=np.sqrt(lam[0]); u=z[:,0]/np.sqrt(m)
        return omega,-.5*omega*w*u*u,u
    def energy(rho,j):
        v=rho-1; omega,g,_=wave(rho)
        return .5*v@B@v+j*omega, B@v+j*g
    g0=wave(np.ones(n))[1]; b=solve(B,w,assume_a='pos'); a=solve(B,g0,assume_a='pos'); resp=-a+b*(w@a)/(w@b)
    return x,w,B,wave,energy,resp

def run(n,kappa,j,mode=0,material='uniform',seed=0):
    x,w,B,wave,energy,resp=model(n,kappa,mode,material,seed)
    s=max(j,.001)
    def fun(z):
        r=1+s*z; f,g=energy(r,j); f0=j*wave(np.ones(n))[0]
        return (f-f0)/s**2,g/s
    sol=minimize(fun,np.zeros(n),jac=True,method='SLSQP',bounds=[(-.95/s,None)]*n,constraints=[{'type':'eq','fun':lambda z:w@z,'jac':lambda z:w}],options={'ftol':1e-13,'maxiter':500})
    assert sol.success,sol.message
    rho=1+s*sol.x; f,g=energy(rho,j); om,_,u=wave(rho)
    rms=np.sqrt(w@((rho-1)**2)); e0=j*wave(np.ones(n))[0]; pred=j*resp
    err=np.sqrt(w@((rho-1-pred)**2))/max(np.sqrt(w@(pred**2)),1e-30)
    free=rho>.050001; station=np.max(abs((g/w)[free]-np.mean((g/w)[free])))
    assert abs(w@rho-1)<1e-10 and f<=e0+1e-10 and station<.001,(station,n,kappa,j)
    assert np.all((g/w)[~free]>=np.mean((g/w)[free])-.001)
    l=np.log(x); l-=w@l; logfit=(w@(l*(rho-1)))/ (w@(l*l)); logerr=np.sqrt(w@((rho-1-logfit*l)**2))/max(rms,1e-30)
    return rms,om,err,logerr,station,rho.min(),rho.max(),rho,x,w,energy

if __name__=='__main__':
    count=0; mx=0
    for n in [24,48,96]:
        x,w,B,wave,energy,resp=model(n,0)
        om,_,_=wave(np.ones(n)); exact=jn_zeros(0,1)[0]; u=j0(exact*x)/abs(j1(exact)); pred=.5*exact*(u*u-w@(u*u)); err=np.sqrt(w@((resp-pred)**2))/np.sqrt(w@(pred*pred))
        print('Bessel',n,om,'freq error',abs(om/exact-1),'response error',err);assert err<.01
    for kap in [0,.002,.02,.2]:
        for j in [0,.001,.005,.02,.08,.25]:
            a=run(48,kap,j); count+=1; mx=max(mx,a[4]);print('main',kap,j,*a[:7]);
            if j==0:assert a[0]<1e-9
            if j==.001:assert a[2]<.02
    for n in [24,48,96]:
        for j in [.005,.08,.25]:
            a=run(n,.02,j);count+=1;mx=max(mx,a[4]);print('refine',n,j,*a[:7])
    for mat in ['power','random']:
        for seed in range(4 if mat=='random' else 1):
            for j in [.005,.08]:
                a=run(48,.02,j,material=mat,seed=seed);count+=1;mx=max(mx,a[4]);print('control',mat,seed,j,*a[:7])
    for mode in [1,2]:
        for j in [.001,.02,.08]:
            a=run(48,.02,j,mode=mode);count+=1;mx=max(mx,a[4]);print('excited',mode,j,*a[:7])
    for mat in ['uniform','power','random']:
        x,w,B,*_=model(48,.02,material=mat); Q=null_space(w[None,:]); assert np.linalg.norm(Q.T@w)<1e-12 and np.linalg.eigvalsh(Q.T@B@Q).min()>0
    print('total',count,'maximum KKT residual',mx)
    from scipy.integrate import solve_ivp
    for kappa,j,mat in [(0,.08,'uniform'),(.02,.08,'uniform'),(.2,.08,'uniform'),(.02,.08,'random'),(.02,0,'uniform')]:
        n=24; x,w,B,wave,energy,resp=model(n,kappa,material=mat); a=run(n,kappa,j,material=mat); target=a[7]
        face=2*np.arange(1,n); G=np.diag(np.r_[face,0]+np.r_[0,face])-np.diag(face,1)-np.diag(face,-1)
        def rhs(t,rho):return -(G@(energy(rho,j)[1]/w))/w
        rng=np.random.default_rng(33); v=.03*sum(rng.normal()*np.cos(i*np.pi*x)/i for i in range(1,5));v-=w@v
        sol=solve_ivp(rhs,(0,2),1+v,method='BDF',t_eval=np.linspace(0,2,101),rtol=2e-9,atol=2e-11);assert sol.success
        vals=np.array([energy(r,j)[0] for r in sol.y.T]); mass=np.max(abs(w@sol.y-1)); dist=np.sqrt(w@((sol.y[:,-1]-target)**2)); inc=max(np.diff(vals));
        assert mass<1e-10 and inc<1e-9 and dist<1e-5 and sol.y.min()>.05
        print('relax',kappa,j,mat,'E drop',vals[0]-vals[-1],'mass error',mass,'max step energy change',inc,'distance',dist)
~~~

Save as pct18.py; run OPENBLAS_NUM_THREADS=1 python pct18.py. Independent audit pending. No protected files or other specialist notes edited.

Manager handoff / RESUME HERE: P1 OPEN. Radial fixed-action material redistribution produces ordinary susceptibility, not an autonomously selected logarithmic density. Next distinct physical experiment: investigate whether coupled radial/angular mode occupations at fixed total action and independently conserved angular momentum can break radial symmetry and select a geometry; compare single-mode, zero-angular-momentum and generic elastic controls. Avoid claiming angular momentum quantization implies prime selection. If manager assigns a different lane-local experiment, follow that. Preserve all previous evidence.


## PCT19 — 2026-12-02 — spontaneous angular deformation with conserved wave action and angular momentum

P1 OPEN. P-M19 BOARD blob 8cca8650e457d0d9f615a705825dbad258a11c85 assigns coupled radial/angular occupations; PCT18 main blob 01dae0ee16386769fc19183df90b450b8c7ce054 establishes radial susceptibility. Root AGENTS, state/log heads, research and continuity protocols read. Prior PCT16–18: prescribed logarithmic travel time does not fix impedance cutoff; reciprocal travelling waves need not strain the material; single radial standing-wave loading gives ordinary susceptibility. Hypothesis here: independent angular symmetry breaking and exact action/angular-momentum conservation might select a universal threshold or stable geometry without arithmetic inputs. Separate physics-first mission, no Cathedral or proof-reconstruction tasks.

### Physical model and exact results within the reduced model

Circular membrane, uniform reference areal density and tension, clamped at radius R, uniform foundation restoring frequency b*c0/R where c0 is unloaded membrane speed. Time unit R/c0, energy unit E0 (e.g. pi R^2 K for independent material stiffness K), action unit E0 R/c0. All following variables dimensionless. Keep three real unloaded wave basis functions, radial ground U0=J0(a0 r)/abs(J1(a0)), first angular doublet Ux=R1 cos(theta), Uy=R1 sin(theta), R1=sqrt(2) J1(a1 r)/abs(J2(a1)), a0,a1 first positive zeros of J0,J1, r physical radius/R. Orthonormal under normalized disk area dnu. Frequencies o0,o1=sqrt(b^2+a_m^2); d=o1-o0>0. The radial density degree is frozen here, distinct from PCT18. Mass-conserving material density load is 1+F1(r)(q_x cos theta+q_y sin theta)+F2(r)(q_c cos 2theta+q_s sin 2theta). For the main case F1 proportional U0 R1, F2 proportional R1^2, normalized to unit disk mean square after angular factor. This maximizes corresponding overlaps, not a universal material choice; compare independent power and random radial profiles. Positivity requires small q, estimated by sup bounds; RWA only intended near carrier degeneracy and weak strain.

Start from wave kinetic mass matrix M=I+delta M and fixed stiffness diag(o0^2,o1^2,o1^2). Expansion of canonical wave energy p^T M^-1 p/2 at small density perturbation, followed by averaging fast sum-frequency terms, gives interaction -sum_ij sqrt(o_i o_j) delta M_ij a_i* a_j/2. The projected dipole matrix element is c1=integral F1 U0 R1 cos^2 theta dnu, quadrupole diagonal c2=integral F2 R1^2 cos(2theta)cos^2 theta dnu. Signs can be absorbed in q; g1=sqrt(o0 o1)c1/2, g2=o1 c2/2. The slow material coordinates have independent positive harmonic restoring energies k1|q1|^2/2+k2|q2|^2/2 and inertias I1,I2. This is a finite, phenomenological RWA Hamiltonian, not a full wave-material microscopic theory. In a carrier rotating frame the exact model energy is

 H=d(|ax|^2+|ay|^2)-2g1 q1 dot Re(a0* (ax,ay))
   -g2[qc(|ax|^2-|ay|^2)+2qs Re(ax*ay)]
   +sum_l (k_l |q_l|^2+|p_l|^2/I_l)/2.

Canonical evolution i da/dtau=partial H/partial a*, qdot=p/I, pdot=-partial H/partial q conserves H. Global phase symmetry conserves J=|a0|^2+|ax|^2+|ay|^2. Spatial rotation acts by ordinary real rotation on (ax,ay), q1,p1 and double-angle rotation on q2,p2. Thus independently conserved angular momentum is
 L=2 Im(ax* ay)+qx py-qy px+2(qc ps-qs pc).
Physical L has units E0 R/c0. These invariants are exact for the effective Hamiltonian, not exact action conservation in a full non-averaged membrane. H bounded below on fixed J because positive material spring dominates linear coupling. Ordinary energy descent at fixed J,L would favor constrained minima, but no claim that conservative trajectories settle into them.

At L=0 a global energy minimum can be realized with a0 and dipole vector real up to a common phase, p=0: for any prescribed wave dipole action J f, the dipole source norm squared <=4g1^2 J^2 f(1-f) and quadrupole source norm squared <=g2^2 J^2 f^2, both bounds saturated together by a real dipole, whose wave L is zero. Complete the square in q. With A=2g1^2/k1, B=g2^2/(2k2), the exact reduced energy relative to pure radial action is
 E(f)=J(d-AJ)f+J^2(A-B)f^2, 0<=f<=1.
For A>B, a continuous symmetry-breaking transition occurs at Jc=d/A, with f=clip((AJ-d)/(2J(A-B)),0,1). For B>A, energy is concave in f and the global minimum jumps from f=0 to f=1 at J=d/B, while radial local instability still begins at J=d/A. At A=B the energy is affine (degenerate at d/A). No-wave J=0 gives undeformed equilibrium. If both angular load channels are forbidden, radial minimum persists at all action in this truncated model. No angular quantization or prime labels inserted. Absolute orientation remains arbitrary; selection is a family, not an intrinsically preferred angle.

Linearizing radial equilibrium in either angular direction gives xdot=d y, ydot=-d x+g1 sqrt(J) q, qdot=p/I1, pdot=-k1 q+2g1 sqrt(J) x. Thus squared normal frequencies are eigenvalues of [[d^2,-d g1 sqrt(J)],[-2g1 sqrt(J)/I1,k1/I1]]. Positive trace, determinant d^2 k1/I1-2d g1^2 J/I1; negative determinant exactly when J>Jc. For J<Jc the quadratic energy on the norm-constrained tangent is positive after quotienting global phase (the quadrupole sector is a positive harmonic oscillator). This proves local energetic stability within the effective model, not asymptotic attraction. Physical growth unit c0/R. Compare with independent exact finite-mass generalized eigenproblem K u=omega^2 M u, at fixed lowest-mode adiabatic action. With dipole load q and no quadrupole, determinant of radial/dipole block is (o0^2-lambda)(o1^2-lambda)-lambda^2 c1^2 q^2. Hence exact small-load curvature yields Jc_exact=k1(o1^2-o0^2)/(o0^3 c1^2), ratio to RWA Jc= o1(o1+o0)/(2o0^2). The two agree only close to degeneracy. This comparison omits higher radial/angular modes and does not establish threshold of full continuum material; higher modes may matter even when foundation is large. Physical falsifier: vary foundation, elastic moduli, or load overlap at independently calibrated wave action; monitor emergence of dipole material deformation and wave angular intensity, and independently monitor softening of the small oscillation. In the near-degenerate limit b large, fixed overlap/moduli, RWA Jc scales as b^-3; threshold is not universal.

Nonzero conserved L: minimize H-O L at prescribed angular rotation rate O such that K1=k1-I1 O^2>0 and K2=k2-4I2 O^2>0. Eliminate p_l=I_l l O R90 q_l (l=1,2) and complete squares in q. At fixed f and wave angular action l_w=J f sin(t), 0<=t<=pi/2 for O>=0, optimize relative phase by choosing a0 real and dipole real and imaginary parts orthogonal with real norm squared J f(1+cos t)/2 (the maximum at fixed f,l_w by the determinant inequality). The quadrupole source norm is g2 J f cos t. The resulting reduced rotating-frame energy is
 E_O(f,t)=J f(d-O sin t)-g1^2 J^2 f(1-f)(1+cos t)/K1-g2^2 J^2 f^2 cos^2 t/(2K2).
Minimize quadratic in f exactly, then one-dimensional t numerically. A global minimizer of H-O L would also minimize H on its resulting fixed J,L leaf (not all leaves covered by this procedure). L=l_w+O(I1|q1|^2+4I2|q2|^2). For O<d the radial local boundary shifts to Jc(O)=K1(d-O^2/d)/(2g1^2) by completing square in dipole imaginary part. Actual finite rotating-frame minima below were numerical grid/refinement candidates, not interval-certified global minima. Mechanical inertia can carry most angular momentum; wave angular action alone is not the full conserved quantity.

### Executed numerical certificate

Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1, final exit 0. Twenty analytic zero-L RWA minima compared to twenty 3-mode finite-mass minimizations (five starts each, density-positive rectangle restricted to aligned dipole/quadrupole), six overlap cases, eight elastic-control minimizations, twelve rotation-frame candidates, eight actual conservative trajectories and two overlap quadrature refinements. At b=0, Jc_RWA=.2157836994, Jc_exact=.4458171580, ratio 2.0660: uncontrolled RWA cannot be trusted. b=10 ratio 1.06267; b=20 Jc=.0007462669834, exact .0007585189654, ratio 1.01642; b=40 ratio 1.004154. At b=20 and J=1.2Jc, RWA f=.09651792649, q1=.006416572820, q2=.0007751338877, exact projected candidate q1=.005991308986, q2=.0006706068310. At b=40 the same relative action yields q1=.001633728347 vs .001605907066. Exact comparison is a finite-dimensional local optimization, not a bound on full PDE.

For b=20 the alternative power profile shifts Jc to .002471944509; four independent random radial shapes give radial Jc=.002223432940,.05522059183,.01088640498,.001733315393 and two of them give discontinuous global RWA transitions. Soft quadrupole k2=.025 gives Jglobal=.0001365763452 vs Jlocal=.0007462669834, with f=0 at .9 Jglobal and f=1 at 1.1 Jglobal. Stiff quadrupole k2=4 gives continuous onset. At J=.7 Jc and O=.4d, rotating candidate f=.1779975339, L=.0004061792144, while O=0 yields f=L=0. At J=1.2 Jc and O=.2d, f=.1636228713, wave angular action .00004501651608, total L=.0002497560863. Rotation is not an independently selected universal geometry; the control parameter O changes the result.

Dynamical checks in RWA: inertia scales chosen independently as sqrt(k1/I1)=.6d, sqrt(k2/I2)=1.5d (arbitrary controls, no claim of natural value); two seed orientations each at .8,1.2,1.5 Jc. First attempted growth fit from generic initial perturbations had a transient 2.8% discrepancy at 1.5Jc; corrected initialization to the growing eigenvector, not the model or tolerance. Final predicted growth at 1.2Jc .04962387246558; measured .04962386614241. At 1.5Jc predicted .07657334979125; measured .07657334452013. These fits measure linear growth before nonlinear saturation; generic nonzero-L trajectories only test conservation. Two elliptic initial conditions L=.00005373122281 and .0001791040760 preserve full L, not generally wave L alone. Largest absolute action, rotating-frame energy, total angular momentum deviations respectively 1.892e-15,1.504e-15,5.506e-15. Below threshold seeded perturbations did not grow beyond initial amplitude in sampled trajectories. No physical laboratory measurement, no zeta/prime comparison because no independently selected arithmetic frequencies emerged. Generic symmetry-breaking bifurcation; no priority claim, no RH-specific threshold or substantial fundamental discovery. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped model and executed finite simulation, independent audit pending.

### Reproduction (local executed Python, pct19.py)

~~~python
import numpy as np
from scipy.special import jn_zeros,jv,roots_legendre
from scipy.optimize import minimize,minimize_scalar
from scipy.integrate import solve_ivp
from scipy.linalg import eigh,eigvals,eig

def couplings(b=10,shape='matched',seed=0,n=128):
    z,w=roots_legendre(n);r=(z+1)/2;w=w*r
    a0=jn_zeros(0,1)[0];a1=jn_zeros(1,1)[0]
    R0=jv(0,a0*r)/abs(jv(1,a0));R1=np.sqrt(2)*jv(1,a1*r)/abs(jv(2,a1))
    P1=R0*R1;P2=R1**2
    if shape=='power':F1=r;F2=r*r
    elif shape=='random':
        rng=np.random.default_rng(seed)
        F1=r*(1-r)*sum(rng.normal()*np.cos(k*np.pi*r) for k in range(4));F2=r*r*(1-r)*sum(rng.normal()*np.cos(k*np.pi*r) for k in range(4))
    else:F1=P1;F2=P2
    F1=F1/np.sqrt(w@(F1**2)/2);F2=F2/np.sqrt(w@(F2**2)/2)
    c1=abs(w@(F1*P1)/2);c2=abs(w@(F2*P2)/4)
    assert abs(w@(R0**2)-1)<1e-12 and abs(w@(R1**2)/2-1)<1e-12
    o0,o1=np.hypot(b,[a0,a1]);g1=.5*np.sqrt(o0*o1)*c1;g2=.5*o1*c2
    return o0,o1,c1,c2,g1,g2,np.max(abs(F1)),np.max(abs(F2))

def params(b=10,shape='matched',seed=0,k1=1,k2=1,n=128):
    o0,o1,c1,c2,g1,g2,s1,s2=couplings(b,shape,seed,n);d=o1-o0
    I1=k1/(.6*d)**2;I2=k2/(1.5*d)**2
    return d,g1,g2,k1,k2,I1,I2,o0,o1,c1,c2,s1,s2

def thresholds(P):
    d,g1,g2,k1,k2,I1,I2,o0,o1,c1,c2,s1,s2=P
    A=2*g1*g1/k1;B=g2*g2/(2*k2)
    return A,B,d/A,d/max(A,B),k1*(o1*o1-o0*o0)/(o0**3*c1*c1)

def exact_min(P,J):
    d,g1,g2,k1,k2,I1,I2,o0,o1,c1,c2,s1,s2=P
    K=np.diag([o0**2,o1**2,o1**2])
    def energy(z):
        q,t=z;M=np.array([[1,c1*q,0],[c1*q,1+c2*t,0],[0,0,1-c2*t]])
        om=np.sqrt(eigh(K,M,eigvals_only=True)[0]);return .5*(k1*q*q+k2*t*t)+J*(om-o0)
    lim=np.array([.48/s1,.48/s2]);sols=[]
    for init in [[0,0],[.01,.001],[.1,.03],[0,.1],[.3,.3]]:
        res=minimize(energy,np.minimum(init,lim*.9),method='L-BFGS-B',bounds=list(zip([0,0],lim)),options={'ftol':1e-15,'gtol':1e-10,'maxiter':500})
        sols.append(res)
    best=min(sols,key=lambda r:r.fun);return best.fun,*best.x,max(best.x/lim)

def rotating(P,J,O):
    d,g1,g2,k1,k2,I1,I2,*_=P;K1=k1-I1*O*O;K2=k2-4*I2*O*O
    assert K1>0 and K2>0
    def at(t):
        c=np.cos(t);s=np.sin(t);A=g1*g1/K1*(1+c);B=g2*g2/(2*K2)*c*c
        lin=J*(d-O*s)-J*J*A;quad=J*J*(A-B);cand=[0.,1.]
        if quad>0:cand.append(np.clip(-lin/(2*quad),0,1))
        f=min(cand,key=lambda f:lin*f+quad*f*f);return lin*f+quad*f*f,f
    ts=np.linspace(0,np.pi/2,4097);es=np.array([at(t)[0] for t in ts]);i=es.argmin();t=ts[i]
    if 0<i<len(ts)-1:t=minimize_scalar(lambda t:at(t)[0],bounds=(ts[i-1],ts[i+1]),method='bounded',options={'xatol':1e-13}).x
    E,f=at(t);l=J*f*np.sin(t);q=2*g1*J*np.sqrt((1-f)*f*(1+np.cos(t))/2)/K1;v=g2*J*f*np.cos(t)/K2
    L=l+O*(I1*q*q+4*I2*v*v)
    return E,f,l,q,v,L,t

def dynamics(P,J,seed=0,ell=0.):
    d,g1,g2,k1,k2,I1,I2,*_=P
    def mat(q):
        x,y,c,s=q;return np.array([[0,-g1*x,-g1*y],[-g1*x,d-g2*c,-g2*s],[-g1*y,-g2*s,d+g2*c]])
    def get(z):return z[:3]+1j*z[3:6],z[6:10],z[10:14]
    k=np.array([k1,k1,k2,k2]);I=np.array([I1,I1,I2,I2])
    def rhs(t,z):
        a,q,p=get(z);a0,x,y=a;da=-1j*mat(q)@a
        force=np.array([2*g1*np.real(a0.conjugate()*x),2*g1*np.real(a0.conjugate()*y),g2*(abs(x)**2-abs(y)**2),2*g2*np.real(x.conjugate()*y)])
        return np.r_[da.real,da.imag,p/I,force-k*q]
    def obs(z):
        a,q,p=get(z);L=2*np.imag(a[1].conjugate()*a[2])+q[0]*p[1]-q[1]*p[0]+2*(q[2]*p[3]-q[3]*p[2]);E=np.real(a.conjugate()@mat(q)@a)+.5*np.sum(k*q*q+p*p/I)
        return np.sum(abs(a)**2),E,L
    M=np.array([[0,d,0,0],[-d,0,g1*np.sqrt(J),0],[0,0,0,1/I1],[2*g1*np.sqrt(J),0,-k1,0]])
    growth=max(eigvals(M).real)
    rng=np.random.default_rng(seed);theta=rng.uniform(0,2*np.pi);e=1e-6*np.sqrt(J) if ell==0 else np.sqrt(.1*J)
    a=np.array([np.sqrt(J-e*e*(1+ell*ell)),e*(np.cos(theta)-1j*ell*np.sin(theta)),e*(np.sin(theta)+1j*ell*np.cos(theta))]);q=np.zeros(4);p=np.zeros(4)
    if growth>1e-9 and ell==0:
        ev,U=eig(M);v=U[:,np.argmax(ev.real)].real;v*=e/abs(v[0]+1j*v[1]);direction=np.array([np.cos(theta),np.sin(theta)])
        a[1:]=(v[0]+1j*v[1])*direction;a[0]=np.sqrt(J-np.sum(abs(a[1:])**2));q[:2]=v[2]*direction;p[:2]=v[3]*direction
    z=np.r_[a.real,a.imag,q,p]
    tmax=(8/max(growth,1e-12)) if growth>1e-9 and ell==0 else 60/d
    sol=solve_ivp(rhs,(0,tmax),z,method='DOP853',rtol=2e-10,atol=2e-12,t_eval=np.linspace(0,tmax,801),max_step=.15/d);assert sol.success
    vals=np.array([obs(y) for y in sol.y.T]);err=np.max(abs(vals-vals[0]),axis=0)
    amp=np.sqrt(np.sum(sol.y[1:3]**2+sol.y[4:6]**2,axis=0))
    fit=(np.polyfit(sol.t[300:650],np.log(amp[300:650]),1)[0] if growth>1e-9 and ell==0 else None)
    assert err[0]<1e-9 and err[1]<1e-9 and err[2]<1e-9
    if fit is not None:assert abs(fit/growth-1)<.01,(growth,fit)
    return growth,fit,err,amp.max()/amp[0],vals[0,2]

if __name__=='__main__':
    for b in [0,5,10,20,40]:
        P=params(b);A,B,jc,gc,ex=thresholds(P);print('foundation',b,'gap,A,B,Jc,exactJc,ratio',P[0],A,B,jc,ex,ex/jc)
        assert A>B
        for frac in [.8,1.0,1.2,1.5]:
            J=frac*jc;E,f,l,q,v,L,t=rotating(P,J,0);f0=np.clip((A*J-P[0])/(2*J*(A-B)),0,1)
            assert abs(f-f0)<1e-8 and abs(L)<1e-10
            em=exact_min(P,J);print('  action',frac,'f,q1,q2',f,q,v,'exact E,q1,q2,bound',em)
    for shape in ['matched','power','random']:
        for seed in range(4 if shape=='random' else 1):
            P=params(20,shape,seed);print('shape',shape,seed,'g1,g2',P[1:3],'thresholds',thresholds(P))
    for k2 in [.025,.1,1,4]:
        P=params(20,k2=k2);A,B,jc,gc,ex=thresholds(P);print('elastic',k2,'A,B,Jc,global',A,B,jc,gc)
        for frac in [.9,1.1]:
            E,f,*_=rotating(P,frac*gc,0);print('   ',frac,E,f)
            if B>A:assert abs(f-(1 if frac>1 else 0))<1e-10
    P=params(20);d=P[0];jc=thresholds(P)[2]
    for frac in [.7,.95,1.2,1.5]:
        for o in [0,.2,.4]:
            O=o*d;J=frac*jc;out=rotating(P,J,O);print('rot',frac,o,*out)
            if O>0 and out[1]>1e-7:assert out[5]>0
    for frac in [.8,1.2,1.5]:
        for seed in [1,2]:print('dyn',frac,seed,dynamics(P,frac*jc,seed))
    for ell in [.3,1]:print('dyn angular',ell,dynamics(P,1.2*jc,1,ell))
    for n in [64,256]:assert np.allclose(params(20,n=n),P,rtol=1e-3,atol=1e-10)
    print('all assertions succeeded')
~~~

Save as pct19.py; OPENBLAS_NUM_THREADS=1 python pct19.py. Code formatting compressed relative to local executed script, same calculations and assertions. Numerical radial maxima are quadrature sample maxima, not rigorous global density bounds; representative near-degenerate solutions are well inside small-load regime. At b=0 RWA candidate strains may be large and physically invalid; retained as explicit negative control. In exact minimizer code only candidates evaluated; solver convergence/globality not independently certified. No changes to protected files, gates or other lanes.

Manager handoff / RESUME HERE: P1 OPEN. Conventional angular mode–material symmetry breaking genuinely occurs with independent action and angular momentum; elastic/overlap/foundation controls shift both onset and transition order, and arbitrary orientation remains unselected. Retire this three-mode route as a universal arithmetic threshold generator. Next distinct lane experiment: investigate whether a freely generated scale hierarchy can emerge under *spatially local* positive energy and conserved material mass in a multi-radius wave medium, without programmed geometric scales, by testing a finite-wavelength instability and nonlinear saturation versus coarsening; compare no-wave, gradient stiffness and random constitutive controls. First check manager BOARD and avoid other specialists' mobile junction, scale propagation and gauge-clock lanes. No user notification; independent audit pending.


## PCT20 — 2026-12-02 — local wave–material scale formation: spinodal wavelength is not equilibrium scale

P1 OPEN. Manager P-M20 BOARD blob 4111064a9d48a870bf6a8e93236e91cbd2284d9c explicitly assigns local material redistribution and finite-wavelength instability at fixed mass/action. PCT19 main blob 5fef189a1e39b8c04aa62f58f63c6e8fdfca5dd7 gives ordinary angular symmetry breaking. Prior local radial/angular work PCT16–19 excluded universal thresholds in its specified classes. This experiment addresses a different question: can a spatially local reciprocal wave and material medium generate its own scale hierarchy, rather than select a wavelength transiently? Root AGENTS, state/log heads, protocol and continuity read; separate physics-first task, no Cathedral gates edited.

### Independent physical model and exact scope

Consider a periodic one-dimensional elastic strip (or thin annular guide with locally homogeneous coefficients) of length L. Complex slowly varying wave envelope a, wave action density n=|a|^2, material displacement s, zero-mean strain q=s_x and conjugate momentum p. Positive coefficients D (wave dispersion), K (elastic modulus), c (strain gradient cost), M (inertia), u,v (repulsive wave nonlinearities), and g (reciprocal loading). Nondimensionalize with fixed length ell0, time t0, action density N0 and energy density E0=N0/t0; displacement unit ell0 so strain dimensionless, momentum density unit E0*t0/ell0 in physical canonical coordinates, or E0*t0 for dimensionless displacement. All equations below use dimensionless variables and canonical slow time. The model is an effective envelope Hamiltonian, not a full radial acoustic PDE; no prime, zeta, golden or logarithmic coordinate programmed. Conserved energy and action:
 
 H=int [D|a_x|^2+u n^2/2+v n^3/3+K q^2/2+c q_x^2/2-g q n+p^2/(2M)] dx,
 J=int n dx, int q dx=0.

Canonical equations i a_t=-D a_xx+(u n+v n^2-gq)a, s_t=p/M, p_t=partial_x(Kq-cq_xx-gn). The last derivative preserves mean momentum and compatibility of strain. Real wave potential gives exact action conservation. H is bounded below: complete the q square, leaving f(n)=(u-g^2/K)n^2/2+v n^3/3. For A=(g^2/K-u)/2>0, f(n)>=-3A^2 n/(4v) for n>=0; adding the conserved multiple 3A^2 J/(4v) makes H nonnegative and changes only the common wave phase if included in its generator. If A<=0 the original energy is already nonnegative. Thus negative tabulated energies are relative to a harmless action-dependent reference, not an unbounded physical energy. Material mass redistribution is represented by compatibility of strain in the reference coordinate, not by an independent Eulerian density equation; large computed strains should not be interpreted as linear elasticity in an actual solid.

Uniform solution a=sqrt(n0)exp[-i(u n0+v n0^2)t], q=p=0. For Fourier perturbations in carrier frame a=sqrt(n0)+x+iy, k nonzero, h=u+2vn0, z=k^2 in continuum (z=4 sin^2(k dx/2)/dx^2 on the lattice), equations
 xdot=D z y, ydot=-(D z+2n0 h)x+g sqrt(n0)q,
 qddot=-z[(K+c z)q-2g sqrt(n0)x]/M.
 
Squared normal frequencies are the eigenvalues of a matrix with diagonals a0=D z(D z+2n0 h), b0=z(K+c z)/M and off-diagonal product 2D g^2 n0 z^2/M. Both eigenvalues real, trace positive, negative lower eigenvalue iff
 (D z+2n0 h)(K+c z)<2g^2 n0.
For n0>0, a growing band extends from zero wavenumber (excluded exact conserved k=0 perturbation) iff g^2>K h in infinite volume. Finite ring further requires its smallest z below the positive cutoff. The growth rate vanishes both as k goes to zero and at the cutoff, so a finite fastest wavelength exists without prescribing a preferred length. It is not an equilibrium length. For g^2/K>u, the infinite-domain upper spinodal action density is nspin=(g^2/K-u)/(2v), not a universal number. At zero action the material is stable. The spectrum is independent of the conserved constant energy shift.

### Exact equilibrium obstruction and independent plateau prediction

At fixed mean action density n0 and mean q=0, no nonconstant finite-period pattern can minimize energy density over freely dilated periodic domains: stretch a(x),q(x) to a(x/b),q(x/b), b>1, p=0. The local energy per length and conserved mean densities are identical, while the positive gradient energy per length is divided by b^2. For nonconstant a or q this is strictly lower. On a discrete lattice with fixed dx, duplicating each individual cell b times gives the same local energy and reduces gradient energy per length by 1/b exactly. This is a thermodynamic-domain comparison, not a proof of absence of finite-box local minima or of coarsening in an isolated Hamiltonian trajectory. The argument applies to any local energy density and nonnegative quadratic first-gradient costs in this class; nonlocal repulsion, competing gradient signs, external constraints or time-dependent drive can evade it.

A stronger explicit prediction follows by minimizing the local material energy with mean-zero q: q=(g/K)(n-n0) if gradient costs are omitted. More generally completing this shifted square gives the exact lower bound H/L >= mean[f(n)]+g^2 n0^2/(2K), with the omitted gradient costs, kinetic energy and squared deviation nonnegative. For A>0 set nstar=3A/(2v)=3(g^2/K-u)/(4v). The identity f(n)+3A^2 n/(4v)=(v/3)n(n-nstar)^2 proves the convex-envelope bound for 0<=n0<=nstar. The thermodynamic infimum of H/L is g^2 n0^2/(2K)-3A^2 n0/(4v), approached by two domains at n=0 and n=nstar, fraction n0/nstar occupied, smooth interfaces of fixed width whose relative cost vanishes as L grows, and q=(g/K)(n-n0). For n0>=nstar, the exact tangent remainder f(n)-f(n0)-f'(n0)(n-n0)=(n-n0)^2[v(n+2n0)/3-A]>=0 establishes uniform global energy minimum, with q=0 and spatially constant wave phase. If A<=0, f convex throughout and uniform minimum follows similarly. Thus coexistence ends at nstar, whereas uniform linear instability ends at nspin=2 nstar/3. Ordinary metastability interval, not an arithmetic threshold; ratio 2/3 is specific to chosen cubic density repulsion and should not be promoted to a physical universal. In a finite box interface cost can make uniform favorable before nstar. No claim of conservative relaxation to minima. 

Experimental falsifier within an independently calibrated guide: vary g,K,c,u,v and mean action; measure early growth versus k and late weakly relaxed domain sizes and plateau intensities, maintaining mean material strain. If dispersion fits the model, early fastest wavelength shifts with gradient cost and inertia; equilibrated large boxes separate into macroscopic domains rather than forming a scale hierarchy. Independently measure plateau action density, predicted to approach nstar. Test dependence on local equation of state and any nonlocal interaction. For actual radial geometry, volume measure and boundary force need separate derivation; no inference that this strip is physical log-radius spacetime.

### Executed numerical evidence (local NumPy/SciPy, final exit 0)

Discrete Hamiltonian lattice with D=1,u=.5,v=.25,K=c=M=1,g=1.6,n0=1,dx=.5. Cutoff z=.8173260452512938, predicted nspin=4.12, nstar=6.18, thermodynamic energy density bound -1.9027. All spectra checked against direct 4x4 eigensystems and exact cutoff condition; 5 sizes, 5 gradient controls, 7 coupling controls, 12 seeded random homogeneous constitutive parameter sets, 6 action controls, 2 mesh refinements, 4 additional metastability controls. Repeated main spectra selected trajectory/optimization seeds. At N=32,64,128,256,512 fastest Fourier mode indices 2,3,7,13,26; max growth .3562093327,.4035909574,.4043838523,.4086337834,.4086337834. At N=256 varying c=.125,.5,1,2,8 shifts fastest indices 20,16,13,10,6 and rates .6213777822,.4924001612,.4086337834,.3228761218,.1817864818. Couplings g=0,.8,1 stable; g=1.01,1.2,1.6,2 give rates .00597463,.13353623,.40863378,.68614064. Random coefficient draws (independent log-uniform factors exp(U[-.7,.7]) on seven coefficients, not a spatial disorder ensemble) give max rates 0 to 1.5853443656. Zero action stable. At fixed L=64, dx=.5 vs .25 growth .4043838523 vs .4038845909; nearest allowed fastest mode changes from 7 to 6. 

Three actual conservative trajectories seeded in unstable eigenvectors verify growth and energy/action balance. For N=32 predicted .35620933272027167, fit .3562093323439724; N=64 predicted .4035909573912979, fit .4035909571693668; N=128 predicted .40438385232660956, fit .40438385205129407. Maximum relative energy error 9.992e-16, relative action error 4.441e-16, summed strain residual 2.169e-19. These are early linear growth tests of the nonlinear Hamiltonian, not long-time saturation claims.

Static constrained minimization: eliminate q exactly by lattice Fourier inverse with zero mode removed. Normalize real envelope to fixed action, use analytic projected gradient and L-BFGS-B, verify finite-difference gradient and projected stationarity (max residual below 1e-5); real-amplitude restriction is appropriate for unforced zero-current energetic candidates, not a full proof of finite-domain global minimization. At N=32,64,128,256 both a single-domain seed and fastest-growing-mode seed converged to a dominant first Fourier mode. Energy densities -.31889670394,-.94396527552,-1.39785908230,-1.64941636687; maximum action densities 3.7028573,5.0061762,5.8897645,6.1615783 approaching independently derived 6.18. Four random perturbation starts at N=128 also reached first-mode candidates, energies agree to about 2e-14. For discrete dilation b=1,2,4,8 of the N=64 stationary profile, local energy -1.3504118327711094 unchanged; gradients .40644655725390744,.20322327862695375,.10161163931347686,.05080581965673844; total densities strictly decrease. 

At N=512, n0=4.5 and 5 (above spinodal, below coexistence endpoint) all Fourier modes linearly stable but phase-separated candidate energies below uniform by .93175634 and .45352305 respectively, with plateau 6.17999 to 6.18001. At n0=6 both tested seeds returned uniform in this finite box, not a disproof of thermodynamic coexistence. At n0=7 both return uniform, as exact tangent inequality predicts. Two seeds per action. No global optimization guarantee for finite N.

Additional actual dissipative gradient evolution with instantaneous material relaxation (q solved quasistatically, not finite-M Hamiltonian evolution) and projected real-wave gradient, fixed action, energy-nonincreasing backtracking steps. Random noise from seed 8; N=128 and 256, 29,894 and 31,765 accepted steps respectively. At t=0 energy .3483272321 and .3487286727, at t=10 -1.3978588883 and -1.5808929127, at t=30 -1.3978588883 and -1.6494162592; t=1200 -1.3978588906 and -1.6494162824, dominant first mode in both. Fourier energy-weighted mode index dropped from 31.4754 to 2.02372 (N=128), 62.7776 to 2.39298 (N=256). Maximum positive numerical energy step <1e-13 tolerance; action retained. Relaxation time is effective gradient-flow time; backtracking time discretization not independently refined, so no physical kinetic exponent inferred.

Conclusion: finite fastest-growing wavelength and energetic coexistence are independently generated but ordinary spinodal physics; exact dilation obstruction excludes an intrinsic equilibrium periodic scale in this specified local positive-gradient class. Neither prime statistics nor zeta modes emerge; no new fundamental law or RH-specific threshold. No notification warranted. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities and executed finite simulations; independent audit pending.

### Reproduction (executed Python pct20.py, OPENBLAS_NUM_THREADS=1)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.linalg import eigvals

P=(1.,.5,.25,1.,1.,1.6,1.,1.,.5)
def lap(a,dx):return (np.roll(a,1)+np.roll(a,-1)-2*a)/dx**2
def lin(P,z):
 D,u,v,K,c,g,M,n,dx=P;h=u+2*v*n
 return np.array([[0,D*z,0,0],[-(D*z+2*n*h),0,g*np.sqrt(n),0],[0,0,0,1],[2*g*np.sqrt(n)*z/M,0,-z*(K+c*z)/M,0]])

def growth(P,z):
 D,u,v,K,c,g,M,n,dx=P;h=u+2*v*n
 a=D*z*(D*z+2*n*h);b=z*(K+c*z)/M;off=2*D*g*g*n*z*z/M
 low=(a+b-np.sqrt((a-b)**2+4*off))/2
 return np.sqrt(np.maximum(0,-low))

def cutoff(P):
 D,u,v,K,c,g,M,n,dx=P;h=u+2*v*n
 roots=np.roots([D*c,D*K+2*n*h*c,2*n*(h*K-g*g)])
 return max(0,np.max(roots.real))

def sweep(P,N):
 dx=P[-1];ks=2*np.pi*np.arange(1,N//2+1)/(N*dx);z=4*np.sin(ks*dx/2)**2/dx**2
 gg=growth(P,z);ee=np.array([max(eigvals(lin(P,zz)).real) for zz in z]);assert max(abs(gg-ee))<1e-7
 assert np.array_equal(gg>1e-9,z<cutoff(P))
 return int(np.argmax(gg)+1),float(gg.max()),int(np.sum(gg>0)),float(cutoff(P))

def fullenergy(P,a,s,p):
 D,u,v,K,c,g,M,n,dx=P;q=(np.roll(s,-1)-s)/dx;nd=abs(a)**2
 return dx*np.sum(D*abs((np.roll(a,-1)-a)/dx)**2+u*nd**2/2+v*nd**3/3+K*q*q/2+c*((np.roll(q,-1)-q)/dx)**2/2-g*q*nd+p*p/(2*M))

def trajectory(P,N,m,eps=1e-6):
 D,u,v,K,c,g,M,n,dx=P;k=2*np.pi*m/N;z=4*np.sin(k/2)**2/dx**2
 A=lin(P,z);ev,U=np.linalg.eig(A);j=ev.real.argmax();rate=ev[j].real
 assert rate>0
 v0=U[:,j].real;v0*=eps/abs(v0[0]+1j*v0[1]);xx=np.arange(N);mode=np.exp(1j*k*xx)
 s=(v0[2]*mode*dx/(np.exp(1j*k)-1)).real;p=M*(v0[3]*mode*dx/(np.exp(1j*k)-1)).real
 a=np.sqrt(n)+(v0[0]+1j*v0[1])*mode.real;a*=np.sqrt(n/np.mean(abs(a)**2));mu=u*n+v*n*n
 def rhs(t,Y):
  a=Y[:N]+1j*Y[N:2*N];s=Y[2*N:3*N];p=Y[3*N:];q=(np.roll(s,-1)-s)/dx;nd=abs(a)**2
  da=-1j*(-D*lap(a,dx)+(u*nd+v*nd**2-g*q-mu)*a)
  stress=K*q-c*lap(q,dx)-g*nd;dp=(stress-np.roll(stress,1))/dx
  return np.r_[da.real,da.imag,p/M,dp]
 Y=np.r_[a.real,a.imag,s,p];T=6/rate
 sol=solve_ivp(rhs,(0,T),Y,t_eval=np.linspace(0,T,121),rtol=2e-10,atol=2e-12,method='DOP853',max_step=.2);assert sol.success
 a=sol.y[:N]+1j*sol.y[N:2*N];s=sol.y[2*N:3*N];p=sol.y[3*N:];amp=abs(mode.conj()@a/N)
 fit=np.polyfit(sol.t[20:100],np.log(amp[20:100]),1)[0];E=np.array([fullenergy(P,a[:,i],s[:,i],p[:,i]) for i in range(a.shape[1])]);J=dx*np.sum(abs(a)**2,axis=0)
 errors=[max(abs(E-E[0]))/abs(E[0]),max(abs(J-J[0]))/J[0],max(abs(np.sum((np.roll(s,-1,axis=0)-s)/dx,axis=0)))]
 assert abs(fit/rate-1)<1e-4 and max(errors)<1e-8
 return rate,fit,errors

def equilibrium(P,N,m,seed=0,noise=.02,phase=False):
 D,u,v,K,c,g,M,n0,dx=P;z=4*np.sin(np.pi*np.arange(N)/N)**2/dx**2
 inv=1/(K+c*z);inv[0]=0
 def energygrad(b,ret=False):
  norm=np.sqrt(np.mean(b*b)/n0);a=b/norm;n=a*a
  q=g*np.fft.ifft(inv*np.fft.fft(n)).real
  E=np.mean(D*((np.roll(a,-1)-a)/dx)**2+u*n*n/2+v*n**3/3-g*q*n/2)
  grad=2*(-D*lap(a,dx)+(u*n+v*n*n-g*q)*a)/N
  grad=(grad-a*np.dot(grad,a)/(N*n0))/norm
  if ret:return E,a,q,np.linalg.norm(grad)*np.sqrt(N)
  return E,grad
 rng=np.random.default_rng(seed);b=1+.4*np.cos(2*np.pi*m*np.arange(N)/N)+noise*rng.normal(size=N)
 if phase:
  nstar=3*(g*g/K-u)/(4*v);b=np.where(np.arange(N)<N*min(n0/nstar,1),np.sqrt(max(nstar,n0)),.001)+noise*rng.normal(size=N)
 h=rng.normal(size=N);h/=np.linalg.norm(h);e=1e-5;E,G=energygrad(b);assert abs((energygrad(b+e*h)[0]-energygrad(b-e*h)[0])/(2*e)-G@h)<1e-8
 R=minimize(energygrad,b,method='L-BFGS-B',jac=True,options={'ftol':1e-14,'gtol':1e-10,'maxiter':6000,'maxcor':20});E,a,q,res=energygrad(R.x,True)
 nd=a*a;ndfft=abs(np.fft.rfft(nd-nd.mean()));mode=np.argmax(ndfft[1:])+1
 assert abs(nd.mean()-n0)<1e-12 and abs(q.mean())<1e-12 and res<1e-5,(R.message,res)
 assert E<=energygrad(b)[0]+1e-12
 return E,int(mode),float(nd.min()),float(nd.max()),res,a,q

def relax(P,N,seed=8,T=1200):
 D,u,v,K,c,g,M,n0,dx=P;z=4*np.sin(np.pi*np.arange(N)/N)**2/dx**2;inv=1/(K+c*z);inv[0]=0
 rng=np.random.default_rng(seed);a=np.sqrt(n0)*(1+.04*rng.normal(size=N));a*=np.sqrt(n0/np.mean(a*a))
 def obs(a):
  n=a*a;q=g*np.fft.ifft(inv*np.fft.fft(n)).real
  E=np.mean(D*((np.roll(a,-1)-a)/dx)**2+u*n*n/2+v*n**3/3-g*q*n/2)
  G=-D*lap(a,dx)+(u*n+v*n*n-g*q)*a;G-=a*np.mean(a*G)/n0
  return E,G
 e,G=obs(a);t=0.;dt=.03;checkpoints=[0,10,30,100,300,600,T];out=[];maxinc=0.;count=0
 def record():
  n=a*a;f=abs(np.fft.rfft(n-n0))**2;k=np.arange(len(f));f[0]=0
  return (t,e,int(np.argmax(f)),float((k@f)/max(f.sum(),1e-30)),float(n.max()))
 out.append(record())
 for target in checkpoints[1:]:
  while t<target-1e-12:
   h=min(dt,target-t);b=a-h*G;b*=np.sqrt(n0/np.mean(b*b));ee,GG=obs(b)
   if ee>e+1e-13:dt=h*.5;continue
   maxinc=max(maxinc,ee-e);a,e,G=b,ee,GG;t+=h;dt=min(.1,dt*1.05);count+=1
  out.append(record())
 assert maxinc<1.1e-13 and abs(np.mean(a*a)-n0)<1e-12
 return count,maxinc,out

if __name__=='__main__':
 print('main cutoff',cutoff(P))
 for N in [32,64,128,256,512]:print('spectrum',N,sweep(P,N))
 for c in [.125,.5,1,2,8]:
  p=list(P);p[4]=c;print('gradient control',c,sweep(p,256))
 for g in [0,.8,1,1.01,1.2,1.6,2.]:
  p=list(P);p[5]=g;print('coupling control',g,sweep(p,256))
 rng=np.random.default_rng(20261202)
 for j in range(12):
  p=list(P);p[:7]=np.array(P[:7])*np.exp(rng.uniform(-.7,.7,7));print('random coefficients',j,sweep(p,256))
 for n in [0,.1,.5,1,2,4]:
  p=list(P);p[7]=n;print('action control',n,sweep(p,256))
 for N in [32,64,128]:
  m,*_=sweep(P,N);print('trajectory',N,m,trajectory(P,N,m))
 for dx in [.5,.25]:
  p=list(P);p[-1]=dx;N=round(64/dx);print('refine',dx,sweep(p,N))
 for N in [32,64,128,256]:
  for m in [1,sweep(P,N)[0]]:
   e,j,lo,hi,res,a,q=equilibrium(P,N,m,seed=4);print('equilibrium',N,m,e,j,lo,hi,res)
 for seed in [1,2,3,5]:
  e,j,lo,hi,res,*_=equilibrium(P,128,5,seed=seed,noise=.08);print('random start',seed,e,j,lo,hi,res)
 e,j,lo,hi,res,a,q=equilibrium(P,64,1)
 def stat(a,q):
  D,u,v,K,c,g,M,n,dx=P;nd=a*a;local=np.mean(u*nd**2/2+v*nd**3/3+K*q*q/2-g*q*nd);grad=np.mean(D*((np.roll(a,-1)-a)/dx)**2+c*((np.roll(q,-1)-q)/dx)**2/2);return local,grad
 local,G=stat(a,q)
 for b in [1,2,4,8]:
  L,H=stat(np.repeat(a,b),np.repeat(q,b));assert abs(L-local)<1e-12 and abs(H-G/b)<1e-12;print('dilation',b,L,H,L+H)
 for n in [4.5,5.,6.,7.]:
  p=list(P);p[7]=n;uniform=p[1]*n*n/2+p[2]*n**3/3
  print('metastable spectrum',n,sweep(p,512),'uniform E',uniform)
  for phase in [False,True]:
   e,j,lo,hi,res,*_=equilibrium(p,512,1,noise=.02,phase=phase);print('metastable equilibrium',n,phase,e,j,lo,hi,res,e-uniform)
 for N in [128,256]:print('relax',N,relax(P,N))
 print('all assertions passed')
~~~

Manager handoff / RESUME HERE: P1 OPEN. PCT20 distinguishes early instability wavelength from equilibrium domain selection and gives an exact thermodynamic dilation obstruction with a measured plateau prediction. Do not repeat the local attractive positive-gradient model as an arithmetic generator. Next candidate: add a physically derived competing interaction (e.g. reciprocal electrostatic or elastic mediator with independently calibrated screening and neutrality) to evade dilation; distinguish genuine finite-scale equilibrium from a hierarchy and check whether spacing/threshold varies with mediator stiffness and screening. Derive positive total energy and conserved quantities first, compare local and random controls, do not impose geometric sequence or zeta amplitudes. Read fresh manager board to avoid overlapping nonlocal optical lane; restrict to mass-conserved material redistribution and its equilibrium cost. No user notification; independent audit requested. No protected edits or other lane edits.


## PCT21 — neutral material mediator defeats indefinite dilation but does not select arithmetic (2026-12-02)

Preflight: PCT20 in this file, manager BOARD.md blob 753a93f9cc893eb4eaebf903f7f386ee2b269f04, AGENTS.md and continuity protocol read. Manager assigns competing screened material mediator to this lane. Physical hypothesis: charge-bearing material redistribution in a neutral background frustrates macroscopic separation, thereby autonomously selecting a length without prescribing geometry or arithmetic. Test whether selection is universal or material-dependent. Literature: Coulomb-frustrated phase separation and screening are established phenomena (Ortix et al., Phys Rev B 75, 195107, https://doi.org/10.1103/PhysRevB.75.195107; Kumar and Safran, PRL 131, 258401, https://doi.org/10.1103/PhysRevLett.131.258401). Distinct effective wave-action/strain model test; no novelty claim for microphase separation.

Retain PCT20 dimensionless reference-coordinate Hamiltonian and compatible mean-zero strain q=s_x. Assume a mobile charged component with density fluctuation proportional to strain in a fixed compensating background, at linearized constitutive order; planar electrostatics with fixed transverse area gives potential (-partial_x^2 + kappa^2) phi=q, zero mean, and positive field energy B/2 integral (phi_x^2+kappa^2 phi^2)=B/2 integral q phi. Electrostatic or quasistatically screened, not a causal full electromagnetic field; strain-density relation is a small-strain approximation. B>0 includes squared charge conversion and inverse permittivity in fixed PCT20 nondimensional units; kappa is inverse screening length in those units. Physical length ell0 multiplies wavelengths and physical rate is divided by t0. Add this term to PCT20 H; canonical q dynamics acquires additional stress B phi, conserving H, wave action and mean momentum absent loss. Material q neutral and periodic. Old action-dependent energy lower bound remains since added energy nonnegative. Controls replace field operator by positive Fourier multiplier B/(z+kappa^2)^p, p>0; p !=1 is an effective alternative nonlocal kernel.

For Fourier squared wavenumber z=k^2 (or lattice Laplacian eigenvalue), stiffness A(z)=K+c z+B/(z+kappa^2). At nonzero k, squared frequencies are eigenvalues of a two-by-two matrix with diagonal a=D z(D z+2 n0 h), b=z A/M and off-diagonal product 2 D g^2 n0 z^2/M, h=u+2 v n0. Exact instability condition g^2>F(z)=(D z+2 n0 h)A(z)/(2 n0). For unscreened B>0 and positive h,D,c, F diverges at both endpoints, and F''(z)=(2 D c+4 n0 h B/z^3)/(2 n0)>0. Unique critical nonzero wavenumber solves 2Dc z+(DK+2 n0 h c)-2 n0 h B/z^2=0, and there is either a finite unstable band or none. Onset coupling and wavenumber explicitly material-dependent. As B approaches zero from above onset z scales as sqrt(2 n0 h B/(DK+2 n0 h c)); k scales as B^(1/4), with no universal numerical prefactor. This is onset wavenumber, not fastest-growing wavenumber far beyond onset. Screening makes F(0)=h(K+B/kappa^2) finite, so long-wave instability can reappear.

At fixed action, eliminate static q exactly: q_k=g n_k/A(k^2) for k !=0, q_0=0. Reduced energy per length = mean[D|a_x|^2+u n^2/2+v n^3/3] minus (g^2/2) sum_{k!=0}|n_k|^2/A. Subtract uniform energy using n>=0, mean n=n0 and cubic tangent remainder v(n-n0)^2(n+2 n0)/3; E-Euniform >= D mean|a_x|^2 + (1/2) sum_{k!=0} [u+4 v n0/3-g^2/A] |n_k|^2. For unscreened B>0 negative coefficient set bounded away from k=0 and infinity; any lower-than-uniform configuration MUST carry density variance in this finite band. If g^2/min A <=u+4 v n0/3 uniform state is a global energetic minimum. Nonlinear finite-band necessity distinct from linear instability. For any fixed bounded smooth nonconstant periodic amplitude profile, arbitrarily stretching the period gives q optimized as above, attractive term vanishes by dominated convergence (A(k^2/b^2) -> infinity for each fixed nonzero Fourier index), gradient energy vanishes and local strictly convex energy is greater than uniform. Direct dilation of nonzero fixed q gives electrostatic energy density growing as b^2. Thus PCT20 indefinite dilation mechanism fails; lower-energy patterned trial profiles exist wherever uniform state linearly unstable. Does not prove unique global period or exclude mixtures of microscopic patterns and large-scale domains, nor prove hierarchy. With screening the dilation obstruction need not hold.

Executed twice in JavaScript calculation runtime: 30 spectral configurations (plus repeated main selections), 14 projected real-amplitude relaxations with exact Fourier static q elimination (not conservative time propagation), normalized action and backtracked energy. All directional-derivative, neutrality, monotonicity, dispersion-sign and finite-band assertions passed. Random controls are homogeneous independently log-uniform coefficients rather than spatial disorder. At B=.1, unscreened, N=128/256/512 random-start candidates reached mode 5/10/20, k=.4908738521, energies .1933836052/.1933836052/.1933891564 versus uniform 1/3; largest box reached iteration cap with residual .00022443. Seed at fastest linear mode finds higher-energy stationary candidates, not unique equilibrium. Removing mediator gives mode 1, energy -1.64941627 at N=256; B=.02 gives mode 6, B=.2 mode 12, B=.4 relaxes to uniform from the tested seed. Screening kappa=2 at B=.1 restores mode 1. Alternate p=.5 and 1.5 give mode 6 and 13 at N=256. For main B=.1 fastest growth .3278429047, refined .3278594105; onset coupling varies from 1.00002824 (B=0) to 2.30590432 (B=1.6). No prime/zeta data input and no logarithmic hierarchy established. Physical prediction: independently vary charge-density conversion, permittivity, screening and elasticity; measure onset wavelength and coupling and long-wave suppression. Verify B^(1/4) onset scaling at weak unscreened repulsion, then test screening. Need independently calibrated small-strain regime and dynamic screening in real material.

Raw output:
~~~json
{"parameters":{"D":1,"u":0.5,"v":0.25,"K":1,"c":1,"g":1.6,"M":1,"n0":1,"dx":0.5},"spectral":[{"N":2048,"B":0,"s":0,"p":1,"h":0.5,"mode":105,"k":0.6442719309119693,"growth":0.40865311124723636,"first":1,"last":148,"gCritical":1.0000282370982478},{"N":2048,"B":0.02,"s":0,"p":1,"h":0.5,"mode":105,"k":0.6442719309119693,"growth":0.39356042731386814,"first":19,"last":147,"gCritical":1.167429434731126},{"N":2048,"B":0.1,"s":0,"p":1,"h":0.5,"mode":104,"k":0.6381360077604268,"growth":0.3278429046785408,"first":44,"last":140,"gCritical":1.3621549758664548},{"N":2048,"B":0.2,"s":0,"p":1,"h":0.5,"mode":104,"k":0.6381360077604268,"growth":0.22495642141462743,"first":67,"last":130,"gCritical":1.5018352135074913},{"N":2048,"B":0.4,"s":0,"p":1,"h":0.5,"mode":0,"k":0,"growth":0,"first":0,"last":0,"gCritical":1.6926650121683735},{"N":2048,"B":0.8,"s":0,"p":1,"h":0.5,"mode":0,"k":0,"growth":0,"first":0,"last":0,"gCritical":1.9525547629582747},{"N":2048,"B":1.6,"s":0,"p":1,"h":0.5,"mode":0,"k":0,"growth":0,"first":0,"last":0,"gCritical":2.305904318610286},{"N":2048,"B":0.2,"s":0.1,"p":1,"h":0.5,"mode":103,"k":0.6320000846088841,"growth":0.2308845225433599,"first":64,"last":130,"gCritical":1.4947492539653013},{"N":2048,"B":0.2,"s":0.25,"p":1,"h":0.5,"mode":102,"k":0.6258641614573416,"growth":0.25665830821070346,"first":47,"last":132,"gCritical":1.4574520552494366},{"N":2048,"B":0.2,"s":0.5,"p":1,"h":0.5,"mode":99,"k":0.607456392002714,"growth":0.3081604731335193,"first":1,"last":136,"gCritical":1.32418659716734},{"N":2048,"B":0.2,"s":1,"p":1,"h":0.5,"mode":100,"k":0.6135923151542565,"growth":0.3648542791634392,"first":1,"last":142,"gCritical":1.0954691735431141},{"N":2048,"B":0.2,"s":2,"p":1,"h":0.5,"mode":103,"k":0.6320000846088841,"growth":0.39488672314776335,"first":1,"last":146,"gCritical":1.0247228628309422},{"N":2048,"B":0.1,"s":0,"p":0.5,"h":0.5,"mode":101,"k":0.619728238305799,"growth":0.3594949018429368,"first":11,"last":142,"gCritical":1.2193771290773212},{"N":2048,"B":0.1,"s":0,"p":1.5,"h":0.5,"mode":110,"k":0.6749515466696822,"growth":0.2779595301126948,"first":73,"last":139,"gCritical":1.4662556344329623},{"N":2048,"B":0.1,"s":0,"p":2,"h":0.5,"mode":117,"k":0.7179030087304801,"growth":0.2036753462072064,"first":97,"last":136,"gCritical":1.5405583473651596},{"N":256,"B":0.1,"s":0,"p":1,"h":0.5,"mode":13,"k":0.6381360077604268,"growth":0.3278429046785408,"first":6,"last":17,"gCritical":1.3621549758664548},{"N":512,"B":0.1,"s":0,"p":1,"h":0.25,"mode":13,"k":0.6381360077604268,"growth":0.32785862685166933,"first":6,"last":17,"gCritical":1.3621573044020403},{"N":1024,"B":0.1,"s":0,"p":1,"h":0.125,"mode":13,"k":0.6381360077604268,"growth":0.32785941052639245,"first":6,"last":17,"gCritical":1.3621586120897722},{"N":1024,"B":0.07205599316428515,"s":0,"p":1,"h":0.5,"mode":58,"k":0.7117670855789375,"growth":0.46916442932744834,"first":16,"last":80,"gCritical":1.1908577335547301,"factors":[0.7205599316428515,0.7173865635512988,1.0606681313694852,1.0257026623496075]},{"N":1024,"B":0.13268011655734332,"s":0,"p":1,"h":0.5,"mode":0,"k":0,"growth":0,"first":0,"last":0,"gCritical":1.272508948157539,"factors":[1.3268011655734333,0.6529608889034487,1.0481307943463343,0.6423250035783331]},{"N":1024,"B":0.12845143708682677,"s":0,"p":1,"h":0.5,"mode":53,"k":0.6504078540635119,"growth":0.36673434496583013,"first":23,"last":70,"gCritical":1.2372664538303084,"factors":[1.2845143708682676,0.5003057684286611,1.386857757578999,0.9563261504128815]},{"N":1024,"B":0.15920173351938316,"s":0,"p":1,"h":0.5,"mode":49,"k":0.6013204688511713,"growth":0.19389276502152594,"first":33,"last":60,"gCritical":1.3153929280161953,"factors":[1.5920173351938316,0.634512793971504,1.1309579077879273,0.8743418977527199]},{"N":1024,"B":0.10008504805228535,"s":0,"p":1,"h":0.5,"mode":100,"k":1.227184630308513,"growth":1.3728434463192034,"first":10,"last":143,"gCritical":1.3354933993503126,"factors":[1.0008504805228535,0.9752502767047749,0.83946042092541,1.8175913768286784]},{"N":1024,"B":0.13965067739300518,"s":0,"p":1,"h":0.5,"mode":82,"k":1.0062913968529805,"growth":0.8008381518893934,"first":17,"last":116,"gCritical":1.632459238481806,"factors":[1.3965067739300518,1.7012039318688257,0.5023398344410664,1.4569059142264635]},{"N":1024,"B":0.053411648045979566,"s":0,"p":1,"h":0.5,"mode":85,"k":1.043106935762236,"growth":0.9038989713977325,"first":11,"last":121,"gCritical":1.1120955007553357,"factors":[0.5341164804597957,0.7399627941009008,0.5971626533135593,1.2812501657027628]},{"N":1024,"B":0.15472663844838339,"s":0,"p":1,"h":0.5,"mode":93,"k":1.141281706186917,"growth":1.288786471100394,"first":12,"last":133,"gCritical":1.5590284714895182,"factors":[1.5472663844838337,1.262740762282938,1.1320405057268481,1.9216755331846815]},{"N":1024,"B":0.10663621167034663,"s":0,"p":1,"h":0.5,"mode":73,"k":0.8958447801252144,"growth":0.7841258086138385,"first":15,"last":103,"gCritical":1.189035978679425,"factors":[1.0663621167034663,0.5470008895849826,1.132706922335907,1.281158304896923]},{"N":1024,"B":0.109641430379951,"s":0,"p":1,"h":0.5,"mode":100,"k":1.227184630308513,"growth":1.2433715786717283,"first":12,"last":142,"gCritical":1.315593082402077,"factors":[1.09641430379951,0.9541113940530928,0.6186623458270345,1.6248470783086708]},{"N":1024,"B":0.11959859789998531,"s":0,"p":1,"h":0.5,"mode":62,"k":0.760854470791278,"growth":0.5672679854926856,"first":17,"last":86,"gCritical":1.4731609436919102,"factors":[1.195985978999853,1.1291228445678725,1.2927120550182263,1.2713771492824066]},{"N":1024,"B":0.1126370614355336,"s":0,"p":1,"h":0.5,"mode":61,"k":0.7485826244881929,"growth":0.5345365387138519,"first":18,"last":84,"gCritical":1.2244901056234891,"factors":[1.126370614355336,0.5678644760731035,1.2570280919612788,1.0904720868106952]}],"equilibria":[{"N":128,"B":0.1,"s":0,"p":1,"h":0.5,"seed":1,"mode":7,"steps":176,"rejected":16,"res":8.656908836808711e-7,"maxInc":0,"initial":{"energy":0.32628758612269826,"mode":7,"k":0.6872233929727672,"centroid":0.6883211939200081,"variance":0.04999388553217084,"attractionBandFraction":1,"action":0.9999999999999997},"final":{"energy":0.27559187004865027,"mode":7,"k":0.6872233929727672,"centroid":0.7085641335061559,"variance":0.6821265127052444,"attractionBandFraction":0.9989111753222016,"action":1.0000000000000002}},{"N":128,"B":0.1,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":1934,"rejected":192,"res":9.980351971378554e-7,"maxInc":6.369904603786836e-14,"initial":{"energy":0.3618548515674639,"mode":50,"k":4.908738521234052,"centroid":3.2566964821824897,"variance":0.011899826142823427,"attractionBandFraction":0.22788562646570587,"action":1.0000000000000007},"final":{"energy":0.19338360517679512,"mode":5,"k":0.4908738521234052,"centroid":0.5345238901163437,"variance":1.0750493959222434,"attractionBandFraction":0.9979753743746304,"action":1.0000000000000004}},{"N":256,"B":0.1,"s":0,"p":1,"h":0.5,"seed":1,"mode":13,"steps":157,"rejected":14,"res":8.371181932955343e-7,"maxInc":0,"initial":{"energy":0.3247858962725342,"mode":13,"k":0.6381360077604268,"centroid":0.6391553943542931,"variance":0.049993885532170906,"attractionBandFraction":1,"action":1.0000000000000007},"final":{"energy":0.24976703947433904,"mode":13,"k":0.6381360077604268,"centroid":0.6663494399061556,"variance":0.8003413369688875,"attractionBandFraction":0.9986627557734389,"action":1.0000000000000002}},{"N":256,"B":0.1,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":6504,"rejected":649,"res":9.98691297150649e-7,"maxInc":9.386935673205699e-14,"initial":{"energy":0.3589465885191827,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.23814707726587778,"action":1.0000000000000007},"final":{"energy":0.19338360522194417,"mode":10,"k":0.4908738521234052,"centroid":0.5345238900925915,"variance":1.0750493958706173,"attractionBandFraction":0.9979753743873042,"action":0.9999999999999998}},{"N":512,"B":0.1,"s":0,"p":1,"h":0.5,"seed":1,"mode":26,"steps":157,"rejected":14,"res":8.352219555814753e-7,"maxInc":0,"initial":{"energy":0.3247858962725346,"mode":26,"k":0.6381360077604268,"centroid":0.6391553943542931,"variance":0.04999388553217094,"attractionBandFraction":1,"action":1.000000000000001},"final":{"energy":0.24976703947434042,"mode":26,"k":0.6381360077604268,"centroid":0.6663494399062913,"variance":0.8003413369709088,"attractionBandFraction":0.9986627557734823,"action":1}},{"N":512,"B":0.1,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":9000,"rejected":898,"res":0.00022443058683628355,"maxInc":0,"initial":{"energy":0.3610465495669921,"mode":106,"k":2.6016314162540475,"centroid":3.0331230596381364,"variance":0.012623150600296945,"attractionBandFraction":0.2082924873185371,"action":0.9999999999999999},"final":{"energy":0.1933891564037282,"mode":20,"k":0.4908738521234052,"centroid":0.534520991109601,"variance":1.0750430757721272,"attractionBandFraction":0.9979816963408701,"action":0.9999999999999998}},{"N":256,"B":0,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":9000,"rejected":900,"res":0.000005830846161782738,"maxInc":9.614531393253856e-14,"initial":{"energy":0.35822818052673205,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.25795469321203934,"action":1.0000000000000007},"final":{"energy":-1.6494162702251498,"mode":1,"k":0.04908738521234052,"centroid":0.1174653104859258,"variance":4.603689069869615,"attractionBandFraction":0.9994162558516687,"action":1.0000000000000004}},{"N":256,"B":0.02,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":9000,"rejected":899,"res":0.0000024428134722500897,"maxInc":9.25370891025068e-14,"initial":{"energy":0.35854925870114984,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.24501263331899714,"action":1.0000000000000007},"final":{"energy":-0.24908759810904937,"mode":6,"k":0.2945243112740431,"centroid":0.40332795778948,"variance":2.1578803560687425,"attractionBandFraction":0.9934551860241885,"action":1.0000000000000002}},{"N":256,"B":0.2,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":5956,"rejected":594,"res":9.972555175333418e-7,"maxInc":9.442446824436956e-14,"initial":{"energy":0.35921883165134855,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.2281997757592362,"action":1.0000000000000007},"final":{"energy":0.30936473208545284,"mode":12,"k":0.5890486225480862,"centroid":0.5980643220743087,"variance":0.529953503780488,"attractionBandFraction":0.9985931208527029,"action":1.0000000000000002}},{"N":256,"B":0.4,"s":0,"p":1,"h":0.5,"seed":2,"mode":0,"steps":282,"rejected":27,"res":9.821665275064775e-7,"maxInc":3.4083846855992306e-14,"initial":{"energy":0.359538464242092,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.19801328859785278,"action":1.0000000000000007},"final":{"energy":0.33333333333595216,"mode":14,"k":0.6872233929727672,"centroid":0.6654594083046343,"variance":3.902830068683888e-11,"attractionBandFraction":0.9999118219538248,"action":1.000000000000001}},{"N":256,"B":0.1,"s":0.5,"p":1,"h":0.5,"seed":2,"mode":0,"steps":9000,"rejected":899,"res":0.0002762934377110581,"maxInc":0,"initial":{"energy":0.3585616390199801,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.25795469321203934,"action":1.0000000000000007},"final":{"energy":-0.250826371364719,"mode":6,"k":0.2945243112740431,"centroid":0.2780384762561656,"variance":2.3863966456479324,"attractionBandFraction":0.9989029555278642,"action":0.9999999999999993}},{"N":256,"B":0.1,"s":2,"p":1,"h":0.5,"seed":2,"mode":0,"steps":9000,"rejected":900,"res":0.0000059162653486140045,"maxInc":9.880984919163893e-14,"initial":{"energy":0.35827320877480634,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.25795469321203934,"action":1.0000000000000007},"final":{"energy":-1.5140604951553511,"mode":1,"k":0.04908738521234052,"centroid":0.11542471586330108,"variance":4.453894409631521,"attractionBandFraction":0.999453611368296,"action":0.9999999999999999}},{"N":256,"B":0.1,"s":0,"p":0.5,"h":0.5,"seed":2,"mode":0,"steps":9000,"rejected":898,"res":0.00004566804929980442,"maxInc":0,"initial":{"energy":0.35865489580757476,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.25795469321203934,"action":1.0000000000000007},"final":{"energy":-0.10398469175210591,"mode":6,"k":0.2945243112740431,"centroid":0.3847224344094161,"variance":1.9311881684223722,"attractionBandFraction":0.9945569411484273,"action":0.9999999999999992}},{"N":256,"B":0.1,"s":0,"p":1.5,"h":0.5,"seed":2,"mode":0,"steps":5288,"rejected":527,"res":9.827201019229941e-7,"maxInc":7.716050021144838e-14,"initial":{"energy":0.359208169870773,"mode":47,"k":2.3071071049800045,"centroid":3.043050579868179,"variance":0.011764494878315209,"attractionBandFraction":0.21671928715441421,"action":1.0000000000000007},"final":{"energy":0.29233716352407596,"mode":13,"k":0.6381360077604268,"centroid":0.6538817656157367,"variance":0.6260356362367286,"attractionBandFraction":0.9987454098645736,"action":1.0000000000000013}}]}
~~~

Reproduction (save as pct21.js; Node):
~~~javascript
function experiment(){
 const D=1,u=.5,v=.25,K=1,c=1,g=1.6,M=1,n0=1,dx=.5;
 function assert(x,msg){if(!x)throw Error(msg)}
 function fft(re,im,inv=false){let N=re.length;for(let i=1,j=0;i<N;i++){let b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}for(let len=2;len<=N;len*=2){let a=(inv?2:-2)*Math.PI/len,cr=Math.cos(a),ci=Math.sin(a);for(let i=0;i<N;i+=len){let wr=1,wi=0;for(let j=0;j<len/2;j++){let x=i+j,y=x+len/2,tr=wr*re[y]-wi*im[y],ti=wr*im[y]+wi*re[y];re[y]=re[x]-tr;im[y]=im[x]-ti;re[x]+=tr;im[x]+=ti;let old=wr;wr=wr*cr-wi*ci;wi=old*ci+wi*cr}}}if(inv)for(let i=0;i<N;i++){re[i]/=N;im[i]/=N}}
 function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
 const z=(j,N,h=dx)=>4*Math.sin(Math.PI*j/N)**2/h**2;
 function A(z,B,s,p,K1=K,c1=c){return K1+c1*z+(B===0?0:B/(z+s*s)**p)}
 function rates(z,B,s,p,K1=K,c1=c,g1=g){let a=D*z*(D*z+2*n0*(u+2*v*n0)),b=z*A(z,B,s,p,K1,c1)/M,off=2*D*g1*g1*n0*z*z/M;let low=(a+b-Math.hypot(a-b,2*Math.sqrt(off)))/2;return Math.sqrt(Math.max(0,-low))}
 function spectrum(N,B,s=0,p=1,h=dx,K1=K,c1=c,g1=g){let max=0,mode=0,first=0,last=0,threshold=Infinity;for(let j=1;j<=N/2;j++){let Z=z(j,N,h),f=(D*Z+2*n0*(u+2*v*n0))*A(Z,B,s,p,K1,c1)/(2*n0);threshold=Math.min(threshold,Math.sqrt(f));let r=rates(Z,B,s,p,K1,c1,g1);assert((r>1e-8)===(f<g1*g1-1e-9),"dispersion sign");if(r>1e-8){if(!first)first=j;last=j}if(r>max){max=r;mode=j}}return {N,B,s,p,h,mode,k:mode*2*Math.PI/(N*h),growth:max,first,last,gCritical:threshold}}
 function relax(N,B,s=0,p=1,seed=1,mode=0,h=dx){let ran=rng(seed),a=Float64Array.from({length:N},(_,i)=>1+(mode?.16*Math.cos(2*Math.PI*mode*i/N):.10*(2*ran()-1)));let inv=Float64Array.from({length:N},(_,j)=>j?1/A(z(j,N,h),B,s,p):0);
 const norm=b=>{let x=Math.sqrt(b.reduce((s,t)=>s+t*t,0)/(N*n0));for(let i=0;i<N;i++)b[i]/=x;return b};
 function obs(a){let n=Float64Array.from(a,x=>x*x),q=n.slice(),im=new Float64Array(N);fft(q,im);for(let i=0;i<N;i++){q[i]*=g*inv[i];im[i]*=g*inv[i]}fft(q,im,true);let E=0,G=new Float64Array(N),dot=0,Q=0;for(let i=0;i<N;i++){let j=(i+1)%N,k=(i+N-1)%N;E+=D*((a[j]-a[i])/h)**2+u*n[i]**2/2+v*n[i]**3/3-g*q[i]*n[i]/2;G[i]=-D*(a[j]+a[k]-2*a[i])/h**2+(u*n[i]+v*n[i]**2-g*q[i])*a[i];dot+=G[i]*a[i];Q+=q[i]}assert(Math.abs(Q/N)<1e-10,"neutrality");for(let i=0;i<N;i++)G[i]-=dot/(N*n0)*a[i];return [E/N,G]}
 function summary(a,e){let re=Float64Array.from(a,x=>x*x-n0),im=new Float64Array(N);fft(re,im);let jmax=1,tot=0,bad=0,centroid=0;for(let j=1;j<=N/2;j++){let w=(re[j]**2+im[j]**2)*(j===N/2?1:2);tot+=w;centroid+=w*j;if(w/(j===N/2?1:2)>re[jmax]**2+im[jmax]**2)jmax=j;if(g*g*inv[j]>u+4*v*n0/3)bad+=w}return {energy:e,mode:jmax,k:2*Math.PI*jmax/(N*h),centroid:centroid/Math.max(tot,1e-30)*2*Math.PI/(N*h),variance:tot/N**2,attractionBandFraction:bad/Math.max(tot,1e-30),action:a.reduce((s,x)=>s+x*x,0)/N}}
 norm(a);let [e,G]=obs(a),initial=summary(a,e);
 let dir=Float64Array.from(a,()=>2*ran()-1),eps=1e-5,plus=norm(a.map((x,i)=>x+eps*dir[i])),minus=norm(a.map((x,i)=>x-eps*dir[i]));assert(Math.abs((obs(plus)[0]-obs(minus)[0])/(2*eps)-2*G.reduce((s,x,i)=>s+x*dir[i],0)/N)<1e-7,"gradient");
 let dt=.05,steps=0,maxInc=0,res=Infinity,rejected=0;for(;steps<9000;steps++){res=Math.sqrt(G.reduce((s,x)=>s+x*x,0)/N);if(res<1e-6)break;let b=norm(a.map((x,i)=>x-dt*G[i])),[ee,GG]=obs(b);if(ee>e+1e-13){dt*=.5;rejected++;continue}maxInc=Math.max(maxInc,ee-e);a=b;e=ee;G=GG;dt=Math.min(.25,dt*1.08)}
 let final=summary(a,e);assert(Math.abs(final.action-n0)<1e-12&&maxInc<1.1e-13&&final.energy<=initial.energy+1e-12,"relax conservation");if(final.energy<u*n0*n0/2+v*n0**3/3-1e-8)assert(final.attractionBandFraction>0,"finite band necessity");
 return {N,B,s,p,h,seed,mode,steps,rejected,res,maxInc,initial,final}
 }
 let spectral=[];for(let B of [0,.02,.1,.2,.4,.8,1.6])spectral.push(spectrum(2048,B));for(let s of [.1,.25,.5,1,2])spectral.push(spectrum(2048,.2,s));for(let p of [.5,1.5,2])spectral.push(spectrum(2048,.1,0,p));for(let h of [.5,.25,.125])spectral.push(spectrum(Math.round(128/h),.1,0,1,h));let ran=rng(77);for(let i=0;i<12;i++){let factors=Array.from({length:4},()=>Math.exp(1.4*(ran()-.5)));spectral.push({...spectrum(1024,.1*factors[0],0,1,dx,K*factors[1],c*factors[2],g*factors[3]),factors})}
 let equilibria=[];for(let N of [128,256,512]){let m=spectrum(N,.1).mode;equilibria.push(relax(N,.1,0,1,1,m));equilibria.push(relax(N,.1,0,1,2,0));}for(let B of [0,.02,.2,.4])equilibria.push(relax(256,B,0,1,2,0));for(let s of [.5,2])equilibria.push(relax(256,.1,s,1,2,0));for(let p of [.5,1.5])equilibria.push(relax(256,.1,0,p,2,0));
 return {parameters:{D,u,v,K,c,g,M,n0,dx},spectral,equilibria}
}
console.log(JSON.stringify(experiment()));
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact identities and executed finite-model calculations. Conventional frustrated phase separation, not a fundamental discovery, universal critical-line selector or RH proof. Manager handoff: PCT21 supplies finite-band energy necessity distinct from fastest-growing mode and material-dependent onset. Review residuals; do not elevate finite-box relaxed profiles to certified global minimizers. P1 remains OPEN. Next distinct investigation: test whether multiple dynamical competing length scales from independently coupled mediators can produce scale ratios robust to independent coefficient changes against single-mediator and screened controls; no imposed geometric progression or fitted targets. If only ordinary parameter-dependent scales occur, retire family and pivot to different independent physical mechanism. No routine notification. Independent audit requested.


## PCT22 — 2026-12-02: finite mediator rank bounds independently unstable spatial bands

Hypothesis: reciprocal coupling of a condensate to multiple conserved neutral material strains might select a robust logarithmic wavelength hierarchy, despite PCT21's material-dependent single scale. Preflight: AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md latest Critical Threshold assignment, OBLIGATIONS.md, PCT21 commit ec5ebb5625685f6523c61b5493852ffa67429ff1 and owned file read. No other lane or historical work changed. Known multiple-scale pattern physics includes Lifshitz–Petrich (https://arxiv.org/abs/cond-mat/9704060), Barkan–Diamant–Lifshitz (https://arxiv.org/abs/1005.5257), Ratliff et al. (https://doi.org/10.1103/PhysRevLett.123.148004); no priority claim for the following narrower bound.

Model: homogeneous periodic or infinite medium, fixed mean density n0=1 in dimensionless units. Each neutral strain is a conserved spatial derivative of displacement; zero modes excluded. For a real Fourier component z=k²>0, density perturbation x and m strains q, potential energy V=(a x²+q^T A q−2x g^T q)/2, a=a0+D z/2 with a0,D>0, A=K+Cz+B/z, with B,C,K real SPD matrices. B/z is unscreened neutral field energy from eliminating the Gauss-law field; K,C local elastic and gradient stiffnesses. Kinetic energy p^T L p/2, L=diag(2Dz,z/M_j), M_j>0. Hamilton equations u_dot=L p, p_dot=−H u, u=(x,q), H=[[a,−g^T],[−g,A]]. This follows from canonical phase-density wave dynamics and longitudinal displacement momentum. Energy conserved; with p_dot=−Hu−G Lp, G PSD, E_dot=−(Lp)^T G Lp. Positive definite H gives linear energy stability per mode. Indefinite H is already unstable without dissipation. Dimensional restoration: z units length^-2, C units K length², B units K/length², a density stiffness, g mixed stiffness. g^T A^-1 g/a is dimensionless; rates use specified inertia and time unit. No lab calibration. No arithmetic input.

Exact finite-band theorem: complete the square to obtain H congruent to diag(a−g^T A^-1 g,A). Thus instability iff a−g^T A^-1 g<0, since L positive and L^(1/2) H L^(1/2) symmetric. At most one negative squared frequency per k. Put Q(z)=B+Kz+Cz². Sign equals that of polynomial P(z)=a(z)det Q(z)−z g^T adj Q(z)g, exact degree 2m+1, leading coefficient D det C/2>0, P(0)=a0 det B>0, and positive for sufficiently large z. Each connected negative interval consumes two positive roots counted with multiplicity: a shared zero separating adjacent negative intervals has multiplicity at least two. Therefore at most m disconnected unstable wavenumber bands for k>0, including coupled non-diagonal positive matrices. No finite m in this constitutive class generates infinitely many disjoint unstable bands accumulating at zero or infinity. This bounds *linear onset of uniform state*, not nonlinear equilibrium, harmonics, cascades, arbitrary nonlocal kernels or infinite channels. Common screening s replaces Q by (z+s²)(K+Cz)+B and the numerator z by z+s²; at most m+1 negative intervals even if one begins at zero. Fractional power controls are numerical only. No RH conclusion.

Dynamic negative eigenvalue −gamma² obtained by secular equation a+gamma²/L00−g^T(A+gamma² diag(1/Ljj))^-1 g=0, strictly increasing in gamma². Initialize its configuration eigenvector and zero momentum so x(t)=cosh(gamma t), integrate Hamilton equations using Störmer–Verlet at two resolutions. Scaling all g by r multiplies static susceptibility ratio by r²; critical coupling is inverse square root of its supremum, hence material-dependent. Isolated unscreened mediator peaks with weak D are near z_j=sqrt(B_j/C_j), k ratio approximately (B2 C1/(B1 C2))^(1/4). Baseline deliberately separated ordinary material scales, not a prediction or fit to golden or zeta targets.

Executed in Code Mode V8: 2 baseline resolutions, 4 conservative trajectories, 14 deterministic controls, 120 random SPD matrix configurations (2–6 coupled mediators), 80 independent factor-of-two coefficient perturbations. All scripted assertions succeeded. Baseline peak k ratio 30.78346; independent perturbations retain two bands in 23/80, with ratios 20.86466–42.50908; 43/80 have one band, 14/80 none. Generic random matrices with exactly two detected bands have ratios 3.68673–44.42773. Single channels each yield one band. Changing B2 by factor 0.1 gives ratio 17.24783, by factors 10 or 100 removes second band. Fractional-power controls each one band. Screened low-k peaks near scan edge are not finite-scale evidence. Finite grid counts are lower bounds on true counts; exact theorem supplies upper bound. Peak susceptibility is not necessarily fastest growth. Growth rates 0.006635275119 and 0.241295004461 measured within relative 1.1e-8 at finer step; maximum relative energy drift 4.655e-5 at fine resolution versus 1.862e-4 coarse. No laboratory or CI run claimed.

Receipt:
~~~json
{"base":{"K":[[0.02,0],[0,0.02]],"C":[[1,0],[0,1]],"B":[[0.0001,0],[0,100]],"g":[0.232379000772445,5.19874984972332],"a0":1,"D":0.01,"M":[1,1],"s":0,"p":1},"baseline":{"bands":[{"lo":0.003248768383370232,"hi":0.031128920656110757,"peak":0.01003926783529314,"r":1.3526402233985282,"k":0.10019614680861305},{"lo":4.521405283814591,"hi":19.544097700542906,"peak":9.513424375754811,"r":1.2925073438655301,"k":3.0843839540100726}],"max":1.3526392853194802,"scaleRatio":30.783458768146293},"refined":{"bands":[{"lo":0.003248768383370232,"hi":0.031234093515472836,"peak":0.010039267986715174,"r":1.3526402233985282,"k":0.10019614756424108},{"lo":4.506180602432433,"hi":19.544097700542906,"peak":9.513424413348439,"r":1.2925073438655301,"k":3.0843839601042604}],"max":1.3526402233129429,"scaleRatio":30.783458596815787},"dynamics":[{"z":0.01003926783529314,"steps":4000,"rate":0.0066352751191286275,"measured":0.0066352748426588585,"relativeEnergyDrift":0.0001861848339138729},{"z":0.01003926783529314,"steps":8000,"rate":0.0066352751191286275,"measured":0.006635275050011186,"relativeEnergyDrift":0.00004654621979915041},{"z":9.513424375754811,"steps":4000,"rate":0.24129500446139024,"measured":0.24129499440743266,"relativeEnergyDrift":0.00018618483345318198},{"z":9.513424375754811,"steps":8000,"rate":0.24129500446139024,"measured":0.24129500194790096,"relativeEnergyDrift":0.000046546226676782824}],"control":[{"kind":"B2","factor":0.01,"bands":[{"lo":0.0028196507097797727,"hi":24.089952157889805,"peak":0.9910886692549704,"r":13.366338584615201,"k":0.9955343636735853}],"max":13.366338572299927,"scaleRatio":null},{"kind":"B2","factor":0.1,"bands":[{"lo":0.003205231299265784,"hi":0.03734785164396541,"peak":0.010425376682555616,"r":1.3775184471097763,"k":0.1021047338890593},{"lo":0.3148088080484504,"hi":23.607330220238556,"peak":3.101422282012882,"r":4.21106953057653,"k":1.7610855407994472}],"max":4.211068158761725,"scaleRatio":17.247834392408624},{"kind":"B2","factor":1,"bands":[{"lo":0.003248768383370232,"hi":0.031128920656110757,"peak":0.01003926783529314,"r":1.3526402233985282,"k":0.10019614680861305},{"lo":4.521405283814591,"hi":19.544097700542906,"peak":9.513424375754811,"r":1.2925073438655301,"k":3.0843839540100726}],"max":1.3526392853194802,"scaleRatio":30.783458768146293},{"kind":"B2","factor":10,"bands":[{"lo":0.0032707581896782335,"hi":0.030711758742191904,"peak":0.01000300519193192,"r":1.35020279024151,"k":0.10001502483093189}],"max":1.35020150979123,"scaleRatio":null},{"kind":"B2","factor":100,"bands":[{"lo":0.0032707581896782335,"hi":0.030711758742191904,"peak":0.009999400439146544,"r":1.3499595302358638,"k":0.09999700215079722}],"max":1.3499577315122113,"scaleRatio":null},{"kind":"single","i":0,"bands":[{"lo":0.0032707581896782335,"hi":0.030711758742191904,"peak":0.009999000299964955,"r":1.3499325067489876,"k":0.0999950013748935}],"max":1.3499306450286144,"scaleRatio":null},{"kind":"single","i":1,"bands":[{"lo":4.613839682733214,"hi":19.41269974998335,"peak":9.5535957309216,"r":1.287112154020705,"k":3.09088914892165}],"max":1.2871118304729188,"scaleRatio":null},{"kind":"screen","s":0.02,"bands":[{"lo":0.0028006937678817304,"hi":0.031128920656110757,"peak":0.009638472222431856,"r":1.3662785320116393,"k":0.09817572114546375},{"lo":4.521405283814591,"hi":19.544097700542906,"peak":9.51303024562519,"r":1.2925357233075745,"k":3.084320062124745}],"max":1.3662779086868637,"scaleRatio":31.416321939258374},{"kind":"screen","s":0.1,"bands":[{"lo":1e-7,"hi":0.03219678444251379,"peak":0.000021842638493912945,"r":1.8027055447341722,"k":0.004673610862482342},{"lo":4.49100718628943,"hi":19.544097700542906,"peak":9.503570103098946,"r":1.2932171759915017,"k":3.0827860942820777}],"max":1.8027055447040616,"scaleRatio":659.6154846842953},{"kind":"screen","s":0.5,"bands":[{"lo":1e-7,"hi":0.03811138112228267,"peak":1.0000000000000918e-7,"r":2.7146100160195137,"k":0.00031622776601685247},{"lo":4.1980429256639855,"hi":19.544097700542906,"peak":9.267038690762037,"r":1.310472226498033,"k":3.0441811199010544}],"max":2.7146100160195137,"scaleRatio":9626.54594896902},{"kind":"screen","s":2,"bands":[{"lo":1e-7,"hi":20.35137468173687,"peak":1.0000000000000918e-7,"r":3.776831595437423,"k":0.00031622776601685247}],"max":3.776831595437423,"scaleRatio":null},{"kind":"power","p":0.5,"bands":[{"lo":0.000008640192878152562,"hi":0.03635355401559122,"peak":0.0013934198768354054,"r":2.2533119499414433,"k":0.03732853970938865}],"max":2.253310926927316,"scaleRatio":null},{"kind":"power","p":1.5,"bands":[{"lo":2.5482967479793466,"hi":23.29096592460546,"peak":7.233680810483385,"r":2.111777400011224,"k":2.6895502989316604}],"max":2.111768913663893,"scaleRatio":null},{"kind":"power","p":2,"bands":[{"lo":1.9854162060207066,"hi":23.927991734281377,"peak":5.758272827842473,"r":2.996364422458793,"k":2.3996401454890006}],"max":2.996361137347295,"scaleRatio":null}],"counts":{"2:1":17,"3:1":19,"4:1":19,"5:2":4,"6:1":22,"4:3":1,"5:1":20,"2:0":6,"4:2":4,"3:2":5,"6:2":2,"2:2":1},"randomRatioRange":[3.6867288137725787,44.42772506395947],"jitterCounts":[14,43,23],"jitterRatioRange":[20.86465522438381,42.50908282798691],"random":[{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":2,"scaleRatio":16.042481043406283},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":3,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":0,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":2,"scaleRatio":12.634306698008833},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":2,"scaleRatio":44.42772506395947},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":2,"scaleRatio":3.6867288137725787},{"n":4,"count":2,"scaleRatio":16.067405283065675},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":2,"scaleRatio":15.22835763564179},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":2,"scaleRatio":6.692893812163324},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":2,"scaleRatio":7.4674631055138105},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":0,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":2,"scaleRatio":6.917328725752579},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":0,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":2,"scaleRatio":21.6985807027338},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":2,"scaleRatio":7.52199933789616},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":2,"scaleRatio":20.684147614057434},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":0,"scaleRatio":null},{"n":3,"count":2,"scaleRatio":42.11208544086223},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":0,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":2,"scaleRatio":25.49321396177928},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":2,"scaleRatio":23.641105979047744},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":0,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":2,"scaleRatio":25.070090549550628},{"n":6,"count":1,"scaleRatio":null},{"n":2,"count":1,"scaleRatio":null},{"n":3,"count":1,"scaleRatio":null},{"n":4,"count":1,"scaleRatio":null},{"n":5,"count":1,"scaleRatio":null},{"n":6,"count":1,"scaleRatio":null}],"jitter":[{"f":[0.7113708494478108,0.7932135432368267,1.9312452464034648,0.5726302965699156,1.8810691182383006,1.9959780708086408,0.6952867174184467,1.5308347904854351],"count":1,"scaleRatio":null},{"f":[0.5469947228128692,0.9642071567231998,0.7055444931976493,1.3411799900180457,0.7456583201159678,1.2260405255227258,0.9453466079318223,1.9263433147687041],"count":2,"scaleRatio":30.226455463507506},{"f":[1.1115681683395175,0.5135050971963498,0.6132376652366376,1.3240220963819351,0.9450432066682191,1.0806043057646122,1.1311279470713616,0.9855029769119558],"count":2,"scaleRatio":20.9903441023564},{"f":[1.3976960366438562,1.2724000169775793,0.9713308151269349,1.0536367216068614,1.1973384805462015,0.842571663940609,1.4931409515989746,0.5386821671959077],"count":1,"scaleRatio":null},{"f":[1.1880829611823787,1.5269529785795004,1.0315046703379125,1.468148910176559,1.4134396323342897,1.3588249641956425,0.5482733021838472,1.4980821817849233],"count":1,"scaleRatio":null},{"f":[1.8824305267242227,1.286652525589728,0.5737942190119565,0.5078787521966837,1.4506141712496308,1.8196831351510796,0.7056809885551627,1.9402515363153958],"count":1,"scaleRatio":null},{"f":[1.0083746124041093,0.7269347797873491,1.8916152323004103,1.6578868196151235,1.2523466555754916,0.8818005312457105,0.7327578696016244,1.5612735451533604],"count":1,"scaleRatio":null},{"f":[0.7175605789375904,1.1432698039095488,0.9715901418336309,0.5426508678116884,0.7288592734093547,1.0083406291663173,1.525069182403075,0.7658611143056814],"count":1,"scaleRatio":null},{"f":[0.8948178211212522,1.2701566624414258,1.2620592503957997,1.0583950888348501,1.870495882491632,1.9490550379715341,0.5932513063737359,0.5820866229215397],"count":0,"scaleRatio":null},{"f":[0.6624368409749875,1.9420104473601285,0.9911272491913077,1.2675204635924873,0.524129025961133,0.5134748337198448,0.8487856954370951,1.083365249839348],"count":1,"scaleRatio":null},{"f":[0.9559850004270368,1.0218184918656894,1.022538672885607,0.967248913667262,0.5772062733691321,1.5316982594554933,0.5991679459985153,1.2702576627543196],"count":1,"scaleRatio":null},{"f":[0.6083023524720685,0.8869804307056622,1.590193797296116,1.9003414493444424,0.5632773825016939,1.2865604546242384,0.638013258854796,0.7178838854881552],"count":0,"scaleRatio":null},{"f":[0.9548698654453591,0.5802638376035428,0.8094050207304557,0.996128456111631,0.6135815496340115,1.5781069605447575,1.4044644248568603,0.5540659947710347],"count":1,"scaleRatio":null},{"f":[0.5405677043208756,0.5530417198536316,0.7839298730904464,0.6972569439858984,0.8816524002189748,1.0816302058278413,1.9055746039443038,0.520059845777453],"count":1,"scaleRatio":null},{"f":[1.4403478915418015,0.5940869919779499,0.7487561737400741,1.2341184359664477,0.9594599825929191,0.5913730697628855,1.2378654387225874,0.9841804676352642],"count":2,"scaleRatio":21.825429092483304},{"f":[0.82611430661453,0.7350232915448079,0.6853368240608955,0.5408836977711804,1.409591269131894,0.591836602152942,0.8993686042311962,1.16974253738998],"count":2,"scaleRatio":31.45969845272963},{"f":[0.5313105724534941,0.6360342358627723,0.5550836052409758,0.7259351031597752,1.1911222540255988,0.9393427846868898,0.5712630981589522,1.4400139606450348],"count":1,"scaleRatio":null},{"f":[1.3585782729176619,0.5452009713377307,1.091411550110238,0.739676426634969,0.8959454623710633,1.585160457567862,0.9111482926338169,1.9241747702885617],"count":2,"scaleRatio":26.719092657285987},{"f":[0.6143319425260675,0.8182091461053197,0.7997082023408645,0.5161540603889483,0.6175203163795422,1.6486415593749901,0.6369913126425901,0.972967376248284],"count":1,"scaleRatio":null},{"f":[1.633968153952472,1.3831558763841951,0.892682626260083,0.6260138850622831,0.6032678510651189,1.2908119417266928,0.8653683387694076,0.7890519282282761],"count":1,"scaleRatio":null},{"f":[1.7011744585074287,1.5698643705117812,1.8507678590501182,1.9861746819283586,0.8455997379413159,0.6505420654746857,0.6324101682593036,0.5143809472192917],"count":0,"scaleRatio":null},{"f":[0.818004124596438,0.9166927529587314,0.7160912173676764,0.8455846733864216,1.5134088872244738,1.4643862211293481,1.0678622248792224,0.6942596467118568],"count":1,"scaleRatio":null},{"f":[1.584815824798627,0.8210816550845679,0.7474390974220723,1.3873678702161618,0.7006269377388348,1.2794489480176792,1.6236339048619728,1.1882973997472464],"count":2,"scaleRatio":22.382862710546743},{"f":[1.0024699211001962,1.3497241484718565,0.7023231881641282,0.5884177926899014,0.7911530208580708,1.6665149634994694,0.7258015085243319,1.213359822219478],"count":1,"scaleRatio":null},{"f":[0.6330751545172351,1.7591383768799254,1.1875918045475489,0.7897575187639146,0.5753036793582589,1.0081919812201998,1.4865638804037102,0.9405671229813766],"count":1,"scaleRatio":null},{"f":[0.5504632145528233,0.5564871945612441,1.0570060585959495,0.5948416126534051,0.9684127365852746,1.8779062233418558,0.8693671680094158,1.8295366762836107],"count":2,"scaleRatio":35.3870341520398},{"f":[0.9669936368232586,0.6347394807824932,0.8174511298196939,0.9378141421916663,1.0568654267187358,0.8288043103059697,1.2548087622819801,1.2543254916018267],"count":2,"scaleRatio":26.821675060748362},{"f":[0.6092048790289357,1.0722186516577628,1.189289734603583,1.4667310537034595,1.179627327213543,1.5459333998444196,1.0679171924364812,0.5289006088944241],"count":1,"scaleRatio":null},{"f":[1.0614168833418,0.6202022845099299,0.8280769360094581,0.9243222756800306,0.6513524801870034,0.5107699441519009,1.1403446484121529,0.9255661670640525],"count":2,"scaleRatio":26.25738870757169},{"f":[1.8098694463376857,0.7099800878120047,1.1670588186549136,0.6010411359454685,1.1343487901636227,1.1182801468379868,0.8783403396028506,0.9305075913146181],"count":1,"scaleRatio":null},{"f":[0.6545684460707875,1.3736652453731204,0.7794424450795643,0.8160091424080328,1.0592521488304436,1.6329705456194183,0.9077014173440899,0.5784964195661427],"count":1,"scaleRatio":null},{"f":[1.0973319748284678,1.870795901181101,1.075793342848804,0.5055293258869497,0.9832349717427423,0.75996323708612,0.5464373162698165,0.7516104766691599],"count":0,"scaleRatio":null},{"f":[0.5688107309307676,0.6554976469427457,1.973944506296761,0.5148731550877634,1.4120427178831378,0.9610898584443123,0.5531503406992251,0.5957665076747191],"count":0,"scaleRatio":null},{"f":[1.861036775514786,1.190287563758117,1.4285218598194733,0.5201667175225855,0.9735101668683132,1.005687449743759,0.77516593654434,0.8929729185371084],"count":1,"scaleRatio":null},{"f":[1.0802868951167075,1.6242816593525125,1.0759771407144376,0.5975631596866655,0.9343267303154689,0.6770982856424319,1.4950188708359984,0.6813271434886774],"count":1,"scaleRatio":null},{"f":[1.026767631081325,0.5194145955596107,0.5750905932849255,1.314464492293817,1.1941132780196708,1.4195615363148046,1.9441837200371028,0.9043196434348844],"count":2,"scaleRatio":20.86465522438381},{"f":[0.8291169775438749,1.0628010234184222,1.76245648096433,0.7217308669778616,1.1171773703401142,1.4490596386972971,1.036268640840231,0.8812233490561634],"count":2,"scaleRatio":40.84131604497092},{"f":[0.5743709479665815,0.704445124960289,0.8004027996391363,0.9398542479758359,1.2987375890061221,0.6747814004968903,0.6629036282798991,1.4278362019317048],"count":1,"scaleRatio":null},{"f":[1.1190001681205155,0.7039880366911775,1.9896889639988475,1.9685106326688289,0.6365819882172311,1.2718223218557516,0.6716633205605096,0.5408872781108762],"count":0,"scaleRatio":null},{"f":[1.3114176751237911,0.7314863061599555,0.8959453970150438,1.403914607713712,1.824695749183747,0.6859145410801379,1.4800982157407978,1.3829922367607916],"count":2,"scaleRatio":23.79408397681148},{"f":[0.8191693645403598,1.1624229221814315,0.5757122360383528,1.719557626011939,0.6518565943095266,1.835878120626497,0.563809282818506,1.9009021558490815],"count":1,"scaleRatio":null},{"f":[0.7655952686912122,1.0871925346484772,1.5113410356407784,0.5519367592223415,1.8932244014508337,1.622398221730156,0.9603565879310976,1.2136251940456142],"count":1,"scaleRatio":null},{"f":[1.403948035189298,1.0315514019441496,0.6352473393488554,1.2448261646218894,0.7793380802358417,1.1058127987588975,1.9892157870794402,0.8832782674565683],"count":1,"scaleRatio":null},{"f":[1.407467343424165,1.1181547326502579,1.3971797436107396,0.5483170082678179,1.0037061015734683,0.9078391558418671,0.748329828355367,1.458164794994788],"count":1,"scaleRatio":null},{"f":[1.0248339809628568,1.2963006657884835,0.5991097935409421,0.6007724885770083,1.5023605638867286,0.6227205010867263,1.351425984579744,0.6855705356814451],"count":1,"scaleRatio":null},{"f":[0.9285669250794781,0.8679685001204449,1.2328467187641845,1.0726238081142663,0.7023097686902839,0.6373932360635601,1.6234336286253217,1.0113079197361352],"count":2,"scaleRatio":31.369514251848695},{"f":[1.9291812401571815,0.632857580682086,0.6437752943214804,0.8434622208444594,0.6606580057291349,0.8842620054838373,0.7222415393558055,1.6357008034964422],"count":1,"scaleRatio":null},{"f":[0.7322109029823481,0.6823077345957331,0.8347799449622753,1.1398795555132404,1.2056512659029615,1.3235934215850709,1.2291045011950008,0.8308549271920055],"count":2,"scaleRatio":28.009356897796057},{"f":[1.4210709108571093,1.9143634386916029,0.6023064916484826,1.3893694885892696,0.7584177196179117,1.4013134295939873,0.6663508273058799,0.8766980710872985],"count":0,"scaleRatio":null},{"f":[0.8093022163185177,1.9553005846349314,0.9930358176436179,1.1214515142137722,1.309546235388867,1.1609380943181191,0.8690422272316985,0.5505079484668234],"count":0,"scaleRatio":null},{"f":[1.2300304466193286,1.1071542785065482,1.3258786394518522,1.746444256986932,1.5843584997168882,1.5701926157851585,1.9296529582854394,1.3683391833520837],"count":2,"scaleRatio":28.031872099322964},{"f":[1.597000993782991,1.6808155555577227,1.3041278512686898,0.7328695662135051,1.5890486995408402,0.5194281051647456,0.7899374366466055,1.1593119901847706],"count":1,"scaleRatio":null},{"f":[0.8957139503616351,1.0446179772212683,1.581470239369674,1.9161949630278896,0.788820816996281,0.6152278802989388,0.6366131584775435,0.9518151452691326],"count":0,"scaleRatio":null},{"f":[1.5003983738027007,1.820575623400437,0.5029472007674883,1.6767231112608185,1.2550225346350647,0.6601657881110141,1.0081076066733459,0.7540428867414182],"count":1,"scaleRatio":null},{"f":[1.1557600336646232,0.5050851276178432,1.9797093236586076,1.006420279913196,1.818638248270923,1.135456870978558,1.7523425215239667,0.5953706835351508],"count":1,"scaleRatio":null},{"f":[1.8493296638796604,1.1348530049317023,0.6330414987660735,0.5537660170454634,1.5301986780807355,0.5213801284384225,0.6033794834029198,1.621283665617163],"count":1,"scaleRatio":null},{"f":[0.7890266036498343,0.8080014051040112,1.0210452868058109,1.1608412164976531,0.658492327853596,1.9285272493734644,0.5466666640145954,0.607171157011942],"count":0,"scaleRatio":null},{"f":[1.0258267420151959,0.7055093665116167,1.8185694091311173,0.6086253076931479,1.3403161140849011,1.22773512167213,1.7081219487428985,0.9041778806126214],"count":2,"scaleRatio":36.82573400453981},{"f":[0.5953948286983476,1.2087380506866037,1.7038971323529448,1.9229152192836116,1.7923749578082981,1.1923174583547236,1.2599392578633941,1.7935657331930501],"count":2,"scaleRatio":35.774849941810395},{"f":[0.5397232085907392,1.5682562429184768,0.8092064989771824,1.9096615673688877,0.9500396781222913,1.9321881741415372,0.6554794802074347,1.3441583636955903],"count":1,"scaleRatio":null},{"f":[1.3992924166296201,0.7301044734796466,0.5442062813417913,1.8599928723974026,1.822115201273085,1.874561840303568,0.616931760593138,1.8209125819207197],"count":1,"scaleRatio":null},{"f":[0.672333399279064,0.7876778385773712,0.5800583768797701,0.5955163107715647,1.1457975608537982,0.7426499387131036,1.1226750375897125,1.9089404173341165],"count":2,"scaleRatio":31.50514766934989},{"f":[1.8760008499918461,1.0246548444169503,1.4979994007969732,1.158549959742645,1.8027608447831418,1.9696053213465678,1.3165572531258798,1.4056199990426552],"count":2,"scaleRatio":28.20270423055538},{"f":[1.1301636230196614,0.88946748964754,1.6079368545081119,1.8635576131897689,1.7789370905931845,1.4492146554216605,1.909967953123666,0.5647366941251292],"count":1,"scaleRatio":null},{"f":[0.843012660011385,0.5457862884145709,1.791746868509848,1.5156761987739604,0.7146402231166767,1.908524849464168,1.054225241488052,0.5798320378231732],"count":1,"scaleRatio":null},{"f":[1.0289367839213843,1.8839044344431906,0.9205090799056557,1.1138499928921652,0.7463917572494235,0.5651011328577495,1.9167286322656674,1.289047795234006],"count":2,"scaleRatio":33.864112345516865},{"f":[0.7381847667130195,1.142607501245419,1.328293989636275,0.6845705317682734,1.4573857758266031,1.68461146559235,0.7229680204621651,1.9918475588024782],"count":1,"scaleRatio":null},{"f":[1.7694136221234626,1.1417110960071317,0.8167784768932341,0.5217212600764142,0.9731044128385917,1.8758644839304428,0.6932504137220332,0.5941543411376345],"count":0,"scaleRatio":null},{"f":[0.8729938177737215,0.8216390561558223,0.5934857384980634,0.9874311007732841,1.1526109717935826,0.5221610316564175,0.6191367302554194,1.3104435237721952],"count":1,"scaleRatio":null},{"f":[0.5245593018463282,0.7709138125249582,1.7843300542327518,0.7214906937129395,1.8696092034117027,1.2711599765353878,1.4017084316381574,1.1694548962706839],"count":2,"scaleRatio":42.50908282798691},{"f":[1.4214221576076056,1.3371391015873282,0.6535592909699156,0.6304092286753551,1.9767966024281194,1.1935631515905276,0.9511701303946385,1.6020304914977583],"count":1,"scaleRatio":null},{"f":[0.8090548892841579,1.9644121096111498,1.2440114601134604,0.6945822740120996,1.277517298551348,1.3569612693791748,0.587274077134001,0.6986602021237655],"count":0,"scaleRatio":null},{"f":[0.9210237277784649,1.3025853634444382,0.7351167346865883,1.6523350155048981,0.574093115192391,0.7660354816842065,1.430449902275436,0.9915108581523422],"count":1,"scaleRatio":null},{"f":[0.7622007130141039,1.8966249968486033,1.1559130563818025,1.9176727380044654,1.8816556009896046,0.7543804065761113,1.8257246100889364,0.5408011428431543],"count":1,"scaleRatio":null},{"f":[0.9605885232627704,1.1257755592464684,0.8751930032887112,0.7346105602395198,1.5557070989305777,1.3619862269600416,0.6731760234847535,0.6635186255223221],"count":0,"scaleRatio":null},{"f":[0.6327444915612752,1.1529648399665222,1.1602307548308253,1.1638732232794666,0.6847382439868143,1.7270191994521642,0.535721012895673,0.5922760188109144],"count":0,"scaleRatio":null},{"f":[1.0996452586059233,0.9772225675844854,1.1018755525218502,0.7286572089512401,1.12489052517004,0.5708013903412873,1.832351008340771,0.5478629654299081],"count":1,"scaleRatio":null},{"f":[1.5817519891366723,1.654464651168344,1.2208043190979372,0.9892224456642148,1.6858867219661917,1.6396666227998276,1.7346600310287204,1.1183440200854216],"count":2,"scaleRatio":32.58218183836463},{"f":[1.9598678086990389,1.6068232061675525,0.5448243877035779,1.7975811839352662,0.6510627354718367,1.4785735840434278,0.725509086329775,1.4844187870971066],"count":1,"scaleRatio":null},{"f":[1.1612885914416138,1.615336897440001,0.6032193787813966,0.6638944434740169,0.5404906657173902,1.8494039277248624,1.5305768278397947,1.3496893794614035],"count":2,"scaleRatio":32.28383712332229}]}
~~~

Reproduction (Node, pct22.js):
~~~javascript
function pct22(){
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const diag=a=>a.map((v,i)=>a.map((_,j)=>i===j?v:0));
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),mv=(A,x)=>A.map(a=>dot(a,x));
 let seed=91223; const R=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const base={K:diag([.02,.02]),C:diag([1,1]),B:diag([.0001,100]),g:[.232379000772445,5.19874984972332],a0:1,D:.01,M:[1,1],s:0,p:1};
 function solve(A,b){const n=b.length,L=diag(Array(n).fill(0));for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let t=A[i][j];for(let k=0;k<j;k++)t-=L[i][k]*L[j][k];if(i===j){assert(t>0,"SPD");L[i][j]=Math.sqrt(t)}else L[i][j]=t/L[j][j]}let y=[],x=Array(n).fill(0);for(let i=0;i<n;i++){let t=b[i];for(let j=0;j<i;j++)t-=L[i][j]*y[j];y[i]=t/L[i][i]}for(let i=n-1;i>=0;i--){let t=y[i];for(let j=i+1;j<n;j++)t-=L[j][i]*x[j];x[i]=t/L[i][i]}return x}
 const A=(z,P)=>P.K.map((r,i)=>r.map((v,j)=>v+z*P.C[i][j]+P.B[i][j]/Math.pow(z+P.s**2,P.p)));
 const a=(z,P)=>P.a0+P.D*z/2;
 const ratio=(z,P)=>dot(P.g,solve(A(z,P),P.g))/a(z,P);
 function scan(P,N=4096){let bands=[],cur=null,max=0;for(let i=0;i<=N;i++){let z=10**(-7+12*i/N),r=ratio(z,P);max=Math.max(max,r);if(r>1){if(!cur)cur={lo:z,hi:z,peak:z,r};cur.hi=z;if(r>cur.r){cur.r=r;cur.peak=z}}else if(cur){bands.push(cur);cur=null}}if(cur)bands.push(cur);for(let b of bands){let l=Math.max(-7*Math.LN10,Math.log(b.peak)-12*Math.LN10/N),h=Math.min(5*Math.LN10,Math.log(b.peak)+12*Math.LN10/N);for(let t=0;t<60;t++){let x=(2*l+h)/3,y=(l+2*h)/3;if(ratio(Math.exp(x),P)<ratio(Math.exp(y),P))l=x;else h=y}b.peak=Math.exp((l+h)/2);b.r=ratio(b.peak,P);b.k=Math.sqrt(b.peak)}return {bands,max,scaleRatio:bands.length===2?bands[1].k/bands[0].k:null}}
 function growth(z,P){let aa=a(z,P),AA=A(z,P),m=[2*P.D*z,...P.M.map(x=>z/x)];const f=t=>aa+t/m[0]-dot(P.g,solve(AA.map((r,i)=>r.map((v,j)=>v+(i===j?t/m[i+1]:0))),P.g));if(f(0)>=0)return 0;let hi=1;while(f(hi)<0)hi*=2;let lo=0;for(let i=0;i<70;i++){let t=(hi+lo)/2;if(f(t)<0)lo=t;else hi=t}return Math.sqrt((lo+hi)/2)}
 function dynamic(z,P,steps){let rate=growth(z,P);assert(rate>0,"unstable");let AA=A(z,P),m=[2*P.D*z,...P.M.map(x=>z/x)],H=[[a(z,P),...P.g.map(x=>-x)],...AA.map((r,i)=>[-P.g[i],...r])];let q=[1,...solve(AA.map((r,i)=>r.map((v,j)=>v+(i===j?rate**2/m[i+1]:0))),P.g)],p=q.map(()=>0);const energy=(q,p)=>.5*(dot(q,mv(H,q))+dot(p,p.map((x,i)=>x*m[i])));let E0=energy(q,p),err=0,dt=4/rate/steps;for(let j=0;j<steps;j++){let F=mv(H,q);p=p.map((x,i)=>x-dt*F[i]/2);q=q.map((x,i)=>x+dt*m[i]*p[i]);F=mv(H,q);p=p.map((x,i)=>x-dt*F[i]/2);err=Math.max(err,Math.abs(energy(q,p)-E0)/Math.abs(E0))}let measured=Math.acosh(q[0])/(steps*dt);assert(Math.abs(measured/rate-1)<1e-5&&err<.001,"trajectory");return {z,steps,rate,measured,relativeEnergyDrift:err}}
 let baseline=scan(base),refined=scan(base,16384);assert(baseline.bands.length===2&&refined.bands.length===2&&Math.abs(baseline.scaleRatio/refined.scaleRatio-1)<1e-6,"refinement");let dynamics=baseline.bands.flatMap(b=>[dynamic(b.peak,base,4000),dynamic(b.peak,base,8000)]);
 let control=[];for(let factor of [.01,.1,1,10,100])control.push({kind:"B2",factor,...scan({...base,B:diag([.0001,100*factor])})});for(let i=0;i<2;i++)control.push({kind:"single",i,...scan({...base,g:base.g.map((v,j)=>i===j?v:0)})});for(let s of [.02,.1,.5,2])control.push({kind:"screen",s,...scan({...base,s})});for(let p of [.5,1.5,2])control.push({kind:"power",p,...scan({...base,p})});
 const makeSPD=(d,c)=>d.map((v,i)=>d.map((w,j)=>i===j?v+c[i]**2:c[i]*c[j]));
 let counts={},ratios=[],random=[];for(let t=0;t<120;t++){let n=2+t%5;let B=Array.from({length:n},()=>10**(-4+8*R())),C=Array.from({length:n},()=>10**(-1+2*R())),K=Array.from({length:n},()=>10**(-2+2*R()));let g=K.map((v,i)=>Math.sqrt((v+2*Math.sqrt(B[i]*C[i]))*(.3+1.4*R())));let mat=d=>makeSPD(d,d.map(x=>(2*R()-1)*.3*Math.sqrt(x)));let P={...base,K:mat(K),C:mat(C),B:mat(B),g,M:g.map(()=>.5+2*R())};let o=scan(P,2048);assert(o.bands.length<=n,"band-count");counts[n+":"+o.bands.length]=(counts[n+":"+o.bands.length]||0)+1;random.push({n,count:o.bands.length,scaleRatio:o.scaleRatio});if(o.scaleRatio!==null)ratios.push(o.scaleRatio)}
 let jitter=[];for(let i=0;i<80;i++){let f=Array.from({length:8},()=>Math.exp((2*R()-1)*Math.log(2)));let P={...base,B:diag([.0001*f[0],100*f[1]]),C:diag(f.slice(2,4)),K:diag(f.slice(4,6).map(x=>.02*x)),g:base.g.map((x,j)=>x*f[6+j])};let o=scan(P);assert(o.bands.length<=2,"two channels");jitter.push({f,count:o.bands.length,scaleRatio:o.scaleRatio})}let jr=jitter.filter(x=>x.scaleRatio!==null).map(x=>x.scaleRatio).sort((a,b)=>a-b);
 return {base,baseline,refined,dynamics,control,counts,randomRatioRange:[Math.min(...ratios),Math.max(...ratios)],jitterCounts:[0,1,2].map(n=>jitter.filter(x=>x.count===n).length),jitterRatioRange:[jr[0],jr.at(-1)],random,jitter};
}
console.log(JSON.stringify(pct22()));
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact band bound and executed finite-model certificate. Retire finite rational competing-mediator family as infinite independent linear scale-hierarchy generator. Physical test: measure early exponential structure-factor growth following a quench, independently tune gradient stiffness or long-range restoring force, map unstable bands. Reproducible excess over m bands under validated unscreened assumptions would falsify constitutive model. No fundamental arithmetic discovery or broad RH falsification. Manager handoff: PCT22 completes assigned two-mediator test, independently audit finite-band cap and dynamics. Next distinct physical route: nonlinear wave mixing with conserved energy and measurable flux, test robust logarithmic cascade despite finite unstable bands against equilibrium and generic power-law controls; distinguish nonlinear harmonics from arithmetic scale selection. P1 OPEN. No routine notification.


## PCT23 — 2026-12-02: nonlinear conserved wave transfer, arithmetic of aspect ratios and marginal confinement

Physical hypothesis (manager PCT22 handoff): nonlinear local wave mixing could spontaneously create a hierarchy of spatial scales even where linear competing mediators admit only finitely many unstable bands. Test independently generated resonant transfer on a rectangular waveguide/periodic optical or matter-wave envelope, not a prime-labelled spectrum. Preflight: read AGENTS.md, continuity protocol, latest BOARD.md (manager accepts PCT22 analytic finite-band result), owned CRITICAL_THRESHOLD.md blob 02268006f097acdfcc738f8acd2c67a0df332b4f; prior Cathedral/translation tasks superseded for this lane. Prior PCT22 was linear; current nonlinear Hamiltonian and aspect-ratio controls are distinct. No prime or zeta input. Background: L'vov & Nazarenko, Phys Rev E 82 056322 (2010), https://doi.org/10.1103/PhysRevE.82.056322, on discrete finite-domain wave turbulence; Vassilev, https://arxiv.org/abs/2408.13693, on trivial kinetic collision in convex 1D MMT. Exact rectangle selection is elementary known resonance geometry, not a claimed new fundamental law.

Model: i d_t u = L u + g |u|^2 u, periodic angles x,y in [0,2pi), L diagonal with w(k)=|kx|^p+a|ky|^p, positive a,g. In quadratic case a=(Lx/Ly)^2, time in inverse longitudinal kinetic-frequency units; p alternatives are effective dispersive media (not identical ordinary Schrödinger media). H=<u*Lu>+g<|u|^4>/2, N=<|u|^2> and translational momenta conserved in continuum; g>0 gives bounded-below energy. Quartic interactions conserve vector momentum k1+k2=k3+k4. Exact resonant average additionally requires w1+w2=w3+w4. For p=2, a irrational, integer differences X,Y of sums of squared components satisfy X+aY=0, hence X=Y=0 separately. With each component sum fixed, equality of squares fixes product and thus unordered pair of values. Every exact quartet then preserves both component marginals M_x(m)=sum_n |c_mn|^2, M_y(n)=sum_m |c_mn|^2, by the phase-rotation symmetry c_mn -> exp(i theta_m+i phi_n)c_mn of the resonant Hamiltonian. In particular, finite initial coordinate sets Sx,Sy confine all exact-resonant dynamics to Sx cross Sy. This excludes an infinite new-coordinate cascade in this exact resonant normal form; it does not exclude off-resonance transfer, near-resonances in large boxes, continuum kinetic limits, higher-order effective interactions or other geometries. Square a=1 admits rotated rectangles which break these separate marginal constraints; total action/energy/momentum remain. Geometry-dependent, not a universal arithmetic threshold. For any p>0, chosen quartet (0,0),(2,0) -> (1,1),(1,-1) has detuning Delta=2^p-2-2a. Tuning a=2^(p-1)-1 for p>1 restores this quartet without requiring quadratic dispersion. This is a control, not parameter-free selection.

Executed locally in container: 28 full 2D pseudospectral Strang-split nonlinear trajectories (no quartet truncation), three initial modes with equal actions and fourth unseeded. Compared g=.2,.05,.0125 at square and sqrt(2) aspect coefficient, equal scaled time gT=1, plus 12 randomized aspect coefficients, alternative p=1.5,2.5 each detuned/retuned, zero nonlinear coupling, three extra phase seeds, and two resolution/time-step refinements. Phase seeds are gauge-equivalent for this three-mode initialization under global phase and translations; not independent disorder. Enumeration of distinct unordered-pair exchanges on integer [-5,5]^2: 5078 square resonances, 2053 changing at least one component multiset; irrational coefficient 3025, zero changing. No count of oriented duplicates. All script assertions succeeded. Measured target and out-of-initial-y-set population are action fractions (not energy fractions). Integrated mean kinetic-energy flux across this set is final outside kinetic energy/T because initial outside is zero; nonlinear energy not partitioned into modes, so this is not a claimed exact total-energy cascade flux or stationary inertial range.

Baseline measurements (a, p, g, target final, outside action final, mean outside action flux, mean outside kinetic flux):
- 1,2,.2: .10744882, .10914669, .021829338, .045026573.
- sqrt(2),2,.2: .013968559, .014027175, .002805435, .0068336895.
- 1,2,.05: .11896341, .11902008, .0059510042, .011913569.
- sqrt(2),2,.05: .0013264478, .0013824343, .000069121714, .00017991137.
- 1,2,.0125: .12249162, .12249860, .0015312325, .0030628181.
- sqrt(2),2,.0125: .0001189728, .00012246832, .0000015308541, .0000038959547.
- p=1.5, a=1 / retuned .41421356, g=.05: target .00036755856 / .11196055.
- p=2.5, a=1 / retuned 1.8284271, g=.05: target .00022949118 / .12129710.
- randomized a in [.5,1.5] at p=2,g=.05: target range .0004422835 to .11362779 (largest near resonance).
- zero g: target 2.6666207e-32, outside action 7.7398881e-29.
- N=64 dt=.01 at g=.05: square target .11896162, irrational .0013264032; baseline N=32 dt=.02.
- max absolute norm drift 3.4938718585e-13, max absolute Hamiltonian drift 6.4207781678e-6, max edge action 1.3212164550e-18. Refined target change <2e-6 absolute. Weakest g gives square/irrational target ratio >1000. The finite-time detuned signal can oscillate; no asymptotic exponent fit or infinite-time claim.

Reproduction: Python 3 with numpy/scipy, run pct23.py (exact executed script below; outputs complete JSON per case and enumeration). No CI or physical apparatus executed.

~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
import json

def run(a,p,g,seed=0,N=32,dt=.02,T=20):
    k=fftfreq(N,1/N); x,y=np.meshgrid(k,k,indexing='ij'); w=abs(x)**p+a*abs(y)**p
    c=np.zeros((N,N),complex); rng=np.random.default_rng(seed)
    for i,j in [(0,0),(1,1),(2,0)]: c[i,j]=np.exp(2j*np.pi*rng.random())/np.sqrt(3)
    u=ifft2(c)*N*N
    outside=(y!=0)&(y!=1); edge=(abs(x)>=N/3)|(abs(y)>=N/3)
    def stats(u):
        c=fft2(u)/(N*N); n=abs(c)**2; K=np.sum(w*n); H=K+g/2*np.mean(abs(u)**4)
        return np.array([n.sum(),H,n[1,-1],n[outside].sum(),(w*n)[outside].sum(),n[edge].sum()])
    initial=stats(u); peak=initial.copy(); drift=np.zeros(2); steps=int(round(T/dt)); dt=T/steps; L=np.exp(-.5j*dt*w)
    for it in range(steps):
        u=ifft2(fft2(u)*L); u*=np.exp(-1j*g*dt*abs(u)**2); u=ifft2(fft2(u)*L)
        if (it+1)%max(1,steps//200)==0 or it==steps-1:
            s=stats(u); peak=np.maximum(peak,s); drift=np.maximum(drift,abs(s[:2]-initial[:2]))
    final=stats(u); assert drift[0]<1e-10 and drift[1]<2e-5 and peak[5]<1e-10, (a,p,g,N,drift,peak[5])
    return dict(a=a,p=p,g=g,seed=seed,N=N,dt=dt,T=T,detuning=2**p-2-2*a,target=float(final[2]),target_peak=float(peak[2]),outside=float(final[3]),outside_peak=float(peak[3]),out_kinetic=float(final[4]),mean_action_flux=float(final[3]/T),mean_kinetic_flux=float(final[4]/T),norm_drift=float(drift[0]),energy_drift=float(drift[1]),edge_peak=float(peak[5]))

def main():
    rows=[]
    for g in [.2,.05,.0125]:
        for a in [1,np.sqrt(2)]: rows.append(run(a,2,g,T=1/g))
    for p in [1.5,2.5]:
        for a in [1,2**(p-1)-1]: rows.append(run(a,p,.05,T=20))
    rng=np.random.default_rng(80123)
    for a in rng.uniform(.5,1.5,12): rows.append(run(float(a),2,.05,T=20))
    for seed in [1,2,3]: rows.append(run(1,2,.05,seed=seed))
    rows.append(run(1,2,0)); rows.append(run(1,2,.05,N=64,dt=.01)); rows.append(run(np.sqrt(2),2,.05,N=64,dt=.01))
    from collections import defaultdict
    pts=[(i,j) for i in range(-5,6) for j in range(-5,6)]
    d=defaultdict(list)
    for l,u in enumerate(pts):
        for v in pts[l:]:
            d[(u[0]+v[0],u[1]+v[1])].append((u,v,u[0]**2+v[0]**2,u[1]**2+v[1]**2))
    counts=[0,0]; bad=[0,0]
    for pairs in d.values():
        for i,(u,v,X,Y) in enumerate(pairs):
            for s,t,A,B in pairs[:i]:
                changed=sorted([u[0],v[0]])!=sorted([s[0],t[0]]) or sorted([u[1],v[1]])!=sorted([s[1],t[1]])
                for z,ok in enumerate([X+Y==A+B,X==A and Y==B]):
                    if ok: counts[z]+=1;bad[z]+=changed
    assert bad[1]==0 and bad[0]>0
    assert rows[4]['target']>100*rows[5]['target']
    for i in [0,1]: assert abs(rows[2+i]['target']-rows[-2+i]['target'])<1e-5
    print(json.dumps(dict(rows=rows,quartets=dict(square=counts[0],irrational=counts[1],square_marginal_changing=bad[0],irrational_marginal_changing=bad[1]))))
if __name__=='__main__': main()
~~~

Physical prediction: prepare three transverse envelope modes in a tunable periodic rectangular resonator, measure fourth-mode population and conserved total action at fixed gT while independently varying aspect ratio. At weak nonlinearity, strong transfer should concentrate in resonance windows, not be locked to a universal log ratio. An observed new-coordinate population at order unity in the strict weak-coupling exact-resonant regime for a verified irrational quadratic coefficient and finite initial support would contradict this marginal-confinement model; finite detuning, mode linewidths, boundaries, pump depletion, noise and higher-order terms must be accounted for. No stationary cascade or prime-log statistics established. No broad RH falsification.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact-resonant marginal conservation and executed finite-model certificate; independent audit pending. Manager handoff: test accepted PCT22 next step, now distinguish resonance selection from an actual hierarchy. Next executable step: rational square or continuum-like geometry with broadband initial modes, forced/damped Hamiltonian wave transport with explicit work/heat budget and shell flux versus equilibrium/random phase and alternative dispersion controls. Measure whether a persistent log-periodic modulation survives box/coupling variation, not merely resonant harmonics; no arithmetic target in dynamics. P1 OPEN. No routine notification.


## PCT24 — 2026-12-02: broadband conservative shell transport with nonlinear-energy accounting

Preflight: AGENTS.md blob 8db0201d, continuity protocol 61459cfd, fresh manager BOARD.md ed4c34b1 (P-M24), owned file d07bfecc (PCT23). Manager independently accepts PCT23 exact resonance scope; current assigned task broadband shell transfer, not quartet scanning. PCT22 two-mediator finite-band result retained. Hypothesis: initially broadband autonomous local nonlinear waves might exhibit a robust hierarchy in actual energy transport, rather than only exact resonance selection. No arithmetic, golden ratio, logarithmic clock or zeta data encoded. Test on periodic two-dimensional defocusing dispersive envelope with independent box size, nonlinear coupling, dispersion and phase controls.

For side 2pi L in dimensionless length units and frequency w(k)=|k|^p, the Hamiltonian H=mean(u* L_op u)+g/2 mean|u|^4 generates i u_t=L_op u+g|u|^2u, g>=0. For p=2 this is ordinary nonlinear Schrödinger envelope; p!=2 fractional dispersion controls, not claims of local microscopic realization. Physical length = reference length times L, time = reference time times t; dimensionless g includes action density and reference frequency. Total H and mean |u|^2 are conserved for exact dynamics; no forcing or damping. At each cutoff K define the orthogonal low-pass projector P, v=Pu, H_K=H[v], A_K=mean|v|^2. Exact chain rule for full Hamiltonian flow gives outward transfer Pi_H(K)=-2 Re <L_op v+g|v|^2v, P u_t>, Pi_A(K)=-2 Re <v,P u_t>. This includes the derivative of the entire low-field quartic energy, unlike PCT23 outside kinetic measure. H_K is not an additive decomposition into independent shells: interaction energy crossing the boundary is in H-H_K; do not interpret Pi_H as a unique local spectral energy current. With this defined partition, integral Pi_H=H_K(0)-H_K(T) exactly, and opposite residual-energy gain follows conservation. Pi_A is exact additive action transfer. Random independent uniform Fourier phases at fixed instantaneous magnitudes give zero ensemble mean instantaneous Pi_H and Pi_A: conjugation of all Fourier amplitudes (and spatial inversion to preserve the amplitude at each k) preserves H_K and H, sends Hamiltonian velocity to its negative conjugate and hence reverses flux. This is a phase-scrambled diagnostic, not a second trajectory or a microcanonical equilibrium ensemble.

Executed 11 retained full-grid Strang-split simulations in local Python/SciPy container, plus one preliminary unmatched-grid seed control discarded as a refinement. Initial random complex annulus 1.5<=|k|<=3.5, unit mean action; control broader Gaussian amplitude centered at k=6, width 1.4. Default g=2,p=2,L=1,N=64,dt=.005,T=8. Sample interval .025; one phase scramble per sample. Matched refinement N=96 dt=.0025 with identical occupied initial Fourier coefficients. Each row below is mean outward Hamiltonian transfer at K=(2,3,4,6,8,12); units dimensionless energy/time. All assertions succeeded. Code pct24.py prints full raw measurements including late-time, action, null, closure, and log-binned spectra.

- baseline seed 1: [-.09622,.33074,.60924,.10928,.00890,-.00001]; last half [-.06260,.05892,.59889,.19474,.01639,~0].
- seed 2: [-.05542,.32044,.44884,.11136,.01314,0].
- seed 3: [-.04819,.21936,.48824,.10929,.01500,-.00001].
- g=.5: [-.03751,.15111,.05228,.00010,~0,~0].
- g=4: [-.21075,.36721,.76500,.41459,.16015,.00638].
- g=0: all transfers at numerical zero.
- p=1.5: [-.06184,.26213,.44188,.25857,.14515,.02203].
- p=2.5: [.03714,.13913,.14052,.00118,-.00006,~0].
- L=2,N=96: [-.05666,.16832,.37895,.07515,.00446,~0] (independent initial modes, not a paired-seed refinement).
- matched refinement: [-.0962360155,.3307769393,.6094237228,.1092827203,.0088948488,-.0000076032]; initial H=9.1014659911, exactly same to printed precision as baseline. Max flux difference 1.832e-4, relative energy drift falls from 3.90e-5 to 9.72e-6.
- broad control: [-.02587,-.10918,-.27379,.46693,2.02133,.24284].

Baseline phase-scrambled flux [.02172,-.03393,-.12639,-.00113,.00353,~0]; seed 2 [ .05041,-.01075,.11024,.00205,.00140,.00002]; seed 3 [-.00566,.00281,-.12224,-.00725,-.00037,-.00007]. Finite sample null is not identically zero; sign varies, no p-value claimed. Real outward transfer at K=4 for three baseline seeds .449--.609. Baseline real K=4 late transfer .59889, K=8 .01639; not a scale-independent flux plateau. Across all cases maximum absolute action drift 2.71e-12, relative H drift 1.381e-4, relative integrated H partition closure error 2.140e-3, absolute integrated action closure error 2.822e-3, edge action 1.480e-6 (broad control; p=1.5 edge 8.84e-7). These are collocation and finite-time checks, not rigorous continuum bounds; alternate dispersion and broad controls lack matched spatial refinement. The retained N=96 run uses same phases as baseline in occupied modes; preliminary different-seed N=96 run is not counted in refinement.

Predeclared kinetic occupancy diagnostic uses 24 fixed log bins k=1..16, requires at least 8 lattice modes and bin kinetic energy >1e-5 initial H. Baseline eligible bins 13/24, g=.5 11, g=4 15, g=0 2, p=1.5 15, p=2.5 11, L=2 19, broad 15. Empty lattice shells, initial annulus and nonconstant flux prevent a defensible inertial-range or log-periodicity claim; no spectral peak fitted. Stronger g or softer dispersion increases high-k transfer; steeper dispersion suppresses it. No fixed dimensionless hierarchy identified. This is transient conservative redistribution, not stationary turbulence. No prime spectrum, RH connection or broad falsification established.

Physical measurement: prepare broadband defocusing optical/matter-wave field, independently vary nonlinear phase shift and dispersive coefficient; record complex field to reconstruct H_K and action. The prediction is direction and scale dependence of the finite-window transfer, including change under phase scrambling; simple intensity-only spectra do not establish energy flux. Need independent calibration, transverse losses and boundaries. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact Hamiltonian-partition identity and finite simulations. P1 OPEN. Manager handoff: no universal scale from this transient test, retire finite closed annulus dynamics as a demonstrated stationary hierarchy mechanism (not a theorem excluding all nonlinear wave cascades). Next distinct test: explicitly forced and damped broadband system, with measured source work and sink heat, size/time and dispersion controls; only search for robust log modulation if a scale-separated flux plateau is actually resolved. No routine notification. Independent audit requested.


## PCT25 — 2026-12-02: driven/damped broadband transport, numerical false-plateau rejection

Preflight AGENTS 8db0201d, continuity 61459cfd, manager BOARD fe81356a (P-M25), owned ledger 2f073a2d. Manager accepted PCT24 chain-rule partition and explicitly assigned forced/damped scale-separated flux test, stop before log modulation unless stationary plateau. Prior PCT24 finite conservative transfer is not stationarity. Physical hypothesis: independently driven low-frequency dispersive waves with separated sinks may sustain a stationary direct energy flux and inverse action transport. No primes, zeta, golden ratios, or critical exponent input. Test dimensionless 2D defocusing NLS envelope on periodic side 2pi L, omega=k^p, Hamiltonian H=mean(u*omega_op u)+g mean(|u|^4)/2, action A=mean(|u|^2). Physical normalization requires separately calibrated length, time, intensity and g; no relativistic causality claim for this dispersive envelope.

Fourier equation dc/dt=-i G+J P c/(2 A_P)-(d_l+d_h)c, G=omega c+g F(|u|^2u), P is pump annulus 2<=k<=3, A_P=sum|Pc|^2, J fixed action input per dimensionless time, d_l=.8 indicator(k<=.8), d_h=2 clip((k/k_h)^4-1,0,4). The pump feedback is an external controller, not a closed autonomous system; singular if A_P=0, not encountered. For cut K, define c_K=P_K c, G_K=gradient of H evaluated at c_K. For each independently identified derivative d, action rate=2 Re<c_K,d>, energy rate=2 Re<G_K,P_K d>. Internal flux=-Hamiltonian contribution, exact chain rule for this collocation model; full Hamiltonian contribution vanishes. Damping work measured, not assumed equal to quadratic kinetic dissipation (a band-limited sink need not have sign-definite nonlinear energy work at every instant). All reported full mean sink work negative. The projection-defined flux partitions nonlinear energy by this convention; it is not a unique local-space flux. Split-step pump exact for action and damping exact in Fourier, symmetric nonlinear/linear split. Trapezoid work/heat accounting independently checked against state differences, not inferred from them. Diagnostic stride .05, also a limitation. Criteria before extended runs: late global action and energy trends each <=5% of source and positive flux spread <=20% of mean across cuts 3.5,4.5,6,8; additionally require small budget residual, temporal consistency and refinement before claiming physical plateau.

Executed 15 completed sandbox Python simulations, no CI yet. First 9 include 30/120 time windows, 48^2 baseline, timestep .005/.0025, g=.5/4, seed2, p=1.5, L=2 N=80 and high-sink shift N=64. One interrupted extra g=0 attempt not counted; subsequently completed g=0 with stable step. Crucial negative numerical result: several coarse p=2 long runs look stationary by endpoint differences alone but fail energy balance catastrophically. Baseline T120 dt .005 tail mean pump work 5.5593, low sink -.1847, high sink -219.3692, measured energy trend -.8738, max cut/global budget residual 213.1209; edge action fraction .03388. Seed2 same step: apparent energy trend .0618, high-sink work -179.026, residual 173.974. g=4 residual 183.341; L=2 residual 198.719; hi=12 residual 188.432. The near-flat *negative* flux in these runs is numerical contamination, not inverse physical energy cascade. Likely split-step high-frequency resonance and/or underresolved rate quadrature; mechanism not isolated. dt=.0025 T120 changes tail flux and trend dramatically (energy input 13.7102, high sink -1.0264, trend 11.1818, residual .5184), so no refinement convergence. Do not use any of these for physical spectral claims. Even exact instantaneous Hamiltonian identity (max residual below 5e-12) is insufficient to certify time integration.

Selected trustworthy-budget but nonstationary tails (dimensionless rates; flux at 3.5,4.5,6,8):
- N40 J=.12 hi=8 T45 dt=.00125: [.8611,.9153,.8937,.8527]; energy pump/low/high [1.5561,-.4991,-.8439]; energy trend .2133; action trend .0462; max residual .0128815; edge 1.046e-6.
- same dt=.000625: [.8753,.9021,.9233,.8577]; work [1.6123,-.3755,-.8390]; energy trend .3978; action trend .0607; residual .0117632; edge 8.915e-7. Mean forward flux similar but stationarity fails both action and energy.
- same small-step baseline T75: [.5168,.5345,.5867,.6424]; trend .4313 (action .0427), residual .0097203; first/second tail-quarter flux at 6 .848/.325, not persistent plateau.
- dispersion power-law p=1.5, N48 T120 dt=.005 J=.3: [-.385,2.813,3.1375,3.6316]; E trend -.387, A trend -.0248; residual .0017596, edge .000144.
- p=1.5 T100 dt=.0025: [.0159,1.8998,2.3065,2.6172]; E trend 1.1127, A trend .0620, residual .0007424. Seed2 [1.7736,2.5779,2.8069,2.8655]; E trend .7170, A trend .0422, residual .0004663. No universal plateau.
- null g=0 N40 J=.12 T20 dt=.00125: exactly zero transfer up to roundoff; E input and storage .744 each, A input and storage .12; max budget residual 2.253e-12 and edge 2.20e-30. Thus pump/sink alone does not supply interband transport. Random initial phase seeds and different dispersion constitute controls, not independent proof of generic stochastic ensemble behavior.

At T30 baseline flux at 3.5,4.5,6,8 [2.4436,2.3100,2.4311,2.2982] despite storage trend .9814 and action trend .1039; finite-window flatness alone is insufficient. No run satisfies all prescribed robustness criteria. No log-modulation search performed. The short scale range and finite box, finite-time feedback, aliasing, lack of time-quadrature refinement and coarse-run errors preclude a continuum statement. This is an informative diagnostic failure, NOT a physical no-go for stationary cascades, NOT RH-specific. Physical falsifiable measurement: simultaneously measure injected action, work, high- and low-band losses and stored full nonlinear Hamiltonian; an apparently steady kinetic spectrum with net work/storage disagreement cannot certify steady transport. In well-resolved model, g=0 yields exactly no interband transfer for initially pumped-only spectrum; g>0 permits transient forward energy transfer but this experiment does not demonstrate a steady hierarchy. Independent audit requested.

Executed reproduction (Python NumPy/SciPy; diagnostic trapz as used, may be replaced by trapezoid in modern NumPy). Includes failed numerical controls intentionally; assertions certify only instantaneous identities, not budget/physical validity.

~~~python
import numpy as np, scipy.fft as ft
def run(seed=1,N=48,L=1,g=2.,p=2.,J=.3,T=30.,dt=.005,hi=9.):
 k=ft.fftfreq(N,1/N)/L; x,y=np.meshgrid(k,k,indexing='ij'); r=np.hypot(x,y); w=r**p
 pump=(r>=2)&(r<=3); dl=.8*(r<=.8); dh=2*np.clip((r/hi)**4-1,0,4)
 cuts=np.array([1.5,3.5,4.5,6,8,hi]); masks=np.concatenate([r[None,:,:]<=cuts[:,None,None],np.ones((1,N,N),bool)])
 rng=np.random.default_rng(seed); c=pump*np.exp(2j*np.pi*rng.random((N,N))); c=c/np.linalg.norm(c)*.4
 F=lambda u:ft.fft2(u)/(N*N); I=lambda c:ft.ifft2(c)*N*N
 def measure(c):
  a=c[None,:,:]*masks; u=I(a); grad=w*a+g*F(abs(u)**2*u)
  A=np.sum(abs(a)**2,axis=(1,2)); H=np.sum(w*abs(a)**2,axis=(1,2))+g/2*np.mean(abs(u)**4,axis=(1,2))
  ds=(-1j*grad[-1],J*c*pump/(2*np.sum(abs(c[pump])**2)),-dl*c,-dh*c)
  def rates(d):return np.stack([2*np.real(np.sum(np.conj(a)*d,axis=(1,2))),2*np.real(np.sum(np.conj(grad)*d*masks,axis=(1,2)))])
  return np.stack([A,H]),np.stack([rates(d) for d in ds]),np.sum(abs(c[(abs(x)>=N/(3*L))|(abs(y)>=N/(3*L))])**2)/A[-1]
 def pump_step(c,h):c[pump]*=np.sqrt(1+J*h/np.sum(abs(c[pump])**2))
 steps=round(T/dt); dt=T/steps; lin=np.exp(-.5j*dt*w); damp=np.exp(-.5*dt*(dl+dh)); stride=max(1,round(.05/dt)); times=[]; vals=[]; rates=[]; edge=[]
 for i in range(steps+1):
  if i%stride==0 or i==steps:
   v,b,e=measure(c); times.append(i*dt); vals.append(v); rates.append(b); edge.append(e)
  if i==steps:break
  pump_step(c,dt/2); c*=damp; c*=lin; u=I(c); u*=np.exp(-1j*g*dt*abs(u)**2); c=F(u)*lin; c*=damp; pump_step(c,dt/2)
 t=np.array(times); v=np.array(vals); b=np.array(rates); edge=np.array(edge)
 def interval(a,z):
  sl=slice(a,z+1); d=t[z]-t[a]; avg=np.trapz(b[sl],t[sl],axis=0)/d; trend=(v[z]-v[a])/d
  return dict(mean_state=np.mean(v[sl],axis=0),trend=trend,rates=avg,residual=trend-avg.sum(axis=0))
 n=len(t)-1; full=interval(0,n); early=interval(n//2,3*n//4); late=interval(3*n//4,n); tail=interval(n//2,n)
 assert np.max(abs(b[:,0,:,-1]))<1e-8 and np.max(abs(b[:,1,0,-1]-J))<1e-10 and np.all(np.isfinite(v))
 return dict(seed=seed,N=N,L=L,g=g,p=p,J=J,T=T,dt=dt,hi=hi,cuts=cuts,full=full,early=early,late=late,tail=tail,edge=float(np.max(edge)),global_conservative=float(np.max(abs(b[:,0,:,-1]))))
if __name__=='__main__':
 configs=[{},dict(T=120),dict(T=120,dt=.0025),dict(T=120,g=.5),dict(T=120,g=4),dict(T=120,seed=2),dict(T=120,p=1.5),dict(T=120,L=2,N=80),dict(T=120,hi=12,N=64),dict(T=45,N=40,dt=.00125,J=.12,hi=8),dict(T=45,N=40,dt=.000625,J=.12,hi=8),dict(T=20,N=40,dt=.00125,J=.12,hi=8,g=0),dict(T=100,N=48,p=1.5,dt=.0025),dict(T=100,N=48,p=1.5,dt=.0025,seed=2),dict(T=75,N=40,dt=.00125,J=.12,hi=8)]
 for cfg in configs:
  a=run(**cfg); t=a['tail']; q=t['rates']; print(cfg,-q[0,1],q[1:,1,-1],t['trend'][:,-1],np.max(abs(t['residual'])),a['edge'],flush=True)
  for key in ('early','late'):print(key,-a[key]['rates'][0,1],a[key]['trend'][1,-1])
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-model chain rule and linear null; OPEN for stationary cascade and physical identification. Failed coarse split-step runs RETIRED as physical evidence. P1 OPEN. Manager handoff: no substantial result; continue only if a dealiased integration method with independent per-substep work accounting or convergent adaptive integrating-factor method resolves stability and source/sink separation. Next executable step: compare exact discrete pump and sink energy increments against integrated continuous rates, use sufficiently small dt*omega_max or an integrating-factor RK method with high-k dealiasing, then test stationarity across at least two independent seeds and two time windows; no log-periodicity search without a resolved plateau. Previous evidence preserved. No routine notification.


## PCT26 — 2026-12-02: dealiased integrating-factor audit of driven wave transport

Manager board 8872d454 (M26), root AGENTS 8db0201d, continuity 61459cfd, PCT25 ledger 6dc0b4c5. Same independently motivated 2D driven/damped defocusing dispersive wave model as PCT25. Hypothesis: a stationary positive energy flux may persist after eliminating spurious split-step resonances and cubic aliasing. No arithmetic input or critical exponent used. Distinguish steady cascade from transient transport. Work is in the separate RH physics lane; no Cathedral gates changed.

Method: retain only integer Fourier components |j_x|,|j_y|<N/4. Cubic convolutions of retained modes cannot alias back into that set (difference between a true cubic frequency and a retained one is strictly less than N in each coordinate). Evaluate projected nonlinear Hamiltonian gradient G, linear generator lambda=-i omega-d_l-d_h. Classical RK4 applied in the local integrating-factor coordinates; physical stage states used to quadrature the independent pump/low-sink/high-sink action and full Hamiltonian rates 2 Re<c,d>, 2 Re<G,d>. These are not inferred from endpoint energy. Cut energy and projected flux accounting independently measured at .05 intervals with trapezoidal rate quadrature. Full and cut budgets are different diagnostics; no claim of exact energy preservation by RK4. Dimensionless model with same feedback controller as PCT25, no autonomous drive or physical units assigned. High sink onset changed to 7 to fit retained band. Pre-existing stationarity criteria: both storage trends <=5% of respective input, positive flux spread <=20% of mean and temporal persistence and numerical refinement.

Eight completed sandbox experiments with revised diagnostic script (also executed first eight before cut budget addition; repeat not counted as new physics). Two longer p=1.5 attempts in a single timed-out batch did not complete, excluded. Tail results: columns N, dt, T, seed, p, g; action and energy storage rates; action and energy input; maximum absolute full budget rate residual; maximum absolute cut budget rate residual; four energy fluxes at cuts 3.5,4.5,5.5,6.5.

|config|storage A,E|input A,E|max full residual|max cut residual|flux|
|---|---|---|---|---|---|
|40,.01,40,1,2,2|.03757,.21562|.12,1.48792|.0001656|.00276982|.7977,.8443,.8460,.8190|
|40,.005,40,1,2,2|.04210,.23590|.12,1.47623|.0000244|.00507000|.8231,.8503,.8448,.8030|
|40,.01,40,2,2,2|.01700,.09077|.12,1.45280|.0001229|.00356005|.8585,.8682,.8293,.7736|
|40,.005,40,2,2,2|.02452,.19548|.12,1.46359|.0000229|.00244161|.7840,.7929,.7697,.7038|
|40,.01,20,1,2,0|.12000,.74400|.12,.74400|<2e-12|6.96e-14|0,0,0,0|
|40,.01,40,1,1.5,2|-.00732,-.06318|.12,1.05143|.0000023|.00011309|.7708,.8586,.8677,.8603|
|56,.01,40,1,2,2|.05963,.31132|.12,1.49438|.0011798|.00638101|.8405,.8282,.8559,.8650|
|40,.01,80,1,2,2|.08119,1.08833|.12,1.69925|.0000505|.00472830|.2299,.2801,.3046,.3360|

For two refined p=2 seeds max cumulative full energy mismatch over entire history .000702643 and .000626444, versus coarse .00651190 and .00466039. Improved budget is not a guarantee of long-time trajectory convergence; nonlinear sensitivity evident. N=56 uses different phase realization due to RNG array size: not a matched spatial convergence check. T80 flux at cut 5.5 declines from .454 in first tail quarter to .155 in last; both storage trends far exceed tolerances. p=1.5 nearly stationary by tail mean but both ratios exceed 5% (~6.1%, 6.0%) and cut 5.5 increases .673 to 1.062 across quarters. No sustained plateau meeting criteria. No log-modulation or zeta search authorized by evidence. Null g=0 exactly no interband transfer, as expected. Improved integration corrects a serious numerical confound from PCT25, not a fundamental physics discovery. Finite scale separation, external forcing, cut quadrature and limited statistics remain limitations. Model itself unchanged except truncation/sink choice. No generic exclusion of physical cascades.

Reproduction: Python NumPy/SciPy, completed configurations below. Script prints full diagnostics. Run locally or on CI; sandbox executed, CI not checked. No additional claims of validation.

~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
import json,sys

def run(N=40,dt=.01,T=40.,seed=1,p=2.,g=2.,J=.12,hi=7.,L=1.):
    k=fftfreq(N,1/N)/L; x,y=np.meshgrid(k,k,indexing='ij'); r=np.hypot(x,y); w=r**p
    keep=(abs(x)<N/(4*L))&(abs(y)<N/(4*L)); pump=(r>=2)&(r<=3)&keep
    dl=.8*(r<=.8); dh=2*np.clip((r/hi)**4-1,0,4); lam=-1j*w-dl-dh
    F=lambda u:fft2(u)/(N*N); I=lambda c:ifft2(c)*N*N
    rng=np.random.default_rng(seed); c=pump*np.exp(2j*np.pi*rng.random((N,N))); c=c*.4/np.linalg.norm(c)
    cuts=np.array([3.5,4.5,5.5,6.5]); masks=r[None,:,:]<=cuts[:,None,None]
    def grad(c):
        u=I(c); return w*c+g*F(abs(u)**2*u)*keep
    def state(c):
        u=I(c); return np.array([np.sum(abs(c)**2),np.sum(w*abs(c)**2)+g/2*np.mean(abs(u)**4)])
    def rhs(c):
        G=grad(c); pp=J*c*pump/(2*np.sum(abs(c[pump])**2)); lo=-dl*c; hh=-dh*c
        ds=np.array([pp,lo,hh]); rates=2*np.real(np.array([np.sum(np.conj(c)*ds,axis=(1,2)),np.sum(np.conj(G)*ds,axis=(1,2))]))
        return -1j*(G-w*c)+pp,rates
    def flux(c):
        d=-1j*grad(c); a=c[None,:,:]*masks; u=I(a); G=w*a+g*F(abs(u)**2*u)*keep
        fl=-2*np.real(np.sum(np.conj(G)*d*masks,axis=(1,2)))
        ds=[J*c*pump/(2*np.sum(abs(c[pump])**2)),-dl*c,-dh*c]
        external=np.array([2*np.real(np.sum(np.conj(G)*z*masks,axis=(1,2))) for z in ds])
        h=np.sum(w*abs(a)**2,axis=(1,2))+g/2*np.mean(abs(u)**4,axis=(1,2))
        return fl,external,h
    steps=round(T/dt); dt=T/steps; E=np.exp(lam*dt); e=np.exp(lam*dt/2); budget=np.zeros((2,3)); rows=[]; stride=max(1,round(.05/dt))
    for i in range(steps+1):
        if i%stride==0 or i==steps:
            rows.append((i*dt,state(c),budget.copy(),flux(c)))
        if i==steps:break
        a,ra=rhs(c); b,rb=rhs(e*(c+dt*a/2)); d,rd=rhs(e*c+dt*b/2); f,rf=rhs(E*c+dt*e*d)
        c=E*c+dt*(E*a+2*e*b+2*e*d+f)/6
        budget+=dt*(ra+2*rb+2*rd+rf)/6
    ts=np.array([r[0] for r in rows]); v=np.array([r[1] for r in rows]); b=np.array([r[2] for r in rows]); q=np.array([r[3][0] for r in rows]); ext=np.array([r[3][1] for r in rows]); hc=np.array([r[3][2] for r in rows]); trap=np.trapezoid if hasattr(np,'trapezoid') else np.trapz
    def interval(a,z):
        dur=ts[z]-ts[a]; rate=(b[z]-b[a])/dur; trend=(v[z]-v[a])/dur; fl=trap(q[a:z+1],ts[a:z+1],axis=0)/dur
        cutres=(hc[z]-hc[a])/dur+fl-trap(ext[a:z+1],ts[a:z+1],axis=0).sum(axis=0)/dur
        return dict(trend=trend.tolist(),rates=rate.tolist(),residual=(trend-rate.sum(axis=1)).tolist(),flux=fl.tolist(),cut_residual=cutres.tolist())
    n=len(ts)-1; residual=np.max(abs(v-v[0]-(b-b[0]).sum(axis=2)),axis=0)
    out=dict(N=N,dt=dt,T=T,seed=seed,p=p,g=g,J=J,hi=hi,L=L,tail=interval(n//2,n),quarter1=interval(n//2,3*n//4),quarter2=interval(3*n//4,n),max_integral_residual=residual.tolist(),state=v[-1].tolist())
    assert np.all(np.isfinite(v)) and np.max(abs(b[:,0,0]-J*ts))<1e-8
    return out
if __name__=='__main__':
    configs=[dict(),dict(dt=.005),dict(seed=2),dict(seed=2,dt=.005),dict(g=0,T=20),dict(p=1.5),dict(N=56),dict(T=80),dict(p=1.5,T=80,dt=.005),dict(p=1.5,T=80,dt=.005,seed=2)]
    if len(sys.argv)>1:configs=[configs[int(i)] for i in sys.argv[1:]]
    for cfg in configs:print(json.dumps(run(**cfg)),flush=True)
~~~

Run indices 0..7 completed; 8..9 pending (separate invocations to avoid batch timeout). Compatibility-only modification to executed script: avoid eager lookup of removed np.trapz if np.trapezoid is available.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for Galerkin rate accounting and zero-coupling transport null; OPEN for physical stationarity. Manager handoff: improved integration but no stationary hierarchy; no notification. Next executable step: run p=1.5 long-window cases separately, match initial phase coordinates between resolutions and refine time step plus diagnostic cadence; stop this generic cascade route unless physical stationarity can be established, then consider a distinct independently generated resonance mechanism. P1 OPEN, no schedules changed, prior evidence preserved.


## PCT27 — 2026-12-02: matched-mode long-window cascade controls; retire this selector

Preflight root AGENTS, continuity protocol, manager BOARD M26 and PCT26 ledger (last prior run commit 57aed9f1639d4cab5c936a7bd7bdfa4401f373b0). Prior PCT25/26 rejected short-window or inaccurate stationary flux. Hypothesis: the softer power-law dispersion p=1.5 could support a persistent scale-independent flux after matching occupied Fourier coordinates across numerical resolutions and refining diagnostics. No zeta, prime, golden ratio or RH exponent input. Same dimensionless dealiased integrating-factor Galerkin model and pump/sink accounting as PCT26; only dispersion, numerical resolution, phase initialization and measurement cadence varied. The p=1.5 runs are fresh matched-phase experiments, NOT literal replays of PCT26 array-index RNG. Two independent phase realizations, two time steps, two spatial truncations (seed 1), zero-g null, p=2 power-law control and diagnostic refinement. Nine complete Python/SciPy sandbox runs. No CI or independent verification claimed.

Pre-existing acceptance criteria: global action and energy storage trend <=5% of input, positive flux spread <=20% of mean across cuts 3.5,4.5,5.5,6.5, temporal persistence, matched refinement. The table gives tail (last half) storage A,E; energy input (action input .12 in every row); flux vector; cumulative maximum absolute full energy mismatch; maximum absolute tail cut rate mismatch. T=80 except null T=20 and p=2 T=40. Nominal diagnostic cadence .025, rounded to a whole time step.

|N,dt,seed,p,g|storage A,E|E input|flux|full integral E error|cut rate error|
|---|---|---|---|---|---|
|40,.01,1,1.5,2|.001011,-.000339|1.001296|.7310,.7661,.7782,.7796|.000184568|.000021212|
|40,.005,1,1.5,2|-.004609,-.021917|.986362|.7518,.7830,.7870,.7767|.000016465|.000018686|
|40,.01,2,1.5,2|.048449,.536310|1.143205|.2934,.3371,.3503,.3571|.000435698|.000019215|
|40,.005,2,1.5,2|.042505,.428911|1.116570|.3652,.3734,.3823,.3888|.000026592|.000030910|
|56,.01,1,1.5,2|.005814,.056940|.966558|.6047,.6415,.6544,.6602|.000520450|.000013151|
|56,.005,1,1.5,2|-.010444,-.065070|.955499|.7353,.7728,.7854,.7827|.000037643|.000013551|
|40,.01,1,1.5,0|.120000,.467251|.467251|all <2e-18 absolute|1.05e-12|1.96e-14|
|40,.005,1,2,2|.033502,.178061|1.497691|.7958,.8080,.8159,.8205|.000587669|.000468326|
|40,.005,1,1.5,2 cadence .05|-.004609,-.021917|.986362|.7518,.7830,.7869,.7767|.000016465|.000077012|

Matched initial A=.16; H=.6813814857253776 for seed 1 at both truncations and steps, H=.6745443811060671 for seed 2. Same L=1 domain, not thermodynamic size scaling. Refined seed 1 N40 superficially meets both tail trends, but cut 5.5 falls .876811 -> .697206 between tail quarters, and first quarter energy storage -.052872 vs input 1.016138 exceeds 5%; seed 2 cut 5.5 falls .565965 -> .198598 and global storage remains 35.4% action and 38.4% energy input. Refined N56 seed 1 cut 5.5 .760280 -> .810505, but tail action storage 8.70% and energy storage 6.81% of input fail. Coarse N40 seed 1 may look stationary by tail averages; its first and second quarter action trends .009328 and -.007305 each exceed 5%. Hence no robust two-seed, two-resolution stationary cascade. No log-bin spectral search performed. Time-step refinement improves independent budget strongly without demonstrating long-time trajectory convergence. The cadence-only control is exactly the same trajectory; halving cadence reduces cut mismatch by factor 4.12. Null g=0 all three external sink rates zero (two sinks for each quantity), action and energy stored at input rate; no band transport. More precisely there are two sink channels, four rates across A/E. p=2 control not stationary. Observed flux is physical within the finite Hamiltonian partition, but generic externally driven dispersive waves and finite time/box do not justify a new law. Not a general physical no-go against stationary wave turbulence.

Reproduction: extract the PCT26 Python block immediately above and make the following precise changes (all remaining numerical operations identical). The reported table contains all nine completed configurations. The original PCT26 output format may be retained (input is rates[:,0], sink is rates[:,1:], max absolute residual is max(abs(residual)), initial state v[0]); these are equivalent to the executed output formatting.

~~~python
# Replace function signature:
def run(N=40,dt=.01,T=80.,seed=1,p=1.5,g=2.,J=.12,hi=7.,L=1.,cad=.025):
    # keep PCT26 through F,I definitions; replace RNG/initialization line:
    rng=np.random.default_rng(seed); c=np.zeros((N,N),complex)
    for a,b in sorted(zip(x[pump],y[pump])):
        c[round(a*L)%N,round(b*L)%N]=np.exp(2j*np.pi*rng.random())
    c*=.4/np.linalg.norm(c)
    # retain all PCT26 functions and numerical loop; replace stride only:
    # stride=max(1,round(cad/dt))
    # optionally include initial=v[0].tolist(), cad=cad in out dict.
# Replace config list in main:
configs=[dict(),dict(dt=.005),dict(seed=2),dict(seed=2,dt=.005),
         dict(N=56),dict(N=56,dt=.005),dict(g=0,T=20),
         dict(p=2,T=40,dt=.005),dict(N=40,dt=.005,cad=.05)]
# e.g. python pct27.py 0 (individual runs) through python pct27.py 8.
~~~

All original finite state and pump action assertions succeeded. Additional stationarity claims are deliberately NOT asserted. Spatial truncation convergence, wider inertial interval and statistical averaging remain unestablished. No new fundamental law, arithmetic spectrum or RH-specific threshold.

Status: RETIRED / SUPERSEDED as an established scale selector for this specific generic forced cascade, not as a physical model of turbulence. P1 OPEN. Manager handoff: PCT26 requested two-seed/time and matched spatial refinement; completed, acceptance failed despite accurate budgets. Stop repeating this cascade experiment absent an independently motivated new constitutive premise. Next distinct task: examine independently generated discrete scale invariance from an actual dynamical resonance instability (not a prescribed log lattice); derive necessary phase-locking conditions and compare against random detuning and ordinary nonlogarithmic controls. Coordinate to avoid duplicating spiral and oscillator-clock lanes. No routine notification, no schedules or protected files changed.


## PCT28 — 2026-12-02: dynamic parametric decay and competing daughter scales

Preflight: root AGENTS 8db0201d, continuity protocol 61459cfd, board M28 (6449b529), PCT27 latest ledger 8b1d05a2, SC18 tail b5cf0ec0 and spiral interactions tail 63cdcb79. PCT27 rejected persistent generic cascade; SC18 investigated driven difference-frequency mixing, spiral interaction lane covers saddle recurrence; neither is repeated here. Older unrelated Cathedral records and all specialist histories not exhaustively reviewed. M28 specifically assigns energy-accounted scale instability with detuned controls. Hypothesis: an autonomous three-wave parametric decay instability could select a robust daughter wavelength ratio without prescribed log spacing. No primes, zeros, golden pitch, or RH exponent input. Test continuum kinematics, pump-depleting Hamiltonian dynamics and actual simultaneous competition. No physical hardware or priority claim.

Let omega(k)=C|k|^p, p>0, parent K nonzero. Units: C has length^p/time. Normalize wavenumbers by |K| and time by 1/omega(K), canonical amplitudes by parent initial amplitude. In 2D translational symmetry requires k+l=K, resonance requires omega(k)+omega(l)=omega(K). If f=omega(k)/omega(K), 0<f<1, then r=|k|/|K|=f^(1/p), s=|l|/|K|=(1-f)^(1/p). Triangle inequality gives |r-s|<=1<=r+s. For 0<p<1, r+s<1, no exact positive-frequency nonzero decay. p=1 permits all splits collinearly. p>1 permits every f strictly between 0 and 1 with angle cos(theta)=(1+r²-s²)/(2r). This is a continuum, not quantized. Equal daughters give r=2^(-1/p), which varies with p; the frequency factor 1/2 is only equal division of the prepared parent frequency, not an emergent exponent. Even perfect resonance therefore does not uniquely fix wavelength or splitting ratio.

Use canonical weakly nonlinear three-wave normal form: H_lab=sum omega_j |z_j|² + G(a*bc+ab*c*). A local scalar cubic displacement interaction expressed in canonical waves contributes vertex proportional to 1/sqrt(omega0 omega1 omega2), with multiplicities and parent normalization absorbed in g; g=.015 in normalized units. This is a chosen scalar model, not a claim that every wave medium has this vertex. A bounded underlying scalar Hamiltonian may require quartic stabilization; none included in the truncated resonant dynamics. Rotate by conserved action combinations to H=d(|b|²+|c|²)/2+2G Re(a*bc), d=omega1+omega2-omega0, with i zdot=partial H/partial z*. Conserved N_b=|a|²+|b|², N_c=|a|²+|c|² and H imply conserved lab energy and vector momentum. Undepleted parent amplitude A=1, equal daughter amplitude losses gamma (maintained pump, not an isolated energy budget) give linear eigenvalues -gamma +/- sqrt(G²A²-d²/4). Thus threshold G²A²>gamma²+d²/4. Physical growth/loss rates multiply by omega(K). No distinguished threshold independent of material vertex, parent amplitude or losses. For isolated equal-seed daughters, H approximately zero as seed tends to zero; turning point from H and N_b=N_c gives max |b|²=A²-d²/(4G²) on unstable separatrix. Stable branch no macroscopic conversion. Seed and observation-time caveats near threshold. Phase-locking is dynamic, not externally imposed for random competition. On exact resonance G=g/sqrt(f(1-f)), so the strongest scalar growth is at the softest permitted split on [fmin,.5]; derivative-weighted control G=4g sqrt(f(1-f)) reverses ordering and constant G=2g is degenerate. These alternative vertices are phenomenological controls, not derived constitutive laws.

Executed Python/NumPy/SciPy sandbox /tmp/pct28.py final exit 0: 486 exact geometry candidates (81 each, p=.6,1,1.2,1.5,2,3); p=.6 zero valid, all other sets 81. Equal daughter wavelength wavenumber ratios p=1,1.2,1.5,2,3: .5,.561231,.629961,.707107,.793701. For 4 convex p, 4 loss values and 81 candidates, 1296 exact and 20736 random-angle linear eigensystems. Scalar fmin=.1: exact growth max .05 and equal daughter .03. At gamma=.04 only 14/81 exact pairs unstable, equal daughters decay .01; at gamma=.06 none of exact or sampled random pairs unstable. For p=1.5 random-angle unstable proportions gamma=0,.025,.04,.06: .089506,.067901,.010031,0; exact proportions 1,1,.172840,0. For p=2 random proportions .057099,.038580,.005401,0. These are sampled geometric controls, not probability estimates for physical noise.

23 autonomous triad integrations plus 3 tolerance refinements. Baseline p=1.5, f=.1: predicted growth .05, measured .0499999992032, peak daughter action .9999981983. Angle detuned +.04: d=.01227941668, G=.04966235625, predicted growth .04928137183, measured .04928142149, peak .9847044663 versus separatrix .9847158659. p=1.5 f=.5, +.04: peak .7452136542 vs .7452136610; p=2 f=.5 +.04: peak .5001405209 vs .5001421831. Most +.3 controls stable, one near threshold p=1.5 f=.1 retains positive growth .004630027 but 850 duration is too short to see depletion; peak 1.516e-7 vs asymptotic .00947684. Zero coupling peak 1e-12. Four independent relative-to-pump phase controls d=.02,G=.04: growth measured .038724196 to .038731227 vs .03872983346; peak .93748893 to .93749727 vs .9375. Max absolute invariant range 1.27e-14 for isolated triads. Initial fixed time-window slope assertion failed near threshold; final adaptive exponential window corrects that diagnostic, no failed growth assertion suppressed except when fewer than 11 samples exist (reported NaN). No claim near-threshold trajectory reached predicted maximum.

Shared dynamic parent, 21 daughter pairs per experiment, independent random phases in each daughter, uniform frequency split grid, no preselected log ladder. H=sum d_j(n_bj+n_cj)/2+2 Re(a* sum G_j b_j c_j). Conserved |a|²+sum n_bj, |a|²+sum n_cj, each n_bj-n_cj and H. Measure first half-parent-action crossing (not equilibrium). All 15 competitions and one tolerance refinement crossed. For 3 seeds:
- scalar fmin=.1, winning f=.1 all seeds, share .702-.943 of daughter action; scalar fmin=.05, winning f=.05 all seeds, share .976-.996.
- flat vertex fmin=.1, winners .12,.30,.14; shares .084-.093, weighted mean f .282-.299. Numerical tie-breaking of theoretical equal growth is meaningless.
- derivative vertex, winners .48,.46,.48, shares .229-.298, mean .413-.428 (linear fastest f=.5).
- random angular detuning +/- .3 scalar vertex, winners .1,.1,.16, shares .99975,.86032,.47652; finite-time competition may differ from linear ranking.
- maximum invariant range 1.65e-14. Refined seed1 scalar fmin=.1 first half-action time 272.4717249125 and share .8468266055 unchanged to printed precision.

Thus even genuine nonlinear parametric amplification and energy transfer do not autonomously select a universal scale ratio in this class: scalar vertex prefers tested soft cutoff, altered vertex changes preference, degeneracy lets noise determine outcomes. Not a general no-go for interacting waves, since cross-pair couplings, detuning shifts, saturation, ultraviolet/infrared convergence, full underlying PDE and thermalization not established; finite frequency grid and initially prepared parent are deliberate model choices. No stationary log-periodic spectrum or arithmetic signal tested/established. Physical discriminating prediction: tune independently measured dispersion and angular detuning at fixed parent; measure daughter onset rate and pump depletion, with independent material coupling calibration. If universal selection were real it would have to persist against the vertex and soft-cutoff variations; it does not in this model. Ordinary wave mixing, no fundamental discovery.

Reproduction (executed Python operations, all output formatting retained except insignificant display details):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
rng=np.random.default_rng(20261202)
g=.015; A=1.; eps=1e-6
def mode(p,r,theta,g=g):
    w=r**p; v=(1+r*r-2*r*np.cos(theta))**(p/2)
    return w,v,w+v-1,g/np.sqrt(w*v)
def growth(d,G,loss=0):
    mat=np.array([[-loss-1j*d/2,-1j*G*A],[1j*G*A,-loss+1j*d/2]])
    s=max(eigvals(mat).real); pred=-loss+np.sqrt(max(0.,(G*A)**2-(d/2)**2))
    assert abs(s-pred)<1e-12
    return s
def resonant(p,f):
    r=f**(1/p); s=(1-f)**(1/p); c=(1+r*r-s*s)/(2*r)
    if c>1+1e-12 or c< -1-1e-12:return None
    theta=np.arccos(np.clip(c,-1,1)); w,v,d,G=mode(p,r,theta)
    assert abs(d)<1e-12
    return r,theta,G
for p in [.6,1,1.2,1.5,2,3]:
    rs=[resonant(p,f) for f in np.linspace(.1,.5,81)]
    ok=[r for r in rs if r is not None]
    print('dispersion',p,len(ok),'equal',rs[-1],'soft',rs[0])
    assert len(ok)==(0 if p<1 else 81)
for p in [1.2,1.5,2,3]:
    fs=np.linspace(.1,.5,81); rows=[resonant(p,f) for f in fs]
    assert np.argmax([x[2] for x in rows])==0
    for loss in [0,.025,.04,.06]:
        e=[growth(0,x[2],loss) for x in rows]
        random=[]
        for r,t,G in rows:
            for th in rng.uniform(0,np.pi,16):
                _,_,d,J=mode(p,r,th);random.append(growth(d,J,loss))
        print('loss',p,loss,np.mean(np.array(e)>1e-12),np.mean(np.array(random)>1e-12),max(e),e[-1])
def run(d,G,phase=0,tol=1e-10):
    z0=np.array([A,eps*np.exp(1j*phase),eps*np.exp(-1j*np.pi/2)])
    def rhs(t,z):
        a,b,c=z
        return -1j*np.array([G*b*c,d*b/2+G*a*c.conjugate(),d*c/2+G*a*b.conjugate()])
    ts=np.linspace(0,850,4251)
    sol=solve_ivp(rhs,(0,850),z0,t_eval=ts,rtol=tol,atol=tol*1e-3,method='DOP853',max_step=1.)
    assert sol.success
    a,b,c=sol.y; na,nb,nc=abs(a)**2,abs(b)**2,abs(c)**2
    H=d*(nb+nc)/2+2*G*np.real(a.conjugate()*b*c)
    err=max(np.ptp(na+nb),np.ptp(na+nc),np.ptp(H))
    assert err<1e-8
    s=growth(d,G); mask=(s*ts>=4)&(s*ts<=6)&(abs(b)<.001)
    measured=np.polyfit(ts[mask],np.log(abs(b[mask])),1)[0] if sum(mask)>10 else np.nan
    if np.isfinite(measured):assert abs(measured-s)<2e-4
    peak=max(nb);pred=max(0.,1-(d/(2*G))**2) if G else 0
    if s>.02:assert abs(peak-pred)<2e-4
    if s<1e-12:assert peak<1e-8
    return s,measured,peak,pred,err
cases=[]
for p in [1.5,2]:
    for f in [.1,.23,.5]:
        r,t,G=resonant(p,f);cases.append((f'{p}/{f}',0,G,0))
        for shift in [.04,.3]:
            _,_,d,J=mode(p,r,t+shift);cases.append((f'{p}/{f}/angle+{shift}',d,J,0))
for phase in rng.uniform(0,2*np.pi,4):cases.append(('phase',.02,.04,phase))
cases.append(('zero',.02,0,0))
for name,d,G,phase in cases:
    result=run(d,G,phase);print('dyn',name,d,G,phase,result)
for name,d,G,phase in cases[:3]:
    print('refine',name,run(d,G,phase,1e-12))
def compete(seed,fmin,vertex,detune=0,tol=1e-10):
    rr=np.random.default_rng(seed);fs=np.linspace(fmin,.5,21);p=1.5
    rows=[resonant(p,f) for f in fs];D=[];J=[]
    for f,(r,t,G) in zip(fs,rows):
        w,v,d,j=mode(p,r,t+detune*rr.uniform(-1,1))
        D.append(d);J.append({'scalar':j,'flat':2*g,'derivative':4*g*np.sqrt(w*v)}[vertex])
    D=np.array(D);J=np.array(J);n=len(J)
    z0=np.r_[1+0j,eps*np.exp(2j*np.pi*rr.random(2*n))]
    def rhs(t,z):
        a=z[0];b=z[1:n+1];c=z[n+1:];return -1j*np.r_[np.dot(J,b*c),D*b/2+J*a*c.conj(),D*c/2+J*a*b.conj()]
    def ev(t,z):return abs(z[0])**2-.5
    ev.terminal=True;ev.direction=-1
    so=solve_ivp(rhs,(0,2000),z0,events=ev,rtol=tol,atol=tol*1e-3,method='DOP853',max_step=1.)
    a=so.y[0];b=so.y[1:n+1];c=so.y[n+1:];nb=abs(b)**2;nc=abs(c)**2
    H=D@((nb+nc)/2)+2*np.real(a.conj()*(J@(b*c)))
    err=max(np.ptp(abs(a)**2+nb.sum(axis=0)),np.ptp(abs(a)**2+nc.sum(axis=0)),np.ptp(H),np.max(np.ptp(nb-nc,axis=1)))
    assert so.success and err<1e-8
    weight=(nb[:,-1]+nc[:,-1]);weight/=sum(weight);i=np.argmax(weight)
    return bool(len(so.t_events[0])),so.t[-1],fs[i],weight[i],weight@fs,fs[np.argmax([growth(d,j) for d,j in zip(D,J)])],err
for seed in [1,2,3]:
    for fmin,vertex,detune in [(.1,'scalar',0),(.05,'scalar',0),(.1,'flat',0),(.1,'derivative',0),(.1,'scalar',.3)]:
        print('compete',seed,fmin,vertex,detune,compete(seed,fmin,vertex,detune))
print('compete refine',compete(1,.1,'scalar',0,1e-12))
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for triad resonance geometry and finite normal-form invariants; RETIRED / SUPERSEDED as universal wavelength ratio selector in this specified class. P1 OPEN. Manager handoff: M28 decay competition request executed, no independent arithmetic signature and no user notification. Do not continue generic triad parameter sweeps. Next distinct premise: check whether physical locality and a separately derived conservation constraint restrict *simultaneously resonant closed networks* (rather than single parent branching) to isolated scale ratios, with native dispersion and random/nonlogarithmic controls, only if genuinely distinct from other lanes. No schedule, protected workflow or historical evidence changes. CI and independent audit pending.


## PCT29 — 2026-12-02: simultaneous closed quartet networks, independent aspect deformation

Preflight: root AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL, M29 BOARD 84d09393 and PCT28 39f1999b, SC18 tail b5cf0ec0 inspected. M29 expressly requests simultaneous resonant closed networks, not isolated triad retuning. SC18 is prepared difference-frequency mixing; its proposed broadband work is distinct from our exact resonance-graph geometry and row/column invariants. Historical Cathedral queues and all other specialist histories not exhaustively reviewed, no changes to them. Hypothesis: simultaneous exact resonances plus local momentum and energy conservation might select an isolated physical aspect or scale ratio. No zeta, primes, golden pitch, or RH exponent inserted.

Physical model: local defocusing cubic nonlinear Schrödinger wave on a rectangular periodic domain, i ψ_t = -D ∇²ψ + G |ψ|²ψ, D>0, G>0. D has dimensions length²/time, G times density has dimensions 1/time. The Hamiltonian is the spatial integral of D |∇ψ|² + G |ψ|⁴/2; norm, momentum and energy are conserved. Use Fourier coefficients normalized by a fixed mean density and frequency unit D (2π/Lx)², r=Lx/Ly, dimensionless g=G times mean density / frequency unit. Compare r independently at equal g and initial normalized modal occupations/phases (e.g. hold Lx, D, mean density and G fixed). Dimensionless mode frequency w(m,n)=m²+r²n². Galerkin truncate to m,n in {-1,0,1}. This is a physically motivated finite projection, not a full PDE convergence certificate. No forced pump. General p controls w=(m²+r² n²)^(p/2) are fractional dispersion controls, not all local differential operators; random frequency perturbation is a phenomenological diagonal detuning control, not a native local medium.

For a-b+c=d, let u=a-b and v=c-b. Exact resonance w_a-w_b+w_c-w_d=-2(u_x v_x+r² u_y v_y)=0. If r² irrational, the integer products vanish separately; the only nontrivial interactions are axis-aligned rectangles, which are exact at *every* r>0. For any finite mode set only finitely many exceptional positive r² can add other rectangles. The construction works for larger integer grids too: simultaneous network closure does not quantize r, since each axis-aligned rectangle survives any independent axis deformation. With irrational r² the averaged quartic Hamiltonian is identical in normalized coordinates, and invariant under independent row/column phases z_mn -> exp(i alpha_m+i beta_n) z_mn. Consequently each row action and column action is conserved; these constraints come from the resonant local interaction, not a prescribed geometric ratio. Linear physical energy is also conserved by exact resonance. The rotating-frame Hamiltonian on slow time τ=g t is H_R=(1/2) sum over resonant a-b+c=d z_a z_b* z_c z_d*, with i dz_d/dτ = sum z_a z_b* z_c. Full projected dynamics keeps every term with phase exp[-i(w_a-w_b+w_c-w_d) τ/g]. Full lab H = sum w |z|² + g/2 sum z_a z_b* z_c z_d* exp[-i delta τ/g], not just kinetic energy. Positive finite defocusing Hamiltonian gives bounded norm and no runaway energy. No assertion of thermal equilibrium, dissipation or asymptotic phase locking.

Executed /tmp/pct29.py with NumPy/SciPy (OPENBLAS_NUM_THREADS=1), exit 0. 361 ordered momentum-conserving terms, including 72 nontrivial axis-rectangle terms (nine geometric rectangles times eight ordered terms). Five generic aspects .73,1.17,1.37,2.03,sqrt(2) each have exactly these 72 terms in this finite box (the last has rational r² but no extra terms on this grid). Square r=1 has 80; p=1.6 or 2.4 have 40 at r=1.37 and 48 at r=1. Random per-mode Gaussian detuning amplitude .15 eliminates all nontrivial exact resonances in the chosen seed; not a statement about near-resonances. 27 resonant integrations across three independent complex-Gaussian normalized initial states. On τ in [0,4], sample every .02; peak half-L1 occupation displacement for the generic networks .2286324665,.2547476893,.3276635267. Max difference across aspects for matched seed below 9.7e-15, row/column drift below 1.38e-13. Square control peak displacements .4089038958,.4150574776,.3329914668; row/column drift .2169023,.0993631,.0564174 (not conservation in square network). Nonquadratic p controls identical to each other on this finite grid, peaks .1070076,.0534088,.3229781. Random detuned exact-resonance control max displacement 2.46e-14. These are deterministic finite-time occupations, not statistical evidence for prime distribution.

Nine full nonaveraged integrations with same seed 1 and g=.08,.025,.008, plus two repeated/refined integrations. Max absolute difference of each modal occupation over the observation grid versus resonant prediction, in descending g:
- r=.73: .016426149,.005247878,.001630348.
- r=1.37: .025660628,.008450172,.002666805.
- r=2.03: .017892583,.005762309,.001865159.
At smallest g, corresponding row/column drift .003528881,.001953418,.001653903. Maximum absolute norm/momentum/total energy range (largest of individual components, not relative) across all simulations 6.06e-9. Repeated r=1.37,g=.008 at rtol 2e-11 instead of 2e-9 changes max occupation only 8.19e-10 and reduces conservation range from 2.42e-9 to 1.77e-11. A finite-time approximate linear-in-g error is observed, not a rigorous uniform averaging estimate near exceptional aspect ratios. Additional repeated resonant baselines for the full tests were executed as in the code. All final numerical assertions succeeded.

Interpretation: even many locally interacting closed resonant loops plus their extra conservation laws can leave a continuous shape freedom. This rules out the proposed necessity of a universal discrete scale ratio from these constraints alone, in this specified separable quadratic dispersion class. It does not exclude geometry-dependent vertices, evolving domains, dissipation, boundary stress or other dispersions; no logarithmic or arithmetic signal demonstrated. Falsifiable physical prediction: in a weakly interacting rectangular periodic wave simulator with calibrated quadratic dispersion and equal normalized initial Fourier occupations/phases, generic aspect deformations preserve the leading slow-time occupation trajectory and separate marginal actions; a square box activates additional resonant channels. Compare optical or matter-wave Fourier populations at matched g t, not equal lab time if nonlinear frequency varies. Finite g and proximity to an exceptional aspect matter. This is conventional four-wave resonance physics, not a novel fundamental law or an RH proof. The finite nine-mode truncation, prescribed rigid domain, chosen positive coupling and finite time are explicit limitations. No physical apparatus tested.

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import product
K=np.array(list(product(range(-1,2),repeat=2))); n=len(K); ix={tuple(k):i for i,k in enumerate(K)}
T=np.array([(a,b,c,ix[tuple(K[a]-K[b]+K[c])]) for a,b,c in product(range(n),repeat=3) if tuple(K[a]-K[b]+K[c]) in ix]); A,B,C,D=T.T
W=np.eye(n)[D].T
nontriv=(A!=B)&(C!=B)
rect=(K[A,0]-K[B,0])*(K[C,0]-K[B,0])==0
rect &= (K[A,1]-K[B,1])*(K[C,1]-K[B,1])==0
rng=np.random.default_rng(29)
ratios=[.73,1.17,1.37,2.03,float(np.sqrt(2))]
for seed in [1,2,3]:
    r=np.random.default_rng(seed); z=r.normal(size=n)+1j*r.normal(size=n); z/=np.linalg.norm(z)
    np.save('/tmp/pct29_z%d.npy'%seed,z)
def model(r,p=2,random=0):
    w=(K[:,0]**2+(r*K[:,1])**2)**(p/2)
    if random: w=w+random*np.random.default_rng(82).normal(size=n)
    delta=w[A]-w[B]+w[C]-w[D]
    reson=np.abs(delta)<1e-10
    return w,delta,reson
def run(r,p,seed,g=.01,full=False,random=0,tol=2e-9):
    w,delta,res=model(r,p,random)
    z0=np.load('/tmp/pct29_z%d.npy'%seed)
    mask=np.ones(len(T),bool) if full else res
    a,b,c,d=T[mask].T; det=delta[mask]; nt=len(a)
    def rhs(t,z):
        v=z[a]*z[b].conj()*z[c]*np.exp(-1j*det*t/g)
        return -1j*(np.bincount(d,v.real,minlength=n)+1j*np.bincount(d,v.imag,minlength=n))
    ts=np.linspace(0,4,201)
    so=solve_ivp(rhs,(0,4),z0,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853',max_step=.05 if not full else np.inf)
    assert so.success
    z=so.y; N=abs(z)**2
    e=w@N+g*.5*np.real(np.sum(z[a]*z[b].conj()*z[c]*z[d].conj()*np.exp(-1j*det[:,None]*ts[None,:]/g),axis=0))
    err=max(np.ptp(N.sum(axis=0)),np.max(np.ptp(K.T@N,axis=1)),np.ptp(e))
    rows=N.reshape(3,3,-1).sum(axis=1); cols=N.reshape(3,3,-1).sum(axis=0)
    rowcol=max(np.ptp(rows,axis=1).max(),np.ptp(cols,axis=1).max())
    transfer=np.max(np.sum(abs(N-N[:,0,None]),axis=0))/2
    assert err<2e-6,(err,r,p,g,full)
    return N,(int(np.sum(res&nontriv)),transfer,rowcol,err,so.nfev)
print('ordered triples',len(T),'axis rectangle nontrivial',sum(rect&nontriv))
for r in ratios:
    w,delta,res=model(r); assert np.array_equal(res&nontriv,rect&nontriv)
    print('generic',r,sum(res&nontriv))
for p in [1.6,2,2.4]:
    for r in [1,1.37]:
        _,_,m=model(r,p); print('graph',p,r,sum(m&nontriv))
for seed in [1,2,3]:
    base,bmet=run(ratios[0],2,seed)
    print('base',seed,bmet)
    for r in ratios[1:]:
        N,met=run(r,2,seed); err=np.max(abs(N-base));assert err<1e-9 and met[2]<1e-8
        print('aspect',seed,r,err,met)
    for r,p,random in [(1,2,0),(1.37,1.6,0),(1.37,2.4,0),(1.37,2,.15)]:
        N,met=run(r,p,seed,random=random);print('control',seed,r,p,random,met)
for r in [.73,1.37,2.03]:
    base,_=run(r,2,1)
    for g in [.08,.025,.008]:
        N,met=run(r,2,1,g,True);print('full',r,g,np.max(abs(N-base)),met)
x,m=run(1.37,2,1,.008,True,tol=2e-9); y,q=run(1.37,2,1,.008,True,tol=2e-11)
print('refine',np.max(abs(x-y)),m,q)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact closed-network deformation and marginal conservation, local simulation certificate executed; RETIRED / SUPERSEDED as a universal shape selector based solely on quadratic resonances in this rigid box. P1 OPEN. Manager handoff: M29 assignment completed; no fundamental discovery or broad falsification, no user notification. Do not repeat isolated resonant graph sweeps. A distinct next physical premise could test finite-bandwidth near-resonant activation with an independently dynamic shape variable and its conjugate stress, only if derived with a conserved total Hamiltonian and distinguishable from manager gauge/shape work; otherwise seek a different observable with independent constraints. No protected files, schedules or prior evidence changed. CI and independent audit pending.


## PCT30 — 2026-12-03: finite-band quartet transfer with reciprocal anisotropy and measured shape excitation

Preflight: AGENTS.md 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, PCT29 CRITICAL_THRESHOLD 0b2b44dc (commit 971ee32c), M30 BOARD c7ad2dba read. M30 assigns finite-band near-resonant activation with independent energy transfer and derived constraints; scattering lane is cavity eigenbranch torque, manager lane is gauge pair response. This experiment is nonlinear quartet population conversion and its reciprocal anisotropy work, not either lane. Other specialist histories and unrelated Cathedral queues not exhaustively retrieved. No historical results modified.

Hypothesis: a dynamical anisotropy coordinate may open or shut a previously detuned conversion channel via reciprocal wave stresses, independent of arithmetic assumptions. Take fixed periodic coordinates, dispersion D(kx² exp(x)+ky² exp(-x)), with dimensionless log anisotropy x, constant determinant and independent elastic coordinate having restoring energy K(x-x0)²/2 and kinetic p²/(2M). This can represent an effective mass tensor coupled to a material strain, not necessarily literal moving walls. The latter would require additional boundary-velocity mode coupling. Frequencies in units D k0², action in units of fixed total modal action N, energy in N D k0² (classical action units), time in 1/(D k0²); K,M are correspondingly scaled positive stiffness and inertia. Local defocusing |psi|^4 Hamiltonian projected to four axial modes (+/-1,0),(0,+/-1). No zeta, golden ratio, prime inputs, target exponent or prescribed temporal drive. Equal +/- occupation within each axis is invariant under pair conversion; total action and momentum conserved within this Galerkin model. Modes outside the four-mode subspace are discarded, not claimed dynamically absent in full PDE.

Let z=Nx-Ny in [-1,1], theta=arg(ax+ ax- conj(ay+ ay-)), so each x mode has occupation (1+z)/4 and each y mode (1-z)/4. Ordered momentum conserving quartic terms are 2N²-sum Nj²+8 Re(ax+ ax- conj(ay+ ay-)), N=1. Thus reduced Hamiltonian
H=cosh(x)+z sinh(x)+g[7/8-z²/8+(1-z²)cos(theta)/4]+K(x-x0)²/2+p²/(2M).
Canonical equations z'=4 H_theta=-g(1-z²)sin(theta), theta'=-4 H_z=-4sinh(x)+g z(1+2cos(theta)), x'=p/M, p'=-sinh(x)-z cosh(x)-K(x-x0). Exact autonomous H conservation by the antisymmetric Poisson bracket. The mechanical sector E_m=K(x-x0)²/2+p²/(2M) satisfies E_m'=-(sinh(x)+z cosh(x))x', so integrated reciprocal power can be compared independently with measured mechanical energy change, rather than using population transfer alone.

Independent prediction: define V(x,z)=cosh(x)+z sinh(x)+K(x-x0)²/2 and v(z)=min_x V(x,z); strict convexity follows from cosh(x)+z sinh(x)>=0 and K>0. Define shape excitation J=p²/(2M)+V(x,z)-v(z)>=0. At axis population parity z=0, conservation requires
E-v(0)-9g/8 <= J <= E-v(0)-5g/8.
In particular, E<v(0)+5g/8 prohibits a crossing for any M, phase history or duration. If E>v(0)+9g/8, passage instead requires a positive shape-excitation budget; in the exactly minimized (quasistatic) model J=0 passage is impossible. This latter limit is not claimed a uniform dynamical adiabatic theorem. The inequality is a necessary condition, not sufficiency. The frozen-coordinate control has its own finite energy band at z=0, with both upper and lower boundaries. For dispersion omega proportional to |k|^p use cosh(a x)+z sinh(a x), a=p/2; a fixed seeded axis-pair frequency detuning adds delta z, leaves mechanical stress unchanged and preserves the parity energy band at fixed E. Fractional dispersion and detuning controls are phenomenological, not universal local constitutive laws.

Executed three Python scripts below with NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0; 54 main/control trajectories plus 4 event diagnostics (first 18 main trajectories were also rerun once during development, not counted). T=150, no damping, no stationary equilibrium claim. Initial z=.8, theta=pi/2 unless noted, x at exact instantaneous stress balance, p=0. g=.09. 18 baseline dynamic/frozen pairs K=.4,1.5,5 and x0=0,.2,.5 (nine settings, two runs each). All negative energy margins prevented parity crossing; positive margin alone did not guarantee it. At K=5,x0=.2,M=1, dynamic minimum z=.433059669 versus frozen -.085432577, despite dynamic margin +.095272843. Dynamic mechanical energy range .073823139, net wave-to-mechanical work .027758386, sampled work balance error 4.41e-10. Six inertia runs M=.03,.1,1,10,100,1000 yield min z .433397,.433379,.433060,.429677,.233422,-.189829. At fixed energy and material stiffness changing inertia changes conversion, rather than selecting a universal threshold. Five seeded phase controls: dynamic minima [.361251,.328789,.424127,.578088,.600352], frozen [-.207796,-.264620,-.100366,.134638,.161806]. Zero nonlinear coupling gives exactly fixed z=.8. Tightening tolerance from 1e-9 to 1e-12 changes baseline min z by 1.50e-13; max absolute energy range across main trajectories 9.28e-12; largest sampled work residual 5.24e-7 (fastest mechanical case, quadrature not integrator error). Three power-law control pairs a=.8,1.2,1.5, dynamic minima [.483186,.353802,.219701], frozen [.263089,-.735594,.499776]. Six random axis detunings from seed 30, sigma=.04, dynamic minima [.661112,.572058,.179155,.383198,.364828,.704392], frozen [.631079,.425572,-.767653,-.286530,-.360937,.695211]. All energy and negative-margin assertions succeeded; control work residual <=5.24e-9.

Key diagnostic: at the baseline initial state parity requires J>=.0502728427883. Directly measured max J for M=.03,1,100,1000: 2.85518e-6,9.67692e-5,.0280859531,.0863455244. First three show no crossing; M=1000 has two event-located crossings with J=.0648024394,.0735435706, both inside the required energy band. This is a concrete prediction for calibrated wave populations and independently measured strain/kinetic energy, not an arithmetic signal. Scope: finite four-mode prepared states, arbitrary material parameters, finite observation time, no dissipative equilibrium, no physical apparatus, no full-PDE convergence. Conventional reciprocal detuning and mechanical energy storage explain the effect; no universal scale ratio, logarithmic arithmetic spectrum or RH-specific stability law. No reason to notify user.

Reproduction: first file pct30.py (executed locally /tmp/pct30.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def H(y,g,K,M,x0):
 z,t,x,p=y
 return np.cosh(x)+z*np.sinh(x)+g*(7/8-z*z/8+(1-z*z)*np.cos(t)/4)+K*(x-x0)**2/2+p*p/(2*M)
def eq(z,K,x0):
 return brentq(lambda x:np.sinh(x)+z*np.cosh(x)+K*(x-x0),-10,10)
def run(g,K,M,x0,z0,theta0,kind='dynamic',tol=1e-9,T=150,p0=0):
 x=eq(z0,K,x0); y0=np.array([z0,theta0,x,p0])
 def rhs(t,y):
  z,th,x,p=y
  return [-g*(1-z*z)*np.sin(th),-4*np.sinh(x)+g*z*(1+2*np.cos(th)),p/M if kind=='dynamic' else 0,-np.sinh(x)-z*np.cosh(x)-K*(x-x0) if kind=='dynamic' else 0]
 s=solve_ivp(rhs,(0,T),y0,rtol=tol,atol=tol*.02,method='DOP853',max_step=.15,t_eval=np.linspace(0,T,3001)); assert s.success
 z,th,x,p=s.y; E=H(s.y,g,K,M,x0); drift=np.ptp(E); assert drift<1e-7,(drift,kind)
 Em=p*p/(2*M)+K*(x-x0)**2/2
 pow=-(np.sinh(x)+z*np.cosh(x))*p/M if kind=='dynamic' else np.zeros_like(p)
 from scipy.integrate import simpson
 work=simpson(pow,x=s.t); residual=abs(work-(Em[-1]-Em[0]))
 xm=eq(0,K,x0) if kind=='dynamic' else x[0]
 barrier=np.cosh(xm)+K*(xm-x0)**2/2+5*g/8
 margin=E[0]-barrier
 if margin<-1e-9: assert min(z)>-1e-8
 return dict(margin=float(margin),minz=float(min(z)),cross=bool(min(z)<0),drift=float(drift),workres=float(residual),mech_range=float(np.ptp(Em)),xrange=float(np.ptp(x)),work=float(work))
if __name__=='__main__':
 z0=.8; g=.09
 for K in [.4,1.5,5.]:
  for x0 in [0.,.2,.5]:
   for kind in ['dynamic','frozen']:
    v=run(g,K,1.,x0,z0,np.pi/2,kind);print(K,x0,kind,v)
 print('controls K=5 x0=.2')
 for M in [.03,.1,1.,10.,100.,1000.]:
  print('mass',M,run(g,5,M,.2,z0,np.pi/2,T=150))
 for seed in range(5):
  theta=np.random.default_rng(seed).uniform(0,2*np.pi)
  for kind in ['dynamic','frozen']:
   print('phase',seed,theta,kind,run(g,5,1,.2,z0,theta,kind,T=150))
 print('zero',run(0,5,1,.2,z0,np.pi/2))
 print('refine',run(g,5,1,.2,z0,np.pi/2,tol=1e-12))
~~~
Second file pct30ctrl.py:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,simpson
from scipy.optimize import brentq
def trial(a,delta,kind):
 g=.09;K=5.;M=1.;x0=.2;z0=.8
 x=brentq(lambda x:a*(np.sinh(a*x)+z0*np.cosh(a*x))+K*(x-x0),-10,10)
 def rhs(t,y):
  z,th,x,p=y
  return [-g*(1-z*z)*np.sin(th),-4*(np.sinh(a*x)+delta)+g*z*(1+2*np.cos(th)),p/M if kind=='dynamic' else 0,-a*(np.sinh(a*x)+z*np.cosh(a*x))-K*(x-x0) if kind=='dynamic' else 0]
 t=np.linspace(0,150,3001);s=solve_ivp(rhs,(0,150),[z0,np.pi/2,x,0],t_eval=t,rtol=1e-10,atol=2e-12,method='DOP853',max_step=.15);assert s.success
 z,th,x,p=s.y
 em=p*p/2/M+K*(x-x0)**2/2
 e=em+np.cosh(a*x)+z*(np.sinh(a*x)+delta)+g*(7/8-z*z/8+(1-z*z)*np.cos(th)/4)
 work=simpson(-a*(np.sinh(a*x)+z*np.cosh(a*x))*p/M,x=t) if kind=='dynamic' else 0
 err=abs(work-(em[-1]-em[0])); assert np.ptp(e)<1e-8 and err<1e-5
 xm=brentq(lambda x:a*np.sinh(a*x)+K*(x-x0),-10,10) if kind=='dynamic' else x[0]
 margin=e[0]-(np.cosh(a*xm)+K*(xm-x0)**2/2+5*g/8)
 if margin<0:assert min(z)>0
 return float(min(z)),float(margin),float(np.ptp(e)),float(err)
if __name__=='__main__':
 rng=np.random.default_rng(30)
 for a,d in [(.8,0),(1.2,0),(1.5,0)]+[(1,float(d)) for d in rng.normal(0,.04,6)]:
  for kind in ['dynamic','frozen']:print(a,d,kind,trial(a,d,kind))
~~~
Third file pct30diag.py (same directory as pct30.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from pct30 import H,eq
K=5.;x0=.2;g=.09;z0=.8
for M in [.03,1.,100.,1000.]:
 def rhs(t,y):
  z,th,x,p=y
  return [-g*(1-z*z)*np.sin(th),-4*np.sinh(x)+g*z*(1+2*np.cos(th)),p/M,-np.sinh(x)-z*np.cosh(x)-K*(x-x0)]
 def event(t,y):return y[0]
 s=solve_ivp(rhs,(0,150),[z0,np.pi/2,eq(z0,K,x0),0],t_eval=np.linspace(0,150,3001),events=event,rtol=1e-10,atol=2e-12,method='DOP853',max_step=.15);assert s.success
 z,th,x,p=s.y
 xm=np.array([eq(float(zz),K,x0) for zz in z]);V=lambda x,z:np.cosh(x)+z*np.sinh(x)+K*(x-x0)**2/2
 exc=p*p/(2*M)+V(x,z)-V(xm,z)
 need=H(s.y[:,0],g,K,M,x0)-V(eq(0,K,x0),0)-9*g/8
 assert np.min(exc)>-1e-10
 if exc.max()<need:assert min(z)>0
 print(M, 'max shape excitation',exc.max(),'required',need,'crossings',len(s.t_events[0]))
 for q in s.y_events[0]:
  z,th,x,p=q;ex=p*p/(2*M)+V(x,0)-V(eq(0,K,x0),0);assert ex>=need-1e-9
  print('cross excess',ex)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite quartet Hamiltonian, energy accessibility inequality and local numerical certificate. Retire generic near-resonant strain scans as a route to universal ratio selection; not a general no-go. Manager handoff: M30 assignment completed; measured stress work and shape excitation discriminate dynamic and frozen models. P1 OPEN. No fundamental arithmetic law. Independent audit and CI pending; code embedded in shared note, not registered in Cathedral CI because distinct research lane. Preserve all prior evidence and schedules. RESUME HERE: do not retune this quartet. Seek an independent composition constraint, e.g. whether lossless local scattering composition through a network has a physically measurable invariant under subdivision without imposing arithmetic lengths; coordinate against scattering lane before executing. No notification warranted.


## PCT31 — 2026-12-03: causal composition invariant for broadband acoustic transmission

Preflight: AGENTS 8db0201d, continuity 61459cfd, PCT30 e8ed8daa and M31 BOARD 54756110 read; SCATTERING 9a87e999 inspected for overlap. M31 explicitly assigns subdivision-invariant lossless local scattering composition to this lane. Scattering lane is reciprocal cavity/rotor PDE; manager lane is local dilation observable; this experiment instead measures flux transmission and first arrival in a fixed one-dimensional stack. Unrelated Cathedral queues and complete specialist histories not retrieved. No prime, zeta, golden pitch or critical exponent used as input. Historical work retained.

Hypothesis: causal positive propagation delays and conservative interface composition could force a physically measurable logarithmic transport invariant independent of geometry subdivision. Acoustic equations rho u_t=-p_x, K^-1 p_t=-u_x, with piecewise positive density rho and bulk modulus K, local energy density (rho u^2+p^2/K)/2 and flux pu. Each layer has finite speed c=sqrt(K/rho), impedance Z=sqrt(K rho) and transit time tau=length/c>0. Pressure and velocity continuous at interfaces; flux-normalized amplitude reflection r_j=(Z_(j+1)-Z_j)/(Z_(j+1)+Z_j)=tanh(delta log Z_j/2), amplitude transmission t_j=sqrt(1-r_j^2), reverse reflection -r_j. Impedance ratios dimensionless; omega*tau dimensionless. All layer parameters are independent experimental settings, not derived constants.

With matched exterior loads and harmonic convention exp(-i omega t), let R,L=reflection amplitude, log power transmission of right substack. Adding interface j and following layer of delay tau_j updates
q=exp(2 i omega tau_j -2 b tau_j),
R_new=(r_j+q R)/(1+r_j q R),
L_new=L+log(1-r_j^2)-2 b tau_j-2 log|1+r_j q R|.
Here b>=0 is optional ideal frequency-independent distributed amplitude loss per transit time, not derived from a microscopic lossy material. b=0 is strictly lossless, T+|R|^2=1. With passive loss, T+|R|^2<=1; missing power is absorbed in the matched attenuator model. Rightmost terminal interface initializes R=r_last, L=log(1-r_last^2).

Exact prediction: mean over an entire common frequency period (delays integer multiples of tau0), or asymptotic uniform frequency average for any finite set of strictly positive delays, satisfies
mean(log T) = sum_j log(1-r_j^2) - 2 b sum_j tau_j = log(T_direct).
T_direct is the squared flux-normalized earliest transmitted pulse coefficient, with delays factored out; every multiple reflection arrives later. This is not the mean transmitted energy. Proof: for Im(omega)>=0, |q|<=1 and the real-r disk automorphism maps |qR|<=1 to |R_new|<=1. Each correction F=log(1+r_j q R) has an analytic bounded branch (power series) since |r_j|<1. For commensurate delays set z=exp(2i omega tau0); F is analytic in the unit disk, F(0)=0, so its circle average vanishes exactly. For general positive delays integrate F over rectangle [0,W]+i[0,H]; vertical-edge contributions divided by W vanish for fixed H as W->infinity by boundedness. The top edge is uniformly O(exp(-2 H tau_j)); then H->infinity proves the asymptotic mean zero without independent random-phase assumption. No rate uniform in vanishing delay or unbounded number of interfaces asserted. Equivalently mean dB insertion loss equals direct-pulse insertion loss. All powers are dimensionless.

Subdivision of an unchanged homogeneous layer adds r=0 and splits its delay, leaving entire spectrum and first arrival unchanged. In contrast grading an actual jump into N equal log-impedance steps changes material: for fixed endpoint ratio exp(B), mean(-log T)=2N log cosh(B/(2N)) ~ B^2/(4N), tends to zero. At zero frequency and b=0, all interface matrices combine to net impedance jump; T(0)=sech^2(B/2) independent of grading. This gives a concrete distinction between causal high-band averaged loss and coherent static mismatch; do not exchange high-band and zero-delay limits. N counts interfaces, not primes. Power loss in a lossless stack is reflection, not dissipation. No critical universal exponent, arithmetic spectrum or threshold follows. This is a standard minimum-phase mechanism, not a novelty claim. Relevant literature: https://doi.org/10.1093/gji/ggaa020 explicitly describes onset-referenced 1D transmission and inverse as a minimum-phase pair; https://doi.org/10.1046/j.1365-2478.2003.00381.x describes flux-normalized recursive layered scattering. No priority claim or comprehensive literature review.

Executed locally /tmp/pct31.py with NumPy, OPENBLAS_NUM_THREADS=1, exit 0 (one nonfatal np.trapz deprecation warning). 17 impedance profiles (flat, power .7, inverse power, exponential, alternating, 12 seeded random); each tested on two integer-delay sets, an exact equal-impedance split, and two passive loss strengths. Independent flux transfer matrix versus recursion on subsampled frequencies; 7 grading counts and 4 finite-window incommensurate tests. 65536 samples across common period; maximum of period-average and independent matrix discrepancies 3.46945e-15. Lossless flux closure asserted <1e-12, passive flux inequality asserted. Power mean log T=-.10543482941014545, arithmetic mean .902986543 vs .903608792 with changed delays; exponential -.10103714383613446, arithmetic mean .908295204 vs .909021371; alternating -2.218986521040792, arithmetic .223641772 vs .240170172. Flat exactly zero log loss and unit power. Random log means span -1.341111203 to -.217770768; thus not a discriminating arithmetic observable. Fixed B=2 grading N=1,2,4,8,16,32,64 yields positive log losses .867561661,.480458028,.247438429,.124675829,.062459352,.031244915,.015624364; DC power .419974342 throughout. N=64 scaled loss .999959313 agrees with B^2/4=1. Irrational delays sqrt(2),sqrt(3),sqrt(5): predicted -.80048080245; window W=10,100,1000,10000 yields -.79122219998,-.79912497355,-.80038170450,-.80047658144. Not a rigorous quadrature error enclosure for arbitrary profiles.

Reproduction (executed Python):
~~~python
import numpy as np
def calc(Z,d,w,loss=0):
    r=np.tanh(np.diff(np.log(Z))/2); assert len(d)==len(r)-1
    R=np.full(w.shape,r[-1],complex); L=np.full(w.shape,np.log1p(-r[-1]**2))
    for j in range(len(d)-1,-1,-1):
        q=np.exp((2j*w-2*loss)*d[j]); den=1+r[j]*R*q
        L+=np.log1p(-r[j]**2)-2*loss*d[j]-2*np.log(abs(den))
        R=(r[j]+R*q)/den
    pred=np.log1p(-r*r).sum()-2*loss*np.sum(d)
    assert np.max(abs(R))<=1+1e-12
    if loss==0: assert np.max(abs(np.exp(L)+abs(R)**2-1))<1e-12
    else: assert np.max(np.exp(L)+abs(R)**2)<=1+1e-12
    return L,R,pred
def direct(Z,d,w):
    r=np.tanh(np.diff(np.log(Z))/2); M=np.broadcast_to(np.eye(2,dtype=complex),(len(w),2,2)).copy()
    for j,x in enumerate(r):
        M=M@ (np.array([[1,x],[x,1]])/np.sqrt(1-x*x))
        if j<len(d):
            e=np.exp(-1j*w*d[j]);M[:,:,0]*=e[:,None];M[:,:,1]*=e.conj()[:,None]
    return -2*np.log(abs(M[:,0,0])),M[:,1,0]/M[:,0,0]
rng=np.random.default_rng(31); w=np.arange(65536)*np.pi/65536; errs=[]; flux=[]
for name,Z in [('flat',np.ones(9)),('power',np.arange(1,10)**.7),('inverse power',np.arange(1,10)**-.7),('exp',np.exp(np.linspace(0,1.8,9))),('alternating',np.exp(np.array([0,.6,-.6,.6,-.6,.6,-.6,.6,0])))] + [('random',np.exp(rng.uniform(-.8,.8,9))) for _ in range(12)]:
    d=rng.integers(1,12,7);L,R,p=calc(Z,d,w);L2,R2=direct(Z,d,w[::257]);e=max(abs(L.mean()-p),max(abs(L[::257]-L2)),max(abs(R[::257]-R2)));errs.append(e); assert e<1e-9
    d2=rng.integers(1,12,7);l2,_,p2=calc(Z,d2,w);assert abs(l2.mean()-p)<1e-9
    z=np.insert(Z,3,Z[2]); dd=np.r_[d[:1],d[1]*.37,d[1]*.63,d[2:]];l3,r3,_=calc(z,dd,w);assert max(abs(L-l3))<1e-10 and max(abs(R-r3))<1e-10
    print(name,'logmean',L.mean(),'arithmetic mean',np.exp(L).mean(),'new lengths mean',np.exp(l2).mean(),'min',np.exp(L).min())
    for loss in [.02,.1]:
        ld,rd,pd=calc(Z,d,w,loss);assert abs(ld.mean()-pd)<1e-9
        errs.append(abs(ld.mean()-pd))
print('max residual',max(errs))
for N in [1,2,4,8,16,32,64]:
    Z=np.exp(np.linspace(0,2,N+1));d=np.ones(N-1);l,r,p=calc(Z,d,w);assert abs(l.mean()-p)<1e-10;print('grading',N,-p,'DC',np.exp(l[0]),'scaled',-p*N)
Z=np.exp([0,.7,-.2,.9,0]);d=np.sqrt([2.,3.,5.])
for W in [10,100,1000,10000]:
    w0=np.linspace(0,W,int(W*64)+1);l,r,p=calc(Z,d,w0);print('irrational',W,np.trapz(l,w0)/W,p)
~~~

Physical test: impedance-calibrated transmission line or acoustic waveguide, matched leads, measure flux S21 spectrum and direct arrival by short pulse time gating. Compare length changes without changing impedances, grading with same endpoint mismatch, and matched passive attenuation. Use finite bandwidth below higher-mode cutoff, calibrate source/detector and loss; exact full-period mean only in nondispersive commensurate ideal model. Incommensurate asymptotic mean may not be accessible in a real finite-band apparatus. Static externally prescribed material, no equilibrium or self-organized lengths; the ideal loss model is not a microscopic derivation. The measured log invariant is a generic composition law, not evidence that RH is a physical law.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite scalar composition and numerical certificate. Manager handoff: M31 assignment completed; generic minimum-phase transmission invariant not a new physical discovery. P1 OPEN. No independent audit or CI verdict for this embedded code. No protected file, schedule or historical evidence changed. RESUME HERE: retire scalar series composition as an arithmetic generator. Investigate whether independently generated parallel-path interference introduces a measurable zero-sensitive composition correction (rather than another scalar impedance sweep); distinguish finite-network transmission zeros from zeta zeros and coordinate with manager/scattering lane first. No user notification warranted.


## PCT32 — 2026-12-03: passive parallel-path transmission zeros and a measurable winding transition

Preflight: root AGENTS 8db0201d, continuity 61459cfd, M32 BOARD f300ec7b, PCT31 CRITICAL_THRESHOLD 532a8c54, SCATTERING 9a87e999 read. M32 explicitly assigned parallel-path zero-sensitive correction to this lane; SCATTERING works on cavity/rotor dynamics, not passive feed-forward interferometry. PCT31 established a scoped scalar series minimum-phase identity, manager accepted algebraically. No change to Cathedral queue, protected files or schedules; unrelated Cathedral histories and other specialist notes not exhaustively retrieved. Local script saved before execution, one append-only research commit per session. P1 OPEN.

Hypothesis: causal wave propagation combined with passive parallel-path interference might independently protect a transmission-zero boundary, detectable in power and phase without any arithmetic input. Contrast PCT31's scalar series composition with a multiport lossless splitter, independent nondispersive delay lines and a lossless recombiner. Each line propagates a normalized traveling wave at positive speed, with transit time tau0+j Delta, tau0>0 and Delta>0. Unit input flux; splitter injects vector sqrt(p_j), recombiner selected port projects onto sqrt(q_j), p,q positive probability vectors. Real orthogonal completions exist, realizable ideally by beam splitters; independently adjustable constant phases phi_j and matched attenuators eta_j in (0,1]. At exp(-i omega t) convention the measured amplitude is exp(i omega tau0) P(z), z=exp(i omega Delta), P(z)=sum_j c_j z^j, c_j=sqrt(p_j q_j) eta_j exp(i phi_j). The common phase is removed by a calibrated direct reference delay, not an arbitrary gauge for winding. All times have time units, omega*Delta dimensionless; c_j are flux-normalized dimensionless amplitudes. Orthogonal output projection gives sum_port T=sum_j p_j eta_j^2, exactly one for eta=1. Loss here means actual absorption in matched arms; in lossless model single-port missing flux is routed into other ports. No arithmetic or golden parameters used. Commensurate lengths are a modeling choice, not a derived hierarchy.

Exact prediction: for c_0,c_m nonzero and no roots on |z|=1, with roots a_k of P(z),
  <log T> = 2 log|c_0| + 2 sum_(|a_k|<1) log(1/|a_k|),
  W = (1/(2pi)) integral_0^(2pi) Re[z P'(z)/P(z)] dtheta = number of roots |a_k|<1 (multiplicity).
The first average is over one frequency period 2pi/Delta; factorization into linear terms and the power-series average of log|1-b exp(i theta)|=0 for |b|<1 proves the formula (or Jensen's formula); argument principle gives W. The log identity remains valid as an integrable boundary limit at isolated real-axis zeros; W not defined on such a crossing. For each |a|<1, omega solutions have Im omega=-log|a|/Delta>0. These are transmission zeros, NOT growing modes or poles; the impulse response is finite and passive regardless of zero location. The mean excess group delay (d arg H/d omega with our convention, referenced to tau0) is Delta W, when no real-axis zero; local group delay need not be a front velocity. All of this is ordinary finite-impulse-response/minimum-phase theory (background https://en.wikipedia.org/wiki/Minimum_phase); no priority claim.

Two-arm case: a=sqrt(p q) eta0, b=sqrt((1-p)(1-q)) eta1, c=(a,b exp(i phi)). With eta0=1, zero radius=a/b, and the winding changes 1->0 at p_c=eta1^2(1-q)/(q+eta1^2(1-q)), from balance a=b, not an imposed half. For p=p_c an output notch goes exactly dark at theta=pi-phi; power minimum=(a-b)^2 and maximum=(a+b)^2. Broadband geometric mean=max(a,b)^2, in contrast to earliest-pulse power a^2. The physically measurable threshold is nonuniversal: it shifts with recombiner and arm loss, while causality/passivity remain intact. No independent equilibrium critical exponent emerges. Even lossless symmetric geometries can have either winding. In the multiarm model each zero crossing changes W by signed multiplicity; no constraint forces the zeros onto the real-frequency axis or onto an RH-related line.

Stronger control: reverse/conjugate coefficients, P_rev(z)=z^m conjugate(P(1/conjugate(z))). For |z|=1, |P_rev|=|P| exactly, yet roots reflect a->1/conjugate(a), so W_rev=m-W. Both devices physically realizable with reversed p,q,eta and negated reversed phases; delays remain positive and earliest reference fixed. They have identical power spectra at every real frequency but different pulse-onset energy and generally different phase winding. In particular no scalar power spectrum can infer the root-side count in this model, even with all-frequency data and strict passivity. This exact ambiguity does not require random noise or finite bandwidth. It is a known all-pass ambiguity, a scoped obstruction to interpreting a power spectrum as proof of a physical zero-exclusion law, not a no-go for other observables or for RH as physics. Need coherent phase or calibrated time-domain impulse response to distinguish the mirror devices.

Executed local NumPy /tmp/pct32.py with OPENBLAS_NUM_THREADS=1, exit 0, 32768 offset frequency samples per case. 78 primary models: 30 two-arm split/loss controls, 16 power-law/flat splitter profiles of 3/5/8/12 arms and random static phases, 32 seeded random simplex profiles, phases and attenuation. All root gaps >.001 (minimum .00146964746), maximum output-flux discrepancy 1.11022e-15, mean-log/root-formula discrepancy 2.13163e-14 and winding/root-count discrepancy 6.21725e-15; W range 0..8. Independent calculations: output fields via full orthogonal recombiner, polynomial evaluation, polynomial root sum, sampled log average and sampled analytic phase derivative. 6 mirror systems and 12 bracketing threshold systems bring total to 96 spectral calculations; all assertions succeeded. Mirrored p=[.8,.2] gave power spectra differing by at most 1.33227e-15, W=0 vs 1, onset powers .64 vs .04 (both geometric mean .64); p=[.52,.31,.12,.05] max difference 1.88738e-15, W=0 vs 3, onset .2704 vs .0025 (geomean .2704); p=[.07,.2,.1,.63] max diff 1.11022e-15, W=3 vs 0, onset .0049 vs .3969 (geomean .3969). Thresholds for q=.2,.37,.79 with eta1=1 were .8,.63,.21; with eta1=.6 were .5901639344,.3800268097,.0873382625. All +/- .01 brackets gave W=1 then 0. Incoherent null: 100000 independently randomized phase vectors with p=q=[.52,.31,.12,.05] yielded mean port power .38531410 vs exact sum p_j^2=.3834, Monte Carlo SE .00080320; no coherent cancellation in phase-averaged intensity, not a statement about phase-averaged log power. No statistical significance claim beyond this check. The numerical certificate is not a validated error enclosure near the unit circle; exact crossing itself derived rather than quadrature-tested.

Reproduction (executed Python):
~~~python
import numpy as np
rng=np.random.default_rng(3212)
# z=exp(+i omega Delta); actual delay convention exp(-i omega t)
def calc(p,q,phase,eta,N=32768):
    p=np.array(p);q=np.array(q);eta=np.array(eta);phase=np.array(phase)
    assert abs(p.sum()-1)<1e-12 and abs(q.sum()-1)<1e-12
    c=np.sqrt(p*q)*eta*np.exp(1j*phase)
    Q,_=np.linalg.qr(np.column_stack((np.sqrt(q),np.eye(len(q))[:,1:])))
    Q[:,0]*=np.sign(Q[:,0]@np.sqrt(q))
    t=(np.arange(N)+.371)*2*np.pi/N
    z=np.exp(1j*t);m=np.arange(len(c));A=np.sqrt(p)*eta*np.exp(1j*(t[:,None]*m+phase))
    out=A@Q;H=out[:,0];T=abs(H)**2
    flux=np.max(abs(np.sum(abs(out)**2,axis=1)-np.sum(p*eta**2)))
    assert flux<1e-12 and max(abs(H-np.polynomial.polynomial.polyval(z,c)))<1e-12
    roots=np.polynomial.polynomial.polyroots(c);r=abs(roots)
    pred=2*np.log(abs(c[0]))-2*np.log(r[r<1]).sum()
    inside=int(np.sum(r<1)); gap=min(abs(r-1))
    hprime=np.polynomial.polynomial.polyval(z,m*c)
    winding=np.mean(np.real(hprime/H))
    mean=np.mean(np.log(T))
    if gap>.001:
        assert abs(mean-pred)<1e-8 and abs(winding-inside)<1e-8
    return c,mean,pred,winding,inside,gap,flux,T
rows=[]
for p0 in [.13,.28,.42,.67,.84]:
    for q0 in [.2,.37,.79]:
        for eta1 in [1.,.6]:
            p=[p0,1-p0];q=[q0,1-q0]
            a=calc(p,q,[0,.37],[1,eta1]);b=abs(a[0]);assert abs(a[2]-2*np.log(max(b)))<1e-12
            rows.append(a)
for m in [3,5,8,12]:
    for exponent in [-1.3,0.,.7,2.]:
        p=np.arange(1,m+1)**exponent;p/=p.sum()
        q=np.arange(1,m+1)**(-.7);q/=q.sum()
        rows.append(calc(p,q,rng.uniform(-np.pi,np.pi,m),np.ones(m)))
for _ in range(32):
    m=int(rng.integers(3,13));p=rng.dirichlet(np.ones(m));q=rng.dirichlet(np.ones(m));phase=rng.uniform(-np.pi,np.pi,m);eta=rng.uniform(.5,1.,m)
    rows.append(calc(p,q,phase,eta))
print('cases',len(rows),'checked',sum(a[5]>.001 for a in rows),'max flux',max(a[6] for a in rows),'max mean error',max(abs(a[1]-a[2]) for a in rows if a[5]>.001),'max winding error',max(abs(a[3]-a[4]) for a in rows if a[5]>.001),'min gap',min(a[5] for a in rows),'winding range',min(a[4] for a in rows),max(a[4] for a in rows))
for p in [np.array([.8,.2]),np.array([.52,.31,.12,.05]),np.array([.07,.2,.1,.63])]:
    phase=rng.uniform(-np.pi,np.pi,len(p));a=calc(p,p,phase,np.ones(len(p)));b=calc(p[::-1],p[::-1],-phase[::-1],np.ones(len(p)))
    err=max(abs(a[-1]-b[-1]));assert err<1e-12 and a[4]+b[4]==len(p)-1
    print('mirror',p,'power diff',err,'winding',a[4],b[4],'direct power',abs(a[0][0])**2,abs(b[0][0])**2,'geomean',np.exp(a[1]))
for q in [.2,.37,.79]:
    for eta in [1.,.6]:
        pc=eta**2*(1-q)/(q+eta**2*(1-q));lo=calc([pc-.01,1-pc+.01],[q,1-q],[0,.37],[1,eta]);hi=calc([pc+.01,1-pc-.01],[q,1-q],[0,.37],[1,eta]);assert lo[4]==1 and hi[4]==0
        print('boundary',q,eta,pc,'winding',lo[4],hi[4])
p=np.array([.52,.31,.12,.05]);phi=rng.uniform(-np.pi,np.pi,(100000,len(p)));y=abs(np.exp(1j*phi)@p)**2;pred=p@p;se=y.std(ddof=1)/np.sqrt(len(y));assert abs(y.mean()-pred)<5*se
print('incoherent',y.mean(),pred,se)
~~~

Physical protocol: calibrated optical or microwave interferometer with two independently adjustable splitters, known differential delay Delta and matched attenuation. Measure complex S21 and all output power simultaneously, first pulse via time gating. Sweep p through predicted p_c at fixed q and eta, verify phase winding switches by one while total flux remains unchanged in lossless case and the output notch reaches zero. Reverse coupling weights and conjugate phases at identical delays, compare magnitude equality and group-delay difference Delta. With q=.2, eta1=.6, the prediction is p_c=.5901639344, not .5. Model is nondispersive feed-forward, prescribed delays and couplers, not autonomous scale selection; real coupler dispersion, reflections, bandwidth, measurement noise and phase reference can spoil exact identities. No empirical run or independent CI verdict. No zeta modes, primes or universal threshold generated.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite passive interferometer composition, zero correction, phase-only distinction and local certificate. Manager handoff: M32 assignment completed; ordinary interference yields tunable boundary, even full power spectra do not identify zero sides. Retire this passive fixed-geometry family as a source of universal zero exclusion; no fundamental discovery or decisive general falsification. P1 OPEN, independent audit requested. RESUME HERE: rather than sweep more splitters, investigate a self-consistent dynamical feedback mechanism that could select amplitude balance without prescribing symmetry, e.g. competition of two independently pumped modes sharing a finite resource with explicit power input/output, calibrated detuning and randomized controls. First coordinate with zero-exclusion/scattering/manager lanes to avoid repeating existing reciprocal-mode work; require stable balance against independently perturbed losses rather than merely an equal-amplitude engineered fixed point. No user notification warranted.


## PCT33 — 2026-12-03: finite-resource pumped oscillator competition and fragility of balance

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD M33 096a9973, PCT32 CRITICAL_THRESHOLD f2281597, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, SC35 separate autonomous quartic pump read. Board explicitly assigns pumped finite-resource competition with variable losses to this lane. SC35 is a closed Hamiltonian field, not this externally energized open reservoir. Search of lane and two peer files for shared gain / mode competition / finite resource found only PCT32 handoff. Other historical files and full conversations not exhaustively searched. No Cathedral gate or schedule changes. P1 OPEN. Background (well-known laser gain competition, no priority claim): https://www.mdpi.com/2304-6732/8/8/340 and https://arxiv.org/abs/1301.3417 .

Hypothesis: autonomous gain depletion can select equal wave energies even with independently perturbed decay rates, potentially stabilizing a dark interference boundary without tuning a splitter. Use pumped common energy reservoir R and two resonator energies I_j, all in energy units, with pump power P, reservoir loss rate k, linear modal loss a_j, stimulated transfer g_j R I_j, local nonlinear absorption b_j I_j^(q+1). g_j has units 1/(energy*time), b_j units 1/(energy^q*time), q>0. Example: two near-degenerate modes sharing a gain medium with local nonlinear absorbers, within a rate approximation (fast polarization, negligible spontaneous injection, no coherent mode conversion). A microscopic derivation for arbitrary b,q is not asserted. Frequencies do not come from this model, and phases are not modeled. No arithmetic inputs:
 Rdot=P-k R-R sum g_j I_j,
 Idot_j=I_j(g_j R-a_j-b_j I_j^q).
Total energy derivative P-k R-sum(a_j I_j+b_j I_j^(q+1)), exact cancellation of internal transfers, positive dissipation. Assume P,k,g,a positive, R,I_j initially positive; b>=0. Nondimensionalize by arbitrary energy E0 and time t0 before comparing q; numerical parameters are dimensionless, not physical constants.

Exact obstruction for b=0: d/dt[(log I1)/g1-(log I2)/g2]=a2/g2-a1/g1, independent of pump, resource trajectory, or its response time. No steady positive coexistence for distinct gain-normalized losses (also no coexistence bounded above and away from zero for arbitrary common reservoir forcing). Nonzero equilibrium, if P/k exceeds minimum threshold m=min(a_j/g_j), has R=m and I_winner=(P/m-k)/g_winner; if thresholds equal, continuum of equilibria instead of robust balance, and log combination is conserved. Even unequal gain but equal threshold leaves initial-data dependence. Below threshold both modes die. For unique winner or off equilibrium global convergence follows from Lyapunov expression below and invariant-set condition: R=R*, extinct components zero when strictly subthreshold, and Rdot=0 fixes remaining energy. At equal thresholds convergence to equilibrium manifold follows by same argument with any positive equilibrium and conservation of log combination fixing unique interior limit when above threshold. This is ordinary homogeneous gain competition, not new physics.

For both b_j>0, I_j*(R)=[max(g_j R-a_j,0)/b_j]^(1/q), then P=R*(k+sum g_j I_j*(R)). RHS continuous strictly increasing for R>=0, unique equilibrium. For positive initial state define V=R-R*-R*log(R/R*)+sum_j [I_j-I_j*-I_j*log(I_j/I_j*)], extinct term I_j. Exactly
 Vdot=-P (R-R*)²/(R R*) -sum_j b_j (I_j-I_j*)(I_j^q-I_j*^q) +sum_(I_j*=0) I_j(g_j R*-a_j).
Cross terms cancel by reciprocal energy exchange. Each term nonpositive, strict away from equilibrium for both b_j>0. Positive R and live mode energies stay bounded away from zero on V sublevel; other energies bounded above. Global convergence by LaSalle (continuous positive-state dynamics, extinct coordinates allowed in closure). Stability does not imply equality. For g1=g2=g and both active, b1 I1^q-b2 I2^q=a2-a1. For q=1 and equal b, absolute energy imbalance exactly (a2-a1)/b, independent of pump, while relative imbalance can vanish at large P. For independently different b_j and common q, high pump limit I1/I2=(g1 b2/(g2 b1))^(1/q), so even unlimited pump does not give universal equal energies. Fractional balance with equal b is conditional on material identity. At q=1, equal g,b, a2>a1, second mode onset at P_c=(a2/g)[k+g(a2-a1)/b]. This varies with absorbers and reservoir loss. For equal-weight combiner, max/min output intensities of phase-coherent input proportional to (sqrt(I1)+/-sqrt(I2))²; balance necessary for perfect notch, not sufficient without phase locking. Phase-free rate equations cannot select winding, zeta modes or spectral phases.

Executed local V8 JS RK4 log-energy variables for positivity, integrated net input-output extra coordinate; matched timestep pairs .01/.005 or .0025/.00125 at P=64. First attempted run stopped at P=64 equal absorber case with coarse energy-budget error .0052295031 exceeding .004 assertion; equilibrium still matched but no pass was claimed. Refined both high-power cases, kept original tolerance, extended randomized cases to T=600 to avoid premature stationarity claims. 28 parameter cases, 56 completed integrations including random Lorentzian gain detuning, losses, three nonlinear power laws, below threshold, equal threshold with unequal preparations and gains, opposite loss perturbations. All final assertions succeeded. Error absolute in dimensionless energy units, cumulative net input-output checked against total energy change, not relative to gross supply. Equal-threshold manifold rows have no single target. Below-pump energy share is not meaningful as both vanish. Lyapunov monotonicity sampled, not rigorous numerical enclosure. Maximum diagnostics:
{"eq":2.105871033108997e-12,"energy":5.633477950794941e-7,"ref":2.948752353404416e-13,"lyap":2.380965695861558e-15,"log":1.1962697499257047e-10}
Full outputs:
~~~json
[
 {
  "name": "linear asymmetry",
  "dt": 0.005,
  "T": 300,
  "target": [
   0.7,
   4.914285714285715,
   0
  ],
  "x": [
   0.7000000000000222,
   4.914285714285528,
   1.8120473633251644e-38
  ],
  "share": 1,
  "err": 2.4330000236716387e-9,
  "eqerr": 1.865174681370263e-13,
  "lv": 3.402569527212726e-16,
  "logerr": 1.0560086138866609e-10,
  "coarseBudget": 4.051373769797806e-8,
  "ref": 9.414691248821327e-14
 },
 {
  "name": "linear reversed",
  "dt": 0.005,
  "T": 300,
  "target": [
   0.7,
   0,
   4.914285714285715
  ],
  "x": [
   0.700000000000022,
   8.948382041237298e-40,
   4.91428571428553
  ],
  "share": 1.8208916944378906e-40,
  "err": 2.5100468370453655e-9,
  "eqerr": 1.8474111129762605e-13,
  "lv": 3.7194680147552867e-16,
  "logerr": 1.1962697499257047e-10,
  "coarseBudget": 4.177470547261919e-8,
  "ref": 9.237055564881302e-14
 },
 {
  "name": "below pump",
  "dt": 0.005,
  "T": 300,
  "target": [
   0.37499999999999994,
   0,
   0
  ],
  "x": [
   0.3749999999999948,
   5.341134859482314e-44,
   1.9694396906963436e-82
  ],
  "share": 1,
  "err": 8.764544645600836e-12,
  "eqerr": 5.162537064506978e-15,
  "lv": 1.3727669881762228e-17,
  "logerr": 1.1687006917782128e-10,
  "coarseBudget": 1.4002132786572474e-10,
  "ref": 2.609024107869118e-15
 },
 {
  "name": "equal threshold initial A",
  "dt": 0.005,
  "T": 300,
  "target": null,
  "x": [
   0.8000000000000056,
   0.7636363636364116,
   3.436363636363556
  ],
  "share": 0.18181818181819467,
  "err": 2.4884601046437638e-9,
  "eqerr": null,
  "lv": 0,
  "logerr": 8.598677325721837e-14,
  "coarseBudget": 4.1421368557337246e-8,
  "ref": 3.419486915845482e-14
 },
 {
  "name": "equal threshold initial B",
  "dt": 0.005,
  "T": 300,
  "target": null,
  "x": [
   0.8000000000000056,
   3.436363636363556,
   0.7636363636364115
  ],
  "share": 0.8181818181818055,
  "err": 2.4884587723761342e-9,
  "eqerr": null,
  "lv": 0,
  "logerr": 8.593126210598712e-14,
  "coarseBudget": 4.1421369445515666e-8,
  "ref": 3.419486915845482e-14
 },
 {
  "name": "equal threshold unequal gains",
  "dt": 0.005,
  "T": 300,
  "target": null,
  "x": [
   0.8000000000000048,
   0.3987995543628149,
   2.534133630424772
  ],
  "share": 0.13597294218337172,
  "err": 2.497294815384521e-9,
  "eqerr": null,
  "lv": 0,
  "logerr": 2.8380076066980564e-14,
  "coarseBudget": 4.1434643271998084e-8,
  "ref": 7.993605777301127e-15
 },
 {
  "name": "loss perturb 0.02",
  "dt": 0.005,
  "T": 1500,
  "target": [
   0.8,
   4.2,
   0
  ],
  "x": [
   0.8000000000000221,
   4.1999999999980915,
   1.7685907411014701e-12
  ],
  "share": 0.999999999999579,
  "err": 2.4820567823269357e-9,
  "eqerr": 1.908695423935569e-12,
  "lv": 2.8419532729557046e-16,
  "logerr": 6.80699940858176e-12,
  "coarseBudget": 4.131100661552978e-8,
  "ref": 6.927791673660977e-14
 },
 {
  "name": "loss perturb 0.08",
  "dt": 0.005,
  "T": 375,
  "target": [
   0.8,
   4.2,
   0
  ],
  "x": [
   0.8000000000000552,
   4.199999999997894,
   1.7685907411113977e-12
  ],
  "share": 0.999999999999579,
  "err": 2.462039461192944e-9,
  "eqerr": 2.105871033108997e-12,
  "lv": 0,
  "logerr": 1.0409451078885468e-12,
  "coarseBudget": 4.098774786243098e-8,
  "ref": 7.016609515630989e-14
 },
 {
  "name": "loss perturb 0.2",
  "dt": 0.005,
  "T": 300,
  "target": [
   0.8,
   4.2,
   0
  ],
  "x": [
   0.8000000000000222,
   4.199999999999858,
   1.654980534237739e-25
  ],
  "share": 1,
  "err": 2.424898948305554e-9,
  "eqerr": 1.4210854715202004e-13,
  "lv": 4.517370992926003e-16,
  "logerr": 5.325517804521951e-11,
  "coarseBudget": 4.0381401777978e-8,
  "ref": 7.283063041541027e-14
 },
 {
  "name": "equal nonlinear P=1",
  "dt": 0.005,
  "T": 300,
  "target": [
   0.8377738446287804,
   0.3936395560822297,
   0
  ],
  "x": [
   0.837773844628787,
   0.3936395560822171,
   2.321286401269428e-22
  ],
  "share": 1,
  "err": 1.3907763829479336e-12,
  "eqerr": 1.2601031329495527e-14,
  "lv": 1.220683156664182e-16,
  "logerr": 0,
  "coarseBudget": 2.1895152357842562e-11,
  "ref": 6.2727600891321345e-15
 },
 {
  "name": "unequal nonlinear P=1",
  "dt": 0.005,
  "T": 300,
  "target": [
   0.792398315464359,
   0.4619915773217953,
   0
  ],
  "x": [
   0.792398315464367,
   0.46199157732177987,
   2.6993611071688407e-28
  ],
  "share": 1,
  "err": 6.481926106971514e-12,
  "eqerr": 1.5432100042289676e-14,
  "lv": 1.1449619719015484e-16,
  "logerr": 0,
  "coarseBudget": 1.0373396586160766e-10,
  "ref": 7.605027718682322e-15
 },
 {
  "name": "equal nonlinear P=4",
  "dt": 0.005,
  "T": 300,
  "target": [
   1.263859175010078,
   1.6110262143145089,
   0.7538833571716517
  ],
  "x": [
   1.263859175010078,
   1.611026214314493,
   0.7538833571716669
  ],
  "share": 0.6812210638997455,
  "err": 2.357593675839098e-9,
  "eqerr": 1.5765166949677223e-14,
  "lv": 3.9346331124359355e-16,
  "logerr": 0,
  "coarseBudget": 3.927313452223302e-8,
  "ref": 7.771561172376096e-15
 },
 {
  "name": "unequal nonlinear P=4",
  "dt": 0.005,
  "T": 300,
  "target": [
   1.1761488243321616,
   2.380744121660808,
   0.22018603041520202
  ],
  "x": [
   1.1761488243321645,
   2.380744121660767,
   0.22018603041523335
  ],
  "share": 0.9153433512086104,
  "err": 2.31769181624486e-9,
  "eqerr": 4.085620730620576e-14,
  "lv": 3.8443022181488e-16,
  "logerr": 0,
  "coarseBudget": 3.860153796608756e-8,
  "ref": 2.0872192862952943e-14
 },
 {
  "name": "equal nonlinear P=16",
  "dt": 0.005,
  "T": 300,
  "target": [
   2.06556277289084,
   3.901607922545258,
   3.0444650654024006
  ],
  "x": [
   2.0655627728908392,
   3.9016079225451916,
   3.04446506540246
  ],
  "share": 0.5616998164739981,
  "err": 5.633477950794941e-7,
  "eqerr": 6.616929226765933e-14,
  "lv": 1.0882104126284312e-15,
  "logerr": 0,
  "coarseBudget": 0.000010949336926024955,
  "ref": 3.375077994860476e-14
 },
 {
  "name": "unequal nonlinear P=16",
  "dt": 0.005,
  "T": 300,
  "target": [
   1.9469064964000853,
   6.234532482000426,
   1.1836331205001065
  ],
  "x": [
   1.9469064964000942,
   6.23453248200036,
   1.1836331205001211
  ],
  "share": 0.8404412648726597,
  "err": 5.601846586600345e-7,
  "eqerr": 6.572520305780927e-14,
  "lv": 9.564959978275934e-16,
  "logerr": 0,
  "coarseBudget": 0.00001089493098049843,
  "ref": 3.197442310920451e-14
 },
 {
  "name": "equal nonlinear P=64",
  "dt": 0.00125,
  "T": 300,
  "target": [
   3.7204160218314763,
   8.629760062375647,
   7.77261720523279
  ],
  "x": [
   3.720416021831469,
   8.629760062375121,
   7.77261720523327
  ],
  "share": 0.5261286166985851,
  "err": 4.816620133851757e-7,
  "eqerr": 5.258016244624741e-13,
  "lv": 2.2353128555575266e-15,
  "logerr": 0,
  "coarseBudget": 0.000009607055815763488,
  "ref": 2.611244553918368e-13
 },
 {
  "name": "unequal nonlinear P=64",
  "dt": 0.00125,
  "T": 300,
  "target": [
   3.5315646471498594,
   14.157823235749296,
   3.164455808937324
  ],
  "x": [
   3.53156464714992,
   14.157823235748713,
   3.1644558089375106
  ],
  "share": 0.8173187372877337,
  "err": 4.811150517980423e-7,
  "eqerr": 5.826450433232822e-13,
  "lv": 2.380965695861558e-15,
  "logerr": 0,
  "coarseBudget": 0.000009598073699379484,
  "ref": 2.948752353404416e-13
 },
 {
  "name": "power law 0.5",
  "dt": 0.005,
  "T": 300,
  "target": [
   1.3570082230188842,
   10.791495127860799,
   0.1991482364110959
  ],
  "x": [
   1.3570082230189175,
   10.79149512786044,
   0.19914823641115784
  ],
  "share": 0.9818802021127763,
  "err": 5.602017605355059e-7,
  "eqerr": 3.588240815588506e-13,
  "lv": 1.3498637883452754e-15,
  "logerr": 0,
  "coarseBudget": 0.00001089447622959483,
  "ref": 1.8118839761882555e-13
 },
 {
  "name": "power law 1",
  "dt": 0.005,
  "T": 300,
  "target": [
   1.9469064964000853,
   6.234532482000426,
   1.1836331205001065
  ],
  "x": [
   1.9469064964000942,
   6.23453248200036,
   1.1836331205001211
  ],
  "share": 0.8404412648726597,
  "err": 5.601846586600345e-7,
  "eqerr": 6.572520305780927e-14,
  "lv": 9.564959978275934e-16,
  "logerr": 0,
  "coarseBudget": 0.00001089493098049843,
  "ref": 3.197442310920451e-14
 },
 {
  "name": "power law 2",
  "dt": 0.005,
  "T": 300,
  "target": [
   2.8546585332127368,
   3.282269438370909,
   1.5226040741164202
  ],
  "x": [
   2.8546585332127346,
   3.2822694383708915,
   1.5226040741164213
  ],
  "share": 0.6831125584972532,
  "err": 5.613977407392667e-7,
  "eqerr": 1.7319479184152442e-14,
  "lv": 6.904626050332924e-16,
  "logerr": 0,
  "coarseBudget": 0.000010915765061625393,
  "ref": 9.325873406851315e-15
 },
 {
  "name": "random 0",
  "dt": 0.005,
  "T": 600,
  "target": [
   1.612620788494528,
   0.3932789394645233,
   1.9207093809298803
  ],
  "x": [
   1.6126207884945207,
   0.3932789394644942,
   1.9207093809299205
  ],
  "share": 0.16995718431174303,
  "err": 3.619547328526096e-9,
  "eqerr": 4.0190073491430667e-14,
  "lv": 6.97885681670039e-16,
  "logerr": 0,
  "coarseBudget": 6.078527103881015e-8,
  "ref": 2.1094237467877974e-14
 },
 {
  "name": "random 1",
  "dt": 0.005,
  "T": 600,
  "target": [
   2.608408887289306,
   0.6466911960275078,
   4.081982184062357
  ],
  "x": [
   2.608408887289296,
   0.6466911960274934,
   4.081982184062403
  ],
  "share": 0.13675953994843248,
  "err": 1.6842500638603042e-7,
  "eqerr": 4.529709940470639e-14,
  "lv": 1.3872365361793666e-15,
  "logerr": 0,
  "coarseBudget": 0.000003129275854441005,
  "ref": 2.3092638912203256e-14
 },
 {
  "name": "random 2",
  "dt": 0.005,
  "T": 600,
  "target": [
   1.5570460411936962,
   1.2632828468129402,
   1.1762022858771986
  ],
  "x": [
   1.5570460411936946,
   1.263282846812935,
   1.1762022858772012
  ],
  "share": 0.5178481433989528,
  "err": 2.8186102341010155e-9,
  "eqerr": 5.329070518200751e-15,
  "lv": 4.4142862993869526e-16,
  "logerr": 0,
  "coarseBudget": 4.7196401009586e-8,
  "ref": 2.6645352591003757e-15
 },
 {
  "name": "random 3",
  "dt": 0.005,
  "T": 600,
  "target": [
   1.5148232366735939,
   1.3133776546033955,
   2.4774665670014793
  ],
  "x": [
   1.5148232366735896,
   1.3133776546033467,
   2.4774665670015334
  ],
  "share": 0.34646046575011175,
  "err": 1.630861623524993e-8,
  "eqerr": 5.417888360170764e-14,
  "lv": 8.416494946291658e-16,
  "logerr": 0,
  "coarseBudget": 2.811557799908826e-7,
  "ref": 2.708944180085382e-14
 },
 {
  "name": "random 4",
  "dt": 0.005,
  "T": 600,
  "target": [
   1.4752321231669763,
   2.3643743225128397,
   0.8073541154878875
  ],
  "x": [
   1.4752321231669805,
   2.3643743225128038,
   0.8073541154878978
  ],
  "share": 0.7454529505694967,
  "err": 5.639896993869797e-9,
  "eqerr": 3.597122599785507e-14,
  "lv": 7.008385941525654e-16,
  "logerr": 0,
  "coarseBudget": 9.525683042355126e-8,
  "ref": 1.9095836023552692e-14
 },
 {
  "name": "random 5",
  "dt": 0.005,
  "T": 600,
  "target": [
   3.0133630999334775,
   1.33260767146922,
   2.114576513925423
  ],
  "x": [
   3.0133630999334864,
   1.3326076714692205,
   2.1145765139254333
  ],
  "share": 0.38657861019301926,
  "err": 1.4295718209211827e-7,
  "eqerr": 1.021405182655144e-14,
  "lv": 8.441485353711034e-16,
  "logerr": 0,
  "coarseBudget": 0.0000026323443433895477,
  "ref": 5.329070518200751e-15
 },
 {
  "name": "random 6",
  "dt": 0.005,
  "T": 600,
  "target": [
   2.6361517231502507,
   0.6815923338164085,
   2.2540684326022666
  ],
  "x": [
   2.636151723150245,
   0.6815923338163857,
   2.254068432602318
  ],
  "share": 0.23217680380961714,
  "err": 1.2636940383004003e-8,
  "eqerr": 5.1514348342607263e-14,
  "lv": 9.260712724100626e-16,
  "logerr": 0,
  "coarseBudget": 2.1775568059823058e-7,
  "ref": 2.6645352591003757e-14
 },
 {
  "name": "random 7",
  "dt": 0.005,
  "T": 600,
  "target": [
   2.3141265748831987,
   1.4187199728086433,
   2.722811222758712
  ],
  "x": [
   2.3141265748831903,
   1.418719972808623,
   2.722811222758771
  ],
  "share": 0.34255928684710946,
  "err": 4.745854109700076e-8,
  "eqerr": 5.906386491005833e-14,
  "lv": 7.404391636166259e-16,
  "logerr": 0,
  "coarseBudget": 8.465818410741122e-7,
  "ref": 3.019806626980426e-14
 }
]
~~~
Reproduce with node or JS engine (source executed in V8):
~~~javascript
function certificate(){
 const rows=[];let seed=33012026;
 function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
 function eq(c){
 const {P,k,g,a,b,q}=c;
 if(b.every(x=>x===0)){
 const m=Math.min(a[0]/g[0],a[1]/g[1]);
 if(P/k<=m)return [P/k,0,0];
 if(Math.abs(a[0]/g[0]-a[1]/g[1])<1e-12)return null;
 const j=a[0]/g[0]<a[1]/g[1]?0:1,I=[0,0];I[j]=(P/m-k)/g[j];return [m,...I];}
 const i=(R,j)=>Math.pow(Math.max(0,(g[j]*R-a[j])/b[j]),1/q);
 let lo=0,hi=P/k;for(let z=0;z<100;z++){let m=(lo+hi)/2;if(m*(k+g[0]*i(m,0)+g[1]*i(m,1))>P)hi=m;else lo=m;}
 const R=(lo+hi)/2;return [R,i(R,0),i(R,1)];}
 function sim(c,dt,T){
 const {P,k,g,a,b,q,init}=c,target=eq(c);let y=[...init.map(Math.log),0];const E0=init.reduce((x,y)=>x+y,0);
 function f(y){let R=Math.exp(y[0]),I=Math.exp(y[1]),J=Math.exp(y[2]),l=b[0]*I**q,m=b[1]*J**q;
 return [P/R-k-g[0]*I-g[1]*J,g[0]*R-a[0]-l,g[1]*R-a[1]-m,P-k*R-(a[0]+l)*I-(a[1]+m)*J];}
 const add=(u,v,h)=>u.map((x,j)=>x+h*v[j]);let err=0,lv=0,logerr=0,prev=Infinity;
 for(let n=0;n<Math.round(T/dt);n++){
 const f1=f(y),f2=f(add(y,f1,dt/2)),f3=f(add(y,f2,dt/2)),f4=f(add(y,f3,dt));y=y.map((x,j)=>x+dt*(f1[j]+2*f2[j]+2*f3[j]+f4[j])/6);
 const x=y.slice(0,3).map(Math.exp);err=Math.max(err,Math.abs(x.reduce((s,t)=>s+t,0)-E0-y[3]));
 if(target){let v=x.reduce((s,t,j)=>s+(target[j]>0?t-target[j]-target[j]*Math.log(t/target[j]):t),0);lv=Math.max(lv,v-prev);prev=v;}
 if(b.every(t=>t===0)){let L=y[1]/g[0]-y[2]/g[1]-Math.log(init[1])/g[0]+Math.log(init[2])/g[1]-(a[1]/g[1]-a[0]/g[0])*(n+1)*dt;logerr=Math.max(logerr,Math.abs(L));}
 }
 const x=y.slice(0,3).map(Math.exp),eqerr=target?Math.max(...x.map((v,j)=>Math.abs(v-target[j]))):null;
 const z={name:c.name,dt,T,target,x,share:x[1]/(x[1]+x[2]),err,eqerr,lv,logerr};
 if(!Number.isFinite(err)||err>0.004||lv>1e-7||logerr>1e-7||eqerr!==null&&eqerr>0.0002)throw Error(JSON.stringify(z));return z;}
 const base={P:4,k:.8,g:[1,1],a:[.7,1.0],b:[0,0],q:1,init:[.5,.2,.9]};
 function add(name,props,T=300){let c={...base,...props,name};let h=c.P>=64?.0025:.01;
 const a=sim(c,h,T),b=sim(c,h/2,T),ref=Math.max(...a.x.map((x,j)=>Math.abs(x-b.x[j])));
 if(ref>2e-5)throw Error("ref "+name+" "+ref);
 rows.push({...b,coarseBudget:a.err,ref});}
 add("linear asymmetry",{});add("linear reversed",{a:[1,.7]});add("below pump",{P:.3});
 add("equal threshold initial A",{a:[.8,.8],init:[.5,.2,.9]});add("equal threshold initial B",{a:[.8,.8],init:[.5,.9,.2]});add("equal threshold unequal gains",{g:[1,1.5],a:[.8,1.2]});
 for(let d of [.02,.08,.2])add("loss perturb "+d,{a:[.8,.8+d]},Math.max(300,30/d));
 for(let P of [1,4,16,64]){add("equal nonlinear P="+P,{P,b:[.35,.35]});add("unequal nonlinear P="+P,{P,b:[.2,.8]});}
 for(let q of [.5,1,2])add("power law "+q,{q,P:16,b:[.2,.8]});
 for(let j=0;j<8;j++){const omega=[2*rnd()-1,2*rnd()-1],g=omega.map(w=>1/(1+w*w));add("random "+j,{g,a:[.55+.5*rnd(),.55+.5*rnd()],b:[.2+.6*rnd(),.2+.6*rnd()],P:4+8*rnd(),q:[.5,1,2][j%3]},600);}
 return rows;
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Physical protocol: two calibrated resonators sharing a rapidly mixed gain medium, independently measure decay rates and stimulated gain slopes, measure stored energy (not just emitted powers), net pump, reservoir decay and modal heat/output. Start from distinct energies and perturb either loss. Test linear absorbers for log-ratio drift; then independent local nonlinear absorbers for stable coexistence and onset shift. If same nonlinear coefficients yield fractional balance at higher pump, perturb coefficients independently and test high-power ratio; do not infer fundamental half from symmetric absorbers. Real spontaneous emission, gain dispersion, spatial hole burning, thermal saturation, coherent coupling and changing absorption law invalidate reduction, especially at high pump. No laboratory test, arithmetic spectrum, universal critical exponent or fundamental discovery.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped energy accounting, competitive-exclusion invariant, stable nonlinear equilibrium, parameter-dependent onset and executed certificate. Manager handoff M33: common gain cannot robustly balance independently lossy waves; independent saturation stabilizes coexistence but ratio material-dependent. Conventional open-system physics. Retire this scalar shared-resource architecture as universal amplitude selector, not all active feedback or RH-as-physics. No independent audit or CI verdict yet. RESUME HERE: coordinate with manager before moving to independent measurable constraint, e.g. reciprocal local exchange conserving an additional charge and equalizing a conjugate quantity without engineered equal losses; avoid closed rotor, scalar gain or product-array repeats. No user notification warranted.


## PCT34 — 2026-12-03: conserved oscillator number and thermal cycle balance

Preflight: AGENTS 8db0201d, continuity 61459cfd, manager BOARD M34 82f66b32, owned PCT33 c49ab41b, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, LOG_TIME 161a7293, PRIME_GEOMETRY e928fe2f checked. Board explicitly assigns open-system independently conserved charge, not engineered losses or closed rotor. Keyword checks found prior L27 chemical-potential closed Hamiltonian and PG literal bosonic product obstruction; this is number-conserving *open thermal transition* dynamics, not a multiplicative occupation charge, fixed gain or closed rotor. Other historical conversations and files not exhaustively searched. No Cathedral gate or schedule changes. P1 OPEN.

Hypothesis: local reciprocal transitions mediated by heat reservoirs with exactly conserved oscillator excitation number could fix a universal balance or a material-independent critical heat reversal. Use three nondegenerate harmonic modes with Hamiltonian H=sum E_i n_i (zero-point subtracted, E_i=hbar omega_i>0), fixed integer N=sum n_i, with thermal transition baths on oriented edges 0->1,1->2,2->0. A number-conserving interaction a_j^dag a_i times bath displacement produces, in a weak-coupling secular rate approximation, the bosonic transition n->n-e_i+e_j with rate Gamma_e exp[-(E_j-E_i)/(2 k_B T_e)] n_i(n_j+1); reverse has opposite exponent. This positive symmetric prefactor is a chosen phenomenological bath spectral strength, not derived for any actual material; can be realized for each fixed gap with an appropriate positive bath spectral density. Baths exchange energy, not excitations. Use energy unit E0, temperature E0/k_B, time 1/Gamma0. No prime, logarithmic, golden or zeta inputs. Independent distinguishable particles remove the stimulation factor, leaving n_i. Fixed energies and rates are prescribed, no frequency creation claim. Assumptions: Markov, weak system-bath coupling, no coherent off-diagonal evolution, thermal reservoirs sustained externally, finite mode count, no particle loss.

Exact results: every jump preserves N and changes system energy by the heat received from its own bath. With probability p(n), Q_e=sum p(n) w(n,m) (H(m)-H(n)) over directed transitions on edge e, d<H>/dt=sum Q_e. At steady state, define J_e as net number transitions along oriented edge; node balance requires J_01=J_12=J_20=J. Then Q_e=J Delta_e with Delta_e=E_j-E_i, sum Delta_e=0, entropy production in k_B per unit time is sigma=-sum Q_e/T_e=J A, A=-sum Delta_e/T_e (dimensionless cycle affinity). For bosons the forward/reverse rate ratio for an occupation-state pair is exp(-Delta_e/T_e) because stimulation factors cancel. For distinguishable occupancy states the ratio includes n_i/(n_j+1); this is the ratio of multinomial state weights, so the extra contribution telescopes in any closed cycle and cancels at stationarity. Equivalently treat labelled independent particles. The finite Markov entropy production is sum over unordered state edges of (p w-p' w') log(p w/(p' w')) >=0, with zero iff each pair balances. The stationarity cancellation yields exactly sigma=J A (including multinomial entropy correction for distinguishable states). If all links positive and N>=1, the configuration graph is connected; one particle can travel round the triangle holding other occupations fixed. The rate-ratio product round that cycle equals exp(A); if A nonzero, detailed balance is impossible, sigma>0 and J has sign A. This is a robust physical *sign* threshold, independent of N and positive link strengths, not a universal threshold value. If A=0, there exist node potentials v_j-v_i=Delta_e/T_e along all edges; p proportional to exp(-sum v_i n_i) (times multinomial factor for distinguishable particles) balances every pair and J=0. Removing a link leaves a connected tree, permits potentials for arbitrary positive T and also J=0. For one common temperature this becomes canonical at fixed N; unique stable stationary distribution follows finite irreducibility and continuous-time Markov evolution. No equal-energy or equal-particle partition follows. At fixed gaps and T, distinguishable particles have N-independent mean fractions; bosons redistribute with N. A common energy offset changes stored energy shares but not heat currents or occupation fractions (zero-point subtraction and physically calibrated transition energies matter).

For ordered levels with positive gaps d1=E1-E0, d2=E2-E1 and T=(2,.7,1.1), reversal occurs at d2/d1=(1/T20-1/T01)/(1/T12-1/T20)=0.787500000000 (from these bath temperatures). Thus the sign criterion is protected by local detailed balance and charge conservation but its critical ratio moves with bath temperatures; no one-half inserted or discovered. This is conventional network thermodynamics, not a literature-priority result. The experiment below tests this sign criterion at fixed calibrated gap ratios .9,1,1.1 times the predicted reversal, together with power-law, random, no-cycle, equal-temperature and distinguishable controls.

Executed in V8: 35 distinct configurations, 70 evolutions from two opposite pure occupation distributions. Uniformization P=I+generator/L with L=1.05 max exit rate; power iteration to L1 update below 2e-14, not time-step truncation of master equation. These are repeated uniformization steps, not measured physical time trajectories. Exact CT dynamics uses Poisson-weighted powers of P; stationary point is the same. Maximum 325 occupation states. Finite-time residual/convergence checks are numerical, not a certified spectral-gap bound. Summary (all assertions succeeded):

~~~json
{
  "configs": 35,
  "starts": 70,
  "states": 325,
  "maxInitialDifference": 2.069158645457251e-11,
  "maxRateResidual": 4.5082305149580214e-11,
  "maxEnergyBalance": 1.5348278203930477e-10,
  "maxCurrentError": 1.4908718704020885e-10,
  "maxNormError": 1.3433698597964394e-13,
  "maxCanonicalError": 7.995739487176579e-13,
  "affinity": [
    {
      "name": "affinity 0.9",
      "boson": true,
      "A": 0.040909090909090784,
      "J": 0.03423552320860379,
      "sigma": 0.0014005441363356755,
      "frac": [
        0.851536986970967,
        0.1259588338984713,
        0.022504179130559684
      ]
    },
    {
      "name": "affinity 0.9",
      "boson": false,
      "A": 0.040909090909090784,
      "J": 0.04337597967245154,
      "sigma": 0.001774471896785798,
      "frac": [
        0.5506719754308493,
        0.3311843326320493,
        0.11814369193710812
      ]
    },
    {
      "name": "affinity 1",
      "boson": true,
      "A": 0,
      "J": -8.621547920029116e-12,
      "sigma": 4.752786908623763e-12,
      "frac": [
        0.853013075436893,
        0.12658932284377825,
        0.02039760171935086
      ]
    },
    {
      "name": "affinity 1",
      "boson": false,
      "A": 0,
      "J": -1.452298351023451e-12,
      "sigma": 1.070773396447014e-12,
      "frac": [
        0.554495134465173,
        0.3363182997147008,
        0.10918656582012791
      ]
    },
    {
      "name": "affinity 1.1",
      "boson": true,
      "A": -0.04090909090909123,
      "J": -0.030578478552905075,
      "sigma": 0.0012509377635635671,
      "frac": [
        0.8543277655480361,
        0.12714936631794937,
        0.01852286813405625
      ]
    },
    {
      "name": "affinity 1.1",
      "boson": false,
      "A": -0.04090909090909123,
      "J": -0.04125340998674844,
      "sigma": 0.0016876395005240574,
      "frac": [
        0.5580362583415258,
        0.3411434489156256,
        0.10082029274284397
      ]
    }
  ]
}
~~~

Selected interpretation: at common unit bath temperature, lowest-mode particle fraction rises from .66524096 (N=1) to .96922940 (N=24) for bosons, but stays .66524096 for distinguishable particles. Driven T=(2,.7,1.1), equal links and E=(1,2,3), N=12 gives .85625271 (boson) vs .56345607 (distinguishable); bosonic energy fraction .73844725, not a protected half. Changing the gap power from .5 to 2 changes bosonic lowest-mode particle fraction .64771120 to .97591824; reversing affinity also reverses heat flow. Varying a link changes flux continuously, and removal eliminates it without imposing equal populations. Hot T=100 control approaches equal boson occupation due to symmetric state counting, not equal modal energy. No arithmetic spectrum emerges because frequencies are independent prescribed inputs; this model tests charge-constrained stability only.

Complete numerical receipt:
~~~json
[{"name":"equilibrium","N":1,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":true,"states":3,"it":34,"diff":1.6778245459647678e-14,"frac":[0.6652409557748172,0.2447284710548007,0.09003057317038074],"energyShare":[0.4669046908068028,0.34352927346867,0.1895660357245271],"heat":[-7.882583474838611e-15,1.3600232051658168e-15,-4.9404924595819466e-15],"eBal":-1.1463052729254741e-14,"sigma":1.1463052729254741e-14,"ce":7.965850201685498e-15,"normErr":1.3322676295501878e-15,"rateResidual":6.458907787677672e-14,"A":0,"J":[-7.882583474838611e-15,1.3600232051658168e-15,2.4702462297909733e-15],"currentErr":1.0352829704629585e-14},{"name":"driven","N":1,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":3,"it":41,"diff":2.8144153674247718e-14,"frac":[0.5634560729077117,0.3486524038654344,0.08789152322685623],"energyShare":[0.3696162227070677,0.4574183889418762,0.17296538835105607],"heat":[-0.008858517345632588,-0.008858517345618766,0.017717034691236533],"eBal":-1.482147737874584e-14,"sigma":0.0009778882784202865,"ce":null,"normErr":2.220446049250313e-15,"rateResidual":8.835130629782139e-14,"A":-0.11038961038961048,"J":[-0.008858517345632588,-0.008858517345618766,-0.008858517345618266],"currentErr":1.432187701766452e-14},{"name":"equilibrium","N":1,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":false,"states":3,"it":34,"diff":1.6778245459647678e-14,"frac":[0.6652409557748172,0.2447284710548007,0.09003057317038074],"energyShare":[0.4669046908068028,0.34352927346867,0.1895660357245271],"heat":[-7.882583474838611e-15,1.3600232051658168e-15,-4.9404924595819466e-15],"eBal":-1.1463052729254741e-14,"sigma":1.1463052729254741e-14,"ce":7.965850201685498e-15,"normErr":1.3322676295501878e-15,"rateResidual":6.458907787677672e-14,"A":0,"J":[-7.882583474838611e-15,1.3600232051658168e-15,2.4702462297909733e-15],"currentErr":1.0352829704629585e-14},{"name":"driven","N":1,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":3,"it":41,"diff":2.8144153674247718e-14,"frac":[0.5634560729077117,0.3486524038654344,0.08789152322685623],"energyShare":[0.3696162227070677,0.4574183889418762,0.17296538835105607],"heat":[-0.008858517345632588,-0.008858517345618766,0.017717034691236533],"eBal":-1.482147737874584e-14,"sigma":0.0009778882784202865,"ce":null,"normErr":2.220446049250313e-15,"rateResidual":8.835130629782139e-14,"A":-0.11038961038961048,"J":[-0.008858517345632588,-0.008858517345618766,-0.008858517345618266],"currentErr":1.432187701766452e-14},{"name":"equilibrium","N":4,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":true,"states":15,"it":203,"diff":2.404575020001354e-13,"frac":[0.8266216516023606,0.13521063482121679,0.0381677135764208],"energyShare":[0.6822866067968462,0.22320345724356308,0.09450993595959072],"heat":[-4.760636329592671e-13,4.171663015029026e-14,-1.5920598173124745e-13],"eBal":-5.935529845402243e-13,"sigma":5.935529845402243e-13,"ce":1.1720111643340192e-13,"normErr":1.9984014443252818e-15,"rateResidual":5.131644249221895e-13,"A":0,"J":[-4.760636329592671e-13,4.171663015029026e-14,7.960299086562372e-14],"currentErr":5.556666238248908e-13},{"name":"driven","N":4,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":15,"it":283,"diff":3.412344462983691e-13,"frac":[0.6882304402785906,0.26954053076197626,0.04222902895943076],"energyShare":[0.5082947988513895,0.39814004684389276,0.09356515430471764],"heat":[-0.03702019078285912,-0.03702019078221208,0.07404038156439618],"eBal":-6.750155989720952e-13,"sigma":0.004086644437346396,"ce":null,"normErr":2.4424906541753444e-15,"rateResidual":4.876538174815776e-13,"A":-0.11038961038961048,"J":[-0.03702019078285912,-0.03702019078221208,-0.03702019078219809],"currentErr":6.610267888618182e-13},{"name":"equilibrium","N":4,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":false,"states":15,"it":184,"diff":2.1926057703399587e-13,"frac":[0.6652409557747938,0.24472847105482454,0.09003057317038379],"energyShare":[0.46690469080677544,0.34352927346869544,0.18956603572452912],"heat":[-2.4552582189585337e-13,4.318767565791859e-14,-1.5509815654013437e-13],"eBal":-3.5743630277806915e-13,"sigma":3.5743630277806915e-13,"ce":1.0534040545233381e-13,"normErr":1.9984014443252818e-15,"rateResidual":3.6661883156259373e-13,"A":0,"J":[-2.4552582189585337e-13,4.318767565791859e-14,7.754907827006718e-14],"currentErr":3.2307490016592055e-13},{"name":"driven","N":4,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":15,"it":212,"diff":2.2998446815589504e-13,"frac":[0.5634560729076851,0.348652403865461,0.08789152322685723],"energyShare":[0.36961622270704303,0.4574183889419022,0.17296538835105468],"heat":[-0.035434069382749955,-0.03543406938243135,0.07086813876484038],"eBal":-3.4092173528676994e-13,"sigma":0.0039115531138246284,"ce":null,"normErr":3.3306690738754696e-15,"rateResidual":3.329540251789498e-13,"A":-0.11038961038961048,"J":[-0.035434069382749955,-0.03543406938243135,-0.03543406938242019],"currentErr":3.297639938892871e-13},{"name":"equilibrium","N":12,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":true,"states":91,"it":484,"diff":5.78652524971045e-13,"frac":[0.9384621133920961,0.04849485933173286,0.013043027276162772],"energyShare":[0.8733284774247894,0.09025818103626876,0.03641334153894198],"heat":[-4.735767333841068e-12,1.5942802633617248e-13,-5.915268275202834e-13],"eBal":-5.167866135025179e-12,"sigma":5.167866135025179e-12,"ce":2.940912238374965e-13,"normErr":8.43769498715119e-15,"rateResidual":3.1599894799747485e-12,"A":0,"J":[-4.735767333841068e-12,1.5942802633617248e-13,2.957634137601417e-13],"currentErr":5.0315307476012094e-12},{"name":"driven","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":1086,"diff":1.4862271558607178e-12,"frac":[0.8562527078099526,0.12796327152772805,0.015784020662306036],"energyShare":[0.7384472487454088,0.22071550825643793,0.04083724299815323],"heat":[-0.07529720671334905,-0.07529720670345505,0.1505944134067292],"eBal":-1.0074913125990292e-11,"sigma":0.008312029316531855,"ce":null,"normErr":1.3211653993039363e-14,"rateResidual":3.1902420862982398e-12,"A":-0.11038961038961048,"J":[-0.07529720671334905,-0.07529720670345505,-0.0752972067033646],"currentErr":9.984457705058958e-12},{"name":"equilibrium","N":12,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":false,"states":91,"it":572,"diff":7.424795127079547e-13,"frac":[0.6652409557747655,0.2447284710548521,0.09003057317038726],"energyShare":[0.4669046908067434,0.3435292734687252,0.18956603572453146],"heat":[-1.4873172138329949e-12,2.614158889358009e-13,-9.40927891157628e-13],"eBal":-2.166829216054822e-12,"sigma":2.166829216054822e-12,"ce":3.6474538868526303e-13,"normErr":5.329070518200751e-15,"rateResidual":1.0876408005557947e-12,"A":0,"J":[-1.4873172138329949e-12,2.614158889358009e-13,4.70463945578814e-13],"currentErr":1.957781159411809e-12},{"name":"driven","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":91,"it":652,"diff":8.334513779239422e-13,"frac":[0.5634560729076453,0.34865240386549573,0.08789152322685817],"energyShare":[0.3696162227070091,0.45741838894193815,0.17296538835105288],"heat":[-0.10630220814915865,-0.10630220814711257,0.21260441629407903],"eBal":-2.192190873273603e-12,"sigma":0.011734659342070908,"ce":null,"normErr":6.661338147750939e-16,"rateResidual":1.0945556255857742e-12,"A":-0.11038961038961048,"J":[-0.10630220814915865,-0.10630220814711257,-0.10630220814703951],"currentErr":2.1191381982532675e-12},{"name":"equilibrium","N":24,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":true,"states":325,"it":815,"diff":9.33510828282307e-13,"frac":[0.9692294021188547,0.02424902943358956,0.006521568447566438],"energyShare":[0.9343841914368528,0.0467544829137458,0.018861325649401437],"heat":[-1.5633716543561604e-11,2.6931235019844735e-13,-9.841016890277388e-13],"eBal":-1.6348505882390896e-11,"sigma":1.6348505882390896e-11,"ce":4.787678480131426e-13,"normErr":1.0880185641326534e-14,"rateResidual":1.1631213199608332e-11,"A":0,"J":[-1.5633716543561604e-11,2.6931235019844735e-13,4.920508445138694e-13],"currentErr":1.6125767388075474e-11},{"name":"driven","N":24,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":325,"it":1828,"diff":2.398387803297269e-12,"frac":[0.9274311036676061,0.06458188699507598,0.00798700933734251],"energyShare":[0.8582907175846078,0.11953455930638723,0.022174723109004913],"heat":[-0.09038752460817978,-0.09038752456919913,0.180775049138024],"eBal":-3.935490822115639e-11,"sigma":0.009977843641105794,"ce":null,"normErr":2.4646951146678475e-14,"rateResidual":1.1428244633450222e-11,"A":-0.11038961038961048,"J":[-0.09038752460817978,-0.09038752456919913,-0.090387524569012],"currentErr":3.916778013035582e-11},{"name":"equilibrium","N":24,"E":[1,2,3],"T":[1,1,1],"G":[1,1,1],"boson":false,"states":325,"it":1145,"diff":1.5392838858081165e-12,"frac":[0.6652409557747411,0.24472847105487938,0.09003057317039094],"energyShare":[0.4669046908067127,0.34352927346875356,0.18956603572453373],"heat":[-4.415541391723787e-12,7.762808950338707e-13,-2.79617496691531e-12],"eBal":-6.435435463605227e-12,"sigma":6.435435463605227e-12,"ce":7.67113315190775e-13,"normErr":1.1102230246251565e-14,"rateResidual":2.1717478963515086e-12,"A":0,"J":[-4.415541391723787e-12,7.762808950338707e-13,1.398087483457655e-12],"currentErr":5.8136288751814424e-12},{"name":"driven","N":24,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":325,"it":1302,"diff":1.746230401963168e-12,"frac":[0.5634560729076054,0.348652403865527,0.08789152322685868],"energyShare":[0.369616222706977,0.45741838894197184,0.17296538835105116],"heat":[-0.21260441630002835,-0.2126044162938823,0.4252088325873272],"eBal":-6.583400491422253e-12,"sigma":0.023469318685262863,"ce":null,"normErr":8.992806499463768e-15,"rateResidual":2.242360785565416e-12,"A":-0.11038961038961048,"J":[-0.21260441630002835,-0.2126044162938823,-0.2126044162936636],"currentErr":6.364742066722329e-12},{"name":"power","N":12,"E":[1,1.4142135623730951,1.7320508075688772],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":1344,"diff":1.9144990023108217e-12,"frac":[0.6477112012885656,0.2692692598014968,0.08301953890993975],"energyShare":[0.5525087030134358,0.3248325115444784,0.12265878544208575],"heat":[0.0047148544878043985,0.0036178350958396104,-0.008332689587859266],"eBal":-4.215256615980323e-12,"sigma":0.00004940925749768836,"ce":null,"normErr":2.220446049250313e-15,"rateResidual":2.565884169525204e-12,"A":0.0043407455444313126,"J":[0.011382665649073028,0.011382665658365774,0.011382665658865842],"currentErr":9.79281412905042e-12},{"name":"power","N":12,"E":[1,2.8284271247461903,5.196152422706632],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":1166,"diff":1.522939312450498e-12,"frac":[0.9419135758038163,0.05628647909503365,0.001799945101169792],"energyShare":[0.8482127292815135,0.1433648899702384,0.008422380748248148],"heat":[-0.12090188344820696,-0.15656213150718595,0.2774640149318772],"eBal":-2.3515689395736672e-11,"sigma":0.03187111601707815,"ce":null,"normErr":1.9761969838327786e-14,"rateResidual":6.8905854012487085e-12,"A":-0.4819942531027621,"J":[-0.06612343571800255,-0.06612343570516756,-0.06612343570515616],"currentErr":1.2846390617937686e-11},{"name":"power","N":12,"E":[1,4,9],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":3366,"diff":4.207064900043194e-12,"frac":[0.975918240928639,0.02402790758914621,0.000053851482349153894],"energyShare":[0.9099347462630158,0.0896133593099206,0.00045189442706361846],"heat":[-0.06304365583195803,-0.10507275953718218,0.16811641525949006],"eBal":-1.0965015007080581e-10,"sigma":0.02879266533059896,"ce":null,"normErr":1.3433698597964394e-13,"rateResidual":3.87175106695522e-11,"A":-1.3701298701298699,"J":[-0.02101455194398601,-0.021014551907436434,-0.021014551907436257],"currentErr":3.6549752807646385e-11},{"name":"random","N":12,"E":[1,1.9792958120349795,2.69519099406898],"T":[1.1711539612384514,1.0014323924202473,0.7070952712325379],"G":[0.44726706594228743,0.48507353169843553,2.2924862841144202],"boson":true,"states":91,"it":2372,"diff":1.64021484572254e-14,"frac":[0.9309193618650466,0.06056732148067593,0.008513316654323548],"energyShare":[0.8669836346584482,0.11164721912304505,0.021369146218506774],"heat":[0.1457747815976016,0.10656582262042474,-0.2523406042045684],"eBal":1.3457956971052454e-11,"sigma":0.12598485122651498,"ce":null,"normErr":4.618527782440651e-14,"rateResidual":7.394430622994217e-12,"A":0.8463496625167228,"J":[0.14885673951232486,0.14885673949872108,0.14885673949864095],"currentErr":1.3683915112139289e-11},{"name":"random","N":12,"E":[1,2.152100750664249,2.9761347640305758],"T":[1.1176754548447208,0.6905773679260164,1.2474490117980168],"G":[1.5272867374122143,2.2287270116619764,1.1012225972488523],"boson":true,"states":91,"it":547,"diff":6.202389062469188e-13,"frac":[0.9318812618248512,0.04893681296661534,0.019181925208538664],"energyShare":[0.8515882360959866,0.09624260191841887,0.05216916198559465],"heat":[-0.6639041538246824,-0.4748539605096844,1.1387581143244025],"eBal":-9.96425164601078e-12,"sigma":0.3687537176222293,"ce":null,"normErr":5.329070518200751e-15,"rateResidual":5.146073416641192e-12,"A":-0.639913807484205,"J":[-0.5762552914247348,-0.5762552914166986,-0.5762552914163415],"currentErr":8.393286066166183e-12},{"name":"random","N":12,"E":[1,2.0579107957426457,3.9067030008882284],"T":[1.1885170680703596,1.8268317744601519,0.6134852434275672],"G":[1.4718909740447998,0.5957078660838306,1.907929133810103],"boson":true,"states":91,"it":1761,"diff":1.8429926147476922e-14,"frac":[0.9424817475017132,0.056691240970777136,0.0008270115275575395],"energyShare":[0.8871433821135041,0.1098154329673995,0.0030411849190963795],"heat":[0.24297607399048715,0.42462206962396076,-0.6675981435791898],"eBal":3.5258129749138334e-11,"sigma":0.651333044368977,"ce":null,"normErr":4.773959005888173e-14,"rateResidual":1.8363693806274202e-11,"A":2.83588522966959,"J":[0.22967538942630764,0.22967538939321955,0.2296753893931322],"currentErr":3.317543462166839e-11},{"name":"random","N":12,"E":[1,1.6567956036422402,3.3764411453157663],"T":[1.1021570037351922,1.3407442799303682,1.8266530551714824],"G":[1.6743483610451222,1.9778045776300133,0.4367155434563756],"boson":true,"states":91,"it":874,"diff":1.1114985299815286e-12,"frac":[0.8704547852902218,0.1065165378729584,0.02302867683685082],"energyShare":[0.7739536823964628,0.15691148381728706,0.06913483378625011],"heat":[-0.3840689494367977,-1.0055829437916206,1.3896518932188262],"eBal":-9.592104888156427e-12,"sigma":0.3377247139644015,"ce":null,"normErr":3.108624468950438e-14,"rateResidual":4.619404670053327e-12,"A":-0.577542411845078,"J":[-0.584761754352427,-0.5847617543397964,-0.5847617543392509],"currentErr":1.3176126856251358e-11},{"name":"link","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,0.05,1],"boson":true,"states":91,"it":875,"diff":1.0768820341663407e-14,"frac":[0.8571642223293031,0.12673689433515162,0.016098883335561528],"energyShare":[0.739613932665571,0.21871275163192944,0.04167331570249965],"heat":[-0.005059879754311325,-0.005059879762302546,0.010119759524600536],"eBal":7.986663413950268e-12,"sigma":0.0005585581515873857,"ce":null,"normErr":1.6431300764452317e-14,"rateResidual":2.625636244857911e-12,"A":-0.11038961038961048,"J":[-0.005059879754311325,-0.005059879762302546,-0.005059879762300268],"currentErr":7.991221399883397e-12},{"name":"link","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,0.3,1],"boson":true,"states":91,"it":874,"diff":5.154138860414636e-15,"frac":[0.8568652660187439,0.12714062226008435,0.015994111721192004],"energyShare":[0.7392321131473885,0.21937271724616764,0.041395169606443856],"heat":[-0.02759034511992864,-0.02759034512816129,0.055180690256376064],"eBal":8.286135666502048e-12,"sigma":0.0030456874450476637,"ce":null,"normErr":2.020605904817785e-14,"rateResidual":2.6830947358344043e-12,"A":-0.11038961038961048,"J":[-0.02759034511992864,-0.02759034512816129,-0.027590345128188032],"currentErr":8.25939316939639e-12},{"name":"link","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,3,1],"boson":true,"states":91,"it":2409,"diff":3.318635690715116e-12,"frac":[0.8552601920824365,0.1292902624800568,0.015449545437552961],"energyShare":[0.737172936132423,0.2228778640420305,0.039949199825546546],"heat":[-0.15561757001233012,-0.15561756998996712,0.3112351399791553],"eBal":-2.3141932814496613e-11,"sigma":0.017178562932860075,"ce":null,"normErr":4.618527782440651e-14,"rateResidual":7.127366991803373e-12,"A":-0.11038961038961048,"J":[-0.15561757001233012,-0.15561756998996712,-0.15561756998957765],"currentErr":2.2752466577458108e-11},{"name":"link","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,20,1],"boson":true,"states":91,"it":14070,"diff":2.069158645457251e-11,"frac":[0.8534471591202442,0.1317064566669535,0.014846384212742087],"energyShare":[0.7348439198866877,0.22680651721026865,0.03834956290304364],"heat":[-0.30913023851602306,-0.30913023837133147,0.6182604767338717],"eBal":-1.5348278203930477e-10,"sigma":0.0341247666537966,"ce":null,"normErr":6.039613253960852e-14,"rateResidual":4.5082305149580214e-11,"A":-0.11038961038961048,"J":[-0.30913023851602306,-0.30913023837133147,-0.30913023836693587],"currentErr":1.4908718704020885e-10},{"name":"link","N":12,"E":[1,2,3],"T":[2,0.7,1.1],"G":[1,0,1],"boson":true,"states":91,"it":876,"diff":4.686055801724248e-15,"frac":[0.8572326099967498,0.12664418260447305,0.01612320739876386],"energyShare":[0.7397010657593585,0.218561066745015,0.04173786749562649],"heat":[7.986944439153376e-12,0,-2.3092638912203256e-14],"eBal":7.963851800241173e-12,"sigma":-3.972478911474685e-12,"ce":null,"normErr":1.3322676295501878e-14,"rateResidual":2.619505742490036e-12,"A":-0.11038961038961048,"J":[7.986944439153376e-12,0,1.1546319456101628e-14],"currentErr":7.986944439153376e-12},{"name":"hot equilibrium","N":12,"E":[1,2,3],"T":[100,100,100],"G":[1,1,1],"boson":true,"states":91,"it":1200,"diff":1.4628957767381934e-12,"frac":[0.3459418865529163,0.33310848029720036,0.3209496331498665],"energyShare":[0.1751597618535925,0.33732372024481494,0.4875165179015925],"heat":[-1.6435464100794661e-12,-3.5133909670470587e-12,-1.04183883742337e-11],"eBal":-1.5575325751360225e-11,"sigma":1.5575325751360225e-13,"ce":7.995739487176579e-13,"normErr":1.6764367671839864e-14,"rateResidual":2.495097804538239e-12,"A":0,"J":[-1.6435464100794661e-12,-3.5133909670470587e-12,5.20919418711685e-12],"currentErr":6.852740597196316e-12},{"name":"affinity 0.9","N":12,"E":[1,2,2.7087499999999998],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":985,"diff":1.3305600219993308e-12,"frac":[0.851536986970967,0.1259588338984713,0.022504179130559684],"energyShare":[0.7313016057662703,0.21634737868066226,0.05235101555306739],"heat":[0.03423552320860379,0.02426442708034493,-0.05849995029810051],"eBal":-9.15179043659009e-12,"sigma":0.0014005441363356755,"ce":null,"normErr":1.9984014443252818e-15,"rateResidual":2.9196147505046935e-12,"A":0.040909090909090784,"J":[0.03423552320860379,0.0342355232174179,0.03423552321761552],"currentErr":9.011728863139723e-12},{"name":"affinity 0.9","N":12,"E":[1,2,2.7087499999999998],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":91,"it":535,"diff":6.812391710533694e-13,"frac":[0.5506719754308493,0.3311843326320493,0.11814369193710812],"energyShare":[0.3591973735453247,0.4320559162202427,0.20874671023443253],"heat":[0.04337597967245154,0.030742725594005663,-0.07411870526832162],"eBal":-1.864425280828641e-12,"sigma":0.001774471896785798,"ce":null,"normErr":6.661338147750939e-15,"rateResidual":9.52303191344378e-13,"A":0.040909090909090784,"J":[0.04337597967245154,0.04337597967408208,0.043375979674218954],"currentErr":1.767412605158114e-12},{"name":"affinity 1","N":12,"E":[1,2,2.7874999999999996],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":1011,"diff":1.3713507737039884e-12,"frac":[0.853013075436893,0.12658932284377825,0.02039760171935086],"energyShare":[0.7334276678511403,0.2176850847933716,0.04888724735548809],"heat":[-8.621547920029116e-12,2.993161274389422e-13,-9.565681580170349e-13],"eBal":-9.278799950607208e-12,"sigma":4.752786908623763e-12,"ce":null,"normErr":2.220446049250313e-14,"rateResidual":2.9841742651908103e-12,"A":0,"J":[-8.621547920029116e-12,3.800839713510379e-13,5.351430254640756e-13],"currentErr":9.156690945493192e-12},{"name":"affinity 1","N":12,"E":[1,2,2.7874999999999996],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":91,"it":565,"diff":7.178165507162099e-13,"frac":[0.554495134465173,0.3363182997147008,0.10918656582012791],"energyShare":[0.362062692498904,0.439204247477508,0.19873306002358807],"heat":[-1.452298351023451e-12,2.4503316042867596e-13,-7.641387522738796e-13],"eBal":-1.9714039428686547e-12,"sigma":1.070773396447014e-12,"ce":null,"normErr":1.9984014443252818e-15,"rateResidual":9.7382958133094e-13,"A":0,"J":[-1.452298351023451e-12,3.1115321959196963e-13,4.2749021106231037e-13],"currentErr":1.8797885620857614e-12},{"name":"affinity 1.1","N":12,"E":[1,2,2.86625],"T":[2,0.7,1.1],"G":[1,1,1],"boson":true,"states":91,"it":1037,"diff":1.4377974386868482e-12,"frac":[0.8543277655480361,0.12714936631794937,0.01852286813405625],"energyShare":[0.735400509405323,0.21889891100706935,0.045700579587607794],"heat":[-0.030578478552905075,-0.02648860703822474,0.05706708558138818],"eBal":-9.741638051785628e-12,"sigma":0.0012509377635635671,"ce":null,"normErr":4.1744385725905886e-14,"rateResidual":3.08942341402317e-12,"A":-0.04090909090909123,"J":[-0.030578478552905075,-0.030578478543405185,-0.03057847854327565],"currentErr":9.629425729018593e-12},{"name":"affinity 1.1","N":12,"E":[1,2,2.86625],"T":[2,0.7,1.1],"G":[1,1,1],"boson":false,"states":91,"it":596,"diff":7.737949398175352e-13,"frac":[0.5580362583415258,0.3411434489156256,0.10082029274284397],"energyShare":[0.3648966889303352,0.44614346504847363,0.18895984602119106],"heat":[-0.04125340998674844,-0.03573576639933754,0.07698917638395132],"eBal":-2.134653565022404e-12,"sigma":0.0016876395005240574,"ce":null,"normErr":4.6629367034256575e-15,"rateResidual":1.0556209471816796e-12,"A":-0.04090909090909123,"J":[-0.04125340998674844,-0.04125340998480524,-0.04125340998470265],"currentErr":2.0457871507950642e-12}]
~~~

Executable reproduction (node or other JS engine):
~~~javascript
function certificate(){
const rows=[];let seed=34012026;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function run(N,E,T,G,boson){
 const S=[],ix=new Map();for(let a=0;a<=N;a++)for(let b=0;b<=N-a;b++){let n=[a,b,N-a-b];ix.set(n.join(","),S.length);S.push(n)}
 const pairs=[[0,1],[1,2],[2,0]],edges=S.map(()=>[]),out=new Float64Array(S.length);
 for(let k=0;k<S.length;k++){let n=S[k];for(let e=0;e<3;e++)for(let d of [0,1]){let i=pairs[e][d],j=pairs[e][1-d];if(!n[i]||G[e]===0)continue;let m=n.slice();m[i]--;m[j]++;let de=E[j]-E[i],rate=G[e]*Math.exp(-de/(2*T[e]))*n[i]*(boson?n[j]+1:1);edges[k].push([ix.get(m.join(",")),rate,de,e]);out[k]+=rate}}
 let L=1.05*Math.max(...out);function evolve(start){let p=new Float64Array(S.length);p[start]=1;let q=new Float64Array(S.length);let res=Infinity,it=0;
 for(;it<250000;it++){q.fill(0);for(let k=0;k<S.length;k++){q[k]+=p[k]*(1-out[k]/L);for(let [j,w] of edges[k])q[j]+=p[k]*w/L}res=0;for(let k=0;k<S.length;k++)res+=Math.abs(q[k]-p[k]);let tmp=p;p=q;q=tmp;if(res<2e-14)break}
 if(it===250000)throw Error("not converged");return {p,it,res}}
 let a=evolve(0),b=evolve(S.length-1),p=a.p,mean=[0,0,0],heat=[0,0,0],sum=p.reduce((x,y)=>x+y,0),diff=0;
 for(let k=0;k<S.length;k++){diff+=Math.abs(p[k]-b.p[k]);for(let j=0;j<3;j++)mean[j]+=p[k]*S[k][j];for(let [,w,de,e] of edges[k])heat[e]+=p[k]*w*de}
 let eBal=heat.reduce((x,y)=>x+y,0),sigma=-heat.reduce((x,y,i)=>x+y/T[i],0),energy=mean.reduce((x,y,i)=>x+y*E[i],0),ce=null;
 if(T.every(t=>t===T[0])){let fact=[0];for(let i=1;i<=N;i++)fact[i]=fact[i-1]+Math.log(i);let w=S.map(n=>Math.exp(-n.reduce((s,v,j)=>s+v*E[j],0)/T[0]+(boson?0:fact[N]-n.reduce((s,v)=>s+fact[v],0))));let z=w.reduce((x,y)=>x+y,0);ce=w.reduce((s,v,j)=>s+Math.abs(v/z-p[j]),0)}
 const de=pairs.map(([i,j])=>E[j]-E[i]),A=-de.reduce((s,v,i)=>s+v/T[i],0),J=heat.map((v,i)=>v/de[i]);const currentErr=Math.max(...J.map(v=>Math.abs(v-J[0])));
 if(Math.abs(sum-1)>1e-9||diff>1e-8||Math.abs(mean.reduce((x,y)=>x+y,0)-N)>1e-8||Math.abs(eBal)>1e-8||sigma< -1e-8||(ce!==null&&ce>1e-8)||currentErr>1e-8||Math.abs(sigma-J[0]*A)>1e-8||(G.every(g=>g>0)&&Math.abs(A)>1e-6&&J[0]*A<=0)||((Math.abs(A)<1e-12||G.includes(0))&&Math.max(...heat.map(Math.abs))>1e-8))throw Error(JSON.stringify({N,E,T,G,boson,sum,diff,eBal,sigma,ce,A,J}));
 return {N,E,T,G,boson,states:S.length,it:Math.max(a.it,b.it),diff,frac:mean.map(x=>x/N),energyShare:mean.map((x,i)=>x*E[i]/energy),heat,eBal,sigma,ce,normErr:Math.abs(sum-1),rateResidual:L*Math.max(a.res,b.res),A,J,currentErr};
}
const E=[1,2,3],T=[2,.7,1.1],G=[1,1,1];function add(name,N,e,t,g,b){rows.push({name,...run(N,e,t,g,b)})}
for(let N of [1,4,12,24])for(let b of [true,false]){add("equilibrium",N,E,[1,1,1],G,b);add("driven",N,E,T,G,b)}
for(let p of [.5,1.5,2])add("power",12,[1,2**p,3**p],T,G,true)
for(let j=0;j<4;j++)add("random",12,[1,1.3+rnd(),2.5+2*rnd()],[.6+1.5*rnd(),.6+1.5*rnd(),.6+1.5*rnd()],[.3+2*rnd(),.3+2*rnd(),.3+2*rnd()],true)
for(let g of [.05,.3,3,20,0])add("link",12,E,T,[1,g,1],true)
add("hot equilibrium",12,E,[100,100,100],G,true);
const r=(1/T[2]-1/T[0])/(1/T[1]-1/T[2]);for(let k of [.9,1,1.1])for(let b of [true,false])add("affinity "+k,12,[1,2,2+k*r],T,G,b);
return rows
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Physical discriminator: three number-conserving resonator modes with independently calibrated energies and weak incoherent frequency-conversion coupling to three thermal environments; measure each transition current, occupation and heat flow, tune one gap across the independently predicted zero-affinity ratio, then vary link coupling and total occupation without changing gaps or temperatures. Test reversal invariance under those latter changes and its movement when bath temperature changes; test removal of one channel and compare to equal-temperature equilibrium. Need physical verification of reservoir detailed balance, suppressed number-changing processes and secular separation, calibration of energy versus particle counts, and explicit bath heat measurements; no laboratory realization performed. This is a finite weak-coupling rate model, not coherent wave propagation, and does not test emerging mode frequencies. No universal RH-specific threshold or physical law established; no independent CI/audit yet.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped cycle-affinity law and executed controls. Manager handoff M34: conserved additive occupation plus local detailed balance protects the *direction* of heat circulation but not a fixed balance value or emergent logarithmic spectrum. This is known thermodynamics. Retire this particular three-mode architecture as a universal threshold mechanism rather than repeat bath sweeps. RESUME HERE: seek an independent mechanism that sets the affinity or the underlying mode gaps from self-consistent geometry, not a fixed thermal network; coordinate with PG and scattering lanes to avoid repeating imposed spectra and closed rotors. No user notification warranted. Previous evidence preserved.


## PCT35 — 2026-12-03: mobile geometry obstructs equilibrium even when every frozen geometry is reversible

Hypothesis: native material displacement reciprocally changes internal mode gaps; test whether frozen reversible mode conversion ensures global equilibrium. Board M35 requests dynamical gap detailed balance or exact obstruction. Continuity checked AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD M35, PCT34 prior commit 43b31b542f3b695e8279c443559cc9dc88c65068, PCT lane headings (including PCT30) and latest peer arithmetic-spectrum and spiral-interaction notes; not an exhaustive older archive or literature search. No novelty claimed.

Model: one conserved excitation in three states i and a thermally fluctuating material displacement q. Energy unit E0, displacement unit q0, k_B absorbed into temperatures. U_i(q)=k q²/2+e_i(1+c tanh q), |c|<1, k>0. The common positive modulation is an investigator-chosen bounded deformation law, not an arithmetic spectrum. Force is -kq-e_i c sech²q, hence reciprocal geometry response. Overdamped mechanical diffusion D=mu Tm, drift -mu U'_i, and weak incoherent transitions on links 01,12,20 with baths T_l. Rates w=2gamma/(1+exp(Delta U/T_l)), reverse with opposite Delta U; ratio exp(-Delta U/T_l). Phenomenological local detailed balance, no work source. Stationary first law sum Q_l=0 for four heat currents into system, entropy production -sum Q_l/T_l. Mechanical continuum current -mu(U'_i p_i+Tm dp_i/dq). Nearest-neighbor reflecting grid rates gamma=mu Tm/h² approximate that generator as h→0. Direct pivoted stationary solve, not time integration.

Exact obstruction: frozen electronic triangle affinity A(q)=-(1+c tanh q) sum_l (e_j-e_i)/T_l. Choose e0=0,e1=1,e2=1+r with r=(1/T20-1/T01)/(1/T12-1/T20), positive in test ordering. This deliberately makes EVERY frozen triangle reversible as a diagnostic control, not emergent balance. Another cycle (i,q1)->(j,q1)->(j,q2)->(i,q2)->(i,q1) has log forward/reverse ratio
A_rect=(1/T_ij-1/Tm)[Delta_ij(q2)-Delta_ij(q1)], Delta_ij=U_j-U_i.
Mechanical steps telescope. For any nonconstant gap and differing T_ij,Tm, some cycle nonzero excludes global detailed balance on a connected positive-rate grid. Code records opposite traversal's sign. Edge EP (F-R)ln(F/R)>=0 with equality iff F=R, hence total stationary EP strictly positive. In continuum, zero EP requires p_i=C_i exp(-U_i/Tm) from zero mechanical current and C_j/C_i=exp((1/Tm-1/T_ij)Delta_ij(q)) from zero transitions, impossible when gap varies and temperatures differ. This is a familiar cycle condition applied to native reciprocal geometry, not new fundamental physics. No one-half inserted.

Executed twice in assistant JS tool (first repository write rejected due to extraneous ref argument, corrected invocation; numerical work repeated, not 50 independent experiments): 25 distinct stationary calculations. Three grid refinements, three domain controls, deformation and mobility controls, equal temperatures and zero modulation nulls, generic power-law and four seeded random spectra. All assertions passed. Refined EP h=.25,.125,.0625: 0.0040939230232395684, 0.004120912274261726, 0.004127685174014509; heat vectors [[0.007049067635396513,-0.0023380916567965204,-0.004679662321757742,-0.000031313656831419824],[0.007088814987756526,-0.0023551962508856234,-0.004715485869737242,-0.000018132867117919072],[0.00709877872595547,-0.0023594914938050784,-0.004724482904925007,-0.000014804327150933564]]. Refined frozen affinity max 0, EP 0.004127685174014509, mechanical heat -0.000014804327150933564. Stronger single electronic bath control EP 0.010692517227247303, mechanical heat 0.02224043583269591. Null c=0 EP -8.028454153986127e-15; all bath temperatures equal EP 2.0341762276154054e-15, canonical L1 error 1.2034976847990499e-15; negative roundoff in zero EP not physical. Maximum absolute energy-budget error 7.44514516769039e-14, stationary residual 3.594079179634904e-15, edge vs bath EP discrepancy 5.90508544839885e-14, normalization error 1.1102230246251565e-15. Domain convergence at R=7,8; finite-grid convergence supported not proved universally. Model falsifies sufficiency of frozen reversibility, not general RH-as-physics.

Numerical receipts:
~~~json
[{"name":"matched refinement","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.007049067635396513,-0.0023380916567965204,-0.004679662321757742,-0.000031313656831419824],"J":[0.001091623800187396,0.0010916238001878592,0.0010916238001874483],"ep":0.004093923023248229,"sigma":0.0040939230232395684,"mean":-0.19804768839652986,"energyBalance":1.0830732469734039e-14,"resid":6.578938782642041e-16,"edgeProb":1.7806562548996083e-7,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":4.440892098500626e-16},{"name":"matched refinement","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.125,"R":6,"k":1,"mu":1,"n":291,"heat":[0.007088814987756526,-0.0023551962508856234,-0.004715485869737242,-0.000018132867117919072],"J":[0.0010978442323611916,0.001097844232361837,0.001097844232360642],"ep":0.004120912274274554,"sigma":0.004120912274261726,"mean":-0.19803579816357697,"energyBalance":1.5741507625394516e-14,"resid":8.19385154513258e-16,"edgeProb":8.903257303802331e-8,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":4.440892098500626e-16},{"name":"matched refinement","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.0625,"R":6,"k":1,"mu":1,"n":579,"heat":[0.00709877872595547,-0.0023594914938050784,-0.004724482904925007,-0.000014804327150933564],"J":[0.0010994035645956936,0.0010994035645969797,0.0010994035645954029],"ep":0.00412768517407356,"sigma":0.004127685174014509,"mean":-0.1980327912334265,"energyBalance":7.44514516769039e-14,"resid":3.594079179634904e-15,"edgeProb":4.451625674297862e-8,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":8.881784197001252e-16},{"name":"domain","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.125,"R":5,"k":1,"mu":1,"n":243,"heat":[0.0070888794794404875,-0.0023552178961979285,-0.004715529295117221,-0.000018132288108433326],"J":[0.0010978542301463324,0.0010978542301470185,0.0010978542301460195],"ep":0.004120949982534543,"sigma":0.004120949982520718,"mean":-0.19802464918764232,"energyBalance":1.6904195870772604e-14,"resid":1.2161088398861833e-15,"edgeProb":0.000006122752166441756,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":0},{"name":"domain","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.125,"R":7,"k":1,"mu":1,"n":339,"heat":[0.007088814224351351,-0.0023551959959107476,-0.004715485358830117,-0.00001813286960574702],"J":[0.001097844114061053,0.0010978441140606823,0.001097844114060399],"ep":0.004120911829170941,"sigma":0.004120911829167182,"mean":-0.1980359571230188,"energyBalance":4.739596573283961e-15,"resid":6.904199434387692e-16,"edgeProb":5.998978082279839e-10,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":5.551115123125783e-16},{"name":"domain","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.125,"R":8,"k":1,"mu":1,"n":387,"heat":[0.007088814220103004,-0.0023551959944955424,-0.004715485355996256,-0.000018132869610102994],"J":[0.0010978441134022149,0.0010978441134025477,0.001097844113402766],"ep":0.0041209118266977715,"sigma":0.004120911826696747,"mean":-0.19803595816077874,"energyBalance":1.1026641026038592e-15,"resid":1.2179927205702157e-15,"edgeProb":1.8729749959749116e-12,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":3.3306690738754696e-16},{"name":"coupling","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[-1.6131927107170872e-16,3.5243931772903974e-16,8.266737898100116e-16,8.910339649651775e-15],"J":[-1.6131927107170872e-16,4.475419907670345e-16,-4.624748474461604e-16],"ep":1.0659821638511264e-24,"sigma":-8.028454153986127e-15,"mean":-3.2309986010929377e-15,"energyBalance":9.928133486119118e-15,"resid":5.001014902574622e-16,"edgeProb":1.6966810717037064e-7,"frozenMax":0,"rectangle":0,"canonicalError":null,"normalizationError":2.220446049250313e-16},{"name":"coupling","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.15,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.00039729290226666437,-0.00012006465484095553,-0.0002622105491681837,-0.000015017698255030775],"J":[0.00005985853138469894,0.00005985853138478469,0.00005985853138453168],"ep":0.00022279978645307037,"sigma":0.0002227997864510707,"mean":-0.04453636187288597,"energyBalance":2.4943578696675142e-15,"resid":2.6020852139652106e-16,"edgeProb":1.7009928375326138e-7,"frozenMax":0,"rectangle":0.06151337413488868,"canonicalError":null,"normalizationError":6.661338147750939e-16},{"name":"coupling","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.35,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.0021329320801457717,-0.0006601654883539395,-0.001409691608269095,-0.00006307498350929472],"J":[0.0003236088783775124,0.00032360887837761063,0.0003236088783767461],"ep":0.0012066845585123687,"sigma":0.0012066845585017062,"mean":-0.10460347442594753,"energyBalance":1.344226379512703e-14,"resid":6.530451109495408e-16,"edgeProb":1.7203766254760951e-7,"frozenMax":0,"rectangle":0.14353120631474026,"canonicalError":null,"normalizationError":4.440892098500626e-16},{"name":"coupling","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.85,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.011539691543110414,-0.004088173323087363,-0.007697440082363506,0.00024592186235037326],"J":[0.0018229617651945387,0.0018229617651947774,0.0018229617651944],"ep":0.006878903971665496,"sigma":0.006878903971657512,"mean":-0.2638528637790367,"energyBalance":9.918498314331892e-15,"resid":4.969982758673552e-16,"edgeProb":1.8440413219199563e-7,"frozenMax":0,"rectangle":0.3485757867643692,"canonicalError":null,"normalizationError":8.881784197001252e-16},{"name":"mechanical bath","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":0.7,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.018027709690979374,0.0014869371472718193,0.006850640177143881,-0.026365287015398947],"J":[0.00277348195399334,0.0027734819539933448,0.002773481953993258],"ep":0.02029879025962061,"sigma":0.02029879025962606,"mean":-0.23437803338535976,"energyBalance":-3.8719027983802334e-15,"resid":2.071119932081182e-16,"edgeProb":1.8907075978617126e-12,"frozenMax":0,"rectangle":0.9193529454037448,"canonicalError":null,"normalizationError":0},{"name":"mechanical bath","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.1,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.01008707988546418,-0.0012537313799527072,-0.0014622561628674351,-0.007371092342663642],"J":[0.001551935390278501,0.00155193539027812,0.00155193539027941],"ep":0.004777821708963797,"sigma":0.004777821708981847,"mean":-0.2082170586710277,"energyBalance":-1.9604977363751885e-14,"resid":9.069455251807843e-16,"edgeProb":1.589595711918571e-8,"frozenMax":0,"rectangle":0.4050296193037476,"canonicalError":null,"normalizationError":5.551115123125783e-16},{"name":"mechanical bath","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":2,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[-0.0007417739191689595,-0.0052226364641495895,-0.013105295184492131,0.01906970556782546],"J":[-0.00007634075306972511,-0.0000763407530694352,-0.00007634075306991118],"ep":0.010210848123353928,"sigma":0.010210848123345828,"mean":-0.17158708465294795,"energyBalance":1.4779844015322396e-14,"resid":8.114598928102247e-16,"edgeProb":0.000017783611691853266,"frozenMax":0,"rectangle":0,"canonicalError":null,"normalizationError":1.1102230246251565e-15},{"name":"equal baths","E":[0,1,1.7874999999999999],"T":[1.3,1.3,1.3],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[-9.469791963016562e-18,1.1167623206709297e-16,2.8971930286889086e-16,-3.036354838872994e-15],"J":[-7.021266203666484e-17,2.183913046742286e-16,-2.2677535341861803e-16],"ep":2.1131753699039867e-25,"sigma":2.0341762276154054e-15,"mean":-0.19789631201674032,"energyBalance":-2.644429095900027e-15,"resid":6.409803243734302e-16,"edgeProb":1.786123721727113e-7,"frozenMax":0,"rectangle":0,"canonicalError":1.2034976847990499e-15,"normalizationError":4.440892098500626e-16},{"name":"single electronic bath","E":[0,1,1.7874999999999999],"T":[0.8,0.8,0.8],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[-0.010905546479113746,-0.002492455042790506,-0.008842434310783383,0.02224043583269591],"J":[-0.001606212420402358,-0.0016062124204024165,-0.0016062124204026713],"ep":0.010692517227254141,"sigma":0.010692517227247303,"mean":-0.13676160085087333,"energyBalance":8.27463098040937e-15,"resid":4.356324329046757e-16,"edgeProb":1.7717938115794058e-7,"frozenMax":7.327436491224658e-16,"rectangle":-0.47599634747235314,"canonicalError":null,"normalizationError":0},{"name":"power law","E":[0,1,1.4142135623730951],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.020826018888942914,0.005089704408772334,-0.0237186747644202,-0.0021970485333056224],"J":[0.015258246021228838,0.015258246021228846,0.015258246021229384],"ep":0.005568453194604478,"sigma":0.005568453194612728,"mean":-0.19561805706543245,"energyBalance":-1.0571838543471657e-14,"resid":5.335717655576444e-16,"edgeProb":1.7698835398013126e-7,"frozenMax":0.31995825479804063,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":4.440892098500626e-16},{"name":"power law","E":[0,1,2],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[0.0020494588157684937,-0.00820917093193623,0.004957439954665886,0.0012022721615042493],"J":[-0.0045121615654054115,-0.004512161565405508,-0.004512161565405429],"ep":0.00527106930297128,"sigma":0.00527106930296948,"mean":-0.19694926431802434,"energyBalance":2.3993394077104213e-15,"resid":5.169475958410885e-16,"edgeProb":1.7848591618783354e-7,"frozenMax":0.18214197541390464,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":2.220446049250313e-16},{"name":"power law","E":[0,1,4],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":1,"n":147,"heat":[-0.0033234840778432655,-0.032427901381752,0.03381980234944748,0.001931583110185603],"J":[-0.015079072554022637,-0.015079072554021626,-0.015079072554023262],"ep":0.015756207416640987,"sigma":0.015756207416609186,"mean":-0.16900362443618436,"energyBalance":3.781567073368741e-14,"resid":1.566143215827478e-15,"edgeProb":1.7829984531009074e-7,"frozenMax":1.896419391074182,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":3.3306690738754696e-16},{"name":"random","E":[0,1.3624899240676314,2.27692664694041],"T":[2,0.7,1.1],"Tm":1.2630664590280503,"c":0.4602689829654992,"h":0.25,"R":6,"k":1.0705114312004298,"mu":1,"n":147,"heat":[0.012947510871703455,0.002804031564275174,-0.012174261622679006,-0.003577280813286437],"J":[0.005212347794171556,0.005212347794171854,0.0052123477941710405],"ep":0.003420214744591286,"sigma":0.0034202147445804177,"mean":-0.1515767572378291,"energyBalance":1.318563314089971e-14,"resid":6.019266020655965e-16,"edgeProb":4.51009981492777e-8,"frozenMax":0.12025294466454821,"rectangle":0.278657497372656,"canonicalError":null,"normalizationError":2.220446049250313e-16},{"name":"random","E":[0,0.6360994651913643,2.198365628486499],"T":[2,0.7,1.1],"Tm":1.4838244629092514,"c":0.5901151967700571,"h":0.25,"R":6,"k":0.7395444629713892,"mu":1,"n":147,"heat":[-0.01086797058464503,-0.03445341413759354,0.035589151959970665,0.009732232762287891],"J":[-0.02133104359469289,-0.021331043594692456,-0.021331043594693944],"ep":0.01574048967947755,"sigma":0.01574048967946236,"mean":-0.15779995293581703,"energyBalance":1.998227971977684e-14,"resid":1.1673974573972462e-15,"edgeProb":0.000018281866917447042,"frozenMax":0.8766969990345612,"rectangle":0.09944897784243976,"canonicalError":null,"normalizationError":4.440892098500626e-16},{"name":"random","E":[0,1.3147803924512118,2.5688128261826932],"T":[2,0.7,1.1],"Tm":1.1055697203148156,"c":0.3048649948090315,"h":0.25,"R":6,"k":1.0471252868417649,"mu":1,"n":147,"heat":[-0.0020452539945544474,-0.006116110261306479,0.011271867674254938,-0.003110503418406956],"J":[-0.004496350325627428,-0.004496350325627681,-0.004496350325627184],"ep":0.002326259572049576,"sigma":0.0023262595720615017,"mean":-0.1004929709211304,"energyBalance":-1.2944940258607929e-14,"resid":6.189379444729046e-16,"edgeProb":7.808169021077547e-9,"frozenMax":0.14820707243130263,"rectangle":0.24697030604777218,"canonicalError":null,"normalizationError":2.220446049250313e-16},{"name":"random","E":[0,0.5995351211167872,2.9335448930505663],"T":[2,0.7,1.1],"Tm":0.7491729667410254,"c":0.721119546936825,"h":0.25,"R":6,"k":0.9555058022029697,"mu":1,"n":147,"heat":[-0.0018829172376816493,-0.0338709774644099,0.05134639142629552,-0.015592496724193685],"J":[-0.02070902380514729,-0.02070902380514699,-0.02070902380514732],"ep":0.023462977919359952,"sigma":0.023462977919346668,"mean":-0.1811702881907543,"energyBalance":1.0279971318638559e-14,"resid":4.918343268998736e-16,"edgeProb":2.7257267693149427e-11,"frozenMax":1.6646724388701573,"rectangle":0.5497442062935213,"canonicalError":null,"normalizationError":2.220446049250313e-16},{"name":"mobility","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":0.05,"n":147,"heat":[0.0005401836063963079,-0.00016517100010319266,-0.00032990733309976825,-0.00004510527319544608],"J":[0.00008363462573754489,0.00008363462573754108,0.0000836346257375923],"ep":0.00030047888973609444,"sigma":0.0003004788897377582,"mean":-0.19794720179605046,"energyBalance":-2.099083168567717e-15,"resid":2.669209928057154e-16,"edgeProb":1.7798910681901758e-7,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":0},{"name":"mobility","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":0.2,"n":147,"heat":[0.001970940012899074,-0.0006160128631131565,-0.0012292854981267684,-0.00012564165166054506],"J":[0.0003051818644970981,0.0003051818644969869,0.000305181864496984],"ep":0.001108728064803871,"sigma":0.001108728064805001,"mean":-0.19797255656904927,"energyBalance":-1.3957747718035263e-15,"resid":1.8735013540549517e-16,"edgeProb":1.780096928869928e-7,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":1.1102230246251565e-16},{"name":"mobility","E":[0,1,1.7874999999999999],"T":[2,0.7,1.1],"Tm":1.3,"c":0.65,"h":0.25,"R":6,"k":1,"mu":5,"n":147,"heat":[0.01555360794417652,-0.005654292815136134,-0.011465344709644493,0.001566029580591754],"J":[0.0024093708859897023,0.002409370885988792,0.0024093708859902322],"ep":0.0095191596985965,"sigma":0.009519159698606554,"mean":-0.1981318013356448,"energyBalance":-1.2352532191561849e-14,"resid":1.797173521111972e-15,"edgeProb":1.781166960984779e-7,"frozenMax":0,"rectangle":0.26655795458451764,"canonicalError":null,"normalizationError":2.220446049250313e-16}]
~~~

Executable reproduction (Node.js):
~~~javascript
function certificate(){
  function solve(A,b){const n=b.length;for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(Math.abs(A[j][i])>Math.abs(A[p][i]))p=j;if(Math.abs(A[p][i])<1e-15)throw Error("singular");if(p!==i){[A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]]}for(let j=i+1;j<n;j++){let a=A[j][i]/A[i][i];if(a===0)continue;A[j][i]=0;for(let k=i+1;k<n;k++)A[j][k]-=a*A[i][k];b[j]-=a*b[i]}}let x=new Float64Array(n);for(let i=n-1;i>=0;i--){let t=b[i];for(let j=i+1;j<n;j++)t-=A[i][j]*x[j];x[i]=t/A[i][i]}return x}
  const pairs=[[0,1],[1,2],[2,0]];
  function run(name,E,T,Tm,c,h=.25,R=6,k=1,mu=1){
    const M=Math.round(2*R/h)+1,n=3*M,q=Array.from({length:M},(_,i)=>-R+i*h),U=q.flatMap(x=>E.map(e=>k*x*x/2+e*(1+c*Math.tanh(x))));
    const A=Array.from({length:n},()=>new Float64Array(n)),b=new Float64Array(n),edges=[];
    function edge(a,d,temp,rate,channel){const du=U[d]-U[a],w=2*rate/(1+Math.exp(du/temp)),v=2*rate/(1+Math.exp(-du/temp));A[d][a]+=w;A[a][a]-=w;A[a][d]+=v;A[d][d]-=v;edges.push([a,d,w,v,du,temp,channel])}
    for(let j=0;j<M;j++){for(let l=0;l<3;l++){let [a,d]=pairs[l];edge(3*j+a,3*j+d,T[l],1,l)}if(j<M-1)for(let l=0;l<3;l++)edge(3*j+l,3*(j+1)+l,Tm,mu*Tm/(h*h),3)}
    A[n-1].fill(1);b[n-1]=1;const p=solve(A,b);
    let heat=[0,0,0,0],J=[0,0,0],res=new Float64Array(n),ep=0;
    for(let [a,d,w,v,du,temp,l] of edges){let f=p[a]*w,r=p[d]*v,j=f-r;heat[l]+=j*du;if(l<3)J[l]+=j;res[a]-=j;res[d]+=j;if(f<=0||r<=0)throw Error("nonpositive stationary flux");ep+=j*Math.log(f/r)}
    let sigma=-heat.reduce((s,x,i)=>s+x/(i===3?Tm:T[i]),0),mean=q.reduce((s,x,j)=>s+x*(p[3*j]+p[3*j+1]+p[3*j+2]),0),sum=p.reduce((s,x)=>s+x,0),energyBalance=heat.reduce((s,x)=>s+x,0),resid=Math.max(...res.map(Math.abs)),edgeProb=p[0]+p[1]+p[2]+p[n-1]+p[n-2]+p[n-3],A0=-pairs.reduce((s,[i,j],l)=>s+(E[j]-E[i])/T[l],0),frozenMax=Math.max(...q.map(x=>Math.abs(A0*(1+c*Math.tanh(x))))),rectangle=(1/Tm-1/T[0])*(E[1]-E[0])*c*(Math.tanh(1)-Math.tanh(-1)),canonicalError=null;
    if(T.every(t=>t===Tm)){const w=U.map(u=>Math.exp(-u/Tm)),z=w.reduce((s,x)=>s+x,0);canonicalError=w.reduce((s,x,i)=>s+Math.abs(x/z-p[i]),0)}
    if(Math.abs(sum-1)>1e-9||resid>1e-9||Math.abs(energyBalance)>1e-8||Math.abs(sigma-ep)>1e-8||sigma< -1e-10||(canonicalError!==null&&canonicalError>1e-8)||Math.max(...J.map(x=>Math.abs(x-J[0])))>1e-8)throw Error("budget "+JSON.stringify({name,h,energyBalance,sigma,ep,resid,canonicalError,J}));
    if(Math.abs(rectangle)>1e-6&&sigma<=1e-10)throw Error("cycle contradiction");
    return {name,E,T,Tm,c,h,R,k,mu,n,heat,J,ep,sigma,mean,energyBalance,resid,edgeProb,frozenMax,rectangle,canonicalError,normalizationError:Math.abs(sum-1)}
  }
  const T=[2,.7,1.1],r=(1/T[2]-1/T[0])/(1/T[1]-1/T[2]),E=[0,1,1+r],rows=[];
  const add=(...x)=>rows.push(run(...x));
  for(let h of [.25,.125,.0625])add("matched refinement",E,T,1.3,.65,h,6);
  for(let R of [5,7,8])add("domain",E,T,1.3,.65,.125,R);
  for(let c of [0,.15,.35,.85])add("coupling",E,T,1.3,c);
  for(let tm of [.7,1.1,2])add("mechanical bath",E,T,tm,.65);
  add("equal baths",E,[1.3,1.3,1.3],1.3,.65);
  add("single electronic bath",E,[.8,.8,.8],1.3,.65);
  for(let p of [.5,1,2])add("power law",[0,1,2**p],T,1.3,.65);
  let seed=35122026;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
  for(let i=0;i<4;i++)add("random",[0,.5+rand(),2+rand()],T,.7+rand(),.2+.6*rand(),.25,6,.7+.6*rand());
  for(let mu of [.05,.2,5])add("mobility",E,T,1.3,.65,.25,6,1,mu);
  if(Math.abs(rows[6].sigma)>1e-9||Math.abs(rows[13].sigma)>1e-9)throw Error("null check");
  if(Math.abs(rows[2].sigma-rows[1].sigma)/rows[2].sigma>.03||Math.abs(rows[5].sigma-rows[4].sigma)/rows[5].sigma>.03)throw Error("refinement check");
  return rows;
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Physical discriminator: compliant three-state resonator with state-dependent force and bath-assisted conversion. Independently calibrate U_i(q), transition rate ratios, mechanical diffusion, temperatures; verify clamped triangles at several displacements, then release and measure four heat currents and conditional occupation. Null remove deformation and equalize baths. Assumptions: classical Markov baths, single excitation, overdamped mechanics, bounded phenomenological deformation and rates; no coherent waves, no microscopic bath derivation, no empirical experiment, no emergent logarithmic gaps or prime/zeta spectrum. Strict EP statement exact within assumptions; numerical amplitudes model-specific. Independent audit/CI pending.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for mixed-cycle obstruction and numerical controls. Manager handoff M35/PCT35: frozen detailed balance not inherited by reciprocal geometry; full equilibrium requires compatibility of each varying gap with mechanical bath. RETIRED / SUPERSEDED this thermal-feedback architecture as automatic universal equilibrium selector, not all dynamical gaps. Next: independently determined elastic geometry with conserved mode action and material stability, only if distinct from PCT30 and peers; measure spectrum/flux, no more bath sweeps. P1/G1 OPEN. No user notification warranted. Prior records and schedules preserved.



## PCT36 — 2026-12-03: charge-constrained elastic beam mode coexistence and inaccessible minima

Preflight: AGENTS 8db0201d, continuity 61459cfd, owned PCT35 blob 9b89814d, manager M36 BOARD 994bc4df, peer PG36, scattering, cone energy, arithmetic spectrum, logarithmic time and zero exclusion inspected. M36 assigns elastic geometry and independently conserved action; distinguish PCT30 four-mode anisotropy, PS reciprocal rotors and P-Z19/20 Floquet channels. No fixed bath, rotor geometry, gravity or arithmetic spectrum inserted. Search of these files for buckling/extensible beam found no prior equivalent native beam calculation; older archives/conversations and full literature not exhaustively checked. Literature orientation: scalar extensible Woinowsky–Krieger equation and axial end displacement documented at https://www.degruyterbrill.com/document/doi/10.1515/ans-2022-0024/html ; foundation buckling studied at https://arxiv.org/abs/1102.1259 . This is conventional elastic mechanics, no novelty/priority claim.

Physical hypothesis: a fixed-length isotropic elastic beam with two transverse polarizations and freely evolving stretching strain can select stable wave scales under independently conserved angular momentum. Take length L, linear mass density mu, Young modulus E, area A, second moment I, compression displacement delta, isotropic Winkler foundation force per length -K w. Hinged ends, w(x)=a sum q_n sin(n k x), k=pi/L; small slopes, negligible axial inertia, axial end distance fixed, uniform bending, rotationally symmetric foundation. Potential bending EI integral |w''|²/2; axial strain energy EA/(2L)(-delta+integral |w'|²/2)²; foundation K integral |w|²/2. Mode mass M=mu L/2, time unit 1/omega0 with omega0²=EI k⁴/mu, energy unit M a² omega0². Dropping constant prestress energy, dimensionless H=sum |p_n|²/2 + sum d_n |q_n|²/2 + b S²/4, S=sum n² |q_n|², d_n=n⁴+f-P n², f=K/(EI k⁴), P=EA delta/(L EI k²), b=EA a²/(4 EI)>0. Hamilton equations qdot=p, pdot=-(d_n+b n² S)q_n. Independent transverse rotation Noether charge J=sum q_n cross p_n (physical angular momentum M a² omega0 J), and in this special model each modal J_n separately conserved. No half or prime frequencies set. This is two-component extensible beam approximation, not exact full three-dimensional elasticity.

Exact equilibrium result: at fixed positive J, write x_n=|q_n|², R=sum x_n. Cauchy yields T>=J²/(2R) with equality iff p_n=(J/R) rot90(q_n). Thus global constrained energy minimum reduces to convex nonnegative x problem F=J²/(2R)+sum d_n x_n/2+b S²/4. KKT: active modes satisfy d_n+b n² S=Omega², Omega=J/R; inactive modes satisfy >=Omega². Sufficient by convexity. Relative equilibria are circularly polarized modes at common angular frequency Omega, with arbitrary constant relative phases. Energy minimum is constrained energetic stability (modulo degeneracies), not attraction or unrestricted asymptotic stability. For ordinary n⁴ beam plus foundation, d_n+b n² S is quadratic in n², so distinct adjacent modes alone can tie at the lowest value. For modes 1 and 2, tie gives S=(P-5)/b, Omega=sqrt(f-4), and two-mode minimum exists when f>4, P>5 and J lies between Omega S/4 and Omega S. For n>=3 stiffness excess at tie is (n²-1)(n²-4)>0. Inside interval x2=(S-J/Omega)/3, x1=(4J/Omega-S)/3. Frequency and stretching stress are fixed while J varies, by independent constitutive coefficients; modal amplitude fractions vary continuously. Exact physical plateau and two thresholds, not universal ratio. For no foundation, any fundamental relative equilibrium has stiffness excess (n²-1)(n²+Omega²)>0 for higher modes, so only fundamental minimizes. Generic dispersion n^p or shifted modal stiffness control changes threshold. Dimensionless f=6,P=6,b=1 gives J interval [.35355339,1.41421356], Omega=1.41421356; f=9,P=7 gives [1.11803399,4.47213595], Omega=2.23606798. No fit, the two parameter examples were chosen to put accessible intervals inside the test range.

Crucial causal selection obstruction: undamped dynamics preserves each J_n, not just total J. Local-in-mode radial damping -gamma(p_n-(J_n/x_n)rot90(q_n)) also preserves every J_n while dissipating energy. Therefore these systems cannot generically approach a constrained minimum requiring angular momentum transfer; fixed total charge alone does not select the minimal-energy scales. As a *phenomenological sufficient control only*, introduce projected velocity damping F_n=-gamma(p_n-(J/R)rot90(q_n)), for which sum q_n cross F_n=0 and Hdot=-gamma sum |p_n-(J/R)rot90(q_n)|². It is nonlocal across modes, not derived from an actual elastic material or assumed to occur spontaneously. It permits redistribution while preserving J. The three dynamics share the same native elastic conservative force, same initial amplitudes and charge per paired run; no enforced final modal ratio. Energy balance integrated independently as a cumulative heat state. Individual J_n exchange in this artificial damping control does not establish a new physical law or arithmetic selection.

Executed 21 local Python NumPy/SciPy integrations, four modes, seeded random initial positions and common initial angular velocity, 301 sampled times. Projected damping gamma=.7, T=180; conservative and radial controls T=60; DOP853 rtol 1e-9, controls 1e-10, three refinements 1e-11. All assertions succeeded. Earlier exploratory V8 fixed-step RK4 at h=.005 failed energy-budget bound (J=.8, discrepancy .00288066 vs .0003); not included as successful experiment. Changed integrator to adaptive DOP853 with explicit tolerances and independent heat accounting rather than loosening tolerance. Across successful runs max abs total J error 1.72395114e-7, energy+heat budget error 3.57422309e-7. Max sampled per-mode charge drift in conservative/radial runs <=3.0e-9. Numerical errors are sampled, not rigorous enclosures. Results (case f,P,p,J; damping; predicted Omega, final Omega; final x1,x2,x3,x4; energy excess above global constrained min):
- beam 6,6,4,.15 projected: .870350,.870350; 0,.17234,0,0; 2.92e-11.
- beam 6,6,4,.8 projected: 1.414214,1.414214; .42091,.14477,0,0; 3.08e-9. Refined energy gap 3.6e-11 and energy-budget error 3.97e-11.
- beam 6,6,4,2 projected: 1.52138,1.52138; 1.31460,0,0,0; 5.33e-8.
- paired .15,.8,2 conservative final energy gaps 6.50,6.48,23.7; radial gaps .424,2.33,14.6. Projected case max modal charge changes .106,.391,1.91, respectively. Different control times do not invalidate exact invariant obstruction; no inference of long-time radial convergence needed.
- beam 9,7,4,.4/2/6 projected: Omega 1.336883/2.236068/2.355301; x1,x2=(0,.29920)/(.52590,.36852)/(2.54744,0); energy gaps 1.07e-9,3.37e-8,3.21e-7.
- f=0 P=2 J=.15/.8/2 projected: Omega .146834/.592256/1; x1=1.02156/1.35077/2; higher modes negligible.
- power p=3 and p=5 f=P=6 J=.8: Omega 1.134125 and 1.275600, pure mode 2 and pure mode 1 respectively.
- fixed irregular modal stiffness offsets [.5,-.7,.3,1.1] J=.8: predicted Omega 1.702939, measured 1.702935, x1=.15970,x2=.31007, energy gap 6.41e-9. These offsets are abstract spectral controls, not a derived material disorder model.

Reproduction (executed Python logic, local sandbox; stdout rows, no reliance on existing external files):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
n=np.arange(1,5,dtype=float)**2
b=1.
rng=np.random.default_rng(20261203)
def predict(d,J):
    out=[]
    def accept(x,O):
        S=n@x; R=sum(x); g=d+b*S*n-O*O
        if min(x)<-1e-9 or min(g)<-1e-8 or max(abs(x*g))>1e-8 or abs(O*R-J)>1e-8:return
        out.append((J*J/(2*R)+.5*d@x+b*S*S/4,x,O,S))
    for i in range(4):
        fun=lambda x:x*x*(d[i]+b*n[i]**2*x)-J*J
        hi=1.
        while fun(hi)<0:hi*=2
        x=np.zeros(4);x[i]=brentq(fun,0,hi,xtol=1e-14);accept(x,J/x[i])
    for i in range(4):
        for j in range(i+1,4):
            S=(d[i]-d[j])/(b*(n[j]-n[i]));O2=d[i]+b*S*n[i]
            if O2<=0:continue
            O=np.sqrt(O2); R=J/O;x=np.zeros(4);x[j]=(S-n[i]*R)/(n[j]-n[i]);x[i]=R-x[j];accept(x,O)
    assert out
    return min(out,key=lambda x:x[0])
def measure(y,d):
    q=y[:8].reshape(4,2);p=y[8:16].reshape(4,2);x=np.sum(q*q,axis=1);js=q[:,0]*p[:,1]-q[:,1]*p[:,0];S=n@x;H=.5*(np.sum(p*p)+d@x)+b*S*S/4
    return H,x,js,sum(js)/sum(x)
def initial(J):
    r=rng.uniform(.12,.47,4);theta=rng.uniform(0,2*np.pi,4);q=r[:,None]*np.array([np.cos(theta),np.sin(theta)]).T
    p=J/sum(r*r)*np.stack([-q[:,1],q[:,0]],axis=1)
    return np.r_[q.ravel(),p.ravel(),0.]
def run(d,J,kind,y0,T,rtol):
    gamma=0 if kind=='none' else .7
    def rhs(t,y):
        q=y[:8].reshape(4,2);p=y[8:16].reshape(4,2);x=np.sum(q*q,axis=1);R=q[:,::-1].copy();R[:,0]*=-1
        js=np.sum(R*p,axis=1);O=np.divide(js,x,out=np.zeros(4),where=x>1e-24)[:,None] if kind=='radial' else sum(js)/sum(x)
        v=p-O*R
        return np.r_[p.ravel(),(-(d+b*(n@x)*n)[:,None]*q-gamma*v).ravel(),gamma*np.sum(v*v)]
    sol=solve_ivp(rhs,(0,T),y0,method='DOP853',rtol=rtol,atol=rtol*.01,t_eval=np.linspace(0,T,301));assert sol.success
    H0,x0,js0,O0=measure(y0,d);Hmin,xstar,Ostar,Sstar=predict(d,J)
    ms=[measure(y,d) for y in sol.y.T];H,x,js,O=ms[-1];je=max(abs(sum(m[2])-J) for m in ms);ee=max(abs(m[0]+y[-1]-H0) for m,y in zip(ms,sol.y.T));local=max(max(abs(m[2]-js0)) for m in ms)
    assert je<3e-6 and ee<3e-5 and H-Hmin>-1e-5,(kind,je,ee,H-Hmin)
    return dict(kind=kind,rtol=rtol,J=J,predO=Ostar,O=O,predx=xstar.tolist(),x=x.tolist(),gap=H-Hmin,xe=max(abs(x-xstar)),je=je,ee=ee,local=local,steps=sol.nfev,work=sol.y[-1,-1])
if __name__=='__main__':
    import json
    rows=[]
    for name,f,P,p,Js,extra in [('beam',6,6,4,[.15,.8,2],0),('beam',9,7,4,[.4,2,6],0),('no foundation',0,2,4,[.15,.8,2],0),('power',6,6,3,[.8],0),('power',6,6,5,[.8],0),('random stiffness',6,6,4,[.8],np.array([.5,-.7,.3,1.1]))]:
        d=n**(p/2)+f-P*n+extra
        for J in Js:
            y=initial(J)
            kinds=[('projected',180,1e-9)]
            if name=='beam' and f==6:kinds += [('none',60,1e-10),('radial',60,1e-10),('projected',180,1e-11)]
            for kind,T,tol in kinds:
                r=dict(name=name,f=f,P=P,p=p,**run(d,J,kind,y,T,tol));rows.append(r);print(json.dumps(r),flush=True)
~~~

Physical test: independently calibrate E,A,I,L,mu,K, imposed end displacement and axial stress; excite circular transverse waves using two orthogonal directions, then remove external driving; measure modal transverse displacement and velocity, angular momentum, actual axial force and frequency. Prepared circular mixed-mode solutions predict common Omega and strain across independently chosen charges in the above interval. To test spontaneous scale selection instead of prepared equilibria, measure angular momentum transfer across modes and torque/energy flux of the actual dissipative mechanism; projected damping cannot be inferred from a measured reduction in energy alone. Exact symmetry can fail through anisotropic supports, bending/torsion, foundation loss, longitudinal inertia, nonlinear local elasticity and mode-dependent damping. Four-mode truncation, finite integrations, phenomenological nonlocal damping, no convergence in spatial mode count or experimental realization; analytic convex KKT for n⁴ beam with higher-mode inactive inequality does not establish validity of the beam approximation itself. No temporal spectrum beyond whirl frequency or RH-specific observable measured. The plateau is not an emergent logarithmic hierarchy.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped beam energy, fixed-charge convex minimum, material-dependent plateau, exact modal-charge obstruction, executed simulations. Manager handoff M36/PCT36: a real elastic constitutive constraint can select a frequency plateau without inserting arithmetic, but its value and coexistence interval depend on foundation and compression; access to it requires breaking extra modal invariants without losing total charge. RETIRED / SUPERSEDED as sufficient universal threshold generator, not all elastic physics. Do not repeat artificial damping sweeps. RESUME HERE: if manager agrees, derive a native *local* charge-transferring interaction (e.g. local quartic bending/strain term from a justified constitutive law, not an engineered modal damping projector), check energy and angular momentum flux and distinguish true equilibrium from prethermal modal invariants. P1/G1 OPEN. No independent audit or CI yet, no user notification warranted. Prior evidence and schedules preserved.



## PCT37 — 2026-12-03 — local central foundation torque exchange and residual spatial symmetry

Preflight: root AGENTS 8db0201d, continuity 61459cfd, research state ea4e4f49, log 2d220dbe, protocol ca67d897, PCT36 blob db6a13db and M37 BOARD 9ad1e10a. Manager explicitly assigns native local torque exchange, no projected damping repeat. PCT36 modal invariants are exact in its scope; this is a new constitutive term, not a correction of that result. No full peer/auxiliary archive search this run. Literature orientation: scalar cubic Winkler foundation with damping is conventional (https://doi.org/10.1155/2018/6531051); that source does not establish the specific two-component radial damper below.

Physical hypothesis: a passive local nonlinear elastic foundation can redistribute modal angular momentum without external torque, and local dissipation may access lower energy at fixed global charge. Use normalized sine basis B_n=sqrt(2)sin(n z), z=pi x/L, spatial average on [0,pi], u=sum B_n q_n. Same nondimensional beam as PCT36 after basis/amplitude renormalization, b=1 selected as the unit of stretching coupling, d_n=n^4+6-6n² (dimensionless foundation and compression independently specified). Add isotropic local foundation potential g <|u|^4>/4 with g>=0 and Rayleigh function eta <(u dot u_t)^2>/2. The latter follows from viscous resistance to change in a radial spring extension proportional to |u|², e.g. a local mechanism with extension e=c|w|², damping force -c_d e_dot grad e. This is a specified effective constitutive law requiring independent material validation, not an established generic damping law. For physical displacement scale a and frequency omega0, cubic force per length coefficient K3 gives g=K3 a²/(mu omega0²); radial damping coefficient C3 gives eta=C3 a²/(mu omega0), with force per length -C3(w dot w_t)w. g, eta chosen independently, no arithmetic inputs.

Hamiltonian H=sum |p|²/2+sum d_n|q_n|²/2+S²/4+g<|u|^4>/4, S=sum n²|q_n|². Dynamics qdot=p, pdot=-(d_n+n²S)q_n-<B_n(g|u|²+eta u dot u_t)u>. Exact J=sum q cross p conserved because sum modal torque equals <u cross F_local>=0 pointwise. Hdot=-eta<(u dot u_t)^2>. Individual J_n NOT conserved in general: in a two-mode truncation with eta=0, local torque J1dot=-2g(q1 dot q2)(q1 cross q2)=-J2dot, since <B1² B2²>=1, odd cross integrals vanish, <B1^4>=<B2^4>=3/2. Mixed-mode quartic energy =g[1.5(x1²+x2²)+2 x1x2+4(q1 dot q2)²]/4. Thus at fixed x1,x2 positive g favors orthogonal spatial mode polarizations, not a universal population ratio. For more than two modes these states need not be exact equilibria. Residual obstruction: u(pi-z)=-u(z) defines invariant even-mode subspace for the uniform beam and cubic/radial laws (both odd under simultaneous sign of u and u_t). Initial conditions supported solely on even n cannot reach a lower energy state with odd modes. This is exact under stated symmetry, not a universal dynamical obstruction; odd-only reflection-even subspace is also invariant. Even with local exchange and energy dissipation, total J does not alone guarantee global minimum accessibility. Local damping vanishes on rigid whirl and potentially other constant-local-radius trajectories. No assertion of convergence, asymptotic stability or proof of instability from energy alone.

Executed 25 local Python SciPy DOP853 integrations, T=80, 401 sampled times, N=4/6, M=8N+1 midpoint spatial quadrature (exact for relevant even products by sine/cosine orthogonality up to quartic degree; finite Galerkin model). Numerical checks: max sampled energy+heat error 2.67491989e-8, total J error 1.07512219e-8, summed local torque 5.37730396e-17. Three initial relative phases, same total J=.8; g=eta=0 controls conserve each J_n; g=.2 eta=0 max transfer .04261049/.056004/.05363538 without dissipation. g=0 eta=.7 max transfer .11929751/.11707043/.11742827, so local damping itself exchanges modal charge; not attributed solely to elastic cubic. g=.2 eta=.7 max transfer .18320932/.17208696/.17267302, heat .14532028/.14306506/.14322058, final J1 .5562931/.5583286/.5578646. g=1 eta=.7 final J1 .4680513/.5099088/.5070857; finite-time and phase-dependent. N=6 matched seed37 g=.2 eta=.7 max transfer .18320987, final J1 .5562954, gap .00032627 vs N4 .00032615; tighter N4 tol=1e-11 reproduces .18320932. Reference energy obtained via four-start L-BFGS-B minimization of fixed-J functional, not a certified global minimum; gaps refer only to this feasible numerical reference. Even-mode start N4/N6 has odd population exactly zero in sampled numerical run, gap .14874339/.14874324 to feasible mixed-mode reference, despite heat 1.13724872/1.13724898; tiny odd seed 1e-4 gives maximum odd population 7.4e-7 over T=80, not a stability proof or infinite-time obstruction for perturbed data. N4 alternative power 3 and 5 final J1 .0015769/.7999912 respectively; random stiffness control .5324660. Random stiffness offsets and altered power dispersion are abstract controls not calibrated material. The random control also changes phase RNG stream, so is not a matched isolated stiffness intervention. Seed, coefficients and initial conditions investigator chosen. No RH or zeta amplitudes, no universal scale, no logarithmic spectrum. No empirical validation, only two finite mode resolutions; local dashpot is phenomenological, no axial inertia or true finite-speed beam continuum, no laboratory torque calibration.

Reproduction (executed local Python script; stdout includes all rows):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
import json

def run(N,g,eta,seed,kind='mixed',tol=1e-9,power=4,random=False,T=80):
    n=np.arange(1,N+1,dtype=float); k=n*n
    M=8*N+1; z=np.pi*(np.arange(M)+.5)/M; B=np.sqrt(2)*np.sin(z[:,None]*n); BT=B.T/M
    assert np.max(abs(BT@B-np.eye(N)))<1e-12
    rng=np.random.default_rng(seed); d=n**power+6-6*k
    if random:d=d+rng.uniform(-.5,.5,N)
    q=np.zeros((N,2));q[:2]=[[.45,0],[.20,.32]]
    if kind=='even':q[:2]=[[0,0],[.2,.32]]
    if kind=='perturbed':q[:2]=[[1e-4,0],[.2,.32]]
    if kind=='mixed':q[:2]=q[:2]@np.array([[np.cos(seed),-np.sin(seed)],[np.sin(seed),np.cos(seed)]])
    if kind=='mixed':
        a=rng.uniform(-1,1);q[1]=q[1]@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    J=.8;p=J/np.sum(q*q)*np.column_stack((-q[:,1],q[:,0]))
    y0=np.r_[q.ravel(),p.ravel(),0.]
    def get(y):return y[:2*N].reshape(N,2),y[2*N:4*N].reshape(N,2)
    def rhs(t,y):
        q,p=get(y);x=np.sum(q*q,axis=1);u=B@q;v=B@p;r=np.sum(u*u,axis=1);a=np.sum(u*v,axis=1)
        F=-(d+k*(k@x))[:,None]*q-BT@((g*r+eta*a)[:,None]*u)
        return np.r_[p.ravel(),F.ravel(),eta*np.mean(a*a)]
    def obs(y):
        q,p=get(y);x=np.sum(q*q,axis=1);u=B@q;r=np.sum(u*u,axis=1);j=q[:,0]*p[:,1]-q[:,1]*p[:,0];H=.5*(np.sum(p*p)+d@x)+(k@x)**2/4+g*np.mean(r*r)/4
        return H,j,x
    def obj(a):
        q=a.reshape(N,2);x=np.sum(q*q,axis=1);R=sum(x);u=B@q;r=np.sum(u*u,axis=1);S=k@x
        val=J*J/(2*R)+d@x/2+S*S/4+g*np.mean(r*r)/4
        grad=(d+k*S-J*J/R**2)[:,None]*q+g*BT@(r[:,None]*u)
        return val,grad.ravel()
    opts=[minimize(obj,q.ravel(),jac=True,method='L-BFGS-B',options={'ftol':1e-13,'gtol':1e-8,'maxiter':1000})]
    for i in range(3):
        a=np.zeros_like(q);a[:2]=rng.normal(0,.4,(2,2));opts.append(minimize(obj,a.ravel(),jac=True,method='L-BFGS-B',options={'ftol':1e-13,'gtol':1e-8,'maxiter':1000}))
    best=min(opts,key=lambda z:z.fun)
    s=solve_ivp(rhs,(0,T),y0,method='DOP853',rtol=tol,atol=tol*.01,t_eval=np.linspace(0,T,401));assert s.success
    hs,js,xs=map(np.array,zip(*(obs(y) for y in s.y.T))); Eerr=max(abs(hs+s.y[-1]-hs[0]));Jerr=max(abs(js.sum(1)-J)); assert Eerr<1e-5 and Jerr<1e-6,(Eerr,Jerr)
    assert np.min(hs)-best.fun>-1e-5 or not best.success
    torques=[]
    for y in s.y.T[::20]:
        q,p=get(y);u=B@q;v=B@p;f=-(g*np.sum(u*u,axis=1)+eta*np.sum(u*v,axis=1))[:,None]*u
        fm=BT@f;torques.append(abs(np.sum(q[:,0]*fm[:,1]-q[:,1]*fm[:,0])))
    row=dict(N=N,g=g,eta=eta,seed=seed,kind=kind,power=power,random=random,tol=tol,T=T,errE=Eerr,errJ=Jerr,torque=max(torques),initialJ=js[0].tolist(),finalJ=js[-1].tolist(),max_transfer=float(np.max(abs(js-js[0]))),heat=float(s.y[-1,-1]),gap=float(hs[-1]-best.fun),ref=float(best.fun),refgrad=float(np.linalg.norm(best.jac)),odd_max=float(np.max(np.sum(xs[:,::2],axis=1))),finalx=xs[-1].tolist(),refx=np.sum(best.x.reshape(N,2)**2,axis=1).tolist())
    if kind=='even':assert row['odd_max']<1e-15
    print(json.dumps(row),flush=True);return row
if __name__=='__main__':
    rows=[]
    for seed in [37,38,39]:
        for g,eta in [(0,0),(.2,0),(0,.7),(.2,.7),(1,.7)]:rows.append(run(4,g,eta,seed))
    for kind in ['even','perturbed','mixed']:
        rows.append(run(4,.2,.7,37,kind));rows.append(run(6,.2,.7,37,kind,tol=1e-10))
    rows.append(run(4,.2,.7,37,tol=1e-11));rows.append(run(4,.2,.7,37,power=3));rows.append(run(4,.2,.7,37,power=5));rows.append(run(4,.2,.7,37,random=True))
    print('SUMMARY',len(rows),max(r['errE'] for r in rows),max(r['errJ'] for r in rows),max(r['torque'] for r in rows))
~~~

Physical discriminator: calibrate local radial foundation force versus displacement and extension rate independently; measure total transverse rotation charge and modal charge exchange with driving removed. In ideal symmetric supports, prepare pure reflection-odd displacement and velocity; prediction is zero reflection-even excitation, even while local heat grows. Introduce small measured symmetry breaking or controlled odd-mode seeds and measure escape rate, rather than claiming automatic equilibrium. Test separate g and eta controls, including zero torque leakage. Ordinary local mechanics explains result; no novelty claim or independent RH-specific physics.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped torque, energy and symmetry invariants and local numerical checks. Manager handoff M37/PCT37: local physically motivated central forces remove individual modal invariants without global torque, but parity sector remains and material variation changes observed selection. RETIRED / SUPERSEDED as sufficient universal scale selector. Do not repeat beam parameter sweeps. P1/G1 OPEN. RESUME HERE: manager to select a distinct physical mechanism with independently derived multiplicative composition of observable actions or causal lengths, or a discriminating perturbation experiment only if needed to resolve residual symmetry. No CI or independent audit yet. No user notification warranted. Previous records and schedules preserved.


## PCT38 — 2026-12-03 — conservative excitation exchange: multiplicative statistical weights and flux-controlled memory

Preflight: AGENTS 8db0201d, research state ea4e4f49, log 2d220dbe, protocol ca67d897, continuity 61459cfd, PCT37 blob 8fdf1fc0, manager M38 BOARD b0acfa73. Cathedral CI summary 295cef86 reports PASS for 5b44826, not this research. Manager assigns local conservative exchange with independently fixed species and multiplicative action composition; checked headings and collision/exclusion/mass-action/spin-exchange/diagonal-ensemble keywords in PCT and BOARD (no prior exclusion or spin-exchange match); not exhaustive auxiliary or peer archive search. PCT34 was incoherent bosonic thermal cycle; this is isolated hard-core resonant exchange and explicit coherent control. No orbit calculation, beam scan, or manager gravity. Conventional context: https://integrable.org/models/symmetric-simple-exclusion-process/ and https://arxiv.org/abs/2011.01257 (diagonal ensemble); no claim of literature novelty.

Physical hypothesis: local resonant exchange of a quantum of internal excitation between fixed distinguishable species A and B might make a multiplicatively composed observable and universal equilibrium. Take N fixed two-manifold sites, equal independently calibrated energy gap epsilon=hbar omega, occupancy n_i=0,1, degeneracies g_i0,g_i1 independently specified positive integers. Counts of A and B sites fixed separately and total excitation Q=sum n_i conserved by exchange A*+B <-> A+B*. Bare internal energy epsilon Q and total excitation action hbar Q conserved. Same gap is a model restriction, not an arithmetic input; no prescribed prime/log rates. Model 1: stochastic microreversible collision. For an occupied i and empty j, assume equal symmetric rate per allowed microscopic final channel k_ij/(g_i0 g_j1+g_i1 g_j0) with k_ij=k_ji positive, units inverse time. This is a conditional collision model; it assumes equal channel strengths and does not derive incoherence or collision frequency from an isolated microscopic Hamiltonian. Then w(i->j)=k_ij g_i0 g_j1/(g_i0 g_j1+g_i1 g_j0), w reverse interchanges numerator. Therefore w/w_rev=r_j/r_i where r_i=g_i1/g_i0, and stationary pi(n)=prod_i r_i^n_i / Z_Q at fixed Q. Direct combinatorial counting gives the same law for uniformly sampled microstates. Path forward/reverse rate ratios telescope to pi(final)/pi(initial), independent of path, and closed cycles give one. This is a multiplicative probability weight and log odds, **not** a multiplication law for the physical action or a dynamically generated logarithmic energy. Connected graph with all positive edge rates makes the fixed-Q exclusion process irreducible (successive occupied/empty swaps along a spanning tree); disconnected components conserve extra charges. For uniform A/B ratios and sizes N_A,N_B, P(X=x)=C(N_A,x) C(N_B,Q-x) r_A^x r_B^(Q-x)/Z_Q. In particular d<E[X]>/d log(r_A/r_B)=Var(X)>0 whenever multiple X allowed: balanced occupations can only be a special degeneracy/capacity condition, not a universal physical threshold. Additive internal energy epsilon Q is unchanged across all profiles, so energy alone fails to determine even the equilibrium share. Log odds generated by multiplicity not the action. Relative entropy to pi decreases under reversible Markov mixing; no thermodynamic entropy-production claim for the coherent isolated system.

Model 2: remove stochastic assumption, g0=g1=1, use time-independent hard-core Hamiltonian H=epsilon Q + hbar sum_edges J_ij(sigma_i^+ sigma_j^-+h.c.), J units inverse time, no baths. Both total Q and full H conserved. For dimensionless time use unit J; free part is constant within Q. Evaluate exact finite spectral-projector time averages (including degeneracies), not a finite-time fit. The two initial number configurations have identical Q and identical mean interaction energy zero, not necessarily identical energy distributions. The kinetic model with matched graph has unique stationary law, whereas unitary dynamics need not mix to it. Measured full spin-ring time-average A share 0.6 versus 0.4 for N=10,Q=4 initialized all in A versus B, while stochastic model tends to 0.5. This is independently explainable by finite-ring phase degeneracy, not a new arithmetic mechanism.

Exact coherent prediction: on an even N nearest-neighbor uniform spin ring with Q fixed and physical boundary exchange phase phi, Jordan-Wigner maps to free fermions with boundary twist theta=pi(Q-1)+phi (mod 2pi), where exchange signs depend on Q parity. Momentum k_m=(2pi m+theta)/N, e_m=2J cos k_m. For initial localized occupation product, one-body expectation propagates via |U_ij|^2. Infinite Cesaro mean P_r equals 1/N for generic theta (all eigenvalues distinct), 1/N+(delta_{r,0}-delta_{r,N/2})/N at antiperiodic theta=pi, and 1/N+(delta_{r,0}+delta_{r,N/2})/N-2/N^2 at periodic theta=0. Derivation: sum pairs of momenta with equal cos k; paired k,-k contribute exp(2ikr), geometric sum vanishes except r=0 or N/2, with sign exp(i theta) at r=N/2. In periodic case remove the two self-paired k=0,pi already counted. For Q<=N/2 initialized entirely in one half A, summing P over that half gives A share 1/2+1/N at antiperiodic twist and 1/2 otherwise. This value is an observable finite-size memory; the baseline half comes from equal spatial halves, the excess vanishes as N grows and can be removed or switched by physical flux. For a generic nonzero perturbation to twist, near-degenerate beating time grows inversely with splitting; infinite-time and zero-perturbation limits need not commute. No physical universal critical half has been discovered.

Executed local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 (initial 26 kinetic + 4 coherent configurations, then complete rerun including 56 Fourier-ring and 24 independent full spin-space parity/flux checks). Kinetic N=10 Q=4 dimension 210, five A and five B. Max detailed-balance, stationary and column-sum discrepancy 2.553513e-15; connected graphs single zero and final TV to predicted pi <=2.676e-9 at T=20/gap; disconnected 5 invariant sectors and initial extreme shares remain 1 or 0. Equal degeneracy stationary A share .5, r_A:r_B=1:2 gives .385786802, 1:4 .279236277, 4:1 .720763723. For 1:4, ring gap .146205806, generic distance^-2 .538856492, randomized connected graph .243588324, same stationary share. Random integer degeneracy controls (seeds39-41) .465763845/.412480537/.448915722, imposed power-law degeneracies i and i² give .334414000/.221704547. Power-law controls are deliberately prescribed and not discoveries. Coherent same equal-degeneracy graph: ring means [.6,.4], TV from uniform [.33878714,.33878714]; power graph [.5,.5], TV [.18311656,.18311656]; random graph [.51101416,.49514426], TV [.10181636,.06079081]; disconnected [1,0]. Max sampled norm and interaction-energy error 1.854073e-14. Fourier checks N=6,8,10,12,16,24,48; Q=2,3; phi=0,.013,.71,pi. Full direct spin matrices N=6,8,10,12; Q=2,3; phi=0,.013,pi. Confirmed predicted half share within 4.22e-15 in full-spin checks (tolerance 1e-9), including zero flux even Q values .666666667,.625,.6,.583333333 respectively and odd Q exactly .5 within roundoff; pi flux interchanges these, .013 flux gives .5 for both at infinite time. Tests use eigenvalue grouping tolerance 1e-10 (1e-9 for first 4 graph controls) and finite sizes, not proof of generic numerical thermalization. Analytic Fourier result supplies exact ideal-ring scope.

Physical discriminator: calibrate equal transition gaps and channel multiplicities independently (spectroscopy); isolate fixed populations and total excitation, measure A share and graph-dependent relaxation after varied initial excitation placement. In incoherent limit test predicted weighted hypergeometric law rather than fitted rates. In coherent spin array with independently measured exchange J and boundary flux, compare even/odd excitation preparations and flux reversal, record time-resolved local excitation populations, energy and charge. Half-ring excess should scale 1/N only at antiperiodic effective twist; monitor disorder, finite dephasing and observation time separately. Actual collision kinetics and controlled synthetic flux require empirical validation; equal-strength channels, fixed sites, equal gaps, ideal hard-core nearest-neighbor coherent ring, small exact models and no material-specific derivation are limits. No arithmetic energies or zeta amplitudes input or found.

Reproduction: local executed code below; no CI or independent audit claimed.

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

N=10; Q=4; A=5
states=np.array([np.array([(m>>j)&1 for j in range(N)],dtype=int) for m in range(1<<N) if m.bit_count()==Q]); lookup={tuple(s):i for i,s in enumerate(states)}
X=states[:,:A].sum(1); D=len(states)

def edges(kind,seed):
    rng=np.random.default_rng(seed)
    ring=[(i,(i+1)%N,1.) for i in range(N)]
    if kind=='ring':return ring
    if kind=='power':return [(i,j,1/(min(j-i,N-j+i)**2)) for i in range(N) for j in range(i+1,N)]
    if kind=='random':return [(i,j,float(rng.uniform(.2,2))) for i,j,_ in ring]+[(i,j,float(rng.uniform(.2,2))) for i in range(N) for j in range(i+2,N) if (i,j)!=(0,N-1) and rng.random()<.2]
    if kind=='split':return [(i,i+1,1.) for i in range(N-1) if i!=A-1]
    raise ValueError(kind)

def calc(g0,g1,kind,seed=38):
    g0=np.array(g0,float);g1=np.array(g1,float); odds=g1/g0
    pi=np.exp(states@np.log(odds));pi/=sum(pi)
    rr=[];cc=[];vv=[];out=np.zeros(D)
    for k,s in enumerate(states):
        for i,j,w in edges(kind,seed):
            if s[i]==s[j]:continue
            if not s[i]:i,j=j,i
            rate=w*g0[i]*g1[j]/(g0[i]*g1[j]+g1[i]*g0[j]); t=s.copy();t[i]=0;t[j]=1
            rr.append(lookup[tuple(t)]);cc.append(k);vv.append(rate);out[k]+=rate
    rr+=list(range(D));cc+=list(range(D));vv+=list(-out)
    L=coo_matrix((vv,(rr,cc)),shape=(D,D)).tocsr()
    P=L.toarray()*pi[None,:]; err=max(np.max(abs(P-P.T)),np.max(abs(L@pi)),np.max(abs(np.asarray(L.sum(0)))))
    assert err<2e-14
    root=np.sqrt(pi);H=L.toarray()*root[None,:]/root[:,None]; eig=eigh(H,eigvals_only=True);assert eig[-1]<1e-10
    zeros=sum(abs(eig)<1e-10);gap=-eig[-zeros-1]
    p0=np.zeros((D,2));p0[np.argmax(X),0]=1;p0[np.argmin(X),1]=1
    T=20/gap; final=expm_multiply(L*T,p0)
    tv=.5*np.sum(abs(final-pi[:,None]),axis=0);means=X@final/Q
    if kind!='split': assert zeros==1 and max(tv)<1e-6
    else: assert zeros==5 and abs(means[0]-1)<1e-10 and abs(means[1])<1e-10
    assert np.max(abs(final.sum(0)-1))<2e-10
    print(kind,seed,g0.astype(int).tolist(),g1.astype(int).tolist(),X@pi/Q,gap,zeros,tv,means,err)
    return X@pi/Q,err

rows=[]
for a,b in [(1,1),(1,2),(1,4),(4,1)]:
    for kind in ['ring','power','random','split']:
        rows.append(calc([1]*N,[a]*A+[b]*(N-A),kind))
for seed in [39,40,41]:
    rng=np.random.default_rng(seed);g0=rng.integers(1,4,N);g1=rng.integers(1,5,N)
    for kind in ['ring','random']:rows.append(calc(g0,g1,kind,seed))
for p in [1,2]:
    for kind in ['ring','random']:rows.append(calc([1]*N,np.arange(1,N+1)**p,kind))
print('KINETIC',len(rows),'maximum_error',max(r[1] for r in rows))
for kind in ['ring','power','random','split']:
    H=np.zeros((D,D))
    for k,s in enumerate(states):
        for i,j,w in edges(kind,38):
            if s[i]==s[j]:continue
            t=s.copy();t[i],t[j]=s[j],s[i];H[lookup[tuple(t)],k]+=w
    assert np.max(abs(H-H.T))<1e-15
    e,V=eigh(H);i0=np.argmax(X);i1=np.argmin(X);p0=np.eye(D)[:,[i0,i1]]
    groups=np.split(np.arange(D),np.flatnonzero(np.diff(e)>1e-9)+1)
    pbar=np.zeros((D,2))
    for ids in groups:pbar+=abs(V[:,ids]@(V[:,ids].T@p0))**2
    assert np.max(abs(pbar.sum(0)-1))<1e-10
    c=V.T@p0;errs=[];shares=[]
    for t in np.linspace(0,30,61):
        psi=V@(np.exp(-1j*e*t)[:,None]*c);probs=abs(psi)**2
        errs.append(max(np.max(abs(probs.sum(0)-1)),np.max(abs(np.sum(psi.conj()*(H@psi),axis=0)))))
        shares.append(X@probs/Q)
    assert max(errs)<1e-10
    tv=.5*np.sum(abs(pbar-1/D),axis=0)
    print('COHERENT',kind,'meanA',X@pbar/Q,'TV',tv,'maxerr',max(errs),'minA',np.min(shares,axis=0),'maxA',np.max(shares,axis=0))
for n in [6,8,10,12,16,24,48]:
    for q in [2,3]:
        for phi in [0.,.013,.71,np.pi]:
            theta=np.pi*((q-1)%2)+phi
            k=(2*np.pi*np.arange(n)+theta)/n
            e=2*np.cos(k);v=np.exp(1j*np.arange(n)[:,None]*k)/np.sqrt(n)
            groups=np.split(np.argsort(e),np.flatnonzero(np.diff(np.sort(e))>1e-10)+1)
            P=sum(abs(v[:,ids]@v[:,ids].conj().T)**2 for ids in groups)
            assert max(abs(P.sum(0)-1))<1e-12
            r=(np.arange(n)[:,None]-np.arange(n))%n
            if abs(np.sin(theta))>1e-10:expected=np.full((n,n),1/n)
            elif np.cos(theta)<0:expected=1/n+((r==0).astype(float)-(r==n//2))/n
            else:expected=1/n+((r==0).astype(float)+(r==n//2))/n-2/n**2
            err=np.max(abs(P-expected));assert err<1e-12
            share=np.sum(P[:n//2,:q])/q
            target=.5+(1/n if abs(np.sin(theta))<1e-10 and np.cos(theta)<0 else 0)
            assert abs(share-target)<1e-12
            print('RING PARITY',n,q,phi,'share',share,'expected',target,'error',err)
for n in [6,8,10,12]:
    for q in [2,3]:
        S=np.array([[(m>>j)&1 for j in range(n)] for m in range(1<<n) if m.bit_count()==q]); ids={tuple(s):i for i,s in enumerate(S)};dim=len(S)
        x=S[:,:n//2].sum(1);init=np.argmax(x)
        for phi in [0.,.013,np.pi]:
            H=np.zeros((dim,dim),complex)
            for i,s in enumerate(S):
                for a in range(n):
                    b=(a+1)%n
                    if s[a]==s[b]:continue
                    t=s.copy();t[a],t[b]=s[b],s[a];z=np.exp(1j*phi*(s[a]-s[b])) if a==n-1 else 1.
                    H[ids[tuple(t)],i]+=z
            assert np.max(abs(H-H.conj().T))<1e-15
            e,V=eigh(H);groups=np.split(np.arange(dim),np.flatnonzero(np.diff(e)>1e-10)+1)
            prob=sum(abs(V[:,g]@V[init,g].conj())**2 for g in groups)
            theta=np.pi*((q-1)%2)+phi;target=.5+(1/n if abs(np.sin(theta))<1e-10 and np.cos(theta)<0 else 0)
            err=abs(x@prob/q-target);assert err<1e-9
            print('FULL SPIN',n,q,phi,'share',x@prob/q,'err',err)
~~~

Code equivalent to executed script with unused imports omitted and first print formatting simplified. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped kinetic detailed balance, exact ideal spin-ring Cesaro kernel and locally executed certificate. Manager handoff M38/PCT38: multiplicative equilibrium weights arise from microstate counts, not physical action; coherent transport has an exact flux/parity-sensitive finite-size memory that disappears as 1/N and is not universal criticality. Retire this architecture as sufficient arithmetic action selector, not all exchange physics. P1/G1 OPEN. RESUME HERE: seek an actual independently measured dimensionless action ratio composed by local collisions (rather than probability ratios), e.g. momentum/energy transfer via autonomous elastic scattering with a closed energy budget, if not already assigned; avoid another exclusion equilibrium sweep. No fundamental discovery or decisive falsification of broad RH-as-physics, no user notification warranted. No independent audit or CI yet; prior evidence and schedules preserved.


## PCT39 — 2026-12-03 — physical collision geometry and autonomous logarithmic clock at dissipative collapse

Preflight: AGENTS 8db0201d, state 9ae17501, log f75c47f2, protocol ca67d897, continuity 61459cfd; manager M39 BOARD 65c0c9fb, PCT38 5b015a34. Latest Cathedral orchestrator summary 0a0b8a7b reports FAIL on 99be482, run 47070632953, numerous Cathedral gates; not a PCT certificate. The explicit physics-only specialist assignment supersedes diversion into unrelated Cathedral repair; flag existing failure for manager, do not change gates/workflows. Checked relevant PCT and BOARD headings and mass-weighted/Coxeter/hard-point/elastic-collision keywords plus SCATTERING and PRIME_GEOMETRY records. Other auxiliary archives not exhaustively searched. PCT38 multiplicative microstate weights are not actions; M39 explicitly assigns local elastic action ratios. Arithmetic-spectrum collision timing and manager internal-oscillator capture are distinct; no travel-time spectrum or nonlinear internal oscillator here. Conventional reference for elastic wedge mapping: https://arxiv.org/abs/physics/0402048 ; known equal-mass collapse threshold: https://doi.org/10.1103/PhysRevE.54.623; no novelty claim. 

Physical hypothesis: repeated local mechanical scattering might generate a logarithmic physical clock or a protected scale without input of arithmetic amplitudes. Three ordered hard point masses on a line, force-free except instantaneous pair impulses. Positive m1,m2,m3; coefficient of restitution e in (0,1], separately specified. For elastic case e=1, momentum and kinetic energy conserved. Let w_i=sqrt(m_i)v_i; normals n1=(-1/sqrt(m1),1/sqrt(m2),0)/norm, n2=(0,-1/sqrt(m2),1/sqrt(m3))/norm. Both perpendicular to COM direction. For gap approaching, w'=w-(1+e)n_i(n_i·w). COM momentum invariant; kinetic loss per impact exactly (1-e²)(n_i·w)²/2. No physical action multiplication assumed: action would need an independently defined time or frequency scale, energy alone is not action. Any fixed elastic collision word is a product of orthogonal reflections, exactly isometric in mass metric. Alternating two reflections rotates the COM-relative plane by 2theta up to orientation, with cos(theta)=c=sqrt(mu12 mu23)/m2=sqrt(m1*m3/((m1+m2)(m2+m3))), muij reduced mass. This excludes exponential velocity-norm amplification by a prescribed collision word, not chaos of the full state-dependent event map. 

For incoming v1>v2>v3 and generic positive gaps, unfold the two-dimensional wedge using mass-weighted positions; a straight ray from infinity to infinity sweeps angular interval pi, crossing equally spaced boundary rays theta apart (excluding simultaneous corner impacts and boundary tangencies). Thus actual collision count is floor or ceil(pi/theta). At theta=pi/k, the count is exactly k and the final relative velocity map is the longest dihedral word: -I for even k, bisector reflection taking incoming to outgoing cone for odd k. For symmetric outer masses m1=m3=M and central m2=b M, b=sec(pi/k)-1 gives this condition. Odd k output exchanges outer velocities, even k reflects each about COM velocity. k=5 gives b=sqrt(5)-2=phi^(-3), but every integer k>=3 is available by continuous externally chosen mass ratios. No prime restriction: composites 4,6,8 equally exact. Golden value is conditional, not selected dynamically. 

Distinct physical test: introduce local loss, no imposed arithmetic times. Adjacent collisions alternate (a just-hit pair separates with speed e times incoming; without forces only the other pair can next collide). Define u_j=-n_(impact j)·w_before>0, a dimensionless ratio u_(j+1)/u_j and elapsed flight dt_j between impacts j and j+1. The actual gap in mass-weighted coordinate opened during dt_(j-1) at speed e u_(j-1), then closes at u_(j+1). Impulse law and free propagation therefore give exact recurrences
u_(j+1)=(1+e)c u_j-e u_(j-1),
dt_j/dt_(j-1)=e u_(j-1)/u_(j+1).
Let A=(1+e)c, roots r±=(A±sqrt(A²-4e))/2. Critical restitution e_c=(1-sqrt(1-c²))/(1+sqrt(1-c²)) (other root reciprocal, outside e<1). At e>e_c roots are complex: a real nonzero solution is a sinusoid times positive decaying radius; it cannot stay strictly positive for all j, so the alternating sequence terminates. For 0<e<=e_c and u2>r_- u1>0 the sequence stays positive. For distinct roots this follows from u_j=B_+ r_+^(j-1)+B_- r_-^(j-1), B_+>0 and u1>0. At double root it is (u1+(j-1)B)r^(j-1), B=u2/r-u1>0. Flight product is dt_j=dt1*e^(j-1)u1*u2/(u_j*u_(j+1)). The measurable total time AFTER first impact to collapse is exactly
T=dt1*u2/(u2-r_-*u1).
For distinct roots, subtract r_-^(j-1)/u_j - r_-^j/u_(j+1) = (u2-r_-u1)*e^(j-1)/(u_j*u_(j+1)); summation telescopes and the final ratio tends to zero. Same identity works at double root by recurrence and final ratio tends to zero as 1/j. No fit. At equality u2=r_-u1 the pure small-root solution gives nonshrinking intervals, so existence of a collapse threshold is not automatic collapse for all initial states. For positive roots and u2<r_-u1, the dominant coefficient is negative and positivity eventually fails (double root also); termination. Below threshold generic collapse yields dt_(j+1)/dt_j -> q=e/r_+²=r_-/r_+ <1 and u_(j+1)/u_j -> r_+, and remaining time T-t_j decays geometrically. Thus log remaining physical time becomes asymptotically linear in event count, with spacing -log q that changes continuously with mass and restitution. At criticality intervals shrink as j^-2, remaining time ~j^-1, despite exponentially decaying normal-speed scale. The actual dynamical threshold therefore changes the clock from geometric to algebraic; energy and time exponents are not interchangeable. The threshold is determined by mass geometry and material loss, not an independently generated universal number. No zeta modes, arithmetic energies or prime-weighted inputs.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/pct39.py, complete rerun exit 0: 700 commensurate elastic trials, 800 generic/random mass trials, 300 power-law mass trials, eight independent random 1000-reflection word controls, 24 inelastic configurations plus three critical refinements and one initial-state null. Counts k=3,4,5,6,7,8,11 exactly across 100 randomized incoming preparations each; maximum velocity map error 6.09e-14, momentum/energy error <=7.11e-15 in chosen units. b=.3 yields 83/17 count 4/5; b=.7 yields 92/8 count 3/4; [1,2,4] yields 17/83 count 2/3. Power-law masses i^(.5),i,i² yield 17/83,34/66,58/42 count 2/3. Random words (not necessarily physically allowed) metric isometry error <=5.32e-13 after 1000 factors. Six restitution thresholds: [1,1,1] .0717967697245; [1,.2,1] .288020100629; [1,4,1] .0102051443364; [1,2,4] .0627460668062; [1,.5,3] .208712152522; [1,.73,2.18] .140917915236. At .8 e_c all lasted 1000 impacts, time and interval ratios match prediction to 1e-40 in 70-decimal arithmetic; ratios range .3854506822 to .4801682773. At e_c 1000-impact partial times converge with algebraic tail; measured last ratio .9979982–.9980004. Equal mass critical partial-time relative tails at 20,100,1000 impacts .0189003885,.00368360717,.000366257602. At 1.0001 e_c all terminate in 318–422 impacts; at 1.05 e_c in 15–19. Equal mass .8 e_c with u2=.01 (instead of 1) stops after 2 impacts. Max energy-plus-loss budget discrepancy <3e-70 in selected arbitrary units; this is numerical precision of ideal impulse law, not experimental accuracy. Initial gaps and velocities independently randomized for elastic tests; inelastic initial state and relative restitution values are deliberately selected to probe analytic boundary, not independent derivation of material parameters. No actual experiment, finite contact duration, restitution dependence on velocity, or many-body thermodynamic limit. Inelastic collapse is an ideal hard-point singularity, not literal infinite impacts in real hardware; finite compliant collisions can regularize it. 

Physical discriminator: three air-track masses or independently calibrated restitution contacts; measure velocities and successive impact times, vary central mass and restitution separately, test predicted count or collapse crossover, and check energy transfer to internal heat. For real finite-duration collision stop testing asymptotic law when flight time comparable to contact duration. Measure log-time spacings rather than assume a logarithmic input. Both elastic and inelastic observations explained by conventional mechanics. No physical action law has been obtained; no substantial new fundamental discovery or broad falsification. 

Reproduction (same executed logic; prints summarized):
~~~python
import numpy as np
import mpmath as mp
mp.mp.dps=70
rng=np.random.default_rng(39)

def normals(m):
    a=np.array([-1/np.sqrt(m[0]),1/np.sqrt(m[1]),0]); b=np.array([0,-1/np.sqrt(m[1]),1/np.sqrt(m[2])])
    return np.array([a/np.linalg.norm(a),b/np.linalg.norm(b)])

def elastic(m,v,g):
    m=np.asarray(m);v=v.copy();g=g.copy();E=.5*np.dot(m,v*v);P=m@v;n=0;err=0
    while n<1000:
        dv=np.diff(v);t=np.full(2,np.inf);i0=dv<-1e-12;t[i0]=g[i0]/(-dv[i0]);i=np.argmin(t)
        if not np.isfinite(t[i]):break
        g+=t[i]*dv;g[i]=0.;mu=m[i]*m[i+1]/(m[i]+m[i+1]);J=2*mu*(v[i]-v[i+1]);v[i]-=J/m[i];v[i+1]+=J/m[i+1];n+=1
        err=max(err,abs(.5*np.dot(m,v*v)-E),abs(m@v-P))
    assert n<1000 and min(np.diff(v))>=-1e-12 and err<1e-10
    return n,v,err

for k in [3,4,5,6,7,8,11]:
    b=1/np.cos(np.pi/k)-1;m=np.array([1.,b,1.]);counts=[];err=0;maperr=0
    for j in range(100):
        v=np.sort(rng.normal(size=3))[::-1];g=rng.uniform(.1,3,2);n,w,e=elastic(m,v,g);counts.append(n);err=max(err,e)
        target=v[::-1] if k%2 else 2*(m@v)/sum(m)-v
        maperr=max(maperr,np.max(abs(w-target)))
    assert set(counts)=={k} and maperr<1e-10
    print('commensurate',k,b,min(counts),max(counts),maperr,err)
for m in [np.array([1.,.3,1.]),np.array([1.,.7,1.]),np.array([1.,2.,4.])]+[np.exp(rng.uniform(-2,2,3)) for _ in range(5)]:
    ns=normals(m);theta=np.arccos(-ns[0]@ns[1]);counts=[];maxerr=0
    for j in range(100):
        v=np.sort(rng.normal(size=3))[::-1];g=rng.uniform(.1,3,2);n,w,e=elastic(m,v,g);counts.append(n);maxerr=max(maxerr,e)
    assert set(counts)<=set([int(np.floor(np.pi/theta)),int(np.ceil(np.pi/theta))])
    W=np.eye(3);err=0
    for i in rng.integers(0,2,1000):
        R=np.eye(3)-2*np.outer(ns[i],ns[i]);W=R@W;err=max(err,np.linalg.norm(W.T@W-np.eye(3),ord=2))
    assert err<1e-10
    print('generic',m,np.pi/theta,np.unique(counts,return_counts=True),maxerr,err)

def inelastic(m,e,limit,u2=mp.mpf('1')):
    m=list(map(mp.mpf,m));e=mp.mpf(e);mu=[m[i]*m[i+1]/(m[i]+m[i+1]) for i in range(2)];c=mp.sqrt(mu[0]*mu[1])/m[1]
    d=[-1/mp.sqrt(mu[0]),((1+e)*c-u2)/mp.sqrt(mu[1])];g=[mp.mpf(0),mp.mpf(1)]
    def energy(d):
        v=[mp.mpf(0),d[0],d[0]+d[1]];p=sum(a*b for a,b in zip(m,v))/sum(m)
        return sum(a*(b-p)**2 for a,b in zip(m,v))/2
    E=energy(d);loss=mp.mpf(0);err=mp.mpf(0);ts=[];us=[]
    for n in range(limit):
        times=[g[i]/(-d[i]) if d[i]<0 else mp.inf for i in range(2)];i=min(range(2),key=lambda i:times[i]);dt=times[i]
        if not mp.isfinite(dt):break
        assert i==n%2 and dt>=0
        g=[g[j]+dt*d[j] for j in range(2)];g[i]=mp.mpf(0)
        u=-d[i]*mp.sqrt(mu[i]);J=-(1+e)*mu[i]*d[i];d[i]=-e*d[i];d[1-i]-=J/m[1]
        loss+=(1-e*e)*u*u/2;err=max(err,abs(energy(d)+loss-E));ts.append(dt);us.append(u)
    assert err<mp.mpf('1e-60')*max(1,E)
    A=(1+e)*c;disc=A*A-4*e;ec=(1-mp.sqrt(1-c*c))/(1+mp.sqrt(1-c*c));t=sum(ts);T=None;ratio=None
    if disc>=-mp.mpf('1e-65'):
        rm=(A-mp.sqrt(max(0,disc)))/2;rp=(A+mp.sqrt(max(0,disc)))/2
        if u2>rm:
            dt1=mp.sqrt(mu[1])/u2;T=dt1*u2/(u2-rm)
            assert len(ts)==limit and t<=T*(1+mp.mpf('1e-60'))
            ratio=e/(rp*rp)
    elif e>ec:assert len(ts)<limit
    rec=max([abs(us[i+1]-A*us[i]+e*us[i-1]) for i in range(1,len(us)-1)] or [0]);assert rec<mp.mpf('1e-60')
    return ec,len(ts),t,T,ratio,(ts[-1]/ts[-2] if len(ts)>2 else mp.nan),err

for m in [[1,1,1],[1,mp.mpf('.2'),1],[1,4,1],[1,2,4],[1,mp.mpf('.5'),3],[1,mp.mpf('.73'),mp.mpf('2.18')]]:
    m=list(map(mp.mpf,m));c=mp.sqrt((m[0]*m[1]/(m[0]+m[1]))*(m[1]*m[2]/(m[1]+m[2])))/m[1];ec=(1-mp.sqrt(1-c*c))/(1+mp.sqrt(1-c*c))
    for mult in ['.8','1','1.0001','1.05']:
        e=ec*mp.mpf(mult);x=inelastic(m,e,1000);_,n,t,T,r,rmeas,err=x
        if T is not None and mult=='.8':assert abs(r-rmeas)<mp.mpf('1e-40') and abs(t/T-1)<mp.mpf('1e-40')
        if mult=='1':assert T is not None and abs(t/T-1)<mp.mpf('.005')
        print('inelastic',list(map(float,m)),mult,float(ec),n,float(t),float(T) if T is not None else None,float(r) if r is not None else None,float(rmeas),float(err))
for n in [20,100,1000]:
    ec=7-4*mp.sqrt(3);x=inelastic([1,1,1],ec,n);print('critical refinement',n,float(1-x[2]/x[3]))
x=inelastic([1,1,1],(7-4*mp.sqrt(3))*mp.mpf('.8'),1000,u2=mp.mpf('.01'));assert x[1]<1000 and x[3] is None;print('noncollapsing seed',x[1])
for p in [.5,1,2]:
    m=np.arange(1,4,dtype=float)**p;n=[];err=0
    for j in range(100):
        v=np.sort(rng.normal(size=3))[::-1];g=rng.uniform(.1,3,2);k,w,e=elastic(m,v,g);n.append(k);err=max(err,e)
    theta=np.arccos(-normals(m)[0]@normals(m)[1]);assert set(n)<=set([int(np.floor(np.pi/theta)),int(np.ceil(np.pi/theta))]);print('power',p,np.pi/theta,np.unique(n,return_counts=True),err)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped hard-point impulse recurrences, time-to-collapse formula, and local certificate; no CI or independent audit. Manager handoff M39/PCT39: collision dynamics can create geometric physical timing without arithmetic input, and switches to algebraic remaining time precisely at a material-dependent loss threshold. Elastic fixed collision words are isometries, with all integer dihedral counts attainable including composites; golden mass ratio conditional only. No universal scale/threshold, independently derived action ratio, or prime spectrum. RETIRED / SUPERSEDED as sufficient arithmetic selector; do not repeat hard-point mass or restitution sweeps. P1/G1 OPEN. RESUME HERE: manager to select a genuinely distinct architecture, e.g. finite compliant recoil coupled to a propagating wave with an independently measurable adiabatic action, only if not duplicating existing mediator or rotor lanes; otherwise audit this formula including equality case. No user notification warranted. Preserve prior records and schedules.


## PCT40 — 2026-12-03 — reciprocal finite-compliance contact and dark internal-mode excitation

Preflight: AGENTS 8db0201d, state 9ae17501, log f75c47f2, protocol ca67d897, continuity 61459cfd, BOARD M40 d1ba6f15, PCT39 6963981f, SCATTERING 9a87e999. Relevant records searched for finite-compliance, soft-sphere, Hertzian, contact/Fourier and forced-oscillator overlap; no duplicate of this specific contact model recovered, other auxiliary archives not exhausted. M40 explicitly assigns finite compliant contact with independent internal modes, not hard-point, piston, or propagating mediator. Prior PCT39 audited by manager. General collision-vibration excitation is established physics, e.g. Benson et al. 1962 https://doi.org/10.1063/1.1733294 ; no literature novelty claimed.

Hypothesis: autonomous conservative finite contact and internal-mode backreaction might select a protected energy scale or composition rule. Choose a local two-body overlap x (positive during contact), reduced mass mu, internal displacement q with modal mass m and independently measured frequency omega. Hamiltonian H=mu*x_dot^2/2 + m*(q_dot^2+omega^2*q^2)/2 + V, V=K*x_+^p*exp(g*q)/p, p>1. K has units energy/length^p, g inverse length; exponential models positive stiffness sensitive to internal deformation, not derived from microscopic elasticity. x force is always repulsive during contact, interaction vanishes at separation; translation invariance conserves center-of-mass momentum. Equations mu*x_ddot=-K*x_+^(p-1)*exp(g*q), m*q_ddot=-m*omega^2*q-g*V. No forcing, imposed collision timing, arithmetic inputs, or dissipation; apparent restitution loss goes into internal mode. Initial x=q=q_dot=0, x_dot=v>0, E=mu*v^2/2. End at first separating zero of x. Exact total energy conservation implies e_eff=sqrt(1-E_int/E) with e_eff=-x_dot_out/v.

At g=0, turning overlap A=(pE/K)^(1/p), duration T0=2A/v integral_0^1 (1-y^p)^(-1/2)dy. Therefore T0 proportional to v^(2/p-1), and normalized potential V0(t)/E is a universal function of t/T0 only for a fixed p. At weak coupling use variation of constants for oscillator: E_int=g^2/(2m)*|integral_0^T0 V0(t)exp(i omega t)dt|^2 + higher orders. Action J=E_int/omega for omega>0, units energy*time. The exact integral uses the actual coupled V and actual separation time instead of V0,T0, with same prefactor, because internal oscillator equation is linear in q when the full trajectory is supplied. Thus no independent action multiplication follows. Independent frequency is physically calibrated; r=omega*T0/pi is a diagnostic not chosen from arithmetic. For p=2 with contact frequency Omega=sqrt(K/mu), V0=E sin^2(Omega*t), T0=pi/Omega. Its Fourier magnitude is (4E/Omega)*|sin(pi*r/2)/(r*(r^2-4))| (removable at r=0,2, values pi E/(2 Omega), pi E/(4 Omega)). Exact leading-order dark points at r=4,6,8,..., not r=2. At harmonic contact, analytic pre-separation ODE can be continued through the transverse separating zero for local dependence on g; symmetry g->-g,q->-q makes x and exit time even, internal outgoing (q,q_dot) odd. Hence when first-order excitation vanishes, outgoing amplitude is O(g^3), energy O(g^6), vs generically O(g^2). This is an upper order bound; nonzero cubic coefficient is numerically supported at tested notches, not proved universally. The dark points are perturbative, not exact at nonzero coupling. This differs from PCT39 instantaneous collision clock.

Executed local Python SciPy/NumPy certificate (OPENBLAS_NUM_THREADS=1 python /tmp/pct40.py, exit 0). Dimensionless mu=m=1. Five power-law exponents 1.5,2,2.5,3,4, elastic baselines, two additional speed scalings each, 20 coupled off-notch runs, 16 coupling/refinement notch runs, 12 seeded random material controls with their own uncoupled references. Total 75 ODE integrations (15 initial shape/velocity controls, 20 off-notch, 16 notch, 24 random paired). Weak-coupling off-notch relative error max 8.30305713e-5 at g=.01. Max relative energy drift among coupled runs 3.76350728e-10 (checked 401 sampled points per orbit, not rigorous interval bound). First sign-changing Fourier zeros in r: p=1.5 [3.3873638,5.44466768,7.4655549]; p=2 [4,6,8]; p=2.5 [4.7424782,6.55118992,8.52513555]; p=3 [5.76625173,6.93950697,9.03154692]; p=4 [10.64971288,11.79462634,14.02411622]. For p=4 these are first detected sign changes on .1 to 16 grid, not certified first zeros (tangencies or narrow double crossings could be missed). Durations at unit K,v: 2.84748252,3.14159265,3.21806546,3.21019565,3.11816950. Speed-scaled duration and normalized Fourier amplitude agree with exact law under stated tolerances. At r=4, g=.4,.2,.1,.05, E_int=2.38355041e-7,3.78675810e-9,5.94136141e-11,9.29298273e-13; successive halving exponents 5.976005,5.994026,5.998508. At r=6 final exponent 6.000611, at r=8 6.000028; off-notch r=2.7 final exponent 1.995729. Nonlinear reciprocal response therefore fills the linear notch but much more weakly than generic frequencies. No failed assertions. Independent random parameters selected before testing except r used as scan coordinate; notch frequencies deliberately chosen to test analytic prediction, not autonomous selection. No prime preference, independent logarithmic spectrum, universal threshold, or RH law.

Physical test: use soft impact with calibrated contact force law and a mechanically coupled internal resonator; measure contact duration and post-impact modal energy, compare against independently measured unexcited contact profile Fourier transform; vary stiffness modulation g and omega independently. Prediction: sixth-power excitation suppression at harmonic-contact linear dark points, quadratic off-notch, shifts with contact force exponent. Finite bandwidth, losses, thermal initial excitation, parameter identification, anharmonic internal mode and multidimensional contacts can fill notches; no empirical validation. The selected exponential constitutive law is an idealized positive stiffness ansatz; no evidence actual materials realize it or that exponent survives arbitrary material coupling. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact energy identity, harmonic weak-coupling cancellation/order bound and executed model-specific numerical certificate. No substantial fundamental discovery; conventional collision-induced vibration explains mechanism. No CI or independent audit yet.

Reproduction (same executed logic):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng=np.random.default_rng(40)

def orbit(p,k,v,g,w,rtol=2e-11):
    def rhs(t,z):
        x,u,q,h=z; X=max(x,0); a=np.exp(g*q); V=k*X**p*a/p
        return [u,-k*X**(p-1)*a,h,-w*w*q-g*V]
    def out(t,z):return z[0]
    out.direction=-1;out.terminal=True
    E=v*v/2; A=(p*E/k)**(1/p); T=2*A/v*quad(lambda y:1/np.sqrt(1-y**p),0,1,epsabs=1e-12)[0]
    s=solve_ivp(rhs,(0,3*T),[0,v,0,0],events=out,rtol=rtol,atol=rtol*1e-3,max_step=min(T/100,0.3/max(w,1)),dense_output=True,method='DOP853')
    assert len(s.t_events[0])==1
    t=s.t_events[0][0];x,u,q,h=s.y_events[0][0];assert u<0
    x0,u0,q0,h0=s.sol(np.linspace(0,t,401));H=(u0*u0+h0*h0+w*w*q0*q0)/2+k*np.maximum(x0,0)**p*np.exp(g*q0)/p
    err=np.max(abs(H/E-1));assert err<2e-8,(p,k,v,g,w,err)
    return t,(h*h+w*w*q*q)/2,err,s.sol

def shape(p,k,v):
    t,_,err,sol=orbit(p,k,v,0,0)
    def F(r):
        w=r*np.pi/t
        return 2*quad(lambda z:k*max(sol(z)[0],0)**p/p*np.cos(w*(z-t/2)),0,t/2,epsabs=2e-12,limit=200)[0]
    return t,F

mx=0;errors=[]
for p in [1.5,2,2.5,3,4]:
    t,F=shape(p,1,1);grid=np.linspace(.1,16,320);roots=[]
    for a,b in zip(grid[:-1],grid[1:]):
        if F(a)*F(b)<0:roots.append(brentq(F,a,b,xtol=1e-10))
    print('shape',p,t,np.round(roots[:5],8))
    for r in [0.7,2.7,5.1,8.3]:
        w=r*np.pi/t;T,J,er,_=orbit(p,1,1,.01,w);mx=max(mx,er);pred=.5*.01**2*F(r)**2;errors.append(abs(J-pred)/max(pred,1e-30))
    for v in [.4,2.2]:
        tv,Fv=shape(p,1,v);assert abs(tv/t/v**(2/p-1)-1)<1e-8
        for r in [.7,2.7,5.1]:assert abs(Fv(r)/(v*v*tv)-F(r)/t)<2e-8
print('off-notch relative max',max(errors))
for r in [2.7,4,6,8]:
    vals=[]
    for g in [.4,.2,.1,.05]:
        t,j,er,_=orbit(2,1,1,g,r,rtol=2e-13);mx=max(mx,er);vals.append(j)
    print('notch',r,vals,'orders',np.log2(np.array(vals[:-1])/vals[1:]))
    if r!=2.7:assert 5.8<np.log2(vals[-2]/vals[-1])<6.2
    else:assert 1.9<np.log2(vals[-2]/vals[-1])<2.1
for _ in range(12):
    p=rng.uniform(1.5,4);k=np.exp(rng.uniform(-1,1));v=np.exp(rng.uniform(-.8,.8));t,F=shape(p,k,v);r=rng.uniform(.3,8);g=.004;w=r*np.pi/t
    T,j,er,_=orbit(p,k,v,g,w);mx=max(mx,er);pred=.5*g*g*F(r)**2
    assert abs(j-pred)/(g*g*(v*v*t)**2)<1e-4
print('max energy rel',mx)
~~~

Manager handoff M40/PCT40: physically autonomous contact induces a material-dependent Fourier filter, and reciprocal feedback turns the harmonic linear dark points into sixth-order energy suppression rather than exact protected zeros. Finite compliance does not provide universal arithmetic selection in this model. P1/G1 OPEN. Retire further isolated collision sweeps; RESUME HERE: manager to allocate distinct architecture with measurable phase/action composition, or independently audit the perturbative order and material dependence. No user notification warranted. Preserve all prior evidence and schedules.


## PCT41 — 2026-12-03 — reciprocal two-contact echo, cubic energy residual, and independent phase controls

Preflight: AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD latest M41 and PCT40 (blob dbe673420cae3a7c7f0499257e37d6a5b569da7a) read. PCT40 manager analytic audit accepts sixth-order upper bound for single-impact dark points, not universal nonzero coefficient. M41 explicitly assigns two temporally separated contact excitations of the same internal mode, independently prepared incident states, phase scrambling and single-hit references; do not duplicate mediator, optical piston, or vortex work. PCT32 fixed passive interferometer and PCT40 single-contact work are distinct. Checked PCT headings and manager assignment; auxiliary archives and older literature not exhaustively searched; no claim of literature novelty. Latest Cathedral CI summary observed PASS for e4faac3, run 47092699485, unrelated to this result. No protected workflow or Cathedral gate modified.

Physical hypothesis: two local conservative collisions with a shared internal oscillator may compose measured actions multiplicatively or autonomously protect a critical threshold. Use PCT40's positive compliant contact energy V=K*x_+^p exp(g*q)/p, reduced mass mu, modal mass m, internal angular frequency omega, with force -dV/dx and oscillator force -g V. x is relative overlap of the current incident projectile; the projectiles do not contact simultaneously and are prepared with chosen incident speeds. Between contacts q follows its free harmonic dynamics. Independently calibrated K,p,g,omega and incident speed set the scales, no prime or zeta input. For a conservative isolated collision, incident and outgoing relative kinetic energy and oscillator energy satisfy E_in+J_in*omega=E_out+J_out*omega, where J=E_mode/omega has action units. COM is a decoupled conserved degree of freedom for each two-body contact; this is a sequence of independently prepared two-body experiments, not a self-contained three-body apparatus with a mobile target. An actual fixed target or independently calibrated effective masses would be needed for implementation.

Let z=q+i*q_dot/omega; E_mode=m*omega^2*|z|^2/2. During a contact of duration T the exact map is
z_out=exp(-i*omega*T)*(z_in - i*g/(m*omega)*integral_0^T exp(i*omega*t)*V(t) dt).
The integral uses the actual trajectory; its dependence on incident oscillator phase cannot be discarded at finite coupling. Thus the elementary observable is a complex amplitude sum, not multiplication of real actions. For independently selected first and second incident speeds v1,v2, at weak g and initially resting oscillator the two single-contact amplitudes are O(g). The second encounter with incoming z=O(g) differs from the uncoupled contact by O(g^2) for smooth transverse collisions; the leading amplitude is the rotated incoming amplitude plus the second single-hit excitation. With A,B the two independent single-hit energies, the phase-dependent two-hit energy is A+B+2*sqrt(A*B)*cos(phase)+o(g^2). For analytic harmonic contact the error is O(g^4) by odd parity in g. Uniform phase gives mean A+B to leading order, extrema (sqrt(A)±sqrt(B))^2; not a multiplicative physical action. Equal incident speeds give mean approximately 2A and peak 4A, not a universal equilibrium share. Discrete phase grid only samples the extrema.

Exact time reversal: suppose first collision starts at oscillator rest, v>0 and exits at speed v_r>0 and z_1. If z_1!=0, freely wait tau=(2 arg(z_1) mod 2pi)/omega, or add whole periods, to reach conjugate(z_1). Prepare an identical second incident contact at speed v_r. Then its initial full relative state is precisely the velocity reversal of the first separating state. Uniqueness of the autonomous time-reversal invariant ODE yields first trajectory retraced: second oscillator exits at rest and outgoing speed v. This is exact independent of coupling strength and p in regimes with unique separating trajectory. Phase and speed are conditioned on measured first output: not spontaneous selection, not a universal zero for arbitrary incident preparations. The nonanalytic onset for 1<p<2 requires care with local uniqueness at x=0; the transverse nonzero contact velocity gives a monotone local coordinate near entry/exit and smooth dynamics in the interior. All tested impacts transverse.

New weak-coupling consequence for p=2, identical incident speeds rather than adjusted v_r: let E=mu*v^2/2, A=E_mode after first hit, v_r determined by E_r=E-A. Set exactly the same free phase tau as above, but prepare second speed v, independent of first measured loss. In harmonic contact the uncoupled duration pi*sqrt(mu/K) is independent of incident energy, and the leading forced outgoing complex amplitude is g*C*E with fixed (material-frequency-dependent) complex C. At fixed incoming z_1 conjugate, the outgoing amplitude derivative with respect to second incident energy is g*C+O(g^3): free rotation is energy independent at g=0, corrections to contact and time are O(g^2) for incoming z=O(g). This follows from analytic pre-separation contact flow and transverse exit for p=2, plus g,z sign parity. Starting at the exact echo reference E_r and changing only second incident energy by A gives amplitude g*C*A+O(g^5), since A=O(g^2). If C!=0 then A=(m*omega^2/2)*g^2*|C|^2*E^2+O(g^4), so residual mode energy
E_res = A^3/E^2 * (1+O(g^2)).
In dimensional notation the asymptotic small parameter is g times a fixed characteristic length (numerics below nondimensional); equivalently E_res/A asymptotic to (A/E)^2, not a generally multiplicative action law. This is a sixth-order weak-coupling energy suppression for a phase-tuned two-hit echo, distinct from PCT40's single-hit Fourier notch. Nonharmonic contact duration and leading amplitude both depend on v, so the coefficient need not be unity. Timing perturbation, other modes, or damping may dominate the tiny residual. A delay chosen to minimize the residual rather than reverse the velocity is a different experiment; no global optimum asserted.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/pct41.py, exit 0 after adding unequal-speed controls, 606 contact integrations in final run: 22 paired configurations (20 with 16 phase samples, 2 with 32; each additionally first hit, exact echo, equal-speed echo), six independent unequal-speed preparations with two single-hit references and 24 phase controls each. Five power-law exponents 1.5,2,2.5,3,4; eight seeded random p,K,omega,v combinations; five harmonic coupling strengths and paired refinements. Units mu=m=1. Maximum sampled relative energy error for the 22 pair configurations 2.30227596431e-9; all unequal-speed energy checks also below 3e-9. Worst exact echo E_res/A=1.36007665731e-21; recovered speed relative error 3.06683567430e-11. This is numerical cancellation in idealized time-reversal dynamics, not laboratory precision. Harmonic g=.16,.08,.04,.02,.01 gives residual energies 3.64435927188e-7,5.71608489263e-9,8.93979320686e-11,1.39717030117e-12,2.18320647903e-14; coefficient E_res*E^2/A^3 =1.01227656,1.00306846,1.00076706,1.00019176,1.00004794. Five p at g=.04 give coefficients 1.23813663,1.00076706,.94581302,.93421712,.92956852. Across all paired phase controls mean/A ranged 1.98214721–1.99992958; high phase samples near 4. Refined mean discrepancy <=6.95e-13 and coefficient discrepancy <=1.35e-9 for selected p=2,2.7. Six independently drawn unequal-speed controls: worst relative deviation of phase-grid mean from A+B 9.4471156684e-5; all sampled energies within predicted leading extrema plus tolerance .005*(A+B). No failed assertions in final run. The phase ensembles are deterministic uniform quadrature, not empirical random trials; randomness only selects material and input conditions. No numerical optimization of echo timing performed.

Physical discriminator: calibrate independent force law and resonator, measure first collision outgoing relative velocity and oscillator phase, then fire identical contact after free phase reversal. Compare speed matched to first output, equal original incident speed, and phase-scrambled and unequal-speed controls. Independently measure energy of projectiles and oscillator, not fit a zero. For harmonic contact test dimensionless residual ratio (E_res/A)/(A/E)^2 approaching unity versus nonharmonic controls and timing perturbations. Exact echo requires ideal reversible single-mode dynamics and matched preparation, not generic uncoordinated collisions; other degrees of freedom, damping, moving target, finite phase jitter, thermal noise, contact hysteresis may destroy it. No laboratory data, arithmetic spectrum, critical-line behavior or universal threshold established. No claim of fundamental discovery or decisive falsification of general RH-as-physics. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact echo, weak-coupling prediction and executed certificate; independent audit and CI of this specific result pending.

Reproduction (executed code, same logic):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(412041)
def hit(v,z,g,p,k,w,rtol=2e-12):
    q,h=z.real,z.imag*w
    def rhs(t,y):
        x,u,q,h=y; a=max(x,0); c=k*np.exp(g*q)
        return (u,-c*a**(p-1),h,-w*w*q-g*c*a**p/p)
    def end(t,y):return y[0]
    end.direction=-1;end.terminal=True
    E0=(v*v+h*h+w*w*q*q)/2
    s=solve_ivp(rhs,(0,100),[0,v,q,h],events=end,method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.08/max(1,w),dense_output=True)
    assert len(s.t_events[0])==1 and s.y[1,-1]<0
    T=s.t[-1];x,u,q,h=s.sol(np.linspace(0,T,301));E=(u*u+h*h+w*w*q*q)/2+k*np.maximum(x,0)**p*np.exp(g*q)/p
    err=np.max(abs(E-E0))/E0
    assert err<3e-9,(p,g,err)
    return -u[-1],q[-1]+1j*h[-1]/w,T,err

def energy(z,w):return .5*w*w*abs(z)**2

def pair(p,k,w,v,g,rtol=2e-12,N=16):
    vr,z,T,err=hit(v,0j,g,p,k,w,rtol)
    E1=energy(z,w);assert E1>1e-12
    tau=(2*np.angle(z)%(2*np.pi))/w
    zz=z*np.exp(-1j*w*tau)
    assert abs(zz-z.conjugate())<1e-12
    ve,ze,_,er=hit(vr,zz,g,p,k,w,rtol)
    vi,zi,_,ei=hit(v,zz,g,p,k,w,rtol)
    out=[hit(v,z*np.exp(-2j*np.pi*j/N),g,p,k,w,rtol) for j in range(N)]
    E=np.array([energy(a[1],w) for a in out]);ee=energy(ze,w);same=energy(zi,w)
    assert abs(ve-v)/v<1e-8 and ee/E1<1e-12
    return dict(E1=E1,echo=ee/E1,echo_v=abs(ve-v)/v,same=same,ratio=same/E1,coeff=same*(v*v/2)**2/E1**3,mean=E.mean()/E1,lo=E.min()/E1,hi=E.max()/E1,err=max(err,er,ei,max(a[3] for a in out)),tau=tau)
rows=[]
for p in [1.5,2,2.5,3,4]:
    a=pair(p,1,1.3,1,.04);rows.append(a);print('power',p,a)
    assert abs(a['mean']-2)<.02 and a['hi']>3.8
for g in [.16,.08,.04,.02,.01]:
    a=pair(2,1,1.3,1,g,rtol=3e-13);rows.append(a);print('scale',g,a)
    if g<=.02:assert abs(a['coeff']-1)<.005
for _ in range(8):
    p=rng.uniform(1.6,3.8);k=np.exp(rng.uniform(-.5,.5));v=np.exp(rng.uniform(-.3,.3));w=rng.uniform(.6,1.6)
    a=pair(p,k,w,v,.025);rows.append(a);print('random',p,k,w,v,a)
    assert abs(a['mean']-2)<.03
for p in [2,2.7]:
    a=pair(p,1,1.3,1,.04,rtol=2e-13,N=32);b=pair(p,1,1.3,1,.04,rtol=2e-12,N=16);rows.extend([a,b]);print('refine',p,abs(a['mean']-b['mean']),abs(a['coeff']-b['coeff']))
    assert abs(a['mean']-b['mean'])<2e-7 and abs(a['coeff']-b['coeff'])<.002
print('summary',len(rows), 'energy',max(a['err'] for a in rows),'echo',max(a['echo'] for a in rows),'speed',max(a['echo_v'] for a in rows),'random_mean_range',min(a['mean'] for a in rows),max(a['mean'] for a in rows))
for j in range(6):
    p=rng.uniform(1.6,3.8);k=np.exp(rng.uniform(-.5,.5));w=rng.uniform(.6,1.6);v1,v2=np.exp(rng.uniform(-.4,.4,2));g=.02
    _,z1,_,_=hit(v1,0j,g,p,k,w);_,z2,_,_=hit(v2,0j,g,p,k,w)
    A,B=energy(z1,w),energy(z2,w);es=np.array([energy(hit(v2,z1*np.exp(-2j*np.pi*i/24),g,p,k,w)[1],w) for i in range(24)])
    lo,hi=(np.sqrt(A)-np.sqrt(B))**2,(np.sqrt(A)+np.sqrt(B))**2
    err=abs(es.mean()/(A+B)-1);assert err<.005
    assert es.min()>=lo-.005*(A+B) and es.max()<=hi+.005*(A+B)
    print('unequal',p,k,w,v1,v2,'mean_error',err,'minmax normalized',es.min()/(A+B),es.max()/(A+B),'pred bounds',lo/(A+B),hi/(A+B))
~~~

Manager handoff M41/PCT41: conservative reciprocal contact admits a perfect deliberately prepared two-hit echo; equal original impact energy gives cubic-in-first-loss residual for harmonic contact, while independent phase and energy controls recover additive energies at weak coupling. No naturally selected multiplicative action or universal threshold. No more tuned contact echo sweeps absent a distinct autonomous preparation mechanism. P1/G1 OPEN. RESUME HERE: manager allocate next architecture; suggest autonomous local multichannel energy/phase correlations with an independently evolving clock and no phase-conditioned preparation, only if nonoverlapping other lanes. No routine user notification warranted. Preserve previous records and schedules.


## PCT42 — 2026-12-03 — autonomous multimode return clock and conservative resonant depletion

Preflight: AGENTS 8db0201d, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, latest BOARD P-M42 and PCT41 (blob 6d689134) read; manager accepts PCT41 and assigns autonomous conservative multimode local contact assembly, no conditioned second hit or propagating mediator. Reviewed all PCT headings and prior contact passages; no duplicate returning trapped projectile found. Other auxiliary archives, older conversations and literature not exhaustively searched. Latest separate Cathedral CI PASS bc3fa69, run 47101470767, not a certificate for PCT42. No Cathedral gate/workflow changes.

Hypothesis: a conservative local contact assembly with its own return clock can prepare coherent phases across impacts without timing conditioned on the previous oscillator state. Can the resulting energy transfer or phase preparation select a universal physical threshold? Consider a harmonically confined projectile x with velocity u, two independently calibrated internal oscillator coordinates q_j, frequencies w_j and couplings g_j=eps*b_j. Masses normalized to one; physical units obtained with reference length L and reference time t0, g_phys=g/L, frequency_phys=w/t0, energy unit m L²/t0². Hamiltonian
H=(u²+Omega²*x² + sum(h_j²+w_j²*q_j²))/2 + V, V=k*x_+²*exp(g dot q)/2.
Local compliant contact couples x to each internal coordinate, no imposed timing, feedback, gain or loss. Initial x=0,u=1,q=h=0, H=E0=1/2. Equations u_dot=-Omega²*x-k*x_+*exp(g dot q), h_dot_j=-w_j²*q_j-g_j*V. Energy exactly conserved by reciprocal force. Coercive positive H bounds all coordinates and velocities. The potential is C¹, piecewise smooth, force locally Lipschitz, hence unique flow. Transverse returns for the tested trajectories. On the negative x branch, free projectile return duration pi/Omega exactly independent of energy; internal modes evolve freely. At eps=0 contact duration d=pi/K, K=sqrt(Omega²+k), total T0=d+pi/Omega. Uncoupled contact shape V0=E*k/K²*sin²(Kt) where E is incoming projectile energy. The clock comes from the equations rather than from a prescribed impact schedule.

At each positive entry, let z_j=q_j+i*h_j/w_j, T_c actual contact duration. Exact map to next positive entry:
z'_j=exp(-i*w_j*(T_c+pi/Omega))*(z_j-i*g_j/w_j*integral_0^T_c exp(i*w_j*t)*V(t)dt).
Projectile energy at entry is E=E0-sum(w_j²|z_j|²/2). At fixed N as eps->0 with initially resting internal modes, the leading impulse is the same each cycle; T_c=d+O(eps²) and E=E0+O(eps²). Thus E_j(N)/E_j(1) tends to sin²(N*w_j*T0/2)/sin²(w_j*T0/2) for nonresonant w_j with nonzero single-contact Fourier coefficient; at w_j*T0=2pi*m integer m it tends to N². Not prime-specific: all commensurate harmonics with nonzero Fourier coefficient qualify. Externally randomized independent phases after each free return give mean N in this weak-coupling limit, not an autonomous control system. It preserves energy at the reset but changes the Hamiltonian trajectory by external intervention. This distinction is essential.

Stronger physical prediction, including depletion: choose resonant w_j*T0=2pi*m_j and set I_j=integral_0^d (k/K²)*sin²(Kt)*cos(w_j*(t-d/2))dt (real by reflection symmetry). Define y_j=w_j*z_j/sqrt(2E0), unit energy normalization, and complex vector a_j=-i*b_j*I_j*exp(i*w_j*d/2)*sqrt(E0/2). The normalized kick per cycle to first order in eps is eps*a*(1-||y||²). There is also a first-order timing term -i*w_j*y_j*(T_c-d). For incoming y on the real line spanned by a, the unperturbed q_j(t) is antisymmetric about d/2, since a_j is -i times a real coefficient times exp(i*w_j*d/2). The first-order contact duration correction is proportional to integral_0^d sin²(Kt)*sum(b_j*q_j(t))dt and vanishes by symmetry. Derivation: solve the forced variational x equation, x1(d)=-k*v/K²*integral_0^d sin²(Kt)*(b dot q(t))dt; exit shift x1(d)/v. Therefore the first-order resonant return vector field preserves the line y=a*r/||a||. For slow impact count s=eps*N the leading ODE is dr/ds=||a||*(1-r²), r(0)=0. Hence total internal energy fraction tends to tanh²(||a||*s). This is a controlled small-eps, fixed finite slow-count limit, not an exact formula for arbitrary coupling or infinite N. On any finite slow-count interval the limiting projectile velocity remains bounded away from zero. Smooth positive-contact flow and transverse return give uniform first-order expansion with O(eps²) remainder in a compact neighborhood; the first-order map vector field is locally Lipschitz, so discrete Euler convergence gives O(eps) upper bound at fixed slow count. The numerical error happens to decrease faster; no universal second-order rate claimed. Relative modal energy shares on the limiting line are b_j² I_j²/sum b_l² I_l², not universal. No need to phase-match a second projectile: the returning first projectile prepares the phase through an independently commensurate clock, but commensurability itself is material tuning, not a self-selected arithmetic spectrum. No convergence for arbitrary initial phases asserted. Exact conservative bounded Hamiltonian flow preserves phase volume; a lower-dimensional phase-locked state cannot attract a positive-measure open basin asymptotically (use volume preservation on bounded energy region or recurrence for almost all points); long transient energy transfer is not dissipative attraction. Special initial resting internal modes are explicitly prepared.

Executed local NumPy/SciPy Python /tmp/pct42.py and /tmp/pct42_slow.py, both exit 0. Omega=1,k=3, T0=3pi/2, w_ref=2pi/T0=4/3; m=(1,2) is explicitly chosen resonant reference not an independently emerging frequency. g=(eps,.8eps). At eps=.0005, 64 successive contacts, measured gains [4095.70404618,4095.70404618], normalized to N² .99992775 in both, cumulative exit-clock deviation 6.1368e-7, total transferred fraction .000108371686. Refinement rtol 2e-12: gain 4095.70414096, energy fraction .000108371688, maximum absolute energy ledger error 3.4552e-10. Generic power-law controls exponents .7 and 1.4 with independent scales, fixed detuned and golden ratio controls, plus six seeded random frequency pairs: maximum absolute normalized gain deviation from independent geometric-sum formula .069642 (near-resonant random draw); other controls <.000051. Random draw w2/w_ref=1.99681172 generated gain 3564.842, versus other off-resonant random modes <21; ordinary near-resonance, no integer-prime selection. Golden-ratio pair gains .522972,2.097586. 24 external phase-scrambling trajectories at same resonant frequencies had mean gain [67.59235,49.01468], median [66.93035,31.71153], versus weak-coupling ensemble expectation 64; finite ensemble fluctuations, not a precise statistical test. Zero coupling exact zero transfer. At eps=.005,.02,.05 over 256 contacts peak transferred fractions .155166475,.866719477,.997410482; at .05 peak index 249, subsequent partial return. Peak transfer close to unity is not equilibrium or evidence of a special half threshold. Maximum timing deviations .000246,.006197,1.06213 respectively; the last case extends beyond fixed moderate slow count and substantial depletion makes phase error accumulate. Max measured absolute energy error among explicitly printed base rows 5.6694e-8; all trajectories, including scramble, asserted <2e-7. No failed assertions.

Slow-count prediction computed independently from quadrature: I=[.54803170,.43842536], ||a||=.3253296386425573. Choose N=ceil(1.5/(eps*||a||)), eps=.05,.02,.01,.005 gives N=93,231,462,923. Observed final transferred fractions .823416465889,.820277349362,.820279213370,.819749433824; predicted .823432199369,.820279855529,.820279855529,.819749617195. Max absolute profile errors over every sampled contact 1.57335e-5,2.50617e-6,6.42159e-7,1.83371e-7. Maximum clock deviations .012477,.004924,.002462,.001228, and maximum sampled energy errors 1.9304e-9,4.4074e-9,1.0629e-8,1.8643e-8 respectively. 44 runs / 4845 contact integrations (11 weak native frequency configurations plus 24 scramble, 1 zero, 3 strong, 1 refinement, 4 slow-count; 37*64+3*256+93+231+462+923=4845). Energy ledger evaluated at accepted solver points (not interval certificate). No empirical experiment.

Physical discriminator: release a trapped projectile at calibrated speed into a compliant target with two internal modes, measure free return time, individual internal energies, clock jitter and projectile energy on each impact. Use independently calibrated contact force law and natural frequencies before observing transfer. Compare near-resonant, off-resonant and independently prepared initial phases; test tanh² envelope and modal shares versus predicted Fourier integrals while varying contact coupling at matched slow count. Real material damping, finite trap range, additional target modes, thermal noise and variable projectile mass may alter the envelope. This is an ideal finite-dimensional mechanical model, with deliberately chosen commensurate reference and resting initial target. Known resonance and energy-depletion physics suffice; no claim of literature novelty, universal threshold, independently generated prime/log spectrum or RH-critical behavior. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped leading-order return map and envelope; independent audit and CI pending.

Reproduction (same executed code, compact logging):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
rng=np.random.default_rng(420142)
O=1.;k=3.;T0=np.pi/O+np.pi/np.sqrt(O*O+k);wr=2*np.pi/T0
def run(w,g,N=64,randomize=False,rtol=2e-10,seed=0):
    w=np.array(w,float);g=np.array(g,float);rg=np.random.default_rng(seed)
    v=1.;z=np.zeros(2,complex);t=0.;E0=.5;rows=[];err=0.;ph=[];imp=[]
    for n in range(N):
        def f(t,y):
            x,u=y[:2];q=y[2:4];h=y[4:];a=max(x,0);K=k*np.exp(g@q);V=.5*K*a*a
            return np.r_[u,-O*O*x-K*a,h,-w*w*q-g*V]
        def end(t,y):return y[0]
        end.direction=-1;end.terminal=True
        s=solve_ivp(f,(0,20),np.r_[0,v,z.real,w*z.imag],events=end,method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.16/max(1,max(w)))
        assert len(s.t_events[0])==1 and s.y[1,-1]<0
        x,u=s.y[:2];q=s.y[2:4];h=s.y[4:];En=.5*(u*u+O*O*x*x+np.sum(h*h+(w[:,None]*q)**2,axis=0))+.5*k*np.maximum(x,0)**2*np.exp(g@q)
        err=max(err,np.max(abs(En-E0)))
        d=s.t[-1];v=-u[-1];zz=q[:,-1]+1j*h[:,-1]/w
        imp.append(np.exp(1j*w*(t+d))*zz-np.exp(1j*w*t)*z)
        t+=d;ph.append(t-(n+1)*T0+np.pi/O)
        z=zz*np.exp(-1j*w*np.pi/O);t+=np.pi/O
        if randomize:z*=np.exp(2j*np.pi*rg.random(2))
        rows.append(.5*w*w*abs(z)**2)
    assert err<2e-7,(w,g,err)
    a=np.array(rows);b=np.array(imp);den=np.sum(abs(b),axis=0)
    coherence=np.divide(abs(b.sum(axis=0)),den,out=np.zeros(2),where=den>0)
    return a,err,max(abs(np.array(ph))),coherence
def summarize(label,w,g,N=64,**kw):
    a,e,j,c=run(w,[g,.8*g],N,**kw)
    gain=np.divide(a[-1],a[0],out=np.zeros(2),where=a[0]>0)
    print(label,'w',np.array(w)/wr,'N',N,'gain',gain,'maxfrac',2*a.sum(1).max(),'finalfrac',2*a[-1].sum(),'timing',j,'coherence',c,'energyerr',e)
    return a,e,j,c
a,e,j,c=summarize('resonant',[wr,2*wr],.0005)
for n in [8,16,32,64]:assert np.max(abs(a[n-1]/a[0]/n**2-1))<.015
for label,w in [('power .7',wr*np.array([1,2])**.7*1.13),('power 1.4',wr*np.array([1,2])**1.4*.91),('detuned',wr*np.array([1.12,1.84])),('golden',wr*np.array([1.17,1.17*(1+np.sqrt(5))/2]))]:
    b,_,_,_=summarize(label,w,.0005)
    alpha=2*np.pi*np.array(w)/wr;n=np.arange(1,65)[:,None];pred=(np.sin(n*alpha/2)/np.sin(alpha/2))**2
    er=np.max(abs(b/b[0]-pred));print('geometric absolute error',er);assert er<.05
for i in range(6):
    w=wr*rng.uniform(.7,2.8,2);b,_,_,_=summarize('random '+str(i),w,.0005)
    alpha=2*np.pi*w/wr;n=np.arange(1,65)[:,None];pred=(np.sin(n*alpha/2)/np.sin(alpha/2))**2
    er=np.max(abs(b/b[0]-pred));print('geometric absolute error',er);assert er<.15
rr=[]
for i in range(24):
    b,_,_,_=run([wr,2*wr],[.0005,.0004],64,randomize=True,seed=i);rr.append(b[-1]/b[0])
print('scrambled final gain mean',np.mean(rr,axis=0),'median',np.median(rr,axis=0));assert np.max(np.mean(rr,axis=0))<200
z,*_=summarize('zero coupling',[wr,2*wr],0);assert np.max(z)==0
for g in [.005,.02,.05]:
    b,_,_,_=summarize('backreaction',[wr,2*wr],g,256)
    print('backreaction peak index',np.argmax(b.sum(1))+1,'peak vs final',b.sum(1).max()/b[-1].sum())
b,_,_,_=summarize('refinement',[wr,2*wr],.0005,rtol=2e-12);assert np.max(abs(a-b))<1e-9
w=wr*np.array([1,2]);b=np.array([1,.8]);K=np.sqrt(O*O+k);d=np.pi/K
I=np.array([quad(lambda t:k/K**2*np.sin(K*t)**2*np.cos(ww*(t-d/2)),0,d,epsabs=1e-12)[0] for ww in w]);C=.5*np.linalg.norm(b*I)
print('C',C,'I',I)
for g in [.05,.02,.01,.005]:
    N=int(np.ceil(1.5/(C*g)));a,e,j,c=run(w,g*b,N,rtol=2e-11);pred=np.tanh(C*g*np.arange(1,N+1))**2
    er=max(abs(2*a.sum(1)-pred));print(g,N,2*a[-1].sum(),pred[-1],er,j,e);assert er<.015
~~~

Manager handoff M42/PCT42: autonomous conservative return clock yields N² coherent weak transfer and independently calculated tanh² slow-count depletion at calibrated resonance; phase scrambling yields ordinary additive mean, generic detuning produces predicted bounded geometric sums, near-resonant random control gives high gain. No universally selected threshold or arithmetic spectrum. P1/G1 OPEN. RESUME HERE: avoid further contact parameter sweeps; independently audit first-order timing cancellation, uniform slow-count expansion and modal share. Manager may allocate a genuinely different autonomous mechanism for dynamically changing clock/geometry, preferably an independently conserved quantity not already exhausted by other lanes. No substantial new fundamental discovery or decisive broad falsification, no routine user notification warranted. Previous evidence and schedules preserved.


## PCT43 — 2026-12-03 — autonomous phase pinning with constitutive flatness and inertial bistability

Preflight: AGENTS 8db0201d, docs/RESEARCH_STATE f6d32134, RESEARCH_LOG 4124ec61, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, BOARD 2ab28b6e latest M43, PCT42 c9c19f57 read; reviewed all PCT headings and searched main PCT and BOARD for Kuramoto, washboard, Josephson, synchronization. M43 assigns bounded autonomous noncommensurate phase selection, no fluid counterflow or tuned contact; this is distinct from PG's free geometric rotor. Separate Cathedral CI PASS 1ef939e run 47114113465, not PCT certificate. Auxiliary archives and historical chats not exhaustively searched. No Cathedral files or gates altered.

Hypothesis: two continuously powered physical oscillators with independently measured incommensurate free rates can autonomously select a common clock through local reciprocal mechanical coupling, without conditioned phase preparation. Is the resulting critical exponent independent of the material torque law? Model two rotors with angles theta1,theta2, inertia I, equal viscous drag b, constant torques tau1>tau2>0 and interaction potential U(delta), delta=theta1-theta2, U'=K*g(delta), g odd periodic, max g=1. Physical units: theta dimensionless, I in kg m², b in kg m²/s, K and tau in N m. Equations I*theta1''=tau1-b*theta1'-K*g(delta), I*theta2''=tau2-b*theta2'+K*g(delta). Exact energy E=I*(w1²+w2²)/2+U, dE/dt=tau1*w1+tau2*w2-b*(w1²+w2²). Total mechanical angular momentum obeys I*d(w1+w2)/dt=tau1+tau2-b*(w1+w2); internal torque cancels, angular momentum is exchanged with motor and bath, not claimed conserved in driven subsystem. Zero drive/drag limit is conservative and not attracting. No externally timed torque or prescribed common phase. Bare rates tau_i/b measured with K=0; at a stable locked equilibrium they converge to (tau1+tau2)/(2b). Relative equation I*delta''+b*delta'=D-2K*g(delta), D=tau1-tau2. The numerical factor 2 comes from reciprocal torque and has no RH interpretation. Static lock exists for D<2K when a rising branch intersects D/(2K). Linear relative stability there follows from I*s²+b*s+2K*g'=0. Above threshold no stationary lock. Inertial coexistence can occur below threshold.

Overdamped limit I=0, dimensionless time s=2Kt/b, d=D/(2K), excess e=d-1>0. Exact mean slip frequency v=2pi/[integral_0^{2pi} 1/(e+1-g(delta)) ddelta]. Physical slip rate (2K/b)*v. If a unique torque maximum has 1-g(delta0+x)=a*x^(2m)+o(x^(2m)), a>0, rescale x=(e/a)^(1/(2m))*z in the bottleneck integral; away from max integral bounded. Dominated convergence on a small max neighborhood (uniform comparable x^(2m)) gives T~e^(1/(2m)-1)*a^(-1/(2m))*(pi/m)*csc(pi/(2m)); hence v~2m*a^(1/(2m))*sin(pi/(2m))*e^(1-1/(2m)). The square-root onset emerges for ordinary quadratic maxima without being inserted into the dynamics. Quartic and sextic maxima give 3/4 and 5/6. Exact smooth realizable periodic torque family g_m(delta)=integral_0^{sin(delta)}(1-u²)^(m-1)du / J_m, J_m=integral_0^1(1-u²)^(m-1)du. Unique positive max at pi/2, a=1/(2m*J_m), J_m=2^(2m-2)*Beta(m,m). m=1 is ordinary sine with exact v=sqrt(e*(2+e)). m=2 g=(9 sin delta+sin 3delta)/8; m=3 polynomial sin delta*(1+cos² delta/2+3cos⁴ delta/8). These are deliberately chosen constitutive power controls, not generated arithmetic indices. Each odd torque has a periodic potential. Mix g2 with fraction r of g1; any fixed r>0 gives quadratic asymptote a=r/2, and for small r crossover excess scale of order r² from equating quadratic/quartic deficits. The mixed family shows that apparent critical exponents depend on measurement window. Random harmonic controls g=(sin delta+c sin 3delta)/(1-c), c in [-.09,.10], monotone as function of sin(delta) because derivative proportional to 1+3c-12c sin²(delta)>0. All generic quadratic maxima. At fixed e, phase slips dissipate relative work: relative drag loss (b/2)*integral delta_dot² dt = pi*D for a periodic running velocity over one full slip, because potential and relative kinetic energy return. This is independent of common motor power and is measurable; not an arithmetic law.

Executed local Python NumPy/SciPy: 86 independent overdamped quadrature evaluations and 19 full two-rotor integrations (including two perturbed locked states and one refined running trajectory). Final assertions succeeded. For e=1e-8 to 1e-9, measured slopes .50000000098, .74998777658, .83321742818; prefactor relative errors at 1e-9: 2.50e-10, 1.30e-5, 2.31e-4. Eight random harmonic slopes .49998287–.50005047. r=.001 mixed slope .531351 in same window, r=.01 .503551, r=.1 .500333. Initial run failed fixed .003 tolerance at r=.01 because finite-window crossover not complete; refined excess window 1e-10 to 1e-11, not relaxed tolerance: slopes .50036023, .50003334, .50000000001 for r=.01,.1,1. Nine full integrations at d=.8, I=.15, b=1,K=.5, bare ratios phi, 2^.37, and seeded random controls, arbitrary initial phases and free-running initial velocities, all locked to within 2.3e-15 mean slip rate over final 50 time units. Same d=.8 and same hardware at I=5 or 10: initialized near the stable equilibrium, lock persisted (perturbed slip <=1.71e-7); independently initialized with high relative speed, running final-window slip .76078915 or .78535987. Thus existence of stable lock is not global dynamical selection; different initial states at identical drive give distinct late-time behavior on tested window. Not an analytical proof of a stable running limit cycle. At d=1.25,I=.15 all three torque controls slipped (.75630,.63664,.60753), estimates over finite window rather than exact asymptotic averages. Maximum absolute energy budget discrepancy 1.411e-10, momentum ledger 3.56e-15, physical units normalized to b=1,2K=1. Refined running trajectory agreed at displayed precision. No zeta or prime inputs. Golden bare ratio no privileged locking.

Experiment proposal: two constant-torque motors with magnetic coupling or programmable passive torsional potential, calibrated torque curve from quasistatic angular scan, independently measured drag and inertia; sweep torque mismatch, measure mean relative revolution frequency and heat/power in relative coordinate. Test ordinary versus flattened max and perturb it by small sinusoidal component; the crossover scales as r². For low damping compare prepared slow and fast starts at identical control settings; record finite observation window and thermal noise. Finite inertia, torque ripple, higher modes, temperature and inability to resolve tiny excess limit applicability of asymptotic overdamped exponents. The ideal flat max is tuned and structurally unstable, not spontaneously generated. Ordinary Adler/driven pendulum physics known (background: https://elib.dlr.de/143823/1/PhysRevB.104.054517.pdf ; Strogatz Nonlinear Dynamics and Chaos, section 8.5). No assertion of novelty for synchronization or hysteresis. This run establishes a scoped constitutive counterexample to universal onset across passive reciprocal phase couplings, not broad falsification of RH-as-physics. No laboratory verification.

Executed certificate (local Python, OPENBLAS_NUM_THREADS=1; minor comment clarifications):
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import betainc, beta
from scipy.optimize import brentq
from math import pi
rng=np.random.default_rng(4307)
def deficit(x,m): return 2*betainc(m,m,np.sin(x/2)**2)
def a_m(m): return 1/(2*m*(2**(2*m-2)*beta(m,m)))
def speed(e,f):
    T=2*quad(lambda x:1/(e+f(x)),0,pi,epsabs=1e-9,epsrel=3e-11,limit=350,points=[.001,.01,.1])[0]
    return 2*pi/T
es=10.**np.arange(-2,-10,-1); errors=[]
for m in [1,2,3]:
    f=lambda x,m=m:deficit(x,m)
    v=np.array([speed(e,f) for e in es]);p=1-1/(2*m);a=a_m(m);pref=2*m*a**(1/(2*m))*np.sin(pi/(2*m))
    slope=np.log(v[-2]/v[-1])/np.log(10);err=abs(v[-1]/(pref*es[-1]**p)-1);errors.append(err)
    print('flatness',m,'a',a,'slope',slope,'pred',p,'relative prefactor error',err)
    assert abs(slope-p)<.002 and err<.003
    if m==1: assert max(abs(v/np.sqrt(es*(2+es))-1))<2e-8
for r in [0,.001,.01,.1,1]:
    f=lambda x,r=r:(1-r)*deficit(x,2)+r*deficit(x,1)
    vv=np.array([speed(e,f) for e in es]); slopes=np.log(vv[:-1]/vv[1:])/np.log(10)
    print('mix',r,'slopes',np.round(slopes,6))
    if r>=.01:
        z1,z2=[speed(e,f) for e in [1e-10,1e-11]]; refined=np.log(z1/z2)/np.log(10);print("refined slope",refined);assert abs(refined-.5)<.003
for c in rng.uniform(-.09,.10,8):
    f=lambda x,c=c:2*(np.sin(x/2)**2-c*np.sin(3*x/2)**2)/(1-c)
    v1,v2=[speed(e,f) for e in es[-2:]];p=np.log(v1/v2)/np.log(10)
    print('random harmonic',c,'slope',p);assert abs(p-.5)<.001
def U(delta,m,K):
    c=np.cos(delta)
    if m==1:return -K*c
    if m==2:return -K*(c+c**3/6)
    if m==3:return -K*(c+c**3/6+3*c**5/40)
    raise ValueError(m)
def run(m,d,r,I,initial,rtol=2e-9):
    K=.5;t2=d/(r-1);tau=np.array([t2+d,t2]); y0=np.r_[initial,[0.,0.]]
    def fun(t,y):
        th=y[:2];w=y[2:4];g=1-deficit(th[0]-th[1]-pi/2,m);F=K*g
        acc=(tau-w+np.array([-F,F]))/I
        return np.r_[w,acc,tau@w,w@w]
    def energy(y):return I/2*np.sum(y[2:4]**2,axis=0)+U(y[0]-y[1],m,K)
    sol=solve_ivp(fun,(0,250),y0,rtol=rtol,atol=rtol/20,method='DOP853',max_step=min(.1,I/2),dense_output=True)
    assert sol.success
    y=sol.sol(np.linspace(0,250,1001));E=energy(y);res=E-E[0]-(y[4]-y[5]);err=max(abs(res))
    slip=((y[0,-1]-y[1,-1])-(y[0,-201]-y[1,-201]))/50
    mom=max(abs(y[2]+y[3]-tau.sum()-(initial[2]+initial[3]-tau.sum())*np.exp(-np.linspace(0,250,1001)/I)))
    print('full',m,d,r,I,initial,'slip',slip,'energy err',err,'momentum err',mom)
    assert err<2e-5 and mom<2e-7
    return slip,err
phi=(1+np.sqrt(5))/2
out=[]
for m in [1,2,3]:
    for r in [phi,2**.37,1.4+float(rng.random())]:
        d=.8; t=d/(r-1);out.append(run(m,d,r,.15,[float(rng.uniform(-pi,pi)),0,t+d,t]))
assert max(abs(s) for s,e in out)<1e-6
d=.8;r=phi;t=d/(r-1);delta=brentq(lambda q:np.sin(q)-d,0,pi/2)
for I in [5,10]:
    v=(2*t+d)/2
    lock=run(1,d,r,I,[delta,0,v,v]);running=run(1,d,r,I,[0,0,t+d+1,t-1]);assert abs(lock[0])<1e-8 and running[0]>.3
for m in [1,2,3]:
    d=1.25;r=phi;t=d/(r-1);s,e=run(m,d,r,.15,[0,0,t+d,t]);assert s>.1
d=.8;r=phi;t=d/(r-1);v=t+d/2
for I in [5,10]:
    s,e=run(1,d,r,I,[delta+.1,0,v+.02,v-.02]);assert abs(s)<1e-6
s,e=run(1,d,r,5,[0,0,t+d+1,t-1],rtol=2e-11);assert abs(s-.7607891539008937)<1e-6
~~~

Manager handoff M43/PCT43: autonomous noncommensurate phase preparation works with continuous motor power and drag, but ordinary reciprocal dynamics yields constitutive-dependent onset exponent and inertia-dependent accessibility. Square-root generic, higher-order flatness controls give other exponents and revert with perturbation. Do not conflate slip exponent with critical-line energy or claim a discovery of standard synchronization. No arithmetic-specific observable. Independent audit requested on prefactor, power-control smoothness and finite-window vs asymptotic coexistence. P1/G1 OPEN. RESUME HERE: retire further two-rotor synchronization sweeps; ask manager to allocate a distinct locally self-generated scale constraint, e.g. a phase-slip process with dynamically evolving constitutive geometry only if nonoverlapping other lanes; do not simply add tunable harmonics or impose flatness. No substantial fundamental discovery or decisive broad falsification, no routine user notification. Previous evidence and schedules preserved.


## PCT44 — 2026-12-03 — autonomous frictional relaxation clock: finite work reservoir versus continuously powered geometry

Preflight: AGENTS 8db0201d; docs/RESEARCH_STATE f6d32134; RESEARCH_LOG 4124ec61; RESEARCH_PROTOCOL ca67d897; CONTINUITY_PROTOCOL 61459cfd; BOARD 29a1ae6c latest M44; PCT43 5c93edf3. Searched all main BOARD and PCT lines for stick-slip, dry/Coulomb friction, spring-block and rate-and-state; no matches. PCT39 instantaneous hard collisions and PCT43 phase locking are different from this local static/kinetic constraint transition. Manager M44 explicitly assigns calibrated reservoir work/loss comparison, no phase-pinning or diamond-chain repetition. Latest separate Cathedral CI PASS run 47122821113 (436028e), not a PCT certificate. Auxiliary archives/history not exhaustively searched. No Cathedral gates, schedules or protected files altered.

Hypothesis: a local dynamically activated constraint (static friction holding a slider until a threshold, then sliding) creates a relaxation clock without periodically forcing its timing. Is this clock autonomous when its mechanical drive is finite rather than continually replenished? Compare identical spring and friction interface with a velocity-controlled drive and a freely moving finite mass. No arithmetic frequencies or half threshold used. Classical spring-block baseline is known: https://doi.org/10.1029/2003JB002597 and https://doi.org/10.1103/PhysRevE.48.4779 . No novelty claimed for ordinary stick-slip.

Model: slider mass m, driver mass M, spring stiffness k, relative extension r=y-x, velocities u=x_dot, w=y_dot, static force S>f>0, sliding resistance F=sign(u)(f+c|u|^p) with c>=0,p>0. At u=0 and |kr|<S static friction balances spring, x remains fixed. At outward crossing |kr|=S, incipient sliding follows sign(r). During slip m u_dot=kr-F, M w_dot=-kr for finite unpowered driver, r_dot=w-u. For ideal powered reference w=V>0 imposed by motor. Heat Q_dot=F*u>=f|u|; work W_dot=kr*V in powered case, zero in finite case. Energy E=m*u²/2+k*r²/2+M*w²/2 (omit driver kinetic term for ideal constant speed). E+Q-W=E0 exactly, including stick intervals. Units m,M kg; k N/m; S,f N; c N/(m/s)^p; E,Q,W joules. Ground/interface can exchange momentum; no momentum conservation claimed for mechanical masses alone. Finite mechanical reservoir is unpowered, not an isolated Hamiltonian subsystem: dissipated heat is included in total ledger, no recovery of heat into directed work assumed.

Exact powered cycle for c=0: start r=S/k,u=0,w=V. Set a=(S-f)/k, omega=sqrt(k/m). Relative solution r=f/k+a cos(omega*t)+(V/omega)sin(omega*t); u=V(1-cos(omega*t))+a*omega*sin(omega*t). First return u=0 at t_s=(2*pi-2*atan(a*omega/V))/omega, r_end=(2f-S)/k in static range. Stick takes 2a/V before next threshold; period T=t_s+2a/V. Net slider distance per cycle V*T, heat and motor work both f*V*T since mechanical state repeats. Thus persistent clock is powered by mean mechanical work fV. Its period varies continuously with material and drive; generic power-law resistance also alters period. No primeness/log spectrum is selected. Golden-ratio speed variation and generic 2^.37 speed variation are just matched input controls, not preferred clocks.

Finite reservoir: E0=S²/(2k)+M V²/2 at initial threshold. From E>=0 and Q>=f times cumulative absolute slider distance, integral_0^t |u| dt <= E0/f for ALL times, all masses and any positive resistance with floor f. Hence time-averaged absolute speed <= E0/(f t) ->0 for every finite M, regardless of repeated slips, phase, or force law above the floor. No sustained positive-throughput periodic slider motion is possible without replenishment. This does not exclude oscillations of the unloaded driver or infinitely many slips of vanishing size, and does not prove finite-time arrest in arbitrary configurations. Once slider stops within static range, driver executes exact harmonic motion around fixed slider, amplitude R=sqrt(r²+(w/sqrt(k/M))²). If R<S/k it cannot trigger another slip; strict margin is a sufficient exact arrest certificate. If R>S/k next outward threshold is found by elementary harmonic evolution, with speed magnitude sqrt(k/M)*sqrt(R²-(S/k)²). Equality is a grazing case, not robust. At large finite M a finite observation window may resemble externally powered relaxation, but the infinite-time transport bound remains zero. Distinct energy budgets, not arithmetic, explain persistence. Lab discriminator: simultaneously log actuator force/velocity, slider absolute travel and heat or calibrated loss; unplug force source after preparing a freely moving low-friction carriage; measure residual spring oscillation and compare static threshold. Calibrate S,f,k,m independently; vary speed and carriage mass. The finite energy bound is testable without spectral fitting. A persistent finite-amplitude powered cycle after verified zero net input and finite initial energy would falsify the assumed loss law or ledger, not establish RH.

Executed local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. 59 trajectories (16 powered, 43 finite, includes 6 repeated refinement runs; 11 baseline parameter sets with 3 driver masses each, 9 power-law controls and 6 refinement runs). All assertions succeeded. 43/43 finite drivers reached the static-amplitude arrest condition in the event model, 1–17 slip events, no assertion of universal finite-time arrest. Baseline powered periods 7.843761–23.423611 normalized time units. Example m=k=S=1,f=.35,V=.12: T=14.3400456932, 8 cycles work=4.81825535; finite M=2,20,200 gave 1,1,3 slips and absolute travel .85470060,1.56472998,4.76496865 versus E0/f bounds 1.46971429,1.84,5.54285714. Residual energies .21525479,.09634451,.27226097; finite driver can keep vibrating without sliding. Powered alternative drag c=.08,p=.5,1,2 yields periods 13.34798444,13.55719885,13.82330494. Golden speed .12*phi and generic .12*2^.37 give 10.41751393 and 11.99265569, respectively. Max sampled absolute energy ledger error 2.501999e-12, max relative exact powered period discrepancy 1.820766e-14. Refinement from rtol 2e-10 to 2e-12 at same parameters agreed in event count and travel within 1e-7. No failed assertions. Ideal static/kinetic discontinuity and exact sticking assumed; no thermal activation, rate-and-state memory, compliance of contacts, distributed elasticity, experimentally calibrated data, or general convergence proof. No physical link between this local material threshold and RH. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped energy obstruction and exact powered cycle, local numerical receipt for finite arrests. Not a broad falsification.

Executed certificate (minor cleanup of a dead conditional and equivalent formatting):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi
rng=np.random.default_rng(4407)
def simulate(m,k,S,f,V,M=None,c=0.,p=1.,cycles=10,tol=2e-10):
    y=np.array([0.,S/k,0.,V,0.,0.])
    E0=.5*k*y[1]**2+(0 if M is None else .5*M*V**2)
    def E(y): return .5*m*y[2]**2+.5*k*y[1]**2+(0 if M is None else .5*M*y[3]**2)
    t=0.;err=0.;slips=[];periods=[];stops=[];start=t;direction=1.;arrested=False
    for j in range(cycles):
        def fun(t,y):
            x,r,u,w,Q,W=y;drag=direction*(f+c*max(0.,direction*u)**p)
            return [u,w-u,(k*r-drag)/m,0 if M is None else -k*r/M,drag*u,k*r*w if M is None else 0]
        def ev(t,y): return direction*y[2]
        ev.direction=-1;ev.terminal=True
        om=np.sqrt(k/m+(0 if M is None else k/M))
        sol=solve_ivp(fun,(0,100/om),y,events=ev,method='DOP853',rtol=tol,atol=tol/100,max_step=.12/om)
        assert sol.success and len(sol.t_events[0])==1
        z=sol.y[:,-1].copy();dt=sol.t[-1];assert dt>1e-8 and np.min(direction*sol.y[2])>-1e-7
        err=max(err,max(abs(E(a)+a[4]-a[5]-E0) for a in sol.y.T))
        slips.append((dt,abs(z[0]-y[0]),z[1]));t+=dt;z[2]=0.;y=z
        if abs(k*y[1])>S+1e-8:
            direction=np.sign(y[1]);continue
        if M is None:
            dt=(S/k-y[1])/V;y[1]=S/k
            y[5]+=.5*k*((S/k)**2-slips[-1][2]**2);direction=1.
        else:
            om2=np.sqrt(k/M);R=np.hypot(y[1],y[3]/om2)
            if R<=S/k*(1+1e-12):arrested=True;stops.append((t,R));break
            phase=np.arctan2(-y[3]/om2,y[1]);a=np.arccos(S/(k*R))
            candidates=[((-a-phase)%(2*pi),1.),((pi-a-phase)%(2*pi),-1.)]
            angle,direction=min(candidates,key=lambda a:a[0] if a[0]>1e-12 else 2*pi)
            dt=angle/om2;y[1]=direction*S/k;y[3]=direction*om2*np.sqrt(R*R-(S/k)**2)
        t+=dt;periods.append(t-start);start=t
        err=max(err,abs(E(y)+y[4]-y[5]-E0))
    assert err<2e-7*max(1.,E0,abs(y[5]))
    dist=sum(a[1] for a in slips)
    assert y[4]>=f*dist-1e-7*max(1.,y[4])
    if c==0: assert abs(y[4]-f*dist)<1e-7*max(1.,y[4])
    if M is not None: assert dist<=E0/f+1e-7
    return dict(n=len(slips),arrest=arrested,T=t,periods=periods,slips=slips,dist=dist,heat=y[4],work=y[5],E0=E0,err=err,resid=E(y),stops=stops)
if __name__=='__main__':
    phi=(1+np.sqrt(5))/2
    cfg=[(1.,1.,1.,.35,.12),(1.,1.,1.,.6,.12),(1.,1.,1.,.35,.35),(1.,1.,1.,.35,.12*phi),(1.,1.,1.,.35,.12*2**.37)]
    for j in range(6):cfg.append((rng.uniform(.7,1.5),rng.uniform(.7,1.5),rng.uniform(.8,1.4),rng.uniform(.15,.4),rng.uniform(.07,.3)))
    out=[];pred_err=[]
    for m,k,S,f,V in cfg:
        a=simulate(m,k,S,f,V,cycles=8);om=np.sqrt(k/m);d=(S-f)/k;ts=(2*pi-2*np.arctan(d*om/V))/om;T=ts+2*d/V
        e=max(abs(np.array(a['periods'])/T-1));pred_err.append(e)
        assert e<2e-8 and abs(a['heat']/a['work']-1)<2e-8
        out.append(a);print('powered',m,k,S,f,V,'period',T,'err',e,'work',a['work'])
        for M in [2*m,20*m,200*m]:
            b=simulate(m,k,S,f,V,M=M,cycles=150);out.append(b)
            print('finite',M,'n',b['n'],'arrest',b['arrest'],'dist',b['dist'],'bound',b['E0']/f,'remaining',b['resid'],'err',b['err'])
    for p in [.5,1.,2.]:
        for M in [None,20.,200.]:
            a=simulate(1,1,1,.35,.12,M=M,c=.08,p=p,cycles=150 if M else 8);out.append(a)
            print('power',p,M,a['n'],a['arrest'],a['periods'][:3],a['err'])
    for M in [None,20.,200.]:
        a=simulate(1,1,1,.35,.12,M=M,cycles=150 if M else 8,tol=2e-12)
        b=simulate(1,1,1,.35,.12,M=M,cycles=150 if M else 8)
        assert a['n']==b['n'] and abs(a['dist']-b['dist'])<1e-7;out.extend([a,b])
    print('summary',len(out),'max ledger error',max(a['err'] for a in out),'max predicted cycle error',max(pred_err),'finite arrests',sum(a['arrest'] for a in out if a['work']==0),'finite total',sum(a['work']==0 for a in out))
~~~

Manager handoff M44/PCT44: local static friction indeed creates a stick-slip clock, but persistent positive throughput requires replenished work. Finite available mechanical energy and positive loss floor give exact total travel and asymptotic mean-speed bounds; 43 finite reservoir trajectories arrest in tested configurations. This is conventional friction mechanics, not arithmetic-specific. Independent audit requested on slip root, work ledger, grazing/arrest tolerance and scope. P1/G1 OPEN. RESUME HERE: retire dry-friction parameter sweeps; investigate loss-free transport with a separately measured invariant, or dynamic recovery of stored energy without treating thermal dissipation as free fuel, only after manager checks overlap with other specialists. No substantial new fundamental discovery or decisive broad falsification; no routine user notification. Preserve previous evidence and schedules.


## PCT45 — 2026-12-03 — reversible optical energy storage and return: self-induced transparency, delay versus transient excitation

Preflight: AGENTS 8db0201d; state f6d32134; log 4124ec61; protocol ca67d897; continuity 61459cfd; BOARD M45 a088d721; PCT44 8a9503b9. M45 specifically assigns loss-free transport and separately measured invariant, no friction or bistable-wall repetition. Searched main BOARD and PCT for Maxwell–Bloch, Rabi, pulse-area, three-wave, soliton/Toda synonyms; M8/M9 already cover sine-Gordon collisions, AS Toda, PCT28 three-wave normal form. This is a different observable: actual optical fluence and local two-level population, not sine-Gordon collision delays or mode triads. Other specialists' complete history and auxiliary archives not searched; manager overlap review requested. Separate Cathedral CI FAIL run 47131723862 (ac666a3, 15:28 UTC), widespread gating failures; recorded for manager/Cathedral repair lane, no changes to protected files or Cathedral gates. User directs independent RH physics lane.

Hypothesis: a locally reversible storage mechanism might select a physical action/energy scale during transport, without continual external work or arithmetic frequencies. Use known self-induced transparency (McCall and Hahn 1969, https://doi.org/10.1103/PhysRev.183.457), not claimed novel. Test if the same transparent pulse area selects a universal fluence, peak population or delay. Independently vary optical detuning ensemble, pulse width, envelope and dephasing. No arithmetic frequencies or zeta inputs.

Model: forward real Rabi envelope O(z,t), retarded time t=t_lab-z/c, symmetric discrete detuning distribution d_j with weights w_j>=0 summing to 1. Bloch coordinates U,V,W start (0,0,-1). U_t=-d V-gamma U; V_t=d U-O W-gamma V; W_t=O V; O_z=-g sum_j w_j V_j. Mirror detunings give antisymmetric U, symmetric V,W, so real envelope is consistent. Units: O,d,gamma inverse seconds; g inverse metre-second; pulse fluence F=int O² dt in inverse seconds (physical electromagnetic fluence has a positive calibrated conversion factor). With no pure dephasing Bloch length is invariant; with gamma>=0 derivative of length squared = -2 gamma(U²+V²). The optical fluence ledger on ANY finite time window [a,b] is F_z=-2g sum w_j[W_j(b)-W_j(a)]. For initially ground-state atoms and forward-only envelope, F(z)+2g int_0^z sum w_j[W_j(b)+1] dz'=F(0). This is scaled excitation-energy ledger in the near-resonant rotating-wave model (not an exact broadband Maxwell energy theorem); dephasing directly changes transverse coherence, not W, and prevents perfect return. No radiation, reflection, population relaxation or thermal recovery included. The g=0 control is uncoupled propagation, with a notional independent test atom responding to the waveform; not a finite population taking energy from the wave.

Exact coherent traveling wave with arbitrary positive width T, s=(t-a z)/T, S=sech(s), H=tanh(s), D_j=1+(d_j T)^2:
O=2S/T,
U_j=-2d_j T S/D_j, V_j=-2 S H/D_j, W_j=-1+2S²/D_j.
Direct differentiation checks all three local equations and O_z=-g mean(V) when a=g T² mean(1/D). Hence 2pi area for every T and symmetric detuning law, optical fluence 8/T (continuous range), no remaining excitation at t=+infinity, peak ensemble excitation P=max mean[(W+1)/2]=mean(1/D). In physical units group speed 1/(1/c+a). The experimentally discriminating relation is a/(g T²)=P, independently measured by ensemble population imaging or calibrated probe and pulse time-of-flight. Even exact return and identical area do NOT select a unique energy, delay or peak population. Area is dimensionless time-integrated Rabi frequency, not a mechanical action or universal fraction. At full resonance P=1, whereas detuning can take P continuously towards 0; neither condition requires 1/2. Fourier envelope is 2pi sech(pi T omega/2), a continuous spectral scaling rather than logarithmic arithmetic modes. Exact shape stability under arbitrary perturbations or spontaneous formation is NOT established by starting from the exact input; standard inhomogeneous broadening area theorem not applied to this discrete finite model. Pulse preparation injects finite energy at boundary, not an autonomous source; returned energy is previously stored excitation, not free work.

Executed local Python NumPy/SciPy/Numba, 28 forward propagation computations (12 exact-shape cases, 14 envelope/amplitude/dephasing/g=0 controls, 2 refined runs). Rotating Bloch vectors exactly for piecewise constant midpoint O, split pure dephasing, RK4 in z. Independent random symmetric detuning ensemble seed 4512; Gaussian and generic power-law weights on 9 detuning bins; resonant single bin. Widths .65,1,phi; phi is just a tested input. All final assertions succeeded. Max relative shape discrepancy across 12 exact inputs 2.2952830e-5; refined resonant and random shape errors 1.2959564e-6 and 3.6472147e-6, both <.35 of coarse errors. Max sampled normalized energy ledger discrepancy 1.13501473e-5; max unit Bloch length squared error (gamma=0) 4.86277685e-14. Exact-case fluence ratios agree with unity within 2e-10; predicted peak population range .21144627–1; predicted retarded delay at L=1.5 .30377939–3.92705098. At T=1, resonant P=1 and delay=1.5; randomized detuning P=.32251527 and delay=.48377291, same 2pi area and F=8. At resonant T=1, equal-fluence Gaussian and signed sech controls yielded output fluence fractions .98912855 and .99722185, but relative shape errors .12972485 and 1.54677741, respectively. Thus near-total fluence alone is not a pulse-shape/area certificate. With gamma=.1,.5, prepared resonant 2pi inputs retain .90728906,.66903846 of fluence; with power-law detuning .91753203,.71910092. Weak amplitude .55 retains .28430680 resonant, .35322815 power-law. Finite time windows include long tails, especially weak inputs; these are finite-distance, finite-window transport values, not asymptotic capture or area threshold measurements. No generic stability proof. No laboratory data, continuum detuning convergence, full carrier-resolved Maxwell dynamics or independent audit. No failed numerical assertions.

Reproducible certificate (locally executed algorithm; equivalent compact transcription, Numba required for practical runtime):
~~~python
import numpy as np
from math import sin,cos,sqrt,exp,pi
from numba import njit
from scipy.integrate import trapezoid
@njit
def medium(O,dt,d,weights,gamma):
    n=len(O);vbar=np.zeros(n);pbar=np.zeros(n);end=0.;normerr=0.
    for j in range(len(d)):
        u=v=0.;w=-1.;delta=d[j];deph=exp(-gamma*dt/2)
        for i in range(1,n):
            a=(O[i]+O[i-1])/2;b=sqrt(a*a+delta*delta)
            u*=deph;v*=deph
            if b>0:
                x=a/b;z=delta/b;c=cos(b*dt);s=sin(b*dt);dot=x*u+z*w
                U=c*u-s*z*v+(1-c)*dot*x
                V=c*v+s*(z*u-x*w)
                W=c*w+s*x*v+(1-c)*dot*z
                u,v,w=U,V,W
            u*=deph;v*=deph
            vbar[i]+=weights[j]*v;pbar[i]+=weights[j]*(w+1)/2
            if gamma==0:normerr=max(normerr,abs(u*u+v*v+w*w-1))
        end+=weights[j]*(w+1)
    return vbar,pbar,end,normerr
def run(T,d,weights,g=1.,gamma=0.,kind='sech',amp=1.,dt=.0125,dz=.01,L=1.5):
    t=np.linspace(-15*max(1,T),15*max(1,T)+g*L*T*T,round((30*max(1,T)+g*L*T*T)/dt)+1);dt=t[1]-t[0]
    O=2/T/np.cosh(t/T);F0=trapezoid(O*O,t)
    if kind=='gauss':
        O=np.exp(-t*t/(2*T*T));O*=sqrt(F0/trapezoid(O*O,t))
    if kind=='signed':
        O=O*np.cos(2.3*t/T);O*=sqrt(F0/trapezoid(O*O,t))
    O*=amp;F0=trapezoid(O*O,t)
    nstep=round(L/dz);dz=L/nstep;ledger=0.;err=norm=0.
    def rhs(O):
        v,p,e,n=medium(O,dt,d,weights,gamma)
        return -g*v,2*g*e,n
    for i in range(nstep):
        a,e1,n1=rhs(O);b,e2,n2=rhs(O+dz*a/2);c,e3,n3=rhs(O+dz*b/2);q,e4,n4=rhs(O+dz*c)
        O+=dz*(a+2*b+2*c+q)/6;ledger+=dz*(e1+2*e2+2*e3+e4)/6
        err=max(err,abs(trapezoid(O*O,t)+ledger-F0)/F0);norm=max(norm,n1,n2,n3,n4)
    v,p,e,n=medium(O,dt,d,weights,gamma)
    shift=g*L*T*T*np.dot(weights,1/(1+(d*T)**2));pred=2/T/np.cosh((t-shift)/T)
    F=trapezoid(O*O,t);centroid=trapezoid(t*O*O,t)/F
    return dict(T=T,kind=kind,amp=amp,gamma=gamma,g=g,dt=dt,dz=dz,F_ratio=F/F0,area=trapezoid(O,t)/pi,delay=centroid,expected=shift,rel_shape=sqrt(trapezoid((O-pred)**2,t)/trapezoid(pred**2,t)),pop_peak=max(p),pred_pop=np.dot(weights,1/(1+(d*T)**2)),pop_end=e/2,ledger_err=err,norm_err=norm)
if __name__=='__main__':
    rng=np.random.default_rng(4512);phi=(1+sqrt(5))/2
    x=np.linspace(-3,3,9);y=rng.uniform(.1,3,4);rand=np.r_[-y,0,y];w=rng.uniform(.3,1,4);rw=np.r_[w,.7,w];rw/=sum(rw)
    ensembles=[(np.array([0.]),np.array([1.])),(x,np.exp(-x*x/2)/sum(np.exp(-x*x/2))),(x,(1+abs(x))**-2/sum((1+abs(x))**-2)),(rand,rw)]
    rows=[];exact=[]
    for T in [.65,1.,phi]:
        for j,(d,w) in enumerate(ensembles):
            r=run(T,d,w);exact.append(r);rows.append(r);print('exact',j,r)
            assert r['rel_shape']<.002 and abs(r['F_ratio']-1)<.0001 and abs(r['pop_peak']-r['pred_pop'])<.0002
    for j in [0,2]:
        d,w=ensembles[j]
        for kind,amp,gamma,g in [('gauss',1,0,1),('signed',1,0,1),('sech',.55,0,1),('sech',1.4,0,1),('sech',1,.1,1),('sech',1,.5,1),('sech',1,0,0)]:
            r=run(1,d,w,g=g,gamma=gamma,kind=kind,amp=amp);rows.append(r);print('control',j,r)
    for j in [0,3]:
        d,w=ensembles[j];a=run(1,d,w,dt=.00625,dz=.005);b=exact[4+j];rows.append(a);print('refined',j,a)
        assert a['rel_shape']<b['rel_shape']*.35
    assert max(r['ledger_err'] for r in rows)<.0005
    assert max(r['norm_err'] for r in rows)<1e-10
    print('summary',len(rows),max(r['ledger_err'] for r in rows),max(r['norm_err'] for r in rows),max(r['rel_shape'] for r in exact))
~~~

Manager handoff M45/PCT45: scoped exact result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (known self-induced transparency, not new fundamental physics). Optical area selection does not imply energy or population selection: independent delay/population relation a=gT²P and F=8/T. Measured near-total transmission alone cannot certify coherent shape; dephasing breaks perfect return even in this idealized model. P1/G1 OPEN. Audit differentiation, finite-window energy units, symmetric detuning condition, and scope of dephasing and prepared-pulse stability. No notification. RESUME HERE: do not repeat SIT/soliton shape sweeps; investigate independently generated action selection with a noncommuting local transport mechanism only after checking latest board for overlap. Preserve previous evidence and schedules.


## PCT46 — 2026-12-03 — conservative wave-action transport through a smooth constriction

Manager M46 assigns independently conserved wave action under reciprocal nonlinear transport, not prepared pulses or internal rotors. Preflight: AGENTS 8db0201d, state 4b9a3263, research log cb7e2eb1, protocol ca67d897, continuity 61459cfd, BOARD 65843210 and PCT45 f70a0ad2 read/searched. Board contains local GP/nonlocal optical peers, DNLS self trapping, and fixed SIT pulses; no dedicated smooth current-constriction continuation located in main board/PCT (other specialist histories and auxiliary files not exhaustively checked). This is a different observable, spatially uniform conserved flux versus local sonic threshold. Known baseline, no literature novelty: Watanabe et al. Phys Rev A 80 053602 (2009), https://doi.org/10.1103/PhysRevA.80.053602 (abstract inspected). It explicitly reports local-density sonic criterion and quantum corrections.

Physical hypothesis: a reciprocal lossless nonlinear wave can exhibit a geometry-generated critical current without a built-in amplitude fraction. Does the conserved action select a universal local density/energy fraction? Use generalized defocusing nonlinear Schrödinger field
i hbar psi_t=-(hbar²/2m)psi_xx+V psi+g |psi|^(2p) psi, p>0.
Wave action N=int |psi|² dx and energy H=int [(hbar²/2m)|psi_x|²+V n+g n^(p+1)/(p+1)] dx are conserved under fixed periodic/twisted-periodic boundaries. n=|psi|² is line density, g n^p energy, J=n v is particle number flux, v=hbar theta_x/m. Stationary ansatz psi=sqrt(n) exp(i theta-i mu t/hbar) gives exact J spatially constant and Bernoulli mu=V+g n^p +m J²/(2n²) -(hbar²/2m)(sqrt(n))''/sqrt(n). No dissipation or imposed arithmetic input. For broad smooth barrier omit gradient term: maximizing J²=(2/m)n²(mu-V-g n^p) over n yields n_c^p=(mu-Vmax)/(g(1+p/2)), J_c²=(pg/m)n_c^(p+2), v_c²=c_c²=pg n_c^p/m. Long-wave uniform-background dispersion (omega-vk)²=c²k²+hbar² k^4/(4m²), so local hydrodynamic counterpropagating speed vanishes at v=c. This is a physical energetic/causal threshold in LDA, not a universal amplitude share; kinetic energy per particle / available chemical potential at the sonic point is p/(p+2). For p=.7,1,2 this is .259259,.333333,.5; half is only the p=2 constitutive control, not imposed. Exact uniform no-barrier limit reproduces this family. At finite gradients the local algebraic bound need not hold.

Numerical experiment: nondimensional m=hbar=g=mu=1, fixed chemical potential, even periodic V(x)=B sum_k w_k(1+cos(k*pi*x/L))/2, half period x in [0,L], weights positive sum 1. Full stationary amplitude boundary problem on half interval, unknown q=J² with a'(0)=a'(L)=0, prescribed a(0)=sqrt(n_center). Continue from high density through a local maximum of J along this symmetric solution family, refine by bounded scalar optimization. Twist is an OUTPUT theta(2L)-theta(0)=2 int_0^L J/a² dx; each stationary profile belongs to its own fixed twist boundary condition. Thus the maximum at fixed mu is not a claim of stability loss at fixed N and fixed winding or a globally maximal current across all possible stationary profiles. No time integration or BdG stability calculation undertaken. Model conserves N,H in real-time at fixed boundary conditions, not along the continuation family. The measured Mach number J/(sqrt(p)*n_center^(1+p/2)) is a local homogeneous estimate, not a true causal horizon for dispersive high-k waves.

Executed local SciPy solve_bvp: 15 configurations and 2 tolerance refinements, 32 continuation points per configuration plus local peak optimizations. p=.7,1,2 and L=3,8,20, B=.35; deterministic and seeded random harmonic barrier shapes; B=.15,.55 controls. No fit to RH. All BVP solves and numerical assertions succeeded. Table columns p, B, L, weights case (0=single cosine; 1=.7,.3; 2=seeded random), peak density, peak J, J/J_LDA, local Mach:
```
.7 .35 3  0 .3530004455 .2907141545 1.42260750 1.41716548
.7 .35 8  0 .3285434068 .2318901466 1.13475267 1.24546938
.7 .35 20 0 .3313938415 .2124294494 1.03952189 1.12771853
1  .35 3  0 .4145298819 .3661631231 1.28363473 1.37195807
1  .35 8  0 .4040363178 .3108282334 1.08965073 1.21029114
1  .35 20 0 .4113707244 .2928752915 1.02671424 1.11002475
2  .35 3  0 .5308240971 .5268859403 1.14635268 1.32220974
2  .35 8  0 .5382079133 .4805199998 1.04547369 1.17299541
2  .35 20 0 .5495926831 .4659450082 1.01376269 1.09078154
1  .35 5  1 .4093975367 .3463939191 1.21433109 1.32236828
1  .35 20 1 .4084390118 .2967878938 1.04043041 1.13698663
1  .35 5  2 .4136210280 .3524483662 1.23555578 1.32492589
1  .35 20 2 .4069760445 .2999102700 1.05137632 1.15514916
1  .15 8  0 .5358777417 .4411844102 1.03425745 1.12466086
1  .55 8  0 .2809832211 .1978356780 1.20398959 1.32826288
```
Seeded random weights [.6609917134514446,.17668260631007154,.162325680238484]. Refined BVP tolerance from 2e-7 to 2e-9 in two cases (p=1,L=8 single, L=20 random); max absolute peak current difference 6.05e-12, center density difference 2.9e-11. Max independently finite-differenced Bernoulli residual on 4001-point dense half-grid excluding two points each end 1.087744e-7 in chemical potential units; this is a residual, not a rigorous global error bound. For all 3 exponents single-cosine J/J_LDA moves toward 1 with increasing L, but no asymptotic proof. Finite-gradient maxima 1.01376–1.42261 times LDA, local Mach 1.09078–1.41717. Local sonic ratio alone is not even a fixed threshold at finite gradient. LDA half fraction special to p=2; ordinary local wave dynamics does not imply arithmetic scale selection. No prime or zeta spectrum measured; do not infer broad falsification. Laboratory test: calibrate EOS, barrier, density, phase gradient independently; compare stationary J curves at fixed mu, with independently measured twist and norm, across widths and EOS. Distinguish energetic vs dynamical stability with excitation spectroscopy. No laboratory validation, no proof of global maximum or branch uniqueness, no dynamical stability or real-time energy ledger tested.

Reproduction (executed local script, equivalent compact transcription; original np.trapz produced only deprecation warning):
~~~python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(461203)
profiles=[np.array([1.]),np.array([.7,.3]),rng.dirichlet([4,2,1])]
def solve(p,B,L,weights,nc,tol=2e-7,prev=None):
 x=np.linspace(0,1,121); ks=np.arange(1,len(weights)+1)
 def V(x):return B*((1+np.cos(np.pi*x[None,:]*ks[:,None]))*weights[:,None]).sum(axis=0)/2
 def rhs(x,y,q):
  a=np.maximum(y[0],1e-6)
  return np.vstack((y[1],2*L*L*((V(x)-1+a**(2*p))*a+q[0]/(2*a**3))))
 def bc(ya,yb,q):return np.array([ya[1],yb[1],ya[0]-np.sqrt(nc)])
 if prev is None:
  a=np.sqrt(nc+(1-B*(1+np.cos(np.pi*x))/2)**(1/p)-(1-B)**(1/p))
  y=np.vstack((a,np.gradient(a,x)));q=[2*nc**2*(1-B-nc**p)]
 else:
  y=prev.sol(x);y[0]+=np.sqrt(nc)-y[0,0];q=prev.p
 s=solve_bvp(rhs,bc,x,y,p=q,tol=tol,max_nodes=15000)
 assert s.success and s.p[0]>=0 and np.min(s.y[0])>0
 return s
def scan(p,B,L,w,tol=2e-7):
 ns=((1-B)/(1+p/2))**(1/p);jc=np.sqrt(p*ns**(p+2));nmax=(1-B)**(1/p)
 s=None;rows=[]
 for nc in np.linspace(.98*nmax,.78*ns,32):
  s=solve(p,B,L,w,nc,tol,s);rows.append((nc,s))
 j=np.array([np.sqrt(s.p[0]) for _,s in rows]);i=np.argmax(j);assert 0<i<len(j)-1
 def obj(n):return -np.sqrt(solve(p,B,L,w,n,tol,rows[i][1]).p[0])
 opt=minimize_scalar(obj,bounds=(rows[i+1][0],rows[i-1][0]),method='bounded',options={'xatol':1e-8});assert opt.success
 n=opt.x;s=solve(p,B,L,w,n,tol,rows[i][1]);J=np.sqrt(s.p[0]);M=J/(np.sqrt(p)*n**(1+p/2))
 xx=np.linspace(0,1,4001);a,da=s.sol(xx)
 vv=B*((1+np.cos(np.pi*xx[None,:]*np.arange(1,len(w)+1)[:,None]))*w[:,None]).sum(axis=0)/2
 bern=-np.gradient(da,xx,edge_order=2)/(2*L*L*a)+vv+a**(2*p)+J*J/(2*a**4)
 err=np.max(abs(bern[2:-2]-1));assert err<2e-3
 return dict(p=p,B=B,L=L,w=w.tolist(),n=n,J=J,ns=ns,jc=jc,ratio=J/jc,M=M,err=err,phase=2*L*np.trapz(J/a**2,xx),nodes=len(s.x))
if __name__=='__main__':
 rows=[]
 for p in [.7,1.,2.]:
  for L in [3.,8.,20.]:
   r=scan(p,.35,L,profiles[0]);rows.append(r);print(r)
 for w in profiles[1:]:
  for L in [5.,20.]:
   r=scan(1.,.35,L,w);rows.append(r);print(r)
 for B in [.15,.55]:
  r=scan(1.,B,8.,profiles[0]);rows.append(r);print(r)
 for p,B,L,w in [(1.,.35,8.,profiles[0]),(1.,.35,20.,profiles[2])]:
  r=scan(p,B,L,w,2e-9);rows.append(r);print('refined',r)
 print('summary',len(rows),max(r['err'] for r in rows))
~~~

Manager handoff M46/PCT46: independently conserved N and H permit a measurable sonic current scale at broad constriction but no universal action fraction. Full stationary dispersive wave calculation shows finite-gradient corrections; do not conflate local current maximum at fixed mu (variable twist and N) with a dynamical critical velocity at fixed boundary conditions. Scoped analytical result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, numerical stationary branch only, independent audit requested. No novel fundamental physics, P1/G1 OPEN. Retire routine barrier sweeps. Next investigate whether a native physical interaction generates the constriction geometry rather than prescribing it, only if board confirms distinct from nonlocal optics/self-gravity lanes; require independent energy and action ledger. Previous evidence and schedules preserved. No user notification.


## PCT47 — 2026-12-03 — two mobile inclusions generate a reciprocal condensate constriction

Manager M47 (BOARD blob 71263b0d) explicitly assigns a self-generated wave constriction, no imposed barrier sweep. Preflight: AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, PCT46 74027d4f. Searched board and PCT history: manager M43 already covers homogeneous binary counterflow; PCT17–21 covers continuous material strain and finite-band formation; PCT46 fixed barrier; here two independently mobile localized inclusions with full reciprocal forces rather than a homogeneous second field or prescribed trajectory. Other auxiliary and specialist histories not exhaustively checked. Related known physics: Dehkharghani et al., Phys Rev Lett 121 080405 (2018), https://doi.org/10.1103/PhysRevLett.121.080405 (abstract and erratum notice inspected); Drescher et al., Phys Rev A 107 063301 (2023), https://doi.org/10.1103/PhysRevA.107.063301 (3D heavy-impurity abstract). No literature novelty claimed.

Hypothesis: wave-mediated clustering of independently moving material inclusions can deepen a constriction without externally setting its location, separation or time history. Does it select a nonzero universal spacing or density? Model is a periodic 1D generalized defocusing GP field and two classical inclusions, no direct pair force, no externally applied barrier after release. Fix length ell, E0=hbar²/(m ell²), t0=hbar/E0, line density nref, Hamiltonian scale nref ell E0, inclusion mass unit nref ell m, momentum unit nref hbar. Below all variables dimensionless, f normalized integral 1 (physical inverse length), lambda dimensionless strength (physical energy times length / (E0 ell)), g positive self coefficient, p positive. H=int [|psi_x|²/2+g n^(p+1)/(p+1)+n V(x,X)] dx + sum P_i²/(2 M_i), n=|psi|², V=sum lambda_i f(x-X_i). Canonical i psi_t=-psi_xx/2+(g n^p+V)psi, Xdot_i=P_i/M_i, Pdot_i=lambda_i int n f'(x-X_i) dx. Wave action A=int n conserved exactly, as is H. Translation symmetry gives total momentum sum P_i + int Im(psi* psi_x) dx; field derivative is -int n V_x, cancels particle force. Wave-energy derivative (including interaction) is -sum Xdot_i Pdot_i. Thus induced forces do not add external energy. With bounded smooth f and g>0 H is bounded below at fixed A even for attractive inclusion. Finite width f is calibrated and prescribed; only particle separation and fluid density evolve. No arithmetic input. Physical model neglects impurity quantum dynamics, hard-core exclusion, internal structure and retardation beyond the GP approximation.

Weak static response at fixed A, homogeneous density n0: Bernoulli mu=g n^p+V-(sqrt n)''/(2 sqrt n), hence delta n_k=-V_k/(h+k²/(4n0)), k nonzero, h=p g n0^(p-1); zero mode removed. Fourier convention V_k=(1/L)int V exp(-ikx). This follows by expanding H to second order in delta n and minimizing: quadratic correction -L/2 sum_(k!=0) |V_k|²/(h+k²/(4n0)). Pair cross contribution -lambda_1 lambda_2/L sum_(k!=0) |fhat(k)|² cos(kd)/(h+k²/(4n0)), where fhat is unnormalized transform of f. For pointlike inclusions on infinite line kernel is sqrt(n0/h) exp(-2 sqrt(n0 h)|d|), by inverting h-partial_x²/(4n0). At large distance relative to width and small relative to ring circumference, weak same-sign couplings attract, opposite signs repel; strength and screening length depend on independently calibrated compressibility. Periodic zero-mode subtraction adds constant, not a force. For equal shapes, same-sign weak pair correction globally minimized at d=0 (positive Fourier weights and cos<=1); no selected positive spacing from this interaction alone. For opposite signs do not claim arbitrary profile monotonicity. This is a perturbative static energy, not an exact effective force during fast motion. At d=0, identical positive-coupling inclusions reinforce density depletion, but finite inertia can overshoot and conservative dynamics need not settle. No stationary sonic current or stability threshold claimed for a moving time-dependent notch.

Executed 19 full wave/particle real-time split integrations (16 configurations and 3 doubled-grid/halved-step refinements), plus fixed-norm initial stationary root solves. Initial two inclusions separated at rest; field initially a positive real stationary solution with particles held at their initial positions (prepared fluid, then autonomous release), not spontaneous nucleation from a completely homogeneous state. No direct particle repulsion, so modeled smooth inclusions can cross. n0=g=1,L=24, Gaussian periodic f of width .45 or random .35–.65. p=.7,1,2; equal positive couplings .4 or .8; opposite .4,-.4; zero-coupling control 0,.4; 4 independently seeded random positive masses, separations, couplings and p. Time 20, N=256, dt=.005, refined N=512 dt=.0025. Root residual max 9.66423e-11; sampled relative total energy error max 2.78673e-8, absolute total momentum error 3.51738e-13, relative norm error 1.86518e-14. All final assertions succeeded. Static force F_left versus linear prediction and dynamic minimum density (initial -> minimum over samples):
```
p   lambda       F_left       F_linear      n_min initial -> min(t)
.7  .4,.4        .01871947    .01927802     .756654 -> .546018
.7  .4,-.4      -.01916966   -.01927802     .759648 -> .735810
.7  0,.4         0           0             .760723 -> .760720
.7  .8,.8        .07178952    .07711209     .552151 -> .236129
1   .4,.4        .01290605    .01257198     .808923 -> .621434
1   .4,-.4      -.01252708   -.01257198     .801040 -> .788142
1   0,.4         0           0             .806303 -> .806301
1   .8,.8        .05279767    .05028792     .634920 -> .313746
2   .4,.4        .00542211    .00496399     .883875 -> .747239
2   .4,-.4      -.00497769   -.00496399     .871214 -> .868477
2   0,.4         0           0             .877467 -> .877465
2   .8,.8        .02391558    .01985598     .764842 -> .478612
random p 1.75999,.79754,1.29797,1.52671:
F_left .00132574,.01820822,.01773561,.01189327
F_linear .00119525,.01765942,.01757907,.01148316
minsep 1.83741,.01287,.00275,.00664
n_min .801486,.385004,.739883,.761031
```
Initial distance 2 for deterministic rows. All six positive deterministic cases sampled separation <.011; all opposite cases monotonically? Only min separation 2 and final separations 5.234805,4.410010,3.214789 established, no monotonicity assertion. Zero controls distance remained 2. Same-sign final separations 1.87465,1.09785,1.98623,1.62350,1.52289,1.12050 in p/coupling order, showing no permanent coalescence during observed window. Three refinements final separation changes <=1.28e-5; max changes in sampled density minimum <=4.55e-4 (minima sampled on different grids/times, not exact extrema); sampled minimum distance differences reflect crossing/time sampling. No certified convergence for all cases. No spectral arithmetic measurements, no universal density threshold. In weak response the screening length is 1/(2 sqrt(p g n0^p)), not a logarithmic or prime-selected length. Physically measurable initial acceleration after release, density notch depth and fluid recoil distinguish this model from a prescribed static barrier. Calibrate EOS and inclusion profile independently; measure particle trajectory and density/phase via imaging, momentum and energy ledgers, opposite-sign and absent-inclusion controls. Direct interaction, thermal noise and finite transverse modes may alter outcome. Known condensate-mediated interaction, not a fundamental discovery. No laboratory data.

Reproduction (executed local Python, compact equivalent):
~~~python
import numpy as np
from scipy.optimize import root
rng=np.random.default_rng(471203)
L=24.;n0=g=1.
def run(p,lam,sig,d,mass,N=256,dt=.005,T=20.):
 dx=L/N;k=2*np.pi*np.fft.fftfreq(N,dx);k2=k*k
 X=np.array([L/2-d/2,L/2+d/2]);P=np.zeros(2);lam=np.array(lam,dtype=float);mass=np.array(mass,dtype=float)
 fk=np.exp(-.5*(sig*k)**2)/dx
 def pot(X):
  spec=fk[None,:]*np.exp(-1j*X[:,None]*k)
  f=np.fft.ifft(spec,axis=1).real;df=np.fft.ifft(1j*k*spec,axis=1).real
  return lam@f,df
 def forces(n,df):return lam*dx*(df@n)
 V,df=pot(X);dn=-np.fft.ifft(np.fft.fft(V)/(p+k2/4)).real;dn-=dn.mean()
 def residual(z):
  a=z[:-1];mu=z[-1]
  return np.r_[.5*np.fft.ifft(k2*np.fft.fft(a)).real+(g*np.abs(a)**(2*p)+V-mu)*a,np.mean(a*a)-n0]
 r=root(residual,np.r_[np.sqrt(np.maximum(.1,1+dn)),1+V.mean()],method='krylov',options={'fatol':1e-10,'maxiter':300});assert r.success
 a=r.x[:-1];assert min(a)>0;err=np.max(abs(residual(r.x)))
 n=a*a;F0=forces(n,df);Flin=forces(n0+dn,df)
 psi=a.astype(complex);prop=np.exp(-.25j*dt*k2)
 def ledger(psi,X,P):
  n=abs(psi)**2;V,_=pot(X);dp=np.fft.ifft(1j*k*np.fft.fft(psi))
  E=dx*np.sum(.5*abs(dp)**2+g*n**(p+1)/(p+1)+V*n)+np.sum(P*P/(2*mass))
  return E,dx*np.sum(np.imag(np.conj(psi)*dp))+sum(P),dx*sum(n)
 E0,M0,A0=ledger(psi,X,P);errors=np.zeros(3);minsep=maxsep=d;minrho=n.min();minrho0=minrho
 for i in range(round(T/dt)):
  psi=np.fft.ifft(prop*np.fft.fft(psi));X+=dt*.5*P/mass
  n=abs(psi)**2;V,df=pot(X);P+=dt*forces(n,df);psi*=np.exp(-1j*dt*(g*n**p+V))
  psi=np.fft.ifft(prop*np.fft.fft(psi));X+=dt*.5*P/mass
  if i%max(1,round(.05/dt))==0 or i==round(T/dt)-1:
   E,M,A=ledger(psi,X,P)
   errors=np.maximum(errors,[abs(E-E0)/max(1,abs(E0)),abs(M-M0),abs(A-A0)/A0])
   dist=abs((X[1]-X[0]+L/2)%L-L/2);minsep=min(minsep,dist);maxsep=max(maxsep,dist);minrho=min(minrho,(abs(psi)**2).min())
 assert max(errors)<3e-5,errors
 return dict(p=p,lam=lam.tolist(),sig=sig,d=d,mass=mass.tolist(),N=N,dt=dt,T=T,F=F0.tolist(),Flin=Flin.tolist(),minsep=minsep,maxsep=maxsep,finalsep=dist,minrho0=minrho0,minrho=minrho,err=errors.tolist(),res=err)
if __name__=='__main__':
 rows=[]
 for p in [.7,1.,2.]:
  for lam in [[.4,.4],[.4,-.4],[0.,.4],[.8,.8]]:
   rows.append(run(p,lam,.45,2.,[1.,1.]));print(rows[-1])
 for _ in range(4):
  p=rng.uniform(.7,2.);sig=rng.uniform(.35,.65);d=rng.uniform(1.6,2.6);m=rng.uniform(.7,1.5,2);lam=rng.uniform(.3,.7,2)
  rows.append(run(p,lam,sig,d,m));print(rows[-1])
 for p,lam in [(1.,[.4,.4]),(1.,[.4,-.4]),(.7,[.8,.8])]:
  rows.append(run(p,lam,.45,2.,[1.,1.],512,.0025));print(rows[-1])
 assert max(max(r['err']) for r in rows)<3e-5
 for r in rows:
  if r['lam'][0]==0:assert abs(r['F'][0])<1e-15 and abs(r['minsep']-r['d'])<1e-6
  else:assert np.sign(r['F'][0])==np.sign(r['lam'][0]*r['lam'][1])
 print('summary',len(rows),np.max([r['err'] for r in rows],axis=0),max(r['res'] for r in rows))
~~~

Manager handoff M47/PCT47: scoped conservation and weak static response CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; autonomous cluster-induced constriction is possible, but no selected positive spacing from same-sign weak interaction alone; real-time trajectories not stationary. Audit kernel normalization and momentum force signs, sampled minima vs exact crossings, and prepared initial fluid. Independent audit pending. P1/G1 OPEN, no universal arithmetic law, no notification. RESUME HERE: do not repeat impurity/GP barrier sweeps; investigate a reciprocal propagating field whose *retarded* interaction distinguishes static force from real-time radiation, only if board confirms distinct from scattering and integration lanes; require conserved energy and independently measured radiation rather than assumed damping. No schedule or protected workflow changes.


## PCT48 — 2026-12-03 — reciprocal retarded field, radiation threshold and symmetry

Manager M48 (BOARD 50fe37dc) assigns retarded inclusion interaction, measured energy flux and static vs dynamic force; no prescribed trajectories or global scale. PCT47 6acb325e accepted scoped static kernel and conservation. Preflight read AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, CI summary 029c0970 (PASS, run 47170877413 at 18:38:22 UTC, unrelated to new experiment). Current board distinguishes scattering's orientation work and zero-exclusion localized degeneracy; this is relative mechanical displacement coupling to a propagating massive field with local flux. Other auxiliary histories not exhaustively checked. Established related work: Edwards, Phys Rev 137 B452 (1965), doi:10.1103/PhysRev.137.B452; George, J Phys A 38 7399 (2005), doi:10.1088/0305-4470/38/33/013; abstracts consulted, no novelty claimed.

Hypothesis: a retarded field can select a physical radiation threshold dynamically and differentiate inclusions with equal static mechanical frequency. Model is an ideal 1D gapped elastic scalar field, two localized source profiles, small relative mechanical displacement q; fixed center by parity and no prescribed q(t). Reference length ell, time t0, field mass per length rho; choose common energy scale E0, displacement unit sqrt(E0 t0²/Mrel) for physical relative coordinate and field unit sqrt(E0 t0²/(rho ell)); all equations below dimensionless, c is speed in ell/t0, mu and Omega inverse time in 1/t0, g calibrated generalized derivative coupling, d and sigma length in ell. Equal/opposite source signs s=+1/-1. Linearization of opposite displacements of two localized equal-width sources yields B(x)=g/2 [f'(x+d/2)-s f'(x-d/2)] for normalized Gaussian f. Overall sign absorbed in q. The equilibrium separation d is specified, not self-selected; q=0 denotes equilibrium and background field subtracted. Independently choose static spring curvature Omega²>0. Hamiltonian H=(p²+Omega² q²)/2 + (integral pi² + <u+q D^-1 B,D(u+q D^-1 B)>)/2, D=mu²-c² partial_x². Expanded spring coefficient Omega²+C with C=<B,D^-1 B> is a static calibration (not time-dependent feedback); represents combined spring curvature and equilibrium-field Taylor terms, not derived from a specific full nonlinear apparatus. Hamiltonian positive. Canonical qddot=-(Omega²+C)q-<B,u>, uddot=-Du-qB. Eliminating u exactly gives free initial-data field plus -integral_0^t D^-1/2 sin((t-t')sqrt D)B q(t')dt'. Retardation not prescribed friction. Static force is -Omega²q; actual force depends on independent field history. Outside source, e=(u_t²+c²u_x²+mu²u²)/2, j=-c²u_t u_x, e_t+j_x=0. Total H conserved. Gaussian tails mean local energy identity including all coupling in inner region is approximate by exponentially small source outside ports; numerical lattice errors measured.

For infinite line and z=omega² in (0,mu²), dispersion equation F(z)=Omega²-z-z integral |Bhat(k)|²/[D(k)(D(k)-z)] dk/(2pi)=0, D(k)=mu²+c²k². Fourier convention Bhat=int B e^-ikx. F strictly decreasing, F(0)=Omega². Thus a subgap localized normal mode exists uniquely iff Omega²<Omega_c²=mu²[1+integral |Bhat|²/(D(k)c²k²) dk/(2pi)]. Equality requires separate square-integrability test: field uhat=-q Bhat/(c² k²), same signs Bhat~k² (square integrable), opposite signs Bhat~k (not square integrable), for nonzero g,d. Above threshold no *subgap* root; embedded bound modes at form-factor zeros not excluded. No universal fraction; critical static spring frequency depends on gap, coupling and geometry. In weak harmonic probe response, imaginary susceptibility for omega>mu is |Bhat(k)|²/(2c²k), k=sqrt(omega²-mu²)/c, outgoing average power for q=Q cos(omega t) is omega Q² |Bhat|²/(4c²k). This diagnostic derives the radiation law, not a forced trajectory in the executed experiment. Same sign |Bhat|²=g² k² exp(-sigma²k²) sin²(kd/2), opposite sign cos². Hence threshold radiation spectral weight scales k³ versus k, or (omega-mu)^(3/2) versus (omega-mu)^(1/2) as mu>0 fixed. Half exponent is an ordinary density-of-states/interference effect, not inserted or universal. General form factor k^m gives k^(2m-1); independent generic power-law spectral controls m=.75,1.25,2.5 gave log slopes .499999970,1.499999970,3.999999970 on k=geomspace(1e-5,1e-3,30) for k^(2m-1)exp(-.25k²). These are spectral nulls only, not dynamical realizations. Finite Gaussian form factors and g chosen before arithmetic, no zeta or prime input.

Executed 19 autonomous finite-difference wave+oscillator integrations (8 matched frequency/sign, 4 gap controls, 1 zero coupling, 4 seeded random, 2 joint time/space refinements). Initially static dressed field u=-D^-1 B q, q=1,p=0,u_t=0 in linear units; q amplitude arbitrarily rescalable, preparation not a pure exact normal mode. Periodic box half-length >=cT+80; T=200, ports +/-25, dx=.2 dt=.035 or half both. Flux integrated independently at ports; local energy ledger uses symmetric nearest-neighbor edge energy. Max sampled relative total-energy and local flux ledger discrepancy 6.6711e-4 each (Verlet, not exact finite-step energy conservation). At Omega=1.04, mu=c=1,g=.35,d=2,sigma=.5, predicted continuum Omega_c=1.00675953 (same), 1.01200112 (opposite); both above their respective subgap thresholds. Net outgoing port energy / H0=.10361659 vs .65551819; refined .10390183 vs .65725219; refined absolute flux-fraction differences .00028524 and .00173400. Same calibrated static spring frequency thus very different radiative loss. At Omega=.8 below both thresholds, emitted fractions .00402170 and .00578584 (initial transient, not exact zero). At Omega=1.15, varying independent mu=.7 to 1.4 changed same-sign emitted fraction .98365256 to .00372393, opposite .91487394 to .00344522. Zero coupling emitted exactly zero. Near-edge form-factor slopes 2.999999929 and .999999848. All executed assertions passed; no preliminary failed numerical run. Finite-time flux is not an asymptotic decay-rate measurement; finite ring eventually recurs and does not prove irreversibility. No lab validation, no statistical significance claim, no arithmetic-specific emergent spectrum. Prepared static displacement and prescribed equilibrium separation, 1D linear reduction, Gaussian sources, gap and spring coefficients are model assumptions. Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model spectral threshold, parity law and conserved continuum ledger; independent audit pending.

Executed reproduction (local Python NumPy/SciPy; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(481208)
def bh2(k,g,d,s,sig):
 return g*g*k*k*np.exp(-(sig*k)**2)*(np.sin(k*d/2)**2 if s==1 else np.cos(k*d/2)**2)
def critical(g,d,s,sig,mu,c):
 return np.sqrt(mu*mu*(1+quad(lambda k:g*g*np.exp(-(sig*k)**2)*(np.sin(k*d/2)**2 if s==1 else np.cos(k*d/2)**2)/(c*c*(mu*mu+c*c*k*k)),0,np.inf,epsabs=1e-12)[0]/np.pi))
def run(O,g,d,s,sig,mu=1.,c=1.,dx=.2,dt=.035,T=200.):
 N=int(np.ceil(2*(c*T+80)/dx/2))*2;x=(np.arange(N)-N//2)*dx
 def fp(z):return -z/sig**2*np.exp(-z*z/(2*sig**2))/(np.sqrt(2*np.pi)*sig)
 B=g/2*(fp(x+d/2)-s*fp(x-d/2));B-=B.mean()
 k=2*np.pi*np.fft.fftfreq(N,dx);D=mu*mu+4*c*c/dx**2*np.sin(k*dx/2)**2
 h=np.fft.ifft(np.fft.fft(B)/D).real; C=dx*np.dot(B,h)
 q=1.;p=0.;u=-h.copy();v=np.zeros(N);port=int(round(25/dx));lo=N//2-port;hi=N//2+port
 def acceleration(q,u):return -(O*O+C)*q-dx*np.dot(B,u),c*c/dx**2*(np.roll(u,1)+np.roll(u,-1)-2*u)-mu*mu*u-q*B
 def energies(q,p,u,v):
  E=.5*(v*v+mu*mu*u*u)+c*c/(4*dx*dx)*((u-np.roll(u,1))**2+(np.roll(u,-1)-u)**2)
  osc=.5*(p*p+(O*O+C)*q*q)+q*dx*np.dot(B,u)
  return dx*E.sum()+osc,dx*E[lo:hi+1].sum()+osc
 def flux(u,v):
  def j(i):return -c*c*(v[i]+v[i+1])*(u[i+1]-u[i])/(2*dx)
  return j(hi)-j(lo-1)
 E0,L0=energies(q,p,u,v);a,b=acceleration(q,u);F=flux(u,v);I=0.;err=0.;loc=0.;qs=[];times=[]
 for i in range(round(T/dt)):
  p+=dt*a/2;v+=dt*b/2;q+=dt*p;u+=dt*v;a,b=acceleration(q,u);p+=dt*a/2;v+=dt*b/2
  f=flux(u,v);I+=dt*(F+f)/2;F=f
  if i%10==0 or i==round(T/dt)-1:
   E,L=energies(q,p,u,v);err=max(err,abs(E/E0-1));loc=max(loc,abs(L+I-L0)/E0);qs.append(q);times.append((i+1)*dt)
 n=len(qs);rms=np.sqrt(2*np.mean(np.array(qs)[int(.8*n):]**2))
 assert err<.003 and loc<.003,(err,loc)
 return [O,g,d,s,sig,mu,c,critical(g,d,s,sig,mu,c),I/E0,rms,err,loc]
if __name__=='__main__':
 rows=[]
 for s in [1,-1]:
  for O in [.8,1.04,1.15,1.4]:
   rows.append(run(O,.35,2.,s,.5));print(np.round(rows[-1],8),flush=True)
 for mu in [.7,1.4]:
  for s in [1,-1]:
   rows.append(run(1.15,.35,2.,s,.5,mu));print(np.round(rows[-1],8),flush=True)
 rows.append(run(1.15,0,2,1,.5));print(np.round(rows[-1],8),flush=True)
 for _ in range(4):
  mu=rng.uniform(.7,1.3);c=rng.uniform(.7,1.3);d=rng.uniform(1.,3.);sig=rng.uniform(.35,.7);s=int(rng.choice([-1,1]));g=rng.uniform(.2,.4);O=rng.uniform(.8,1.5)
  rows.append(run(O,g,d,s,sig,mu,c));print(np.round(rows[-1],8),flush=True)
 refs=[]
 for s in [1,-1]:
  a=rows[1 if s==1 else 5];b=run(1.04,.35,2.,s,.5,dx=.1,dt=.0175);refs.append(abs(a[8]-b[8]));rows.append(b);print('refined',np.round(b,8),flush=True)
 assert max(refs)<.025
 assert abs(rows[12][8])<1e-14
 ks=np.geomspace(1e-5,1e-3,30)
 exps=[np.polyfit(np.log(ks),np.log(bh2(ks,.35,2,s,.5)/ks),1)[0] for s in [1,-1]]
 assert np.max(abs(np.array(exps)-[3,1]))<1e-5
 print('SUMMARY',len(rows),'errors',np.max(np.array(rows)[:,10:],axis=0),'flux_ref',refs,'edge exponents',exps,flush=True)
 for m in [.75,1.25,2.5]:
  print(m,np.polyfit(np.log(ks),np.log(ks**(2*m-1)*np.exp(-.25*ks*ks)),1)[0])
~~~

Manager handoff M48/PCT48: review subgap monotonicity and equality square-integrability, power normalization, and local flux ledger. Identical static stiffness does not specify actual radiative damping; sign geometry changes edge power and material gap controls threshold. No fundamental law or decisive falsification of broad hypothesis. P1/G1 OPEN. No notification. RESUME HERE: retire generic retarded-field parameter sweeps; consider independently formed localized geometries with *multiple radiation channels* and whether a symmetry protects a mode against ALL open channels, only after checking zero-exclusion lane for duplication. Distinguish embedded eigenmode from finite lifetime. No schedule or protected workflow changes.


## PCT49 — 2026-12-03 — all-channel nodal protection versus commensurability

Preflight: M49 board c3b83207, PCT48 8b7907af, zero-exclusion 9dcabf1b (P-Z9–21 dark actuator/Floquet and P-Z25 nonlinear wall energy ledger); scattering 9a87e999. Distinct from nonlinear dark capture/degeneracy and manager M14/15 branch-mode root weights: count exact compact modes on a cyclic elastic graph with independently open radiation channels, and contrast physical displacement radiation after moving a contact without changing the ring spectrum. AGENTS 8db0201d, research state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI b920cbf9 PASS 19:23:03 UTC run 47179363299. Auxiliary histories not exhaustive. Established literature: bound states in continuum of open rings (Bulgakov et al., https://arxiv.org/abs/cond-mat/0610197); compact loop scars (https://doi.org/10.1088/1751-8121/ad03a5). No novelty claim for BICs.

Hypothesis: physical nodal interference can prevent energy loss into every open channel and select discrete geometric orders without reference to prime or zeta amplitudes. Test whether surviving orders favor primes and whether radiation is protected under independent changes in port impedance versus geometry. Positive conservative mass-spring network: ring of n unit masses with unit nearest-neighbor springs; attach independent semi-infinite chains by positive contact springs at sites d in D including 0. Lead spring k_l and mass m_l independently calibrated, propagation bands 0<omega<2 sqrt(k_l/m_l). Units length ell, mass m0, spring k0, time sqrt(m0/k0), energy k0 ell^2. All nonzero free-ring frequencies strictly inside all lead bands (upper edge >2); no arithmetic input other than discrete physical site count. H=sum m_i v_i²/2+sum_edges k_ij(u_i-u_j)²/2, conserved by m_i u_i''=sum k_ij(u_j-u_i). Total momentum conserved for finite free chains, not separately measured.

Exact result: at a frequency strictly inside each lead band, any square-summable time-harmonic normal mode is identically zero on each semi-infinite lead: characteristic roots exp(±ik) have unit modulus and nonzero solutions are not square summable. First lead equation then forces each contact ring displacement to vanish. Remaining ring eigenproblem is free periodic discrete Laplacian. For nonzero j<n/2, pair sin/cos at omega_j=2 sin(pi j/n); contact 0 excludes cos, other contacts require n divides 2 j d for every d. Zero and Nyquist modes are excluded from compact nodal modes because contact 0 kills their one-dimensional eigenspaces (zero is also a band edge). Thus g=gcd(n,{2d:d in D}), allowed j multiples of n/g, exact count floor((g-1)/2). Conversely every such sine extended by zeros is an exact eigenmode for ANY positive attachment springs and independent lead masses/stiffnesses (all-open assumption specifies BIC classification). Bezout gives n|jg iff all individual conditions. For odd prime n and nonzero contact no protected modes; composites can have none or many. Conditional nodal selection favors commensurate subdivision, not zeta modes. Frequencies are sine dispersion not log. For uniform ring any initial displacement and velocity projected on normalized protected eigenvector defines independently conserved energy (p_j²+omega_j² x_j²)/2 by symmetry of mass-weighted stiffness and zero lead support. Invariant component, not spontaneous creation of coherence or guarantee the rest escapes. Outside-band localized modes and finite-time bright residual not excluded. No imposed half threshold. Shifting one port can destroy all exact protected modes without changing free ring spectrum. Exact model-specific falsification of prime-favored nodal selection, not broad RH-physics hypothesis.

Executed local V8 JavaScript: 43,624 exhaustive direct nodal enumerations versus gcd for n=9..65, all three-contact sets anchored at 0. Counts agree in all cases. Zero prime-size and 4,228 composite-size contact sets admit protected modes; maximum count 15. Plus 16 autonomous spring network integrations, 320 masses per lead, T=120, dt=.03 and .015 refinements. Energy ledger: local includes ring, first eight lead masses per channel and half boundary edge; exact outgoing power across oriented cut i->j is -k(v_i+v_j)(u_j-u_i)/2. Integrated trapezoid flux and independently measured local energy. Initial mode j=3 or seeded broadband displacement/velocity. Controls: shifted contact, prime n, rounded golden-angle contact spacing (0,11,23; approximate successive n/phi² increments), power-law varying ring mass, random ring stiffness/masses, random lead impedance, random contacts and refinement.

Measured rows in executed order (n; contacts; material; preparation; net flux/H0):
30; 0,10,20; uniform; mode; 1.6311532242199769e-29
30; 0,10,21; uniform; mode; .6309833276254574
31; 0,10,20; uniform; mode; .2890689158124588
30; 0,11,23; uniform; mode; .9783129569344428
30; 0,10,20; power; mode; .08665877555374737
30; 0,10,20; random; mode; .17929235936814678
30; 0,10,20; lead-random; mode; 1.5420945760072605e-29
30; 0,10,20; uniform; broadband; .6065637657809047
30; 0,10,21; uniform; broadband; .6141200582086271
31; 0,10,20; uniform; broadband; .6242211126511481
30; 0,5,22; uniform; broadband; .5893432754232214
30; 0,24,16; uniform; broadband; .691124135228878
30; 0,2,29; uniform; broadband; .5023558473654237
30; 0,27,24; uniform; broadband; .6792228871334997
30; 0,10,20; uniform; mode; refined 2.156192106666222e-29
30; 0,10,21; uniform; mode; refined .6310109933184082
Max relative energy discrepancy .0004631726849729789; local energy-plus-flux .000550286005026398; max uniform-ring protected projection energy discrepancy normalized to initial total energy .00010536084545165192. Broadband baseline initial protected share .2194700958392559, final local share .3931326346707653; shifted-port initial protected share zero but final local share .3855538278923416. Thus finite observation does not identify all exact trapped energy, and different random initial conditions are not a paired broadband comparison. Mode-prepared baseline/shift are paired (same displacement). Refined shifted flux difference .0000276656929508. All numerical assertions succeeded. Finite graph eventually recurs, no strict causal front in lattice ODE, no asymptotic escape inferred. Prescribed ring/port topology, not independently generated geometry; ideal linear springs, prepared excitations; no lab validation. Model-specific CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit pending. First repository write rejected as invalid arguments, retried with documented schema; no prior evidence modified.

Reproduction (executed V8 JavaScript; standalone Node-compatible):
~~~javascript
function pct49(){
 let seed=490312;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 function gcd(a,b){while(b){let r=a%b;a=b;b=r}return a}
 function count(n,ports){let g=ports.reduce((g,d)=>gcd(g,2*d),n);return Math.floor((g-1)/2)}
 function numeric(n,ports){let c=0;for(let j=1;j<n/2;j++)if(ports.every(d=>Math.abs(Math.sin(2*Math.PI*j*d/n))<1e-10))c++;return c}
 let cases=0, prime=0, composite=0, maxdark=0;
 for(let n=9;n<=65;n++){let isp=true;for(let k=2;k*k<=n;k++)if(n%k===0)isp=false;for(let a=1;a<n;a++)for(let b=a+1;b<n;b++){let c=count(n,[0,a,b]);if(c!==numeric(n,[0,a,b]))throw Error("count");cases++;if(c){if(isp)prime++;else composite++;maxdark=Math.max(maxdark,c)}}}
 function run(n,ports,kind,init,j=3,dt=.03,T=120,L=320){
  let N=n+ports.length*L,m=new Float64Array(N).fill(1),u=new Float64Array(N),v=new Float64Array(N),a=new Float64Array(N),edges=[],cuts=[],inside=new Uint8Array(N);inside.fill(1,0,n);
  for(let i=0;i<n;i++){let k=1;if(kind==="power")m[i]=1+.18*(i/n)**2;if(kind==="random")m[i]=.85+.3*rng();if(kind==="random")k=.85+.3*rng();edges.push([i,(i+1)%n,k])}
  ports.forEach((p,c)=>{let start=n+c*L,k=1.5+.4*c/Math.max(1,ports.length-1),lm=.9+.1*c/Math.max(1,ports.length-1);if(kind==="lead-random"){k=1.4+.6*rng();lm=.8+.2*rng()}
    if(2*Math.sqrt(k/lm)<=2)throw Error("closed band");edges.push([p,start,.55]);for(let z=0;z<L;z++){m[start+z]=lm;if(z<8)inside[start+z]=1;if(z<L-1){edges.push([start+z,start+z+1,k]);if(z===7)cuts.push([start+z,start+z+1,k])}}});
  for(let i=0;i<n;i++){u[i]=init==="mode"?Math.sin(2*Math.PI*j*i/n):2*rng()-1;v[i]=init==="mode"?0:2*rng()-1}
  function accel(){a.fill(0);for(let [i,l,k] of edges){let f=k*(u[l]-u[i]);a[i]+=f/m[i];a[l]-=f/m[l]}}
  function ledger(){let e=0,local=0;for(let i=0;i<N;i++){let h=.5*m[i]*v[i]**2;e+=h;if(inside[i])local+=h}for(let [i,l,k] of edges){let h=.5*k*(u[l]-u[i])**2;e+=h;local+=.5*h*(inside[i]+inside[l])}return [e,local]}
  function flux(){let f=0;for(let [i,l,k] of cuts)f-=.5*k*(v[i]+v[l])*(u[l]-u[i]);return f}
  let [E0,Q0]=ledger(),I=0,F=flux(),err=0,loc=0,steps=Math.round(T/dt);dt=T/steps;accel();
  function projection(){let E=0;for(let h=1;h<n/2;h++){if(!ports.every(d=>Math.abs(Math.sin(2*Math.PI*h*d/n))<1e-10))continue;let x=0,p=0;for(let i=0;i<n;i++){let z=Math.sqrt(2/n)*Math.sin(2*Math.PI*h*i/n);x+=z*u[i];p+=z*v[i]}E+=.5*(p*p+4*Math.sin(Math.PI*h/n)**2*x*x)}return E}
  let D0=projection()/E0,Derr=0;
  for(let t=0;t<steps;t++){for(let i=0;i<N;i++){v[i]+=.5*dt*a[i];u[i]+=dt*v[i]}accel();for(let i=0;i<N;i++)v[i]+=.5*dt*a[i];let f=flux();I+=.5*dt*(F+f);F=f;if(t%20===0||t===steps-1){let [e,q]=ledger();err=Math.max(err,Math.abs(e/E0-1));loc=Math.max(loc,Math.abs(q+I-Q0)/E0);if(kind!=="power"&&kind!=="random")Derr=Math.max(Derr,Math.abs(projection()/E0-D0))}}
  if(err>.004||loc>.004||Derr>.001)throw Error("ledger "+[err,loc,Derr]);
  return {n,ports,kind,init,dt,T,L,darkCount:count(n,ports),D0,Derr,flux:I/E0,local:ledger()[1]/E0,err,loc}
 }
 let rows=[];for(let c of [[30,[0,10,20],"uniform","mode"],[30,[0,10,21],"uniform","mode"],[31,[0,10,20],"uniform","mode"],[30,[0,11,23],"uniform","mode"],[30,[0,10,20],"power","mode"],[30,[0,10,20],"random","mode"],[30,[0,10,20],"lead-random","mode"],[30,[0,10,20],"uniform","broad"],[30,[0,10,21],"uniform","broad"],[31,[0,10,20],"uniform","broad"]])rows.push(run(...c));
 for(let i=0;i<4;i++){let a=1+Math.floor(rng()*29),b=1+Math.floor(rng()*29);while(b===a)b=1+Math.floor(rng()*29);rows.push(run(30,[0,a,b],"uniform","broad"))}
 rows.push(run(30,[0,10,20],"uniform","mode",3,.015));rows.push(run(30,[0,10,21],"uniform","mode",3,.015));
 if(Math.abs(rows[0].flux)>1e-12||Math.abs(rows[6].flux)>1e-12||rows[1].flux<.05||Math.abs(rows[1].flux-rows[15].flux)>.004||prime!==0)throw Error("contrast");
 return {cases,prime,composite,maxdark,rows}
}
console.log(JSON.stringify(pct49(),null,2));
~~~

Manager handoff M49/PCT49: audit all-open lead square-summability and integer count, separation of exact protected subspace and finite-time radiation, and port ledger. Exact commensurability selects conventional nodal modes; prime-size rings are excluded in this topology, no new fundamental law. P1/G1 OPEN. No notification. RESUME HERE: do not repeat dark-state graph sweeps; if manager agrees investigate reciprocal geometry evolution that can change contact locations or length without engineered arithmetic feedback, with independently measured work and node-tracking; distinguish prepared geometry from spontaneous selection. Do not duplicate manager local strain or Zero Exclusion nonlinear dark dynamics. Prior evidence and schedules unchanged.
