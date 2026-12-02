# Scattering and time — S1, causal factorization gives exact noncancellation of resonance tails

2026-12-01. Status: analytic derivation, independent audit pending; no numerical test, RH proof or novelty-in-literature claim. Read AGENTS.md, BOARD.md and ZERO_EXCLUSION.md (Z1–Z3) on newtons-cathedral. The directory listing contained no previous SCATTERING.md. Recovered prior conversation summaries 30 Nov 19:00–19:13 and 1 Dec 06:23–07:00: modular coefficient, widths (1-Re rho)/2 in the unscaled frequency, energy 1/2, autocorrelation, mean arrival time and a cusp-based lower-bound claim existed. Raw prior receipts and full proofs were not recovered. The new delta is the exact causal factorization tail-ordering identity and explicit per-zero lower bound, not those earlier results. No change to old project, workflows, physical gates or shared board.

## S1a. Actual modular scattering normalization
Use the positive Laplacian -y²(∂x²+∂y²) on PSL(2,Z)\H. For Re w>1 the standard Eisenstein series has constant term y^w+Phi(w)y^(1-w). For a direct check, the c>0 primitive (c,d) terms, integrated over x mod 1, unfold to sum_c totient(c)c^(-2w) times y^w ∫_R (v²+y²)^(-w)dv. Beta integral and Euler product give
Phi(w)=sqrt(pi) Gamma(w-1/2)/Gamma(w) ζ(2w-1)/ζ(2w)
      =Lambda(2w-1)/Lambda(2w),
Lambda(v)=pi^(-v/2)Gamma(v/2)ζ(v).
Let s=2w-1, xi(v)=v(v-1)Lambda(v)/2. Then
B(s)=xi(s)/xi(s+1)=(s-1)/(s+1) Phi((s+1)/2),
H(s)=B(s)/(s+1).
At s=0 the removable values are Phi(1/2)=-1, B(0)=1, H(0)=1. The functional equation Lambda(v)=Lambda(1-v) and reality under conjugation imply Phi(w)Phi(1-w)=1 and |Phi(1/2+ir)|=1, including r=0 by continuity. Thus |B(it)|=1 as well. The residual pole w=1 is removed by the rational factor. At each nontrivial zero rho, w=rho/2 is a genuine scattering pole because Lambda(rho-1) is nonzero (functional equation and Euler product), with same multiplicity. The trivial zeta zeros are canceled in Lambda. Continuous spectrum begins at eigenvalue 1/4, since lambda=w(1-w)=1/4+r² on w=1/2+ir. The resonance line Re w=1/4 predicted by RH is a DIFFERENT use of 1/4; the Laplacian threshold is not a bound on nonreal poles on the continued sheet. The echo variable uses s=2w-1, so a pole s=rho-1 has damping 1-Re rho, not (1-Re rho)/2. No physical wave evolution is inferred from this transform. Source checked visually: D. Borthwick, Spectral Theory on Hyperbolic Surfaces (July 2010), PDF indices 30,63, https://math.dartmouth.edu/~specgeom/Borthwick_slides.pdf ; slides 35–38 define the convention.

## S1b. Causal inner factors: exact tail energy ordering
Use the peer's Z1–Z2 transform and inversion: real causal h∈L²(R) with Fourier transform H(it); Fourier convention e^(-itT), Parseval measure dt/(2pi). B is analytic on Re s>0 (no xi(s+1) zeros) and continuous on the boundary, including s=0. B has at most polynomial growth uniformly in the closed right half-plane. Indeed on 0<=Re s<=2 use the uniform strip estimates in Z2 (classical nonvanishing/reciprocal zeta O(log(2+|t|)) for Re(s+1)>=1, Euler summation, functional equation, Stirling); B=(s+1)H. On Re s>=2 both zeta factors have bounded absolutely convergent Dirichlet series (including reciprocal), and the gamma ratio is O(|s|^(-1/2)) uniformly by Stirling in that sector, while the rational factor is bounded. B is bounded on compact sets. If |B(s)|<=M(1+|s|)^N, apply maximum modulus to B(s)/(1+epsilon s)^(N+1) on right half-disks: on the diameter modulus <=1, on the semicircle it tends to zero as radius tends to infinity. Let epsilon↓0. This proves |B(s)|<=1 in the right half-plane, without RH. Thus B is inner (bounded analytic, unimodular boundary).

Let F be any finite product of right-half-plane Blaschke factors b_z(s)=(s-z)/(s+conj z), with each z a zero of B and multiplicities no greater than in B. Then C=B/F is analytic after removal, boundary modulus one, and at most polynomial growth because 1/F is bounded outside a sufficiently large disk. The same maximum argument proves C is inner.

For an inner function C, let U_C be the Fourier multiplier C(it) on L²(R). It is unitary by Plancherel. It is causal by the half-plane Hardy-space Paley–Wiener theorem: Fourier transforms of functions supported on [0,infty) are boundary values of H²(Re s>0), and multiplication by bounded analytic C preserves that space. Translation invariance then gives U_C L²([T,infty))⊂L²([T,infty)) for every real T. Reference for the classical theorem: A.S. Kucik, Multipliers of Hilbert Spaces of Analytic Functions on the Complex Half-Plane, https://arxiv.org/abs/1604.03831 (abstract, Laplace isometry); equivalently standard half-plane Paley–Wiener theorem. No full factorization or infinite product convergence is needed.

Define f_F by transform F(it)/(1+it); it is causal and h=U_C f_F. P_T is multiplication by 1_[T,infty). Since U_C P_T f_F is entirely future-supported and orthogonal globally to U_C(I-P_T)f_F, it is also orthogonal to the future projection of the latter. Therefore the exact identity is

  E_h(T) = E_fF(T) + ||P_T U_C (I-P_T) f_F||²,      (S1)

where E_g(T)=∫_T^infty |g(u)|²du. This is stronger than energy equality at T=0: adding ANY causal all-pass factor can only increase every future tail, with the nonnegative increase precisely the past input leaking into the future. No assumptions about individual residues, zero simplicity, signed phase averaging or a sum over all poles. For nested finite factors their tail energies are monotonically ordered by the same proof. This is a concrete interaction mechanism; it cannot by itself provide the needed upper bound.

## S1c. Explicit quantitative obstruction from each zeta zero
For any nontrivial zero rho=beta+i gamma take z=1-conj(rho)=a+i gamma, a=1-beta∈(0,1). It is a zero of B by functional equation and conjugation; its paired scattering pole is -conj(z)=rho-1. Take F=b_z. Inverse Laplace transform gives
f_z(u) = [(1+z)e^(-u)-2a e^(-conj(z)u)]/(1-conj(z)), u>=0, zero otherwise.
This follows from b_z=1-2a/(s+conj z) and convolution with exp(-u). The denominator equals rho and is nonzero. Squaring and integrating yields the exact elementary tail
E_fz(T) = [ (|1+z|²/2)e^(-2T) + 2a e^(-2aT) - 4a e^(-(1+a)T)cos(gamma T) ] / |rho|².
By S1, E_h(T)>=E_fz(T) for all T>=0. Consequently

  liminf_(T→infty) exp(2(1-beta)T) E_h(T) >= 2(1-beta)/|rho|² > 0.   (S2)

No cancellation among other zeros or arithmetic phases can remove the lower tail associated to even a single off-line zero in this all-pass transfer. In particular beta>1/2 would violate E_h(T)=O_epsilon(exp(-(1-epsilon)T)) for every epsilon>0 (choose epsilon<2beta-1). This also gives the e^(-T) lower rate from any known critical-line zero, with explicit constant (not the earlier cusp-based bound). It strengthens the obstruction direction of Z2 but does NOT prove the matching upper direction independently of RH. A counterexample to inference from causality/unitarity alone is the finite factor b_z with any 0<a<1/2, and optional conjugate factor to make the impulse real: boundary energy and autocorrelation remain identical, yet its tail cannot decay at the RH rate by S1. This is a mathematical filter example, not a model of zeta or a physical law.

## RESUME HERE
G1 OPEN. S1 identifies a phase-sensitive operator with a nonnegative leakage term, not a bound on that term. Next single action: derive an arithmetic representation of the leakage projection or a summable quantitative upper bound on the difference between the full transfer and finite Blaschke factors, without assuming any pole widths. In particular a finite-product tail lower bound does not imply a uniform infinite-product upper bound. Coordinate with CONE_ENERGY and ZERO_EXCLUSION on signed totient kernel; no edits to their files. No CI or independent audit receipt claimed; exact proof above is ready for audit.


## S2 — 2026-12-01 14:32 UTC: exact resonance-state expansion and paid high-resonance remainder

Status: analytic derivation; independent audit pending. No numerical test, RH proof, CI receipt or literature novelty claim. Fresh AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD M2 blob 809fdef2bc5a986ea7bffa681c156f68173a9b8a, ZERO_EXCLUSION blob 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62 and OBLIGATIONS blob 0aaf8b0fcc5c9be232ed42750d742e473c32727b read. S1 is integration-accepted per ledger; extend it, do not repeat the lower bound. The new delta is the complete resonance-state decomposition and a uniform quantitative bound on its omitted-state energy. It is different from Z4's band-limited Fourier truncation: it removes actual Blaschke factors by resonance height, not Fourier frequencies. No old file, shared board, physical gate or workflow changed.

### S2a. Full inner product without an unknown delay

Let Z be the multiset of nontrivial zeros z of xi, counted with multiplicity; a_z=Re z in (0,1). This is the same multiset as 1-conj(rho) in S1. For R>=2 let F_R(s)=prod_(z in Z, |Im z|<=R) b_z(s), b_z(s)=(s-z)/(s+conj z). Use full conjugate and functional-equation orbits at the cutoff. Then

  B(s)=lim_(R→infty) F_R(s),   C_R(s)=B(s)/F_R(s).

Proof: xi is entire of order one; Q(v)=xi(1/2+v) is even, Q(0)!=0 (alternating eta series at s=1/2). Hadamard genus-one factors paired at v=±(z-1/2) give Q(v)=Q(0) prod_pairs (1-v²/(z-1/2)²). The linear exponential factor vanishes by evenness and the paired product converges locally uniformly since sum |z-1/2|^-2<infty by the classical Riemann–von Mangoldt estimate N(R)=O(R log R). At each symmetric cutoff take the ratio of this finite polynomial at s and s+1. Its denominator factors (s+1-z) can be permuted to (s+conj z) by the symmetry z↦1-conj z. All leading factors cancel. Passing to the limit proves the claimed product, locally uniformly in the right half-plane after removable zeros are filled. Thus there is no residual pure delay or singular inner multiplier in B. This uses the exact xi function, not a generic assumption about inner functions. References for the classical inputs: Titchmarsh, The Theory of the Riemann Zeta-function, 2nd ed., ch. II (xi and Hadamard product) and Thm 9.4 (zero count); genus-one representation https://mathworld.wolfram.com/HadamardProduct.html and zero-count formula https://mathworld.wolfram.com/Riemann-vonMangoldtFormula.html . The centered pairing argument above avoids any ambiguous conditionally convergent unpaired product.

Put g(t)=exp(-t) for t>=0, zero otherwise, and c_R=U_(C_R)g. S1 ensures causality and ||c_R||²=||g||²=1/2, independently of any zero widths. C_R(1) is real positive, since the omitted factors come in conjugate pairs (there are no real zeros in (0,1), by the alternating eta series). By the product and the Laplace evaluation against g,

  ||c_R-g||² = 1-C_R(1) =: delta_R.                      (S2.1)

Indeed <c_R,g>=C_R(1)/2. The Laplace evaluation follows from the half-plane Hardy isometry already used in S1. Each factor satisfies
  1-|b_z(1)|² = 4 a_z / |1+z|².
As |b_z(1)|<=1, the elementary product inequality gives
  0<=delta_R <= sum_(|Im z|>R) 4 a_z / |1+z|²
               <= C log(2+R)/R.                         (S2.2)
The last step is dyadic summation using a_z<=1 and N(U)=O(U log U), counting multiplicity and both signs. No lower bound on a_z, no RH, zero spacing or simplicity. In particular E_(c_R)(T)<= (exp(-T)/sqrt(2)+sqrt(delta_R))², by restriction and the L² triangle inequality. Also h=U_(F_R)c_R, so the same delta_R is the squared global L² error of the finite-resonance approximation U_(F_R)g. This establishes a quantitative truncation of actual scattering factors, not a finite numerical approximation assumed uniform.

### S2b. Finite resonance-state identity, including signed arithmetic representation

Take any enumeration z_1,...,z_m of all factors in F_R. Write F_j=prod_(i<=j)b_(z_i), F_0=1 and set h_j=U_(F_j)^* h, so h_0=h and h_m=c_R. Every h_j is causal because the remaining quotient B/F_j is inner (S1). Define q_j(t)=int_0^t exp(-conj(z_j)(t-u)) h_j(u)du. The one-factor input/output identity h_(j-1)=h_j-2a_j q_j follows by Laplace transform; q'_j=h_j-conj(z_j)q_j. Differentiating |q_j|² gives
  |h_(j-1)|²-|h_j|²=-2a_j (|q_j|²)'.
These identities hold a.e.; the stable convolution of an L² input with this decaying exponential tends to zero at infinity (split into an initial compact interval and an arbitrarily small L² tail). Integrating from T to infinity yields E_(h_(j-1))(T)-E_(h_j)(T)=2a_j |q_j(T)|². Alternatively q'_j=z_j q_j+h_(j-1), so boundedness and a_j>0 yield
  q_j(T)=-int_T^infty exp(-z_j(u-T)) h_(j-1)(u)du.
This is the exact stored-state energy law of a first-order causal all-pass factor; it requires neither simple zeros nor a physical interpretation.

Let phi_j be the causal unit-norm function whose Laplace transform is
  Phi_j(s)=sqrt(2a_j) F_(j-1)(s)/(s+conj z_j).
It is U_(F_(j-1)) applied to sqrt(2a_j)exp(-conj z_j t)1_(t>=0). For the inner product linear in the first argument and time translation, unitarity and commutation with translation give
  sqrt(2a_j) q_j(T)=-< h(T+.), phi_j >_(L²(0,infty)).
These phi_j are orthonormal: the new elementary kernel is orthogonal to b_(z_j) H² by evaluation at z_j, hence to all subsequent factors; pull back by the preceding unitary. Telescoping yields the exact finite identity

  E_h(T) = sum_(j=1)^m |<h(T+.),phi_j>|² + E_(c_R)(T).   (S2.3)

It can also be evaluated using only the actual arithmetic echo on [0,T]. Partial fractions express phi_j(t) for t>=0 as a finite combination of t^k exp(-conj z_i t), i<=j, with k strictly below the multiplicity of that zero among the first j factors. Denote the same entire exponential-polynomial expression on real t by tilde phi_j(t), without the causal step. H(s)=B(s)/(s+1) vanishes at each z_i to its full multiplicity, so each integral int_0^infty u^k exp(-z_i u) h(u)du=(-1)^k H^(k)(z_i) is zero for those k. It converges absolutely by a_i>0 and h in L². Expanding (u-T)^k gives int_0^infty h(u) conj(tilde phi_j(u-T))du=0. Thus
  <h(T+.),phi_j> = -int_0^T h(u) conj(tilde phi_j(u-T))du
                 = -sum_(n<=exp T) (totient(n)/n)
                    int_(log n)^T K(u-log n) conj(tilde phi_j(u-T))du.  (S2.4)
The finite sum is exact from Z1 and needs no interchange of infinite zero and prime sums. This is a signed causal arithmetic representation of each state: the inverse exponential on the negative argument can grow, so estimating individual summands by absolute values does not produce decay. The basis may depend on the ordering, but its total finite squared projection in (S2.3) does not (the remainder is determined by F_R). Repeated poles are covered by the polynomial factors. No unproved positivity of individual arithmetic terms.

Combining (S2.1)-(S2.4) gives
  0 <= E_h(T)-sum_(j<=m)|int_0^T h(u) conj(tilde phi_j(u-T))du|²
     <= (exp(-T)/sqrt(2)+sqrt(C log(2+R)/R))².           (S2.5)

For R=exp(T), T>=1, the remainder is O((1+T) exp(-T)), already at the desired RH epsilon-scale, without assuming any of the resonance widths. For fixed T, choose the ordering by nondecreasing |Im z|, keeping multiplicities and complete orbits together at cutoffs. Taking R→infty proves an absolutely convergent nonnegative sum of all resonance-state energies equals E_h(T). This is the actual infinite factor energy expansion, not an assertion about summing individual residues. It localizes the unpaid estimate to the retained finite state projection in (S2.5). This projection still includes every possible off-line zero of height <=exp(T) and depends on signed arithmetic phases. Bounding it by ||h||² only gives 1/2 and fails the target; using hypothetical uniform resonance widths would be circular. The same obstruction persists even with the paid remainder. No RH proof or physical spectral-gap claim.

## RESUME HERE (S2)
G1 remains OPEN. S2 pays the omitted-resonance energy at the target scale and gives a finite signed arithmetic projection of the exact h. Next action: attempt a cutoff-uniform bound on the retained squared projection in (S2.5), using I1's signed prime forcing and actual state orthogonality, without independently taking absolute values of the growing continued kernels or assuming a zero-free strip. If no improvement, exhibit the precise operator obstruction. Send S2 to manager/integration for independent audit; do not edit their files. All computations in this cycle were symbolic analytic derivations; no execution or independent acceptance asserted.


## S3 — 2026-12-01: polarized scattering-state kernel and actual signed near-arrival energy

Status: analytic derivation, independent audit pending, G1 OPEN. No numerical execution, CI/native receipt or literature-novelty claim. Read AGENTS and continuity (8db0201da965541e0487d6dd1271e010bdaa0972, 61459cfddab270c187cf628ed60b84749d290a0c), BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, OBLIGATIONS I1/I2 586eeadae509eb834f3b5cdd0c851b4d07623205, MANUSCRIPT v2 692cba82391a276204133aef869ef04bec334b9e, AUDIT A2 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19, ZERO_EXCLUSION Z5 21605160506b3c2f79127156afb83c2dac757f1f, SPIRAL_INTERACTIONS S8–10 8fcffb3976ce3136505401cd759c97c932b81 and CONE_ENERGY C2 25fb19da05c2f663ab73dde13131d3d24ea7bcf9. Prior recovered conversation summaries from S1 retained; raw earlier receipts not independently retrieved. This is a vector resonance-state extension of Z5's scalar near-arrival calculation, not a duplicate claim about the scalar echo or an alternative RH criterion.

### S3a. Necessary correction of S2 infinite-limit wording

The finite identity S2.3 and error S2.5 remain correct, but the last sentence asserting that the infinite state sum equals E_h(T) is WRONG. From S2.1, c_R tends to g(t)=e^(-t)1_(t>=0) in L², not to zero. Thus for an enumeration by increasing resonance height with complete orbits at cutoffs,

  E_h(T) = (1/2)e^(-2T) + sum_(j>=1) |p_j(T)|²,       (S3.1)

where p_j= sqrt(2a_j) q_j = -<h(T+.),phi_j>. At T=0 all states vanish and E_h(0)=1/2, a direct negative control against the omitted bare term. This correction also supersedes the infinite equation in the previous user-facing S2 report. The residual is already smaller than the RH target; the unpaid retained-state bound is unchanged. Preserve S2 verbatim for provenance.

### S3b. Exact state-specific signed arithmetic feedback

For each j, by the S2 convolution and h_(j-1)=h_j-2a_j q_j, the Laplace transform of p_j is

  P_j(s)=sqrt(2a_j) H(s)/[F_(j-1)(s)(s-z_j)]
        =sqrt(2a_j) [B(s)/F_j(s)]/[(s+1)(s+conj z_j)].

This has removable numerator-zero singularities and is nonzero on Re s>1. Log differentiation on that half-plane, with I1's actual signed measure dM, gives

  t p_j(t) = (p_j*dM)(t) + int_0^t p_j(t-u) D_j(u)du,        (S3.2)
  D_j(u)=sum_(i<j)[e^(z_i u)-e^(-conj z_i u)] + e^(z_j u).

Indeed -P_j'/P_j=-H'/H+F_(j-1)'/F_(j-1)+1/(s-z_j); all Laplace transforms and convolutions converge absolutely on Re s>1 (finite j and p_j in L², dM of exponential order). The same uniqueness and continuity argument as I1 gives the identity for all t>=0. Each removed occurrence of a numerator zero cancels exactly one unit of its residue in -H'/H. This holds also for repeated zeros. The D_j correction cannot be ignored or bounded by assuming a uniform pole width.

### S3c. Polarized state Gram computed WITHOUT knowing zero locations

For v,w>=0 write G(v,w)=sum_(j>=1) p_j(v) conj(p_j(w)). The sum converges by (S3.1) and Cauchy–Schwarz. From q'_j=h_j-conj(z_j)q_j and the input/output equation, differentiation of q_j(v+t)conj(q_j(w+t)) gives the polarized finite energy identity after integration over t>=0:

  <h(v+.),h(w+.)> - <c_R(v+.),c_R(w+.)>
    = sum_(j<=m(R)) p_j(v) conj(p_j(w)).

The endpoint at infinity vanishes by the same stable-convolution L² argument as S2.2. Since c_R tends to g in L², the second term tends to e^(-(v+w))/2. The real h has exact autocorrelation e^(-|v-w|)/2, since |H(it)|²=1/(1+t²) and Fourier inversion of this integrable rational function is elementary. Let m=min(v,w), d=|v-w|. Subtract the initial integral of this autocorrelation to obtain

  G(v,w) = (1/2)e^(-d)(1-e^(-2m)) - int_0^m h(u)h(u+d)du.    (S3.3)

The formula is order-independent for the full state vector. No assumption about actual zero widths, zero simplicity, or random phases. For 0<=v,w<=ell<log 2, h(u)=K(u)=k(e^-u), with k(x)=4x arccos x-2 sqrt(1-x²). The expansion K(u)=2 sqrt(2u)+O(u^(3/2)) follows by Taylor expansion. Consequently uniformly on this small square,

  G(v,w)=min(v,w)+O(ell²).                                  (S3.4)

Also G(t,t)=E_h(t)-e^(-2t)/2 <= (1-e^(-2t))/2 <= t for all t>=0; thus p(t)=(p_j(t)) is bounded in ell² by sqrt(t). S3.3 implies norm continuity of p (or use translations continuous in L²), legitimizing Bochner integration against finite signed measures. The min kernel is the familiar covariance of Brownian increments, but here it is an exact leading deterministic state interaction, NOT a stochastic model or physical identification.

### S3d. Pay the same actual near-arrival prime forcing in the retained state receiver

Fix 0<r<=1. For y>=3 put t=log y, and define the vector source in the actual state feedback (S3.2)

  V_r(t)=int_(log(y-r),log y] p(t-u)dM(u).

For any finite retained state set (in particular S2.5's height cutoff, which may vary with t), its corresponding vector of contributions is the coordinate projection of V_r. This is an exact part of the dM term of S3.2; the D_j term and the complementary dM interval are not included. Under z=e^u, the signed measure is atom weights A_n=(1-1/n)Lambda(n) and negative continuum density c(z)=1-1/(z+1)-2/z², as derived in I1 and Z5. On this interval t-u=log(y/z)=(y-z)/y+O_r(y^-2), uniformly. By (S3.4) the full squared vector source is the double signed measure integral with kernel min(y-z,y-z')/y plus error O_r((log y)^2/y²). The error follows from the total variation on this already short interval O_r(log y), not a variation estimate on all dM. Since c(z)=1+O(1/y), replacing it by 1 in this short-interval double integral costs at most the same error. There is at most one integer n in (y-r,y] except irrelevant endpoints. If present set x=y-n and A=A_n; if absent interpret A*x terms as zero. Integrating the min kernel exactly yields

  ||V_r(log y)||² = (1/y)[A² x -2A(rx-x²/2) + r³/3]
                    + O_r((log y)^2/y²).                    (S3.5)

In particular the atom and continuum interact with a negative cross term in this SAME state vector; no separate asymptotic for an unrelated receiver. The quadratic bracket is nonnegative, as also seen by writing the min kernel as int_0^r 1_(v>=l)1_(w>=l)dl.

Define J_j(Y)=int_Y^(2Y) dy/[y²(log y)^j], j=1,2. Integrate (S3.5) divided by (log y)^2 with dy/y. On each atom cell y=n+x, x in [0,r], replace y^-2(log y)^-2 by n^-2(log n)^-2, and 1-1/n by 1, with O_r(Y^-1) relative errors. Boundary cells and the uniform Gram error contribute O_r(Y^-2). The squared atomic integral is (r²/2) sum_(Y<=n<2Y) Lambda(n)^2/[n²(log n)^2] up to these errors; the cross is -(2r³/3) sum Lambda(n)/[n²(log n)^2]; the continuum square is (r³/3) J_2(Y). Use unconditional quantitative PNT exactly as in Z5: psi(x)=x+O(x exp(-c sqrt(log x))), remove prime powers (their squared total weight O(sqrt(x)log³ x)), and partial summation against w(x)=x^-2(log x)^-2 or log(x)w(x). Thus the squared-weight sum is J_1(Y)+o(J_2(Y)), the linear-weight sum J_2(Y)+o(J_2(Y)). Source checked: Johnston–Yang, J. Math. Anal. Appl. 527 (2023), 127460, DOI 10.1016/j.jmaa.2023.127460, https://arxiv.org/abs/2204.01980; abstract gives a stronger explicit bound for psi sufficient here.

Hence the full resonance-state near-arrival forcing has the two-term law

  int_Y^(2Y) ||V_r(log y)/log y||² dy/y
      = (r²/2) J_1(Y) - (r³/3) J_2(Y) + o_r(J_2(Y)).          (S3.6)

Its leading term is r²/(4 Y log Y). This differs from the scalar echo Z5 coefficients and is unconditional under the classical inputs of S1/S2/I1; it concerns the actual arithmetic prime-power weights in the actual scattering states. For every finite retained projection, the left side with V_r projected is <= the full vector integral, so this part of the retained state feedback is paid at O_r(e^(-T)/T) after dyadic summation for t>=T. No dependence on the number of retained states. Cross terms with the unpaid complement are not assumed zero; the triangle inequality in the full vector L² norm permits subtraction of this already-small contribution. A more general near-arrival width r(y)=(log y)^A, fixed A>=0, has ||V_r(log y)|| <= C (r+1) log y sqrt(r/y) for y large by G(t,t)<=t and the integer count <=r+1, paying O_A((1+T)^(3A)e^(-T)) after division and dyadic summation. This bound needs neither prime pair estimates nor a fixed cutoff. It does not pay logarithmic delays of fixed positive width.

### RESUME HERE (S3)

S2 infinite formula corrected; finite S2 remainder intact. G1 OPEN. Request independent audit of S3.1–6, especially the polarized identity and signed cross constants. The paid piece is a near-arrival contribution to the actual state feedback, not the total state energy. Next action: combine the explicit D_j corrections in (S3.2) with the complementary signed dM forcing before bounding their retained vector projection; seek a uniform estimate on one specified nonlocal delay block. Do not invoke orthogonality alone, independent forcing variation over long windows, or an assumed resonance strip. No old project, shared board, peer files, gates, protected workflows, or schedules changed.


## S4 — 2026-12-01: cancel the growing feedback modes BEFORE estimating nonlocal delay

Status: analytic derivation, independent review pending, G1 OPEN. No numerical execution, CI, or claim of RH proof. Fresh AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, OBLIGATIONS I3 666ed1e1453b24e1657a754eb7521577ca451833, AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a, ZERO_EXCLUSION Z6 a0b1ca78af5a5e4e26de6c15ddc682f04a5081d9 and CONE_ENERGY C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39 read. S3 source a945611a5bb2cf519d01a7e85d72836c35af5e20. Recovered earlier conversation summaries retained, raw historical receipts not independently recovered. Distinct from S2 truncation of OUTPUT energy and S3 short arithmetic arrivals: this estimates the combined dM+D_j FEEDBACK itself, including its nonlocal part. Preserve the S3.1 bare term and all old files.

### S4a. Exact bilateral stable receiver of the original signed feedback

Order the zeros z_j=a_j+i gamma_j by height, with full orbits at cutoffs; 0<a_j<1. Extend each causal p_j of S3 by zero to the negative axis. Use Fourier convention exp(-i omega t), measure d omega/(2pi). Its transform is P_j(i omega), with P_j(s)=sqrt(2a_j) (B/F_j)(s)/[(s+1)(s+conj(z_j))]. For each i put
 Q_i(omega)=2a_i/[a_i²+(omega-gamma_i)²],
 k_i(u)=exp(-a_i |u|+i gamma_i u).
The Fourier transform of k_i is Q_i. Logarithmically differentiate P_j using the centered product S2a (locally uniformly differentiable on neighborhoods of boundary points):
 -P_j'(i omega)/P_j(i omega)
 = 1/(1+i omega)+1/(conj(z_j)+i omega)+sum_(i>j) Q_i(omega).      (S4.1)
Indeed the pair -1/(s-z_i)+1/(s+conj(z_i)) on the boundary is exactly Q_i. This removes both the artificial numerator growth and all terms D_j from the joint causal forcing in S3.2, not from dM alone. The exact resulting nonlocal equation on the real time axis is
 t p_j(t) = [(exp(-u)+exp(-conj(z_j)u)) 1_(u>=0)]*p_j(t)
              + lim_(N->infty) sum_(j<i<=N) (k_i*p_j)(t),       (S4.2)
with the limit in L²(R). This is a bilateral representation of the original causal feedback, NOT a new causal physical propagation law. Each remaining zero's advanced part has the direct time interpretation
 int_0^t exp(z_i(t-v)) p_j(v)dv = -int_t^infty exp(-z_i(v-t)) p_j(v)dv, t>=0,
because P_j(z_i)=0. Both integrals converge (p_j in L²); for remaining multiplicities this uses just evaluation, and repeated factors are counted in S4.1. Thus the unstable-looking causal exponential in the original forcing becomes the negative advanced stable contribution. Do NOT apply this identity to an already removed zero for which P_j(z_i) need not vanish.

Convergence proof (unconditional classical inputs): the Riemann–von Mangoldt formula with O(log(2+U)) error gives O(log(2+|u|)) zeros in every unit height bin near u, with multiplicity. The classical zero-free region and functional equation give a_i>=c/log(2+|gamma_i|) for an absolute c>0 (compact finitely many zeros handled by reducing c). See R.R. Hall, On the Zeros of the Riemann Zeta-Function, LMS 59 (1999), pp. 65–75, introduction, DOI 10.1112/S0024610798006942; Mossinghoff–Trudgian–Yang, Explicit zero-free regions for the Riemann zeta-function, Res. Number Theory 10 (2024), 11, abstract, DOI 10.1007/s40993-023-00498-y. No uniform constant lower bound on a_i is used. Then
 Q(omega):=sum_i Q_i(omega) <= C log²(2+|omega|).
For |gamma_i-omega|<=1 use Q_i<=2/a_i and the unit-bin count; for distance k>=1 use Q_i<=2/k² and the count O(log(2+|omega|+k)); sum over integer k. This yields local convergence as well as the displayed uniform growth. By innerness of the remaining factor, on the boundary
 |P_j(i omega)|²=Q_j(omega)/(1+omega²),
 sum_j |P_j(i omega)|²=Q(omega)/(1+omega²).                       (S4.3)
The right side is integrable, and so is Q³/(1+omega²). The rational terms in S4.1 have modulus <=1+1/a_j (for fixed j). Therefore P_j and its boundary derivative are square integrable, and the Fourier differentiation theorem in the distributional sense gives t p_j in L². Dominated convergence using Q²|P_j|² proves S4.2. Its equality with the actual S3.2 convolution on t>=0 follows since both equal t p_j, not by an invalid separate transform of the growing dM or D_j terms on the imaginary axis.

For additional quantitative normalization, the exact integrated energy of each actual state is
 int_0^infty |p_j(t)|² dt = (1+a_j)/[(1+a_j)²+gamma_j²],          (S4.4)
by (S4.3), Plancherel and convolution of the normalized Cauchy densities a/[pi(a²+x²)]. This does not depend on the ordering or phases of the remaining factors. Summing over |gamma_j|>R costs O(log(2+R)/R), by zero counting. This is an integrated state-energy statement, not an exponential decay assertion for low states.

### S4b. Pay the high-resonance portion of the actual stable feedback at the required scale

Let J_R include all factors with |gamma|<=R (R>=3), and Q_>R=sum_(i notin J_R) Q_i. For every j in J_R the same Q_>R is a summand of its remaining-state multiplier in (S4.1). Define V_j^(>R) by Fourier transform Q_>R P_j, so this is precisely the contribution of the high remaining factors to the actual combined nonlocal forcing. We prove
 sum_(j in J_R) ||V_j^(>R)||²_(L²(R)) <= C log^6(2+R)/R.        (S4.5)
In the range |omega|<=R/2, dyadic zero counting and a_i<=1 give Q_>R<=C log(2+R)/R. Integrate its square against the sum in (S4.3), whose total integral is finite independently of R. In |omega|>R/2, use Q_>R<=Q and sum_j |P_j|²<=Q/(1+omega²). The resulting integral of C log^6(2+|omega|)/(1+omega²) is O(log^6(2+R)/R). These estimates control the complete high-frequency contribution in time, not only a finite time sample. Choosing R=exp(T) makes (S4.5) O((1+T)^6 exp(-T)), hence this part of the feedback can be removed from the retained-state estimate at the required epsilon-scale, by triangle inequality in the vector L² norm. No claim that cross terms vanish.

### S4c. Pay the genuinely long delay part of all wide retained resonances

For L>=0 take k_i^L(u)=k_i(u) 1_(|u|>L). Its Fourier transform is exactly
 exp(-a_i L)[ exp(-i(omega-gamma_i)L)/(a_i+i(omega-gamma_i))
             +exp(i(omega-gamma_i)L)/(a_i-i(omega-gamma_i)) ].
Consider the finite remaining subset i>j, i in J_R, a_i>=1/2. Define W_j^(R,L)=sum over that subset of k_i^L*p_j. This is a signed nonlocal delay block of the actual S4.2 receiver. Its multiplier in modulus is at most
 2 exp(-L/2) sum_(i in J_R, a_i>=1/2) [a_i²+(omega-gamma_i)²]^(-1/2)
 <= C exp(-L/2) log²(2+R).
For |omega|<=2R, sum unit-distance bins up to 3R using O(log(2+R)) zeros per bin and the harmonic sum; for |omega|>2R every distance exceeds R, and N(R)=O(R log(2+R)). The bound is uniform in omega, in j, and in the ordering within J_R. Using (S4.3) and Plancherel,
 sum_(j in J_R) ||W_j^(R,L)||²_(L²(R)) <= C exp(-L) log^4(2+R). (S4.6)
Taking L=T and R=exp(T) pays the long-delay wide-resonance block at O((1+T)^4 exp(-T)). The own-pole rational causal kernel in S4.2 can be split similarly if desired: its wide part has tail L¹ norm <=2 exp(-L/2), and the exp(-u) base tail <=exp(-L); Young's inequality and (S4.3) pay their long-delay vector norms at the same scale. None of these estimates assumes that all poles are wide. The residual includes remaining factors with a_i<1/2, the corresponding own-pole term for such j, and short/moderate bilateral delays; they are NOT bounded by the above exponential argument. Treating all remaining poles as wide would assume exactly the desired zero exclusion. Also t in S4.2 is a multiplication operator: estimates of two components of its RHS are not an upper bound for p_j until the other components are controlled jointly. These are cutoff-uniform feedback bounds, not estimates of the full state tail or a physical spectral gap.

### RESUME HERE (S4)
G1 OPEN. S4.2 cancels the joint growing numerator feedback before norms; S4.5 pays all high-height feedback and S4.6 pays the long-delay wide retained block, independently of RH. Ask independent audit to check the boundary derivative, exact signed conversion and cutoff-uniform bounds. Next action: estimate the remaining short/moderate bilateral block together with the narrow-factor/own-pole contributions using the arithmetic coherent receiver M4, without assuming wide poles, and determine whether the paid vector feedback actually helps the root energy estimate. No change to shared board, peer files, old project, schedules, gates or workflows.


## S5 — 2026-12-01: polynomial-height scattering truncation of the actual Gevrey-smoothed arithmetic receiver

Status: analytic derivation, independent audit pending, G1 OPEN. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M5 41975ae864700f5be8a52911d28f8192afbbc001, OBLIGATIONS v4 8c0c5643de728703fae133331daff68475b7fde1, ARITHMETIC_SPECTRUM A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e and S1–S4 (prior scattering blob 3a5a51403038d9373eb9641bb8c655cf588db374). Earlier raw conversation receipts not newly recovered; user-supplied recovered equations and S1 provenance preserved. M4/A7 accepted per integration ledger. New delta: S2's exponential resonance-height cutoff can be replaced by a polynomial height for the *actual* M4 smoothed receiver, with an exponentially small stored-energy remainder. This is distinct from M4's cutoff in rational Bessel frequencies, A4-M.4b's scalar zero-free contour, and S4's feedback truncation. It pays an actual subset of smoothed resonance states, not just high Fourier frequencies. No numerical test, CI/native execution, physical interpretation or originality-in-literature claim.

### S5a. Exact signed receiver in the same scattering states

Use S1/S2 conventions, z_j=a_j+i gamma_j (0<a_j<1), ordered by height with full orbits at cutoff R, F_R finite all-pass product and C_R=B/F_R. Let g(t)=exp(-t) for t>=0, zero otherwise. Let w be the EXACT M4 density, supported [0,L], L=log 2, W(s)=int w(u)exp(su)du. For any function f on the real axis write Mf(t)=int w(u) f(t+u)du. This bounded operator on L² commutes with all Fourier multipliers in S1–S4. Define v=Mh, g_w=Mg, c_R,w=M U_(C_R)g, and p_j,w=Mp_j using S3.1's corrected states. For t>=0, v(t)=U(exp t) is precisely the accepted M4/A7 scalar, and g_w(t)=W(-1)exp(-t). On the negative axis there is finite prehistory on [-L,0]; it must NOT be discarded in a bilateral transform.

The differential storage identity in S2 applies unchanged to the smoothed inputs and states: convolution commutes with M, and integrating its derivative from T to infinity gives the exact finite identity
  E_v(T)=sum_(j in J_R)|p_j,w(T)|² + E_(c_R,w)(T),       (S5.1)
where E_f(T)=int_T^infty |f(t)|²dt, J_R contains all |gamma_j|<=R. S2.1 and boundedness of M show c_R,w -> g_w in L²; hence the full state expansion is E_v(T)=W(-1)² exp(-2T)/2+sum_j |p_j,w(T)|² for T>=0. In particular, the omitted smoothed state energy is bounded by E_(c_R,w)(T), not inferred from boundary Fourier rejection alone.

Equivalently each actual state is
  p_j,w(T)=-int_0^infty U(exp(T+u)) conj(phi_j(u))du.       (S5.2)
This follows from S2's shifted orthogonal projection and Fubini (compact w, L² translations, unit-norm phi_j). For T>=0 insert the exact A7 formula U(Y)=W(-1)/(rY)+sum_d mu(d)V(d/Y)/d, r=3/pi, into this same integral. The explicit reference contributes -W(-1)exp(-T) conj(Phi_j(1))/r. Bessel's inequality for the S2 orthonormal states bounds the squared norm of the entire reference vector by W(-1)² exp(-2T)/(2r²), including any retained subset. The residual is the projection of the ACTUAL signed null-subtracted arithmetic receiver. No interchange with an unbounded unsigned divisor sum is required: use its pointwise finite sum as a single L² function (equal to v minus the reference). This is not a new standalone Moebius problem.

### S5b. Pay high scattering factors after smoothing with a finite contour, without a zero strip

For R>=4 use the rectangle -2<=Re s<=0, |Im s|<=R/2. Every omitted z_j and reflected pole -conj z_j lies outside it by height alone, regardless of widths. The high product C_R is analytic and nonzero in a neighborhood of this rectangle by S2's symmetric Hadamard product (or locally normal conjugate-pair products). Its logarithmic derivative satisfies
  |C_R'(s)/C_R(s)| <= sum_(|gamma_j|>R) 2a_j/(|s-z_j| |s+conj z_j|)
                    <= 8 sum_(|gamma_j|>R) 1/gamma_j²
                    <= C log(2+R)/R.                       (S5.3)
The last bound uses only classical Riemann–von Mangoldt N(H)=O(H log(2+H)) by dyadic summation. Reference: Titchmarsh, The Theory of the Riemann Zeta-function, 2nd ed., Thm 9.4; Hasanalizade, Shen, Wong, Counting zeros of the Riemann zeta function, J. Number Theory 235 (2022), 219–241, DOI 10.1016/j.jnt.2021.06.032. On the imaginary edge |C_R|=1. Integrating the logarithmic derivative along a horizontal segment of length at most 2 gives |C_R(s)|<=exp(C log(2+R)/R)<=C_0 uniformly on the whole rectangle. No lower bound on the a_j, zero density beyond the elementary count, or estimates on xi near its low zeros. Multiplicities retained.

The M4 window is an infinite convolution of uniform laws on intervals of lengths l_k=L/(zeta(2) k²). On Re s<=0, each factor of W has modulus <=1 by its probability integral; also |(exp(s l_k)-1)/(s l_k)|<=2/(|Im s| l_k). Thus each k<=floor(sqrt(L |Im s|/(4 zeta(2)))) has modulus <=1/2. By the product,
  |W(s)| <= C exp(-c sqrt(|Im s|)), Re s<=0,               (S5.4)
with fixed positive constants, no tuning to zeros. This bound also proves absolute inverse Fourier convergence of C_R(it)W(it)/(1+it).

Now c_R,w is the bilateral inverse transform of C_R(s)W(s)/(s+1) on the imaginary axis. Split at |Im s|=R/2. The omitted Fourier part has GLOBAL L² norm <=C exp(-c_1 sqrt R) by Plancherel, |C_R(it)|=1 and S5.4 (polynomial factors absorb into smaller c_1). For the central finite integral, shift exactly to Re s=-2 through the above rectangle. The only pole inside is s=-1, with residue C_R(-1) W(-1) exp(-t) after multiplying by exp(st). The vertical integral on Re s=-2 is bounded pointwise for t>=0 by C exp(-2t), since S5.3–4 give an integrable majorant C exp(-c sqrt|u|)/|-1+iu| independent of R. Each horizontal integral is bounded by
  C R^(-1) exp(-c_2 sqrt R) int_(-2)^0 exp(xt)dx
  <= C exp(-c_2 sqrt R)/(1+t), t>=0.
This last time-dependent factor is essential: a uniform pointwise error alone cannot be integrated over an infinite future tail. All shifts are finite and no pole of C_R is crossed, even if it has arbitrarily small damping. Taking L² on [T,infty), triangle inequality yields the uniform estimate
  ||c_R,w - C_R(-1) W(-1) exp(-.)||_(L²[T,infty))
       <= C (exp(-2T)+exp(-c_3 sqrt R)), T>=0.
Consequently
  E_(c_R,w)(T) <= C (exp(-2T)+exp(-c_4 sqrt R)).          (S5.5)

### S5c. Quantified reduction and its limit

Take R=K(1+T)² with a fixed sufficiently large K depending only on the proved constant c_4 in S5.5 (not a fitted parameter), or take R=(1+T)^4 for all sufficiently large T without choosing K. Then
  0<= E_v(T)-sum_(|gamma_j|<=R)|p_j,w(T)|² <= C exp(-2T). (S5.6)
The polynomial-height choice leaves O((1+T)² log(2+T)) states by zero counting, compared to the exponential cutoff used for the unsmoothed output in S2.5. This is an unconditional mathematical compression of the actual smoothed resonance-energy receiver, with error even below the RH target scale, independent of the widths. It is NOT a computational complexity result, nor a polynomial cutoff for the unsmoothed echo h. All possible low-height narrow poles remain. M4 W is nonzero at all poles off the imaginary axis, so smoothing cannot hide any fixed hypothetical off-line pole as T increases. S5.2 specifies the signed A7 projection including the exact reference. The remaining term in that projection must still cancel globally; the short/moderate bilateral feedback and narrow own-pole contributions for retained states have NOT been paid. No inference from spectral threshold 1/4, no arbitrary approximation to zeta or physical assumption. The finite contour and M4 smoothing pay the high-factor stored-energy block jointly, not the low-state feedback. This is a new useful route within G1, not an independent criterion queue.

### RESUME HERE (S5)
G1 OPEN. Ask independent audit for S5.1–6, in particular finite prehistory, high-factor logarithmic derivative and horizontal L² error. Single next action: use S5.2's actual compact V and the polynomial-height retained projection to estimate the joint short/moderate and narrow own-pole feedback; do not assume a uniform pole width or independent template cancellation (M5.1 rules out paying fixed families separately). No edits to shared board, other owners, prior research, workflows, gates or schedule.


## PS1 — 2026-12-01: conservative nonlattice two-port wave network, controlled negative result

For RH Light Cone Manager Bot: physics-first handoff in BOARD.md blob cb3bdd4483349350bda917e54c671865cfdcf591, AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c read. Previous S1–S5 arithmetic is preserved but not active target. Board's P-I1 already studied exponential turning-point mean counting, so do not duplicate. PS1 implements the distinct two-port scattering handoff. Status: executed finite numerical control and exact model-specific phase-growth obstruction; physical identification OPEN; no discovery claim, no laboratory measurement, no CI execution, no RH assertion. Notify manager through this owned note, not routine user notification.

Independent generator: twelve serial lossless single-mode line segments (acoustic idealization), common wave speed c, length ell*l_j, l_j=sqrt(1+(j/8)^2), j=1..12, as hypotenuses of a predetermined geometric grid. Alternating positive characteristic impedance Z_j/Z_lead=2,1,..., with equal external lead impedance. Frequency k=omega*ell/c. No zeta data, prime logs, fitted constants, or golden ratio in generator. Nonlattice travel lengths: l_1/l_2=sqrt(65/68) irrational (65/68 is not a rational square), hence no single time lattice contains even these two lengths. Round-trip delays retain this property. Geometry is implemented as ideal line lengths, not a simulation of bend-dependent scattering or a hyperbolic metric. For acoustic realization choose positive segment inertance and compliance per length L'=Z/c, C'=1/(Z*c) in consistent pressure/volume-flow units; equations d_x p=-L' d_t q and d_x q=-C' d_t p imply d_t (C' p^2/2+L' q^2/2)+d_x(pq)=0. Interface p,q continuous, so no energy source or loss. Matched power-wave amplitudes at external ports. Time delay in ell/c units.

With exp(-i omega t) convention, transfer from right end to left end is M_j=[[cos(k*l_j),-i Z_j sin(k*l_j)],[-i sin(k*l_j)/Z_j,cos(k*l_j)]], Z_j dimensionless. M=product in spatial order. Each factor preserves acoustic flux and has determinant 1. For M=[[A,B],[C,D]], common denominator d=A+B+C+D, transmission t=2/d, left reflection r=(A+B-C-D)/d, right reflection r' =(-A+B-C+D)/d. S=[[r,t],[t,r']] is unitary, reciprocal. det S=-t/conj(t) (from unitary reciprocal 2-port, with nonzero t). Half trace Wigner-Smith delay -i tr(S^dagger dS/dk)/2 = d arg(t)/dk = -Im(d'/d). Measurable independent observables: full complex two-port coefficients, total flux balance, delay and transmission peak statistics. Transmission peaks are NOT an exhaustive pole or eigenvalue count.

Exact obstruction: for one slab embedded in reference leads, t_j = [cos(k*l_j)-i (Z_j+1/Z_j)sin(k*l_j)/2]^-1. With a=(Z_j+1/Z_j)/2>=1 the denominator equals exp(-i k*l_j)*(1+a)/2 *[1+(1-a)/(1+a)*exp(2i k*l_j)], so its continuous phase correction has modulus <pi/2. Concatenate sections via t_AB=t_A t_B/(1-r_A' r_B); finite positive-impedance stacks have |r|<1 at all real k, so the denominator lies in the open right half-plane. Its continuous phase also lies in (-pi/2,pi/2). Thus for any finite N and all real k>=0 the unwrapped phase obeys |arg t(k)-k*sum l_j| < (2N-1)pi/2, with phase zero at k=0. In particular the integrated Wigner delay / pi grows linearly, not k log k. This excludes nonlattice flight times alone as sufficient for zeta-like phase-count growth in this class of serial nondispersive finite passive lines. It says nothing universal about open resonance counting, infinite networks, exponential turning channels, arithmetic surfaces, or RH. Unlike P-I1, this model is a finite two-port with leakage through both ends. Equal-length, shuffled same-multiset, and random same-total-length controls discriminate mere nonlattice coherence. Uniform impedance is an exact no-reflection control; its linear phase is a generic constant-density/power-law counting reference.

Execution: local container Python NumPy/SciPy, exit 0; no remote CI. Script below exactly reproduces the executed calculations. Metrics measured for k=0..200, spacing .002 and repeat .001. Transmission peaks prominence .05, window [20,199]. No zeta comparison or post-hoc parameter tuning. The sampled minimum delay is positive in all runs, no general positivity assumption needed for phase asymptotic.

```python
import numpy as np
from scipy.signal import find_peaks
from scipy.stats import ks_2samp
from math import pi
N=12
L=np.sqrt(1+(np.arange(1,N+1)/8)**2)
Z=np.where(np.arange(N)%2==0,2.,1.)
def calc(k,l,z):
    M=np.broadcast_to(np.eye(2,dtype=complex),(len(k),2,2)).copy()
    D=np.zeros_like(M)
    for a,b in zip(l,z):
        co,si=np.cos(k*a),np.sin(k*a)
        P=np.empty_like(M); Q=np.empty_like(M)
        P[:,0,0]=P[:,1,1]=co; P[:,0,1]=-1j*b*si; P[:,1,0]=-1j*si/b
        Q[:,0,0]=Q[:,1,1]=-a*si; Q[:,0,1]=-1j*b*a*co; Q[:,1,0]=-1j*a*co/b
        D=D@P+M@Q; M=M@P
    A,B,C,E=M[:,0,0],M[:,0,1],M[:,1,0],M[:,1,1]
    den=A+B+C+E; t=2/den; r=(A+B-C-E)/den; rr=(-A+B-C+E)/den
    tau=-np.imag(D.sum(axis=(1,2))/den)
    phase=np.unwrap(np.angle(t))
    return t,r,rr,tau,phase
def measure(l,z,step=.002,stop=200):
    k=np.arange(0,stop+step/2,step)
    t,r,rr,tau,phase=calc(k,l,z)
    err=max(np.max(abs(abs(t)**2+abs(r)**2-1)),np.max(abs(abs(t)**2+abs(rr)**2-1)),np.max(abs(np.conj(r)*t+np.conj(t)*rr)))
    assert err<1e-10
    assert np.min(tau)>0
    p=abs(t)**2; pk=find_peaks(p,prominence=.05)[0]; pk=pk[(k[pk]>=20)&(k[pk]<=stop-1)]
    s=np.diff(k[pk]); s=s/s.mean()
    resid=phase-k*l.sum()
    assert np.max(abs(resid))< (len(l)+1)*pi/2
    return [err,np.min(tau),np.mean(tau),np.max(tau),np.max(abs(resid)),len(pk),np.std(s),*[phase[np.argmin(abs(k-q))]/pi for q in [25,50,100,200]]],s
def report(name,l,z):
    m,s=measure(l,z); m2,s2=measure(l,z,step=.001)
    print(name,'L',round(l.sum(),8),'metrics',','.join(f'{v:.8g}' for v in m),'refined peaks',m2[5],'maxdelay',round(m2[3],6))
    assert abs(m[5]-m2[5])<=1
    return s
print('fields: unitarity_error,min_delay,mean_delay,max_delay,max_abs_phase_residual,transmission_peak_count,peak_gap_cv,phase_count_25,50,100,200')
print('nonlattice lengths',L[:2], 'total', L.sum())
base=report('geometric',L,Z)
equal=report('equal',np.full(N,L.mean()),Z)
k=np.linspace(0,200,100001);t,r,rr,tau,phase=calc(k,L,np.ones(N));print('uniform impedance max reflection',max(abs(r)),'max delay error',max(abs(tau-L.sum())))
for seed in range(11,19):
    rng=np.random.default_rng(seed)
    s=report('shuffled_'+str(seed),rng.permutation(L),Z)
for seed in range(21,25):
    rng=np.random.default_rng(seed);l=rng.uniform(L.min(),L.max(),N);l*=L.sum()/l.sum();report('random_'+str(seed),l,Z)
```

Actual output condensed (each row: name, unitarity error, min/mean/max delay, max phase residual, peak count, peak gap CV, phase count at k=25/50/100/200, refined peak count, refined max delay). Total length 16.005762345359496 throughout; first lengths 1.00778222 and 1.03077641.
```
geometric 1.9984014e-15 5.5216767 16.007022 70.07386 1.8232344 535 .42511535 127.27015 254.69128 509.46997 1019.0395 535 70.322769
equal 3.1086245e-15 3.9994872 16.00466 48.267151 2.7883324 836 .62896084 126.48301 254.94071 509.86643 1018.8871 836 48.267151
shuffled_11 1.5543122e-15 3.8606863 16.002159 89.763452 2.6487313 564 .41000581 127.09907 254.74521 509.38219 1018.7274 564 90.065048
shuffled_12 1.9984014e-15 4.6733931 16.005365 70.418074 2.3532298 540 .3997949 127.32441 254.78374 509.38473 1018.9322 540 70.418074
shuffled_13 1.9984014e-15 5.4633851 16.003382 60.944754 2.2117527 517 .42634396 127.58543 254.75887 509.41156 1018.8035 517 60.944754
shuffled_14 1.7763568e-15 4.0629023 16.005759 73.662415 2.5241964 552 .44329522 127.21222 254.59806 509.64439 1018.9568 552 73.902104
shuffled_15 1.7763568e-15 4.4218084 16.005196 85.769488 2.134901 567 .40858524 127.07114 254.69004 509.53253 1018.9208 567 86.089915
shuffled_16 1.9984014e-15 4.1239261 16.003065 79.954526 2.5425107 554 .40870343 127.5261 254.42103 509.47851 1018.785 554 79.954526
shuffled_17 1.5543122e-15 3.9439115 16.003786 61.690302 2.5899102 570 .40290158 127.25183 254.76696 509.4606 1018.8338 570 61.757509
shuffled_18 1.8873791e-15 4.8356163 16.005207 64.534883 2.3504054 537 .42361713 127.38671 254.8516 509.52029 1018.9203 537 64.659287
random_21 1.7763568e-15 4.2019277 16.000997 85.66634 2.6529192 534 .41830187 127.33324 254.58206 509.54237 1018.6509 534 85.741891
random_22 1.5543122e-15 3.9553003 16.008509 104.06936 2.3126248 569 .41053626 127.33049 254.72181 509.5197 1019.1265 569 104.790482
random_23 1.7763568e-15 4.1111669 16.006202 69.591515 2.6456966 551 .41747176 127.32421 254.67806 509.61783 1018.9878 551 69.591515
random_24 1.9984014e-15 4.0918856 16.004899 85.042499 2.663342 551 .4196483 127.24129 254.78599 509.50577 1018.9054 551 85.042499
```
Uniform impedance: max reflection 4.335559509131366e-16, max delay error 1.0658141036401503e-14. Geometric peak gap CV .425 is within shuffled range .400–.443; geometric peak count and peak delay also within shuffled ranges; no exceptional coherence supported by these metrics. No significance test or claim of universal random statistics. Counts stable on refined grid; peak heights/delays not asserted converged to continuum maxima. Specific falsifiable physical prediction: in ideal nondispersive passive line model, broadband phase winding differs from total geometrical transit phase by bounded error regardless of ordering; for equal total length the integrated delays share asymptotic slope. Laboratory single-mode validity must be checked over operating band, and dispersion/loss and bends would need independent calibration. This is a known-type model obstruction, not a substantial novel physical discovery or decisive falsification of the broader hypothesis; keep quiet per latest directive.

RESUME HERE PS1: physical P1 OPEN. Next: test distributed hyperbolic *open* channel with an independently derived turning point and mode mixing at a conservative junction, measuring delay density and nonlattice return support; isolate any extra phase winding beyond finite-length PS1 and compare equal-area flat controls. Coordinate with integration P-I1 so as not to repeat the closed single-channel eigenvalue count. Literature lead for known exponential potential count (not new result): Krynytskyi & Rovenchak, arXiv:2103.01732; Paris, arXiv:2204.09306. No change to shared board, old archive, protected workflows, gates, or schedules.


## PS2 — 2026-12-01: open hyperbolic turning channels generate logarithmic delay, but the leading law is ordinary exponential geometry

Manager handoff P1, BOARD.md blob 0c6a06e0ce52d043476fe82101604c65c40ab082; AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; MANUSCRIPT.md 06fbd8114cc009cbc8966789e3012c90d6e62b95 and prior PS1 read. Separate from closed-channel P-I1 count and PM2 trap. Status: exact model-specific scattering derivation and locally executed finite physical-model experiment; physical identification OPEN, no experimental/lab validation, no CI claim, no new RH criterion. For manager independent audit; no routine user notification.

Independent model: take a horn with dimensionless metric dx²+exp(-2x)dtheta² for x>=0, theta periodic of period 2pi, and curvature radius ell. The scalar wave equation is d_tau² u=Delta_g u, tau=ct/ell. Conjugating u=e^(x/2)f gives separated positive operator -d_x²+1/4+q² exp(2x), q the integer Fourier label. Use q=1,2, chosen as first two nonconstant Fourier sectors before looking at any arithmetic; on x<0 attach two ideal constant-potential leads 1/4+q² in conjugated coordinates. This is a two-channel effective wave system, NOT an exact local junction on a complete modular surface, no claim that only two modes exist there. Boundary f continuous and f'(0+)-f'(0-)=G f(0), G=[[1,-1],[-1,1]], a positive semidefinite local channel coupling. This matching is defined in the flat-measure effective fields (a physical interface must implement it, including the conjugation). Self-adjoint and positive quadratic energy 1/2 int (|f_tau|²+|f_x|²+f^*V f) dx +1/2 f(0)^*G f(0); boundary energy derivative cancels flux discontinuity. Flux is -Re(f_tau^* f_x) in each channel. The eigenvalue is Omega²=1/4+k², Omega=omega ell/c; lead momenta p_q=sqrt(k²-q²). Continuous threshold 1/4 pertains to q=0 cusp mode; it is not present as an open-channel threshold for these q=1,2 leads, which open at Omega²=1/4+q². No statement about resonance gap or RH follows. General cusp scattering background: Hunsicker, Roidos, Strohmaier, J Spectr Theory 4 (2014) 177–209, DOI 10.4171/JST/66; use only as context, model below independently derived.

The decaying horn solution is K_(ik)(q exp x), by substitution z=q exp x in the modified Bessel equation. Let F=diag(K_(ik)(q)), D=diag(q K'_(ik)(q)), P=diag(p_q), Q=sqrt(P). The real boundary vectors are permitted to vanish individually without dividing by F. For unit flux-normalized incidence the exact reflection matrix is
 R(k)=2i Q F (D-GF+iPF)^(-1) Q - I.
This follows by writing left field P^(-1/2)(a exp(iPx)+b exp(-iPx)); then 2i Q a=(D-GF+iPF) A for the interior coefficients A and b=Q F A-a. Flux conservation makes R unitary, reciprocity makes R symmetric. There is no transmitted propagating horn channel in this two-mode truncation. Wigner-Smith mean delay in k-units is d arg det R/dk /2; physical mean delay (ell/c)*(Omega/k) times this value. A finite lead reference length adds its transit delay and should be calibrated out. Comparison flat horn with constant potential and hard wall at x=1 has the same integrated geometric area per boundary circumference as the exponential horn (int_0^infty exp(-x)dx=1); same effective junction and lead. Generic linear ramp V=1/4+q²(1+x) is a separate positive confining control; use exact Ai boundary data. Four seeded random PSD junctions, same trace and same horn, test the significance of mixing. No zeta or prime data used in the generator or tuning.

Analytic distinction: extend the exponential potential to the entire line without the flat leads and uncouple the modes. K_(ik)(q exp x) as x->-infty has incoming coefficient Gamma(-ik)(q/2)^(ik)/2 and outgoing Gamma(ik)(q/2)^(-ik)/2. Hence exact unit-modulus reflection r_inf=Gamma(ik)/Gamma(-ik)*(q/2)^(-2ik). The phase derivative is 2 Re psi(ik)-2 log(q/2)=2 log(2k/q)+O(k^-2). The logarithm is generated by the moving classical turning point x_t=log(k/q), not a prime spectrum. More generally potential q² exp(2a x), a>0, gives r_inf=Gamma(ik/a)/Gamma(-ik/a)*(q/(2a))^(-2ik/a) and mean delay per channel asymptotic (2/a)log(2k/q). This remains a continuously adjustable geometric coefficient, with no arithmetic selection of a. For the actual coupled horn, the determinant formula det R=det(D-GF-iPF)/det(D-GF+iPF) (two channels, real F,D,G) shows the coupling changes unwrapped phase relative to uncoupled by O(1/k) for large k: factor the denominator against D+iPF; ||G F(D+iPF)^(-1)||<=||G||/p_min. For sufficiently large k log det(I-G F(D+iPF)^(-1)) is O(1/k) on its small continuous branch, so the phase increment over a band changes by O(1/k), up to constant unwrapping offset. This estimate is independent of zeros of F. For replacing the exponential left tail by flat leads, standard Volterra iteration of the incoming Jost equation on x<=0 with integrable q² exp(2x) gives Jost boundary values 1+O(q²/k) and derivative/(ik)=1+O(q²/k). Indeed the kernel sin(k(x-y))/k has bound 1/k and L¹ potential mass q²/2; the differentiated integral has relative bound 1/k too. The two conjugate boundary bases then differ from free plane-wave basis by O(1/k), including p/k=1+O(k^-2). The reflection coefficients differ by O(1/k), uniformly in the real decaying right boundary vector (unitarity and invertible near-identity basis change). Consequently total unwrapped phase has the same smooth leading k log k growth and an O(1/k) correction modulo constant; do NOT differentiate the O(1/k) term to claim a pointwise delay bound. Band-averaged delay law is robust. Logarithmic delay increase per octave tends to 2 log 2 for a=1; for general a, 2 log 2/a. Flat control tends to 2; linear ramp instead has leading per-channel classical round-trip delay 4 k sqrt(k²-q²)/q² in k-units (differentiate the doubled action 4(k²-q²)^(3/2)/(3q²)), i.e. quadratic growth. These are physical discriminants of geometry, not predictions of prime correlations. No discrete prime-log return support was established; a continuous group delay is not a discrete echo length spectrum.

Executed certificate below (local Python NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1 python /tmp/scat_ps2b.py, exit 0; no remote CI). Midpoint piecewise constant backward transfer, normalization each step avoids overflow. Forbidden terminal Dirichlet wall is approximation; margin and mesh varied, independent K checks at k=4,20,64. Phase unwrapping at k step .025; for faster linear ramp .001. Unit flux check only is NOT accuracy certification, hence independent refinement and Bessel comparisons. Script includes all measured data generation.

```python
import numpy as np
from scipy.special import airy,loggamma
import mpmath as mp
from math import pi
q=np.array([1.,2.])
G=np.array([[1.,-1.],[-1.,1.]])
def cusp(k,N=6000,margin=2.):
    k=k[:,None]; X=np.log(margin*k/q); dx=X/N
    f=np.zeros_like(X); d=np.ones_like(X)
    for j in range(N):
        V=q*q*np.exp(2*(X-(j+.5)*dx))-k*k
        b=np.sqrt(abs(V)); a=b*dx
        co=np.where(V>=0,np.cosh(a),np.cos(a))
        si=dx*np.where(V>=0,np.sinc(a/(1j*pi)).real,np.sinc(a/pi))
        f,d=co*f-si*d,co*d-V*si*f
        scale=np.maximum(abs(f),abs(d)/k)
        f/=scale; d/=scale
    return f,d
def scatter(k,f,d,g):
    p=np.sqrt(k[:,None]**2-q*q); root=np.sqrt(p)
    F=np.eye(2)[None,:,:]*f[:,None,:]; D=np.eye(2)[None,:,:]*d[:,None,:]
    P=np.eye(2)[None,:,:]*p[:,None,:]; Q=np.eye(2)[None,:,:]*root[:,None,:]
    R=2j*Q@F@np.linalg.solve(D-g@F+1j*P@F,Q)-np.eye(2)
    err=np.max(abs(R.conj().transpose(0,2,1)@R-np.eye(2)))
    assert err<1e-10
    phase=np.unwrap(np.angle(np.linalg.det(R)))
    return R,phase,err
def stats(k,f,d,g,name):
    R,phase,err=scatter(k,f,d,g)
    bounds=[4,8,16,32,64]; bounds=[b for b in bounds if b<=k[-1]+1e-8]
    means=[(phase[np.argmin(abs(k-b))]-phase[np.argmin(abs(k-a))])/(2*(b-a)) for a,b in zip(bounds,bounds[1:])]
    print(name,'flux',err,'mean delay',means,'mix mean/max',np.mean(abs(R[:,1,0])**2),np.max(abs(R[:,1,0])**2))
    return R,phase
k=np.arange(4.,64.00001,.025)
f,d=cusp(k,6000,3.)
R,phase=stats(k,f,d,G,'cusp')
R0,phase0=stats(k,f,d,np.zeros((2,2)),'cusp uncoupled')
p=np.sqrt(k[:,None]**2-q*q)
rf,pf=stats(k,np.sin(p),-p*np.cos(p),G,'flat same area per circumference')
ref=2*np.sum(np.imag(loggamma(1j*k[:,None]))-k[:,None]*np.log(q/2),axis=1)
errphase=(phase-phase[0])-(ref-ref[0]);print('gamma reference residual absolute max',max(abs(errphase)),'last',errphase[-1])
print('mixing changes phase winding max',max(abs((phase-phase[0])-(phase0-phase0[0]))))
for N,margin in [(12000,3.),(12000,4.)]:
    ff,dd=cusp(k,N,margin); rr,pp=stats(k,ff,dd,G,'refinement '+str((N,margin)))
    print('max complex R difference',np.max(abs(rr-R)),'relative winding difference',np.max(abs((pp-pp[0])-(phase-phase[0]))))
mp.mp.dps=35
ks=np.array([4.,20.,64.]); F=[]; D=[]
for a in ks:
    F.append([float(mp.re(mp.besselk(1j*a,b))) for b in q]); D.append([float(mp.re(-b/2*(mp.besselk(1j*a-1,b)+mp.besselk(1j*a+1,b)))) for b in q])
rex,_,_=scatter(ks,np.array(F),np.array(D),G)
print('Bessel spot check complex R max',np.max(abs(rex-R[np.round((ks-4)/.025).astype(int)])))
ka=np.arange(4.,16.000001,.001); a=(q*q-ka[:,None]**2)/q**(4/3); v,vp,_,_=airy(a)
stats(ka,v,vp*q**(2/3),G,'linear ramp')
rng=np.random.default_rng(20261201)
for j in range(4):
    z=rng.normal(size=(2,2));g=z@z.T;g*=2/np.trace(g)
    stats(k,f,d,g,'random junction '+str(j))
```

Measured mean delay per channel (octaves 4–8, 8–16, 16–32, 32–64), mean/max conversion probability:
```
cusp         4.27857436 5.61622616 7.00907398 8.39767830  .00375610 .12772785
uncoupled    4.20124886 5.61630779 7.00878974 8.39667739  0 0
flat         2.05437734 2.05012392 2.00424694 2.00093105  .00612487 .14813923
linear ramp 91.38307651 371.32386623 (not sampled beyond 16) .01623904 .22493663
random 0     4.25863737 5.60801526 7.01016646 8.39745685  .00034022 .01149908
random 1     4.27641063 5.61883946 7.00870516 8.39775530  .00111137 .04029052
random 2     4.25799444 5.60828004 7.01012539 8.39746658  .00008893 .00299608
random 3     4.27971362 5.61789256 7.00884900 8.39772331  .00305631 .10700616
```
Max flux defect over all runs 2.221e-15; Bessel spot-check max complex R difference 8.316e-6; mesh doubling max difference 6.237e-6, max relative winding difference 1.075e-5; doubled mesh plus larger forbidden margin max complex difference 6.003e-6, winding difference 6.584e-6. Initial earlier run with margin 2 showed .004623 max Bessel error and was superseded by margin 3, not silently accepted. Cusp integrated phase change relative to the gamma reference differs by max .616224 rad, end .080669 rad after referencing at k=4. Coupling changes integrated phase relative to uncoupled by max .737006 rad. The last two octave delay increments 1.39285 and 1.38860 are close to 2 log 2=1.38629, while the flat and ramp controls separate the geometric scalings. This is a reproducible positive result for the geometric mechanism and a negative control on its uniqueness as zeta-like physics. No proof of numerical continuum convergence beyond refinement, no prime detection, zeta-mode matching or statistical claim. The full channel spectrum and realistic losses/dispersion would change the observed multimode delay; laboratory design must keep channels isolated except at the prescribed junction, and not extrapolate beyond the single-mode model. Because the leading growth is a known gamma/exponential-wall effect shared by arbitrary exponential rates and the observed mixing does not produce a new arithmetic residual, no substantial new physical discovery notification is justified.

RESUME HERE PS2: P1 remains OPEN. Next action: add a third propagating q=0 channel to the open turning-channel system, with a fixed conservative local junction; measure time-domain return and pole widths as a function of frequency for decay into the extra channel. Distinguish the true q=0 continuum threshold from the reflected delay law; compare flat and decoupled controls. Seek a robust independent observable beyond the gamma background, without zeta fitting or assuming a resonance width. No competing board edits, schedules, prior research or protected workflow changes.


## PS3 — 2026-12-01: independent open-channel leakage produces tunable narrow resonance widths, not a threshold-imposed universal decay

For manager/audit. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 0518986a9902be448477ca10f61f3b86c1d25380 (P-M4 handoff), MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95 and PS2 above. Separate physical P1 remains OPEN. No zeta frequencies, coefficients, primes or RH imposed. No change to prior archive, gates, board or workflows. Local execution only, no lab or CI receipt. The q=0 channel is now propagating, but the q=1,2 left ports of PS2 are deliberately terminated at the conservative junction, to isolate escape through q=0 rather than conflating it with escape back through the incident branch ports. This is an effective graph of wave channels, not a claim of an exact local geometric junction on a modular surface.

Model: dimensionless x, time tau=ct/ell, spectral parameter Omega^2=k^2+1/4. On the full line f0 sees V0=1/4. On two half-lines x>=0, fj sees Vj=1/4+j^2 exp(2x), j=1,2 as derived in PS2. Interface energy (1/2)sum_j wj |f0(0)-fj(0)|^2, fixed positive wj. Form domain H1 on each edge with finite potential energy, f0 continuous across zero. Variation gives jump f0'(0+)-f0'(0-)=sum wj(f0-fj), fj'(0)=wj(fj-f0). Thus self-adjoint positive wave generator; quadratic form >=(1/4)||f||^2, and Weyl sequences supported arbitrarily far along f0 show continuum [1/4,infinity). Flux conservation follows from cancellation with derivative of interface energy. Flat control: Vj=1/4+j^2 on [0,1], Dirichlet at 1, same interface and open channel, same effective area per boundary circumference as PS2. Decoupled wj=0 gives no reflection and real trapped Neumann modes. Equal springs (1,1) primary; redistributed same total (.6,1.4) control fixed before reading spectra. No fitted constants. Background Bessel normalization: NIST DLMF 10.25,10.27,10.30; PS2 exact gamma coefficient is independent of this junction.

Exact reflection and transmission: set Fj=K_(ik)(j), Dj=j K'_(ik)(j), Aj=Dj-wj Fj; for flat use Fj=sin(pj), Dj=-pj cos(pj), pj^2=k^2-j^2. Matching gives fj(0)=-wj Fj/Aj f0(0). Away from Aj=0 the effective real point admittance is g(k)=sum wj+sum wj^2 Fj/Aj. For incidence from left, t=2ik/(2ik-g), r=g/(2ik-g), hence |t|^2+|r|^2=1 at real k. Apparent admittance poles are treated by limits; do not call these scattering poles. True outgoing poles (unless removable) are roots of
 D(k)=(2ik-w1-w2) A1 A2 - w1^2 F1 A2 - w2^2 F2 A1.
 At the selected isolated roots numerator of t is nonzero (Aj nonzero, k nonzero); no exceptional coincident dark mode assumed. In the outgoing convention exp(-i Omega tau), negative Im k gives decay. If an isolated real Robin branch root k0 has mj(k0)=wj, mj=Dj/Fj, then Lagrange identity gives mj'(k0)=2 k0 integral_0^infty |fj(x)/fj(0)|^2 dx>0 (replace infinity by 1 for flat). Indeed the derivative of W(f,partial_k f) is -2k f^2 and its terminal value is zero. With other branch regular, linearizing the exact denominator about k0 gives
 delta_k ~= wj^2/[mj'(k0)(2ik0-sum w - w_other^2 F_other/A_other)].
 This is a local approximation, numerically checked, not uniform over near-degenerate branches. In the one-branch weak-coupling limit w->0 a simple Neumann root continues analytically to Robin k0(w), and implicit-function expansion gives delta_k=w^2/(2ik0(0) m'(k0(0)))+O(w^3). Thus arbitrarily slow leakage is possible while the continuum threshold is *exactly unchanged*. This rigorously falsifies a universal inference from that threshold and conservation alone in this model class. It does not falsify an arithmetic-specific law on a modular surface. The measured high-frequency isolated modes show width consistent with wj^2/(k^2 log(2k/j)) in horn and wj^2/k^2 in flat. No uniform two-branch asymptotic theorem is claimed; the extra log is consistent with PS2's moving turning point and measured Robin slope. Single-pole energy ringdown time in seconds is ell/[c*(-2 Im sqrt(k_pole^2+1/4))], approximately ell/(c*width) at high k; this is a prediction for an isolated narrowband mode, not a full impulse-response exponential law (continuum thresholds and interference can yield other tails).

Executed local CPU twice, mpmath dps=25 and 40; both exited 0. First isolated branch-1 Robin root above each target 8,16,32,64 found by sign scan and local root solve; this is a selected sequence, not complete resonance statistics. Width=-2 Im k. No zeta comparison or tuning. Numerical roots not interval enclosed. Code exactly reproduces primary measures (40-digit run; repeat with 25).
```python
import mpmath as m
m.mp.dps=40
def fd(k,q,kind):
    if kind=='horn':
        v=m.besselk(1j*k,q)
        return v,-q/2*(m.besselk(1j*k-1,q)+m.besselk(1j*k+1,q))
    p=m.sqrt(k*k-q*q)
    return m.sin(p),-p*m.cos(p)
def vals(k,kind,w):
    f,d=zip(*(fd(k,q,kind) for q in (1,2)))
    return f,[d[j]-w[j]*f[j] for j in range(2)]
def det(k,kind,w):
    f,a=vals(k,kind,w)
    return ((2j*k-sum(w))*a[0]*a[1]-w[0]**2*f[0]*a[1]-w[1]**2*f[1]*a[0])/(m.sqrt(abs(f[0])**2+abs(a[0]/k)**2)*m.sqrt(abs(f[1])**2+abs(a[1]/k)**2))
def g(k,kind,w):
    f,a=vals(k,kind,w)
    return sum(w)+sum(w[j]**2*f[j]/a[j] for j in range(2))
def robin(k,q,w,kind):
    f,d=fd(k,q,kind)
    return m.re((d-w*f)/m.sqrt(abs(f)**2+abs(d/k)**2))
def check(kind,w):
    print(kind,w)
    for target in (8,16,32,64):
        q=1; a=m.mpf(target); fa=robin(a,q,w[0],kind)
        for i in range(100):
            b=a+m.mpf('.08'); fb=robin(b,q,w[0],kind)
            if fa*fb<0: break
            a,fa=b,fb
        k0=m.findroot(lambda k:robin(k,q,w[0],kind),(a,b),solver='anderson')
        slope=m.re(m.diff(lambda k:fd(k,q,kind)[1]/fd(k,q,kind)[0],k0))
        f2,d2=fd(k0,2,kind)
        other=w[1]**2*f2/(d2-w[1]*f2)
        pred=w[0]**2/(slope*(2j*k0-sum(w)-other))
        pole=m.findroot(lambda k:det(k,kind,w),(k0+pred,k0+pred*1.1),tol=m.mpf('1e-17'),verify=False)
        residual=abs(det(pole,kind,w))
        assert residual<m.mpf('1e-12') and m.im(pole)<0
        width=-2*m.im(pole); ratio=width/(-2*m.im(pred))
        errors=[]; rets=[]
        for delta in (-3,-1,-.5,0,.5,1,3):
            k=m.re(pole)+delta*width; z=g(k,kind,w)
            t=2j*k/(2j*k-z); r=z/(2j*k-z)
            errors.append(abs(abs(t)**2+abs(r)**2-1)); rets.append(float(abs(r)**2))
        print([float(x) for x in [k0,m.re(pole),width,slope,ratio,width*k0*k0*(m.log(2*k0) if kind=='horn' else 1),max(errors),residual]],'R',rets)
for kind,w in [('horn',(1,1)),('flat',(1,1)),('horn',(m.mpf('.6'),m.mpf('1.4')))]: check(kind,w)
```
Actual output (k0, Re pole, width, Robin slope, ratio width/predicted width, scaled width, reflection probability at Re pole):
```
horn 1,1
8.852188922 8.851889904 .004316259544 25.69559635 1.000931149 .9720021941 .981140777
16.63819846 16.63816733 .001024149983 58.46969639 1.000027391 .9936773567 .996317901
32.06204362 32.06204026 .0002334444131 133.4952596 1.000006048 .9984925336 .999167882
64.50539854 64.50539816 .00004943202194 313.5401221 1.000000121 .9996028486 .999764114
flat 1,1
8.041088642 8.040485962 .01492288358 8.293718284 1.002108031 .9649003197 .993496129
17.36519506 17.36513225 .00329069538 17.48075118 1.000387178 .9923091903 .998543851
33.03214128 33.03213206 .0009145309295 33.09274391 1.000103274 .9978651436 .999594037
64.42593304 64.42593179 .0002407877929 64.45698392 1.000026869 .9994380962 .999893018
horn .6,1.4
8.836520978 8.836371349 .00154879613 25.38191098 1.000956529 .347334105 .963942717
16.63134553 16.63133408 .0003699961807 58.27996874 1.000009133 .3586494705 .996184949
32.05904594 32.0590448 .00008412584125 133.3842592 1.000002991 .3597491562 .999265591
64.50412265 64.50412252 .00001779946241 313.4782266 1.000000043 .3599208848 .999767993
```
Scaled width means width*k0^2*log(2k0) for horn, width*k0^2 for flat. Values agree at shown precision across 25 and 40 dps. Maximum sampled real-axis flux defect 2.585e-26 (25 dps), 2.296e-41 (40); max normalized pole residual 1.364e-18 and 1.680e-31 respectively. Normalizer in det is real positive, used only for stable root residuals, not treated as analytic function in the pole derivation. Near last horn mode with equal springs sampled R at offsets -3,-1,-.5,0,.5,1,3 widths = .0222695,.187856,.484643,.999764,.515357,.212427,.0322307. Flat control likewise narrow. In high-frequency horn sample, redistributing spring strength changes width by factor ~.36 at almost unchanged resonance frequency, with identical 1/4 threshold. This isolates junction strength and geometric dwell as physical decay controls. Not evidence for critical-line universality or prime statistics. No full time-domain pulse calculation, laboratory test or random ensemble in this run; redistributed deterministic same-total spring control is not called random. No general claims from four selected poles. Existing PS2 random controls remain separate.

RESUME HERE PS3: P1 OPEN. Next action: replace point interface by a smooth, finite spatial mode-conversion region derived from a conservative local energy density, to test whether distributed mixing avoids high-frequency decoupling or merely creates a new adjustable leakage law. Compare same integrated coupling, flat and random-profile controls, and calculate actual reflected pulse energy versus time rather than only pole widths. Avoid integration's independent derivative-coupling lane by focusing on distributed *potential* mixing, not a new spectral count. This run is a model-specific negative result for a generic threshold-to-width inference (already known to be conceptually invalid), not decisive falsification of the user's broader fundamental-law hypothesis. No user notification requested for routine/inconclusive results; manager independently audit.


## PS4 — 2026-12-01 23:31 UTC: distributed conservative mode conversion and actual reflected pulse energy

For manager and audit. Resumed PS3 (blob 5ae80a1e68af05ccfc7f415322aec4734e2010ef), latest BOARD P-M5 handoff, AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, relevant old-project state/log/protocol headers. Independent P1, no old-project changes. No primes, zeta frequencies, golden parameters or fitted constants used. PS2's logarithmic group delay and PS3's point spring width are not claimed as new here.

Physical model: two scalar channels u=(u0,u1), wave equation u_tt=-A u in dimensionless time tau=ct/ell, A=-d²/dx²+I/4+diag(0,Q(x))+v(x)L, L=[[1,-1],[-1,1]]. Q=1 on x<0; Q=exp(2x) on x>=0 for horn. Channel 0 remains open on the entire line. Flat control Q=1 and channel 1 terminates at x=1 with Dirichlet boundary; channel 0 stays open. Potential mixing v supported on [0,1]. Standard positive conserved energy integral of (|u_t|²+|u_x|²+u*Vu)/2; V>=I/4; open q0 yields essential spectrum [1/4,infty). Two left ports propagating for omega²>5/4. Incident packet entirely channel 0. This is not a full modular surface or an exact Maxwell device. Smooth primary v=1-cos(2pi x); two seeded controls have eight cells with nonnegative cosine bumps of random weights uniform [.25,1.75], normalized mean one. All integral v=1. Decoupled v=0 control. Flat and horn use identical coupling support. This is potential mixing, not derivative/inertial mixing owned by integration.

At real omega, k²=omega²-1/4, p=(k,sqrt(k²-1)). Right boundary at x=1 uses outgoing q0 and decaying q1 (or zero q1 at flat wall). Propagate matrix of independent solution columns F,D backward to x=0. For incident displacement a=e0/sqrt(k), matching gives (D+i P F)c=2i P a, r=sqrt(P)(Fc-a), t=sqrt(k)c0. Flux conservation |r0|²+|r1|²+|t|²=1. Finite terminal horn wall is approximation, tested via mesh and margin change. Analytic signal packet A(omega)=Gaussian of width .65, truncated at +/-3.25 around center, normalized sum |A|² d omega=1. To obtain actual time-domain outward energy flux at left reference plane, reconstruct u_t and u_x of each reflected component from transforms of -i sqrt(omega/p) A r and -i sqrt(p/omega) A r. Real product u_t conjugate(u_x) is outward flux for analytic signal convention (same normalization cancels common factor for real fields). For right transmission use analogous outward flux (same product after sign reversal). Parseval total energies, time centroid integral tau J / integral J, late energy integral tau>2. Time origin is incident packet center at left reference plane. Transmitted reference plane at x=1. Flux of a superposition need not be nonnegative pointwise; integrated total is positive. Not a pole width, not a causal impulse response (packet band limited).

High-frequency derivation: on compact mixing interval the uncoupled q0 outgoing Green kernel is O(1/k); q1 kernel is also uniformly O(1/k) for real high k since at x=1 the one-port right reflector is unimodular, and propagation over bounded Q on [0,1] differs from free waves by O(1/k) in the basis (f,f'/k), by Volterra iteration. In particular a right decaying solution normalized to unit incident wave at x=0 is uniformly bounded there, and the outgoing left/right Wronskian has magnitude 2p with this normalization. With fixed integrable v, the coupled Lippmann-Schwinger iteration on [0,1] converges at large k, first Born error in reflection amplitude O(k^-2). The outgoing reflected q1 amplitude at first order, up to overall sign, is i/(2 sqrt(k p1)) times integral v(x) exp(ikx)[exp(ip1 x)+r_h exp(-ip1 x)] dx plus O(k^-2), where r_h is the uncoupled horn (or flat) unit-modulus reflection at x=0. The first term goes to zero inside the integral by Riemann-Lebesgue; the second tends to r_h integral v as k-p1=O(1/k). Thus 4k² |r1|² -> (integral v)², independent of horn vs flat and of fixed profile rearrangement. The same limit holds for normalized packets of fixed bounded bandwidth as center increases, uniformly by the preceding estimates. This is a physically falsifiable asymptotic prediction but not new arithmetic: fixed bounded potential mixing cannot maintain nonvanishing high-frequency reflected conversion. Conversion occurs mostly through forward mixing and a return from the turning region rather than direct high-frequency backscatter. Horn and flat differ in return delay, not asymptotic conversion strength. Do not infer a universal theorem for all couplings, especially derivative coupling or growing support. For lab units the delay measured here is multiplied by ell/c and physical potential strength c²/ell². No actual material realization identified.

Executed local certificate: OPENBLAS_NUM_THREADS=1 python /tmp/scat_ps4.py, exit 0; NumPy, SciPy. Exact executed calculation below (removed unused import only). No remote CI receipt or experimental measurement.
```python
import numpy as np
from numpy.linalg import solve
def profile(x,seed):
    if seed is None: return 1-np.cos(2*np.pi*x)
    rng=np.random.default_rng(seed); w=rng.uniform(.25,1.75,8); w/=w.mean()
    j=np.minimum((8*x).astype(int),7); y=8*x-j
    return w[j]*(1-np.cos(2*np.pi*y))
def horn_bc(k,N,margin):
    X=np.log(margin*k); dx=(X-1)/N; f=np.zeros_like(k); d=np.ones_like(k)
    for j in range(N):
        v=np.exp(2*(X-(j+.5)*dx))-k*k; b=np.sqrt(abs(v)); a=b*dx
        co=np.where(v>=0,np.cosh(a),np.cos(a)); si=dx*np.where(v>=0,np.sinc(1j*a/np.pi).real,np.sinc(a/np.pi))
        f,d=co*f-si*d,co*d-v*si*f
        z=np.maximum(abs(f),abs(d)/k); f/=z; d/=z
    return f,d
def scattering(omega,kind,seed,N=512,margin=3.,strength=1.):
    k=np.sqrt(omega**2-.25); p=np.sqrt(k[:,None]**2-np.array([0,1])); M=len(k)
    F=np.zeros((M,2,2),complex); D=F.copy(); F[:,0,0]=1; D[:,0,0]=1j*k
    if kind=='horn': F[:,1,1],D[:,1,1]=horn_bc(k,N*4,margin)
    else: D[:,1,1]=p[:,1]
    dx=1/N; x=(np.arange(N)+.5)*dx; v=strength*profile(x,seed)
    for j in range(N-1,-1,-1):
        W=np.array([[v[j],-v[j]],[-v[j],v[j]+(np.exp(2*x[j]) if kind=='horn' else 1)]])
        a,U=np.linalg.eigh(W); z=a[None,:]-k[:,None]**2; b=np.sqrt(abs(z)); bdx=b*dx
        co=np.where(z>=0,np.cosh(bdx),np.cos(bdx)); si=dx*np.where(z>=0,np.sinc(1j*bdx/np.pi).real,np.sinc(bdx/np.pi))
        f=U.T@F; d=U.T@D
        F=U@(co[:,:,None]*f-si[:,:,None]*d); D=U@(co[:,:,None]*d-z[:,:,None]*si[:,:,None]*f)
    inc=np.zeros((M,2),complex); inc[:,0]=1/np.sqrt(p[:,0]); rhs=2j*p*inc
    c=solve(D+1j*p[:,:,None]*F,rhs[...,None])[...,0]; r=np.sqrt(p)*(np.einsum('nij,nj->ni',F,c)-inc)
    t=np.sqrt(k)*c[:,0]; defect=np.max(abs(np.sum(abs(r)**2,axis=1)+abs(t)**2-1)); assert defect<1e-9,defect
    return r,t,defect
def pulse(omega,r,t):
    dw=omega[1]-omega[0]; cen=(omega[0]+omega[-1])/2; a=np.exp(-.5*((omega-cen)/.65)**2); a/=np.sqrt(np.sum(a*a)*dw)
    k=np.sqrt(omega**2-.25); p=np.sqrt(k[:,None]**2-np.array([0,1])); N=8192; dt=2*np.pi/(N*dw); tt=(np.arange(N)-N//2)*dt
    def ft(z):return np.fft.fftshift(np.fft.fft(z,n=N))*dw/np.sqrt(2*np.pi)
    def flux(spec,pp):
        q=ft(-1j*np.sqrt(omega/pp)*a*spec); d=ft(-1j*np.sqrt(pp/omega)*a*spec)
        J=np.real(q*d.conj()); E=np.sum(J)*dt
        return E,np.sum(tt*J)*dt/E if E>1e-15 else np.nan,np.sum(J[tt>2])*dt,np.min(J)
    out=[flux(r[:,j],p[:,j]) for j in range(2)]; tran=flux(t,k); assert abs(sum(x[0] for x in out)+tran[0]-1)<1e-9
    return out,tran
for cen in [8,16,32,64]:
    om=cen+np.arange(-260,261)*.0125
    for kind,seed,strength in [('horn',None,1),('flat',None,1),('horn',20261201,1),('horn',20261202,1),('horn',None,0)]:
        r,t,err=scattering(om,kind,seed,strength=strength); out,tr=pulse(om,r,t)
        print(cen,kind,seed,strength,'R0,R1,T',*[round(x[0],10) for x in out+[tr]],'delay1',out[1][1],'lateR1',out[1][2],'scaled',4*(cen**2-.25)*out[1][0],'flux',err,flush=True)
    if cen in [8,64]:
        r,t,_=scattering(om,'horn',None); rr,tt,_=scattering(om,'horn',None,N=1024,margin=4.)
        out,tr=pulse(om,rr,tt); print('refinement',cen,np.max(abs(r-rr)),np.max(abs(t-tt)),out,flush=True)
```
Measured (center omega, primary horn R0,R1, transmitted energy, delay of converted return, scaled converted energy; flat R1, delay, scaled):
```
8    1.99503e-5  .0041124828 .9958675669 5.55160827 1.04868311   .0040895704 2.03573888 1.04284044
16   9.834e-7    .0009901229 .9990088937 6.93016158 1.01289570   .0009869093 2.00744655 1.00960817
32   6.01e-8     .0002449622 .9997549777 8.31771000 1.00312039   .0002447912 2.00179625 1.00241983
64   3.7e-9      .0000610863 .9999389099 9.70408401 1.00077761   .0000610742 2.00047126 1.00057928
```
Horn delay increments 1.37855,1.38755,1.38637 vs geometric 2 log 2=1.38629. Late return tau>2 at omega 8,64: horn .004110841,.00006108635; flat .0021068425,.00003067821. Random-profile controls scaled converted energies at omega 8,16,32,64: seed 20261201 [1.19614670,1.00585802,1.00962477,1.00088328]; seed 20261202 [1.21269938,1.00668851,1.01279855,1.00097185]. Their converted delays at 64: 9.70375446,9.70362124. Decoupled controls zero reflection exactly in executed output, unit transmission. Maximum frequency flux defect 5.951e-14; integrated flux conservation asserted for every packet. Doubling spatial mesh and increasing horn margin 3->4 changes max complex reflected amplitude by 2.483e-7 at omega 8 and 2.639e-7 at 64; delay changes <8e-7. No frequency-grid refinement or separate time-domain PDE solver: packet bandwidth, finite FFT period (~503 dimensionless units), finite terminal wall and discretization limit claims. No claim of complete continuum error enclosure or prime detection.

Interpretation: the independent geometry generates log delay and a stable pulse system, but the signal carrying the long return loses strength as inverse frequency squared, with the very same leading strength on the flat and random controls. This rules out this fixed potential mixing as a persistent high-frequency converter; not a decisive falsification of broad RH-as-physics and not a new fundamental discovery. No routine notification. Manager can compare against P-I5's independently derived finite high-frequency impedance reflection (different energy form). No board or other lane edits.

RESUME HERE PS4: P1 remains OPEN. Next action: investigate whether continuous geometric angular coupling (rather than prescribed v) can generate a measurable return correlation at fixed total energy. Start with a genuinely nonseparable horn metric and derive the positive Laplace-Beltrami quadratic form and flux before discretizing; compare a separable metric and a randomized angular deformation with matched area and curvature budget. Avoid claiming arithmetic from a logarithmic delay or duplicating integration's derivative-impedance experiment. If physical generator unavailable, report exact obstruction and retire fixed-potential mixing as full arithmetic generator.


## PS5 — 2026-12-02 00:31 UTC: nonseparable horn geometry controls return phase at fixed area and curvature distribution

Manager/audit checkpoint, P1 OPEN. Read AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972), BOARD P-M6 (db3069dbc314f467ddf9502c6384aca9370c0433 at first retrieval; later retrieval included P-M6), PS4, old state/log/protocol headers and continuity (61459cfddab270c187cf628ed60b84749d290a0c). User's independent physical generator priority supersedes old queue selection. Prior conversation supplied in run; no further complete old transcripts retrieved. No old project edits. PS4 derived fixed potential mixing strength O(k^-2), not claimed again here. New experiment uses only metric, no stipulated potential conversion, prime or zeta data, or fitted physical constants. Geometry specialist owns channel accessibility; this lane measures reflected phase/coherence and flux. 

Dimensionless coordinates x,theta, time ct/ell. Cylinder x<=0 with ds²=dx²+dtheta²; horn x>=0 with ds²=dx²+a² dtheta², a=e^-x b, b=1+eps f(x) cos(m theta+phase), eps=.3, f=sin^4(pi(2x-j)) on each disjoint half-interval j/2<=x<=(j+1)/2 for j=0,1, zero elsewhere. m positive integer, phase constant within each bump. b>0, metric and first derivatives match at bump endpoints except the intended cylinder/horn background kink at x=0 (weak matching continuity of displacement and flux). Exact scalar wave equation u_tt= a^-1 d_x(a u_x)+a^-1 d_theta(a^-1 u_theta). Positive conserved energy 1/2 integral [a(|u_t|²+|u_x|²)+a^-1|u_theta|²] dx dtheta. No physical loss; open port carries energy away. Not full vector Maxwell or material model. Set u=e^(x/2)v in horn. Weak harmonic form integral [b|v_x+v/2|²+e^(2x)b^-1|v_theta|²-omega² b|v|²]. In unperturbed region zero angular mode has wave number k=sqrt(omega²-1/4); nonzero angular modes have turning point. Left cylinder open at omega>|m|, p_m=sqrt(omega²-m²); global essential spectrum begins at zero because of cylinder, not 1/4. Right horn threshold 1/4 is not a resonance decay law.

Exact control: area density integrated around theta is 2pi e^-x for all nonzero m and phases, and Gaussian curvature in these geodesic coordinates is K=-a_xx/a. At fixed x in each bump, K and measure a dtheta depend on theta only through cos(m theta+phase), so the complete area-weighted distribution of K (including integrated K²) is identical for all deformed controls. This is not equality of the full geometry or of curvature gradients. The undeformed baseline is area matched only. With both m=2, rotation theta->theta+pi is an exact symmetry; uniform incoming m=0 belongs to the even sector, so every odd reflected Fourier amplitude is identically zero, not merely small. With both m=1 and phases zero mirror symmetry forces r_+1=r_-1; independent angular offsets break the mirror and permit a measurable relative phase. A common global rotation changes relative phase by a known convention-dependent amount; compare amplitudes as well, or fix source/detector angular orientation. Relative shifts of the two bumps cannot be removed by a common rotation. These exact controls show scalar curvature histograms and conservation alone do not determine return coherence. No claim that arbitrary geometry generates primes or that this falsifies RH as a fundamental physical law.

Executed local NumPy/SciPy Fourier-Galerkin and linear x finite-element certificate (exit 0), 128 angular quadrature nodes, two-point Gauss x quadrature. Right wall L=log(4k)+.5: nonzero angular modes Dirichlet (finite evanescent-wall approximation), zero mode exact outgoing derivative v'=ikv. Left incoming flux normalized to one, matching outgoing complex amplitudes using natural form; evanescent port wave numbers use positive imaginary square root. Conservation defect <1.1e-14 in reported runs. Main comparisons dx<=.025,M=4 and dx<=.0125,M=6; selected finer dx<=.00625,M=8. Not interval-enclosed, no wall-margin or angular quadrature refinement independent of x refinement, no CI or lab result. Three frequencies fixed prior to inspecting results. Randomized phase seed 20261202 (two fixed draws 2.37464376,1.00310078); mixed second harmonic control uses same two phases. No ensemble generalization from two random draws.

Reproduction (executed core, main and finer loops):
```python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
def run(omega,dx,M,patterns,eps=.3):
    k=np.sqrt(omega**2-.25); L=np.log(4*k)+.5
    N=int(np.ceil(L/dx)); h=L/N
    ms=np.arange(-M,M+1); d=len(ms); th=np.arange(128)*2*np.pi/128
    U=np.exp(1j*th[:,None]*ms)/np.sqrt(len(th)); D=U*(1j*ms)
    rows=[]; cols=[]; data=[]
    for j in range(N):
        B=np.zeros((2*d,2*d),complex)
        for t in ((1-1/np.sqrt(3))/2,(1+1/np.sqrt(3))/2):
            x=(j+t)*h; b=np.ones(len(th))
            if x<1:
                q=int(2*x); m,phase=patterns[q]
                b+=eps*np.sin(np.pi*(2*x-q))**4*np.cos(m*th+phase)
            mass=U.conj().T@(b[:,None]*U)
            ang=np.exp(2*x)*(D.conj().T@((1/b)[:,None]*D))
            n=np.array([1-t,t]); dn=np.array([-1,1])/h+n/2
            B+=h/2*(np.kron(np.outer(dn,dn),mass)+np.kron(np.outer(n,n),ang-omega**2*mass))
        ids=np.arange(j*d,(j+2)*d); rows.extend(np.repeat(ids,2*d)); cols.extend(np.tile(ids,2*d)); data.extend(B.ravel())
    p=np.sqrt(omega**2-ms**2+0j); inc=np.zeros(d,complex); inc[M]=1/np.sqrt(omega)
    for j in range(d): rows.append(j);cols.append(j);data.append(-1j*p[j])
    last=N*d+M; rows.append(last);cols.append(last);data.append(-.5-1j*k)
    A=coo_matrix((data,(rows,cols)),shape=((N+1)*d,)*2).tocsc()
    keep=np.r_[np.arange(N*d),last]; rhs=np.zeros(len(keep),complex);rhs[:d]=-2j*p*inc
    sol=spsolve(A[keep][:,keep],rhs); refl=sol[:d]-inc; r=np.sqrt(p.real)*refl; tr=np.sqrt(k)*sol[-1]
    defect=abs(np.sum(abs(r)**2)+abs(tr)**2-1); assert defect<1e-8,defect
    return r,tr,defect
ph=np.random.default_rng(20261202).uniform(0,2*np.pi,2)
cases={'separable':([(1,0),(1,0)],0),'m1':([(1,0),(1,0)],.3),'m2':([(2,0),(2,0)],.3),'phase':([(1,ph[0]),(1,ph[1])],.3),'mixed':([(1,ph[0]),(2,ph[1])],.3)}
for om in (3.4,5.4,7.4):
    for name,(pat,e) in cases.items():
        r,t,err=run(om,.025,4,pat,e); r2,t2,err2=run(om,.0125,6,pat,e)
        print(om,name,abs(r2[6])**2,sum(abs(r2[[5,7]])**2),sum(abs(r2[[4,8]])**2),abs(t2)**2,np.angle(r2[6]),np.angle(t2),np.angle(r2[7]*r2[5].conj()),max(abs(r-r2[2:-2])),abs(t-t2),max(err,err2))
        if name=='m2': assert np.max(abs(r2[1::2]))<1e-10
        if name=='separable': assert np.max(abs(np.delete(r2,6)))<1e-10
for om in (3.4,7.4):
    for name in ('m1','m2','phase'):
        pat,e=cases[name]
        a,t,_=run(om,.0125,6,pat,e); b,s,err=run(om,.00625,8,pat,e)
        print(om,name,sum(abs(b[[7,9]])**2),sum(abs(b[[6,10]])**2),np.angle(b[9]*b[7].conj()),max(abs(a-b[2:-2])),abs(t-s),err)
```
Measured at dx<=.0125, M=6: omega, case, reflected powers in combined +/-1 and +/-2, relative +/-1 phase (radians, undefined when amplitude vanishes):
3.4 m1 .000447748 .000155062 ~0; m2 ~0 .010657628 undefined; phase .031548084 .000247010 .395085119; mixed .016182154 .003224707 -1.500152315.
5.4 m1 .070584392 .000264271 ~0; m2 ~0 .063583957 undefined; phase .053476402 .000949128 -2.890106868; mixed .025226611 .040055358 -1.590419100.
7.4 m1 .103881899 .000593886 ~0; m2 ~0 .077020100 undefined; phase .073762818 .000461973 -2.919859278; mixed .034943613 .023231049 -1.648296464.
Separable converted amplitudes below 1e-15; specular powers .005462085,.002147414,.001135609 at three frequencies. Finest refinement (omega,case,R1,R2,phase,max reflected amplitude change vs M6):
3.4 m1 .00044701674 .00015499785 ~0 4.412e-5
3.4 m2 ~0 .01065975361 undefined 4.363e-5
3.4 phase .03156089262 .00024712238 .394947558 4.946e-5
7.4 m1 .10394895730 .00059484452 ~0 4.942e-4
7.4 m2 ~0 .07714054881 undefined 6.827e-4
7.4 phase .07386419356 .00046392220 -2.919786761 5.991e-4
At omega 3.4, randomized relative offset increases combined first-harmonic return power by factor 70.6 vs aligned bumps, despite exactly matched area/curvature distributions. At 7.4 it decreases return instead. No universal improvement by randomization; interference is frequency dependent. Transmission phase changes up to .0301 rad in coarse refinement and .00731 in selected finer refinement (long propagation accumulation); do not use it as a precise measured phase. Relative reflected phase stable within .00014 rad on selected fine controls. Physical prediction: independently fabricate/derive scalar wave media implementing the metric with angularly resolved input/receive at x=0; measure reflected +/-1 phase and power for aligned vs relatively rotated bumps while conserving total flux. Physical omega is c/ell times dimensionless omega, curvature ell^-2 times K. Exact parity selection robust to symmetry-preserving changes; ordinary symmetry-breaking imperfections may leak. Curvature-matched controls rule out using the curvature histogram alone to predict these scattering observables, but not any general arithmetic hypothesis. This is a scoped physical model result, not substantial independent evidence for RH-as-physics. No routine notification. 

RESUME HERE PS5: P1 OPEN. Next: derive the leading small-deformation reflected amplitude from the metric's kinetic/mass perturbation (not PS4 potential), with an independently specified physical deformation profile. Predict phase-dependent cancellation/brightening before computing; compare exact scattering and broadband phase coherence for relative rotations, including a power-law taper control and wall-margin refinement. Determine whether any effect survives phase randomization without encoding integer or prime spacings. Manager can independently audit exact area/curvature and selection rule; no other lane files or schedules edited.


## PS6 — 2026-12-02: metric Born interference versus power taper and randomized phase

Manager checkpoint, P1 OPEN. Read AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD P-M7 blob 2100a17d0be461ab72791ab14ecd9a8feb80a28a, PS5 (SCATTERING blob 42cc7df20d229e0a70573a05cef641e402317bb2), old state/log/protocol headers and continuity. User's physics-first separate mission overrides old queue selection. No edits outside this lane. No zeta/prime frequencies, fitted constants, or imposed logarithmic time in the dynamics.

Model: PS5 scalar metric ds²=dx²+a²dtheta², a=a0(x)b(x,theta), b=1+eps*g; cylinder on left, a0=e^-x (hyperbolic) or a0=(1+x/2)^-2 (power taper matched entrance radius and first derivative), x>=0. g=sum over two disjoint half-unit bump supports f_j(x) cos(theta+phi_j), f_j=sin^4(pi(2x-j)). Set u=a0^-1/2 v, d=-a0'/2a0. Conserved energy as PS5, no absorption. Harmonic weak form Q integral [ b |v_x+d v|² + a0^-2 b^-1 |v_theta|² - omega² b |v|² ]. Derivative at eps=0 is exactly integral g[(v_x+d v) conjugate(w_x+d w) - a0^-2 v_theta conjugate(w_theta) - omega² v conjugate(w)]. This follows by differentiating b and 1/b; angular term vanishes for uniform incident baseline. The outgoing weak matrix is A(eps), source unchanged. Assuming invertibility at the test frequency, v'= -A(0)^-1 A'(0) v(0). Fourier selection g couples incoming m=0 only to +/-1 at first order. Under phi_j shift, each coefficient acquires exp(i m phi_j), because Fourier projection uses exp(-im theta). Define B_j as two reflected amplitudes of v' with only bump j in A' and zero phase; ordered (-1,+1). Then first-order prediction for relative rotation phi is r/eps=B_0+B_1*(exp(-i phi),exp(i phi)). Mirror symmetry yields equal +/- coefficients for each B_j. By rotation by pi, changing sign of eps changes sign of odd-channel amplitudes; with analytic invertibility the amplitude error is O(eps²) after dividing by eps, not O(eps). This is a finite outgoing matrix statement and a continuum local expansion where the outgoing resolvent is regular, not an assertion of uniform all-frequency analyticity.

For band-averaged combined converted power, P=mean_omega sum_m (|B_0m|²+|B_1m|²), C=mean_omega 2 Re sum_m conjugate(B_0m) B_1m. Leading converted power / eps² = P+C cos(phi). Uniform randomized relative phase yields P exactly; the interference term vanishes irrespective of taper, no arithmetic needed. Power taper transformed m=0 potential d²-d'=2/(x+2)², outgoing exact v=e^(i omega (x+2))(1+i/(omega(x+2))); exponential potential 1/4, outgoing v=e^(i kx), k²=omega²-1/4. Cylinder means global threshold zero; right exponential threshold 1/4 differs from power taper threshold zero. A local phase interference contrast is not evidence of critical-line resonance law.

Executed local NumPy/SciPy FE / Fourier Galerkin certificate below. Frequencies 3.4,5.4,7.4, eps=.03,.015, rotation 0,pi/2,pi, both tapers; power-weighted band uniformly sampled 3.1..7.7, 47 then 93 points. 32-point angular quadrature, dx=.025,M=2, wall where a0^-1 approximately margin*omega with +.5 extension; refined dx=.0125,M=3, margin 5 instead of 4. Exact outgoing zero-mode boundary; nonzero Dirichlet far wall approximation. Flux conservation asserted <1e-9 every solve. Initial run exit 0 but amplitude comparison at pi/2 exposed incorrect exp(+i phi) for m=-1 in postprocessing; fixed phase sign above, not adjusted model. Corrected run completed all 36 finite-eps solves, all 6 point refinements, both coarse bands and exponential refined band before 120 s timeout; power refined band independently completed exit 0 in separate command. No CI or laboratory verification. The code below reproduces corrected experiment; run with adequate local timeout.

```python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
def geom(x,kind):
    if kind=='exp':return np.exp(-x),.5
    return (1+x/2)**-2,1/(x+2)
def run(om,kind,eps,ph,dx=.025,M=2,margin=4,linear=False):
    k=np.sqrt(om**2-.25); L=(np.log(margin*om) if kind=='exp' else 2*(np.sqrt(margin*om)-1))+.5
    x=np.r_[np.linspace(0,1,int(np.ceil(1/dx))+1),np.linspace(1,L,int(np.ceil((L-1)/dx))+1)[1:]]
    N=len(x)-1; ms=np.arange(-M,M+1); d=len(ms); th=np.arange(32)*2*np.pi/32
    U=np.exp(1j*th[:,None]*ms)/np.sqrt(len(th)); D=U*(1j*ms)
    rows=[];cols=[];data=[];deriv=[[],[]]
    for j in range(N):
        h=x[j+1]-x[j]; B=np.zeros((2*d,2*d),complex); C=[B.copy(),B.copy()]
        for t in [(1-1/np.sqrt(3))/2,(1+1/np.sqrt(3))/2]:
            xx=x[j]+t*h; a,beta=geom(xx,kind); b=np.ones(len(th)); q=-1
            if xx<1:
                q=int(2*xx);g=np.sin(np.pi*(2*xx-q))**4*np.cos(th+ph[q]);b+=eps*g
            mass=U.conj().T@(b[:,None]*U);ang=a**-2*(D.conj().T@((1/b)[:,None]*D))
            n=np.array([1-t,t]);dn=np.array([-1,1])/h+beta*n
            B+=h/2*(np.kron(np.outer(dn,dn),mass)+np.kron(np.outer(n,n),ang-om**2*mass))
            if q>=0 and linear:
                G=U.conj().T@(g[:,None]*U);H=-a**-2*(D.conj().T@(g[:,None]*D))
                C[q]+=h/2*(np.kron(np.outer(dn,dn),G)+np.kron(np.outer(n,n),H-om**2*G))
        ids=np.arange(j*d,(j+2)*d);rows.extend(np.repeat(ids,2*d));cols.extend(np.tile(ids,2*d));data.extend(B.ravel())
        for q in range(2):deriv[q].extend(C[q].ravel())
    p=np.sqrt(om**2-ms**2+0j);inc=np.zeros(d,complex);inc[M]=1/np.sqrt(om)
    last=N*d+M;a,beta=geom(L,kind)
    z=1j*k if kind=='exp' else 1j*om+(-1j/(om*(L+2)**2))/(1+1j/(om*(L+2)))
    shape=((N+1)*d,)*2;keep=np.r_[np.arange(N*d),last]
    if linear:Cs=[coo_matrix((c,(rows,cols)),shape=shape).tocsc()[keep][:,keep] for c in deriv]
    for j in range(d):rows.append(j);cols.append(j);data.append(-1j*p[j])
    rows.append(last);cols.append(last);data.append(-beta-z)
    A=coo_matrix((data,(rows,cols)),shape=shape).tocsc()[keep][:,keep];rhs=np.zeros(len(keep),complex);rhs[:d]=-2j*p*inc
    lu=splu(A);s=lu.solve(rhs);r=np.sqrt(p.real)*(s[:d]-inc);T=z.imag*abs(s[-1])**2
    err=abs(np.sum(abs(r)**2)+T-1);assert err<1e-9,err
    if linear:return np.array([np.sqrt(p.real)*lu.solve(-C@s)[:d] for C in Cs]),err
    return r,err
for kind in ['exp','power']:
    for om in [3.4,5.4,7.4]:
        B,_=run(om,kind,0,[0,0],linear=True);B=B[:,[1,3]]
        for phi in [0,np.pi/2,np.pi]:
            pred=B[0]+B[1]*np.exp(1j*np.array([-1,1])*phi)
            for e in [.03,.015]:
                r,er=run(om,kind,e,[0,phi]);act=r[[1,3]]/e
                print(kind,om,phi,e,np.sum(abs(pred)**2),np.sum(abs(act)**2),np.linalg.norm(act-pred),er)
        b2,_=run(om,kind,0,[0,0],dx=.0125,M=3,margin=5,linear=True)
        print('ref',kind,om,np.max(abs(b2[:,[2,4]]-B)))
    for N,dx,M,margin in [(47,.025,2,4),(93,.0125,3,5)]:
        vals=[]
        for om in np.linspace(3.1,7.7,N):
            B,_=run(om,kind,0,[0,0],dx=dx,M=M,margin=margin,linear=True);b=B[:,[M-1,M+1]]
            vals.append([np.sum(abs(b[0])**2+abs(b[1])**2),2*np.real(np.vdot(b[0],b[1]))])
        P,C=np.trapezoid(np.array(vals),dx=4.6/(N-1),axis=0)/4.6
        print('band',kind,N,P,C,P+C,P-C,C/P)
        if N==47:
            ph=np.random.default_rng(20261202).uniform(0,2*np.pi,10000)
            print('random analytic ensemble',kind,np.mean(P+C*np.cos(ph)),np.std(P+C*np.cos(ph))/100)
```

Receipts: selected first-order powers / eps² at omega 3.4 for exp aligned/quadrature/opposed = .00686575,.43167512,.85648450 (opposed/aligned 124.75); power taper .00534554,.29499237,.58463921 (109.37). At eps .015, exponential actual .00686096,.43167859,.85645505; power .00534446,.29498171,.58457656. At omega 7.4 exponential leading aligned/opposed 1.11093553/.31543442; power .85413303/.27149399. Thus low-frequency cancellation reverses at higher frequency and is shared by both geometries. Corrected complex-amplitude errors divided by eps decrease approximately fourfold when eps halves (e.g. exp 3.4 quadrature error at eps .015 =4.45672e-5; power 7.4 aligned =2.09460e-4). Max reported conservation defect 1.51e-14. Largest selected Born coefficient mesh+margin refinement change .005583 (exp,7.4); no interval bounds or separate isolation of wall effect.

Band outputs (P,C,P+C,P-C,C/P):
 exp coarse .548959909,.154235213,.703195121,.394724696,.280958974
 exp fine .551855628,.155464097,.707319726,.396391531,.281711537
 power coarse .533351520,.161837098,.695188618,.371514422,.303434212
 power fine .536122968,.163149704,.699272673,.372973264,.304313961.
Seeded 10000 uniform relative-phase draws applied to analytic leading response (not 10000 PDE runs): exp mean .549557058 (MC SE .001086529), power .533978101 (SE .001140081). Incoherent response not zero; only cross term disappears. Coarse-to-fine stability supports comparative result over chosen band, not all bands. Physical omega=c/ell times dimensionless omega; eps is fractional angular radius modulation. Prediction: relative rotation switches angular conversion at fixed conserved flux, and contrast occurs with matched entrance radius/slope even when asymptotic threshold differs. This is a scoped exclusion of this two-bump interference signature as evidence for special arithmetic physics. No prime statistics or zeta modes emerge; no claim of novelty in general Born interference, no routine user notification.

RESUME HERE PS6: P1 OPEN. Manager can audit derivative/phase convention and compare threshold controls. Retire externally prescribed two-bump geometry as direct arithmetic generator. Next investigate a genuinely autonomous geometric degree of freedom (e.g. elastic angular phase field coupled by metric variation to the scalar wave) with positive conserved total energy, rather than optimizing fixed phases. Derive backreaction and test whether any relative phase locking arises without input arithmetic and survives initial-condition/random controls; coordinate with manager to avoid duplicate strain or rotor experiments. No other files or gates changed.


## PS7 — 2026-12-02: autonomous metric phase backreaction, conserved wave–rotor energy

Manager checkpoint, P1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD 9b179049b18b19544a0de88bc3c0f664dc9ff40b (P-M8 distinct lane), PS6 blob 3c00c66fc5ef73c0fe6a2b12c5ad5e025a08e61e, old state/log/protocol headers and continuity. Latest separate physics-first priority supersedes old queue; no changes elsewhere. Earlier complete transcripts unavailable; supplied mission and prior lane records sufficient for this experiment.

PS6 imposed two orientations and found interference generic to both tapers. Here their orientations are canonical dynamical variables coupled reciprocally to the scalar wave by the same action, not imposed phases or adjustable spectral frequencies. Take closed 0<=x<=2, periodic theta, homogeneous Dirichlet wave endpoints. Dimensionless x=physical axial distance/ell, time=c t_phys/ell. Let a=a0(x)[1+eps sum_j f_j(x) cos(theta+q_j)], j=0,1, f_j=sin^4(pi(x-j)) for j<=x<=j+1 and zero otherwise. a0=e^-x or (1+x/2)^-2, matched entrance radius and slope. eps=.3, dimensionless inertia I=1 for both phase coordinates; these are declared model parameters, not measured constants or fits. Energy unit E0, physical inertia for angle q is I E0 ell²/c². This is an ideal scalar-wave medium with internally mobile metric parameters, not Einstein dynamics, Maxwell, or a validated material. Closed finite cavity makes energy exchange unambiguous but does not measure open cusp resonances. No zeta, prime or golden frequencies in action.

Action density integrated over x,theta is [a u_t² - a u_x² - a^-1 u_theta²]/2 plus I sum qdot²/2. Consequently p=a u_t, P_j=I qdot_j and
H= sum P_j²/(2I) + integral [p²/a + a u_x² + u_theta²/a]/2.
Hamilton equations: u_t=p/a, p_t=partial_x(a u_x)+partial_theta(a^-1 u_theta); qdot=P/I;
Pdot_j= (1/2) integral (partial_qj a)[p²/a²-u_x²+u_theta²/a²].
In particular the time-dependent metric wave equation is partial_t(a u_t)=partial_x(a u_x)+partial_theta(a^-1 u_theta), not a u_tt=... . Omitting a_t u_t would violate reciprocal exchange. The boundary flux vanishes; H is exactly conserved by Hamilton's equations and positive (eps<1). Wave-only Hdot=-sum qdot_j Pdot_j, rotor Hdot=+same. Under simultaneous q_j->q_j+delta and u,p(theta)->u,p(theta+delta) action invariant, so continuum J=sum P_j+integral p u_theta is conserved; the finite angular lattice retains discrete rotation, not exact continuous J, and J was not tested. Hamiltonian Liouville volume preservation rules out an attracting synchronized lower-dimensional set with positive phase-volume basin in this closed finite model, but permits libration or statistical locking. On bounded energy sublevel the lattice wave and momenta are bounded by positivity and Dirichlet endpoints; this is not a claim about irreversible open systems.

Discretize with axial/angle arithmetic edge means A=(a_i+a_neighbor)/2; H_wave=sum p_i²/(2 vol a_i)+ (vol/2) sum [A_x (du/dx)² + (du/dtheta)²/A_theta]. Canonical nodal p includes vol. The exact split flows of rotor kinetic, wave kinetic, and wave potential are elementary shears, including reciprocal forces. Symmetric composition R(h/2) V(h/2) K(h) V(h/2) R(h/2) is symplectic and reversible, second order, not exactly energy-conserving at finite h. No numerical damping or imposed phase difference. Initial q independent uniform [-pi,pi], P independent uniform [-.5,.5], same seed for each geometry; initial wave angularly uniform sine fundamental, zero momentum, amplitude normalized to wave energy 1 in each case (same total energy per paired seed). At t=20..40 measure R=|mean exp(i(q1-q0))| (temporal coherence) and unwrapped relative winding. Prespecified finite-window proxy R>.9 and phase range<pi; not proof of asymptotic locking. Uncoupled exact drift q=q0+Pt shows high R can arise merely from close initial velocities. No population inference from 16 paired seeds.

Executed local NumPy split-step experiment: coarse nx=nt=16, h=.01 for exponential, power and eps=0; refined nx=nt=32,h=.005 for both coupled geometries. First shell command reached timeout after refined exponential completed; independently reran refined power exit 0. No refined uncoupled claim (exact rotor drift is grid-independent). Central finite-difference torque checked for nonzero test wave momentum and angular dependence, max error <1e-8; short 100-step reversal residual <1e-9; energy drift asserted <.005. No CI or lab run. Receipts below, in order R mean, proxy count/16, mean absolute winding over last 20 units, mean/max over ensemble of max wave energy excursion from 1, maximum sampled relative total H drift:
exp coarse .328861056,1,1.101942628,.005697789/.008273522,8.924415e-5
power coarse .319160132,0,1.121591459,.004748260/.008658531,8.188137e-5
uncoupled coarse .322228059,1,1.099059367,.000090568/.000090568,8.852537e-5 (wave energy variation is numerical error; rotor P constant)
exp fine .327967461,1,1.103468671,.005847983/.008396956,2.302597e-5
power fine .319354004,0,1.121084185,.004654776/.009086441,2.063749e-5.
Short reversal residuals respectively 7.77e-16,3.89e-16,2.22e-16,6.66e-16,3.89e-16.
Only proxy-positive trajectory is ID12 in exp and also uncoupled; R=.95221 (fine exp) vs .94835 uncoupled. Power fine R=.89041 for same ID. No new locked ID. Other refined exp R by seed: .06760,.34077,.28392,.21954,.25713,.08943,.18372,.14590,.12521,.21833,.18441,.67182,.95221,.64996,.12738,.73013; power fine .07164,.46412,.18499,.21909,.18854,.14089,.20239,.15461,.10513,.21381,.19580,.68018,.89041,.54964,.12958,.71885. The modest reciprocal wave energy exchange is numerically resolved; it does not produce a robust new locked population in this preparation. No spectral/arithmetic claim; no prime or zeta mode test justified by the result. It is a weak-backreaction finite-window negative control, not a general no-go or decisive falsification of RH-as-physics.

Reproduction (executed algorithm; run individual cases with sufficient time):
~~~python
import numpy as np
def run(kind, eps, nx, nt, dt, T=40., seeds=16):
    rng=np.random.default_rng(20261202)
    q=rng.uniform(-np.pi,np.pi,(seeds,2)); P=rng.uniform(-.5,.5,(seeds,2))
    x=np.linspace(0,2,nx+1); dx=x[1]; dth=2*np.pi/nt; vol=dx*dth
    th=np.arange(nt)*dth
    a0=np.exp(-x) if kind=='exp' else (1+x/2)**-2
    f=np.stack([np.where((x>=j)&(x<=j+1),np.sin(np.pi*(x-j))**4,0.) for j in [0,1]])
    f[:,[0,-1]]=0
    u=np.broadcast_to(np.sin(np.pi*x/2)[None,:,None],(seeds,nx+1,nt)).copy(); u[:,[0,-1]]=0
    p=np.zeros_like(u)
    def geom(q):
        z=th[None,None,:]+q[:,:,None]
        a=a0[None,:,None]*(1+eps*np.einsum('jx,bjt->bxt',f,np.cos(z)))
        da=-eps*a0[None,None,:,None]*f[None,:,:,None]*np.sin(z)[:,:,None,:]
        return a,da
    def potential(u,a):
        A=(a[:,1:]+a[:,:-1])/2; B=(a+np.roll(a,-1,axis=2))/2
        du=np.diff(u,axis=1); dv=np.roll(u,-1,axis=2)-u
        kx=vol/dx**2; kt=vol/dth**2
        E=.5*(kx*np.sum(A*du**2,axis=(1,2))+kt*np.sum(dv**2/B,axis=(1,2)))
        gu=np.zeros_like(u); g_a=np.zeros_like(a)
        w=kx*A*du; gu[:,1:]+=w;gu[:,:-1]-=w
        w=kt*dv/B; gu+=np.roll(w,1,axis=2)-w
        w=.25*kx*du**2;g_a[:,1:]+=w;g_a[:,:-1]+=w
        w=-.25*kt*(dv/B)**2;g_a+=w+np.roll(w,1,axis=2)
        gu[:,[0,-1]]=0
        return E,gu,g_a
    def energy(q,P,u,p):
        a,_=geom(q); V,_,_=potential(u,a)
        W=V+.5*np.sum(p*p/(vol*a),axis=(1,2)); return W+.5*np.sum(P*P,axis=1),W
    V,_,_=potential(u,geom(q)[0]);u/=np.sqrt(V)[:,None,None]
    H0,_=energy(q,P,u,p)
    def step(q,P,u,p,h):
        q+=.5*h*P
        a,da=geom(q)
        _,g,ga=potential(u,a);p-=.5*h*g;P-=.5*h*np.einsum('bxt,bjxt->bj',ga,da)
        v=p/(vol*a);u+=h*v;P+=.5*h*vol*np.einsum('bxt,bjxt->bj',v*v,da)
        _,g,ga=potential(u,a);p-=.5*h*g;P-=.5*h*np.einsum('bxt,bjxt->bj',ga,da)
        q+=.5*h*P
    a,da=geom(q); testu=u+.1*np.sin(th)[None,None,:]*u; testp=.07*vol*a*testu
    _,_,ga=potential(testu,a); ga-=.5*testp**2/(vol*a*a)
    analytic=np.einsum('bxt,bjxt->bj',ga,da)
    for j in range(2):
        delta=np.zeros_like(q);delta[:,j]=1e-5
        fd=(energy(q+delta,P,testu,testp)[0]-energy(q-delta,P,testu,testp)[0])/2e-5
        assert np.max(abs(fd-analytic[:,j]))<1e-8
    initial=tuple(v.copy() for v in (q,P,u,p))
    n=round(T/dt);dt=T/n; errors=0.;hist=[];max_exchange=np.zeros(seeds)
    for i in range(n+1):
        if i%max(1,round(.1/dt))==0 or i==n:
            H,W=energy(q,P,u,p);errors=max(errors,np.max(abs(H/H0-1)));max_exchange=np.maximum(max_exchange,abs(W-1))
            hist.append((i*dt,(q[:,1]-q[:,0]).copy()))
        if i<n:step(q,P,u,p,dt)
    times=np.array([v[0] for v in hist]);dif=np.array([v[1] for v in hist]); tail=dif[times>=T/2]
    R=abs(np.mean(np.exp(1j*tail),axis=0)); winding=abs(tail[-1]-tail[0])/(2*np.pi)
    locking=(R>.9)&(np.ptp(tail,axis=0)<np.pi)
    print(kind,eps,nx,nt,dt,'Rmean',R.mean(),'lock',locking.sum(),'windingmean',winding.mean(),'exchange mean/max',max_exchange.mean(),max_exchange.max(),'error',errors,flush=True)
    print('R',np.round(R,5),'locked IDs',np.flatnonzero(locking),flush=True)
    assert errors<.005
    if eps==0:assert max_exchange.max()<.005 and np.max(abs(P-initial[1]))<1e-12
    q,P,u,p=[v.copy() for v in initial]
    for i in range(100):step(q,P,u,p,dt)
    for i in range(100):step(q,P,u,p,-dt)
    rev=max(np.max(abs(v-w)) for v,w in zip((q,P,u,p),initial)); print('reverse',rev,flush=True);assert rev<1e-9
    return R,locking
for kind,eps in [('exp',.3),('power',.3),('exp',0.)]:run(kind,eps,16,16,.01)
for kind in ['exp','power']:run(kind,.3,32,32,.005)
~~~

Physical discriminator: independently calibrate c,ell,E0,I, modulate two mechanically free annular deformation orientations rather than driving their phase, measure their relative angular velocity and scalar cavity energy; model predicts opposite signed energy exchange and time-dependent mass term. This preparation does not discriminate arithmetic physics from generic wave mechanics. For meaningful follow-up do not merely increase the coupling until something locks. Compute frozen metric cavity eigenfrequencies versus relative orientation and derive the adiabatic rotor potential from conserved wave action, with controlled scale separation and independently tested frequency curvature; compare exponential/power and phase-random controls to actual dynamical libration boundary. If phase selection remains a generic wave-action effect, retire it as arithmetic generator. No routine notification; manager audit requested. No other lane or schedule modified.

RESUME HERE PS7: P1 OPEN. Derive adiabatic wave-action torque from a single independently computed instantaneous scalar eigenbranch, then measure the trapping separatrix against full reciprocal dynamics at slow rotor speed. Keep finite-cavity eigenvalues separate from open scattering poles. 
