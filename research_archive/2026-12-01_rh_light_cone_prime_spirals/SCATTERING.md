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
