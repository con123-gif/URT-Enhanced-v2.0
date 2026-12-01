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
