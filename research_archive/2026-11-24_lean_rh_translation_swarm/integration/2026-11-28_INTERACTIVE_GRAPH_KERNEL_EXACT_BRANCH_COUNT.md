# Exact graph-kernel branching count for the native grid exchange
28 November 2026. Human finite algebra and source-matched improvement to the finite support bound. Not a compact Lean replay, not a full-chain comparator, not RH closure. Credit Alpöge, Sernau, Anthropic collaborators and Claude for the original graph kernel, gauge fixing and square transport. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207. Builds on 21074036870d8529aedd4fb593898e971b7b7edf and c8cf67c23fa91b98cc4b88e0565c4c4ddce84c53.

## 1. Actual source, not a hypothetical kernel
SquareLawFourier.lean blob 30b9b78f2a54057e44688b7eadd3a97912996050 defines graphKernel chi e x y as zero except for pairs
    y = firstCols(e,k), x = invLastRows(e,k), k in GL_{a+b}(R),
where e identifies b+a with N+n, y is (N+n) by b, x is a by (N+n), and nonzero value is chi(det k)/|GL_b(R)|. Use finite commutative ring R, q=|R|, with all native character/unit conditions. The source proves well-definedness, equivariance and an exact partner identity, and chooses an orbit representative function d(y) equal to |GL_b(R)| on a single representative of the right GL_b orbit and zero otherwise. The source proves nonzero d(y) graphKernel entries are roots of unity and preserve the required left inverses.

## 2. Exact nonzero fiber count
Fix y admitting a nonzero graphKernel entry, and choose k with firstCols(e,k)=y. Reindex by e; all other l with the same first b columns have
    k^-1 l = [[I_b,B],[0,C]], C in GL_a(R), B in Mat(b,a,R).
Indeed the first b columns equal the inclusion, and invertibility of the block triangular matrix forces C invertible over a commutative ring (determinant criterion). Conversely all such matrices are invertible. Its inverse is [[I_b, -B C^-1],[0,C^-1]], hence
    invLastRows(e,l) = C^-1 invLastRows(e,k).
The map C↦C^-1 invLastRows(e,k) is injective because invLastRows(e,k) has a right inverse (last columns of k). Every C is realized by B=0. Thus EXACTLY |GL_a(R)| matrices x have graphKernel(x,y) nonzero. For unit determinant the character value is nonzero. This count is also a direct description: the x are the isomorphisms from the quotient R^(a+b)/im(y) to R^a, written as maps from the full free module. No enumeration of B is required. For y with no completion the fiber is empty.

For fixed x admitting a nonzero entry, the same reasoning with the inverse matrix or the symmetry of the quotient gives exactly |GL_b(R)| y's: y ranges over bases of ker(x). Consequently the absolute row sum of graphKernel is 1 and its absolute column sum is |GL_a(R)|/|GL_b(R)|. The graph kernel is not a probability measure in both directions unless dimensions match. These absolute sums are invariant under complex conjugation and every field automorphism because the phase is a root of unity and the denominator is rational. The source's sum_graphKernel_mul already exploits the fixed-x orbit; the new application is the fixed-y count in the grid move.

## 3. Apply to the ACTUAL IsTidy.exists_square_move
GridMove.lean blob c1cb8b1e2cf780d03ae869204320c3f25573cc02 defines
    y(S) = fromRows (S(p,v)) ((S(Q,U)).submatrix τ σ).toCols1
    G(d) = Λ.bind( d(y(S)) * graphKernel χ ε (M2.fromCols((M1.submatrix ρ τ).toRows1),y(S)) * additive phase, t(S,M)).
The source proves G(1)=G(d) by equivariance and right-orbit averaging. Its existing IsShortSum bound counts the two matrices M1,M2 separately by tupleBound²; it retains root-of-unity coefficients and left inverses. Let a=card(NodeIndex r), b=card(NodeIndex p), N=card(NodeIndex v), n=card(NodeIndex U), t=card T. The supplied equivalences σ,ρ,τ,ε ensure N+n=a+b, and rank of R node=a+t. M2 is a by N, reindexed M1 is (a+t) by n. For fixed S:
- x = [M2,top_a(M1)] ranges over a by (N+n) matrices; there are exactly |GL_a(R)| admissible x if y(S) has a completion, else none.
- bottom_t(M1) is free, q^(tn) possibilities.
- d(y(S)) is either zero (no contributions) or cancels the denominator |GL_b|. The additive phase has modulus one, so every nonzero coefficient still has modulus one and is a root of unity, as in the native proof.
Thus the exact NONZERO branch count of the bind before possible collisions/cancellations is either 0 or
    B_square=|GL_a(R)| q^(t n) <= q^(a²+t n).
Compared to full enumeration q^(aN+(a+t)n)=q^(a(a+b)+tn), the retained fraction is
    B_square / B_raw = |GL_a(R)| / q^(a(a+b)) <= q^(-ab).
This is not a claim that the original code literally iterates all these pairs at runtime; it is a refinement of its analytic support-count estimate. Because the original proof of H.2.bind also establishes the required left inverses for every nonzero branch, simply restrict its index set to the nonzero coefficients to obtain the sharper short-sum representation. The same G(1)=G(d) identity, equivariance, and square-law scalar C are retained. More precisely track an explicit support budget S0 instead of integer order n_old in IsShortSum: each square multiplies it by B_square, not tupleBound². Any collisions only reduce the number of distinct support tuples; the bound is on terms with multiplicity. Use a multiset/list or dependent pair index to preserve repeated coefficients, rather than claiming each aggregated coefficient is a root of unity.

For any complex automorphism sigma, the resulting functional satisfies
    |sigma(Phi(f))| <= S0 B_square max_{supported tuples z} |sigma(f(z))|.
The p-adic sup bound is unchanged: coefficients remain units. One can track the exact support product for successive moves, but must also include the distinct descent_past_gridPathMap expansions and initial datum from GridFirstColumns.lean. No claim that all these factors are reduced by the same exponent. This is a genuine arithmetic-free tightening of the *existing* finite-data size majorant, not a new square-law proof.

## 4. Fourier side: exact normalized lift transform
With native unnormalized matrixFourier using primitive additive ψ and trace pairing, nextDatum p at blocks [[Y,X],[0,I_t]] equals p(-Y)/q^(nt). For dual blocks [[A,B],[C,D]] compatible with the transposed dimensions, trace product = tr(A Y)+tr(C X)+tr D. Orthogonality of primitive characters on the free X block gives
    matrixFourier(nextDatum p)([[A,B],[C,D]])
      = 1_{C=0} ψ(tr D) matrixFourier(p)(-A).
For conjugated p the same formula holds with conjugated input p, since the divisor is rational. This also follows from the free-block summation already present in SquareLaw.sum_fourier_eq_nextDatum; no claim of novelty for the Fourier identity. Together with the exact support fiber count this makes the finite probability recursion explicit in both position and Fourier coordinates.

## 5. Remaining full-chain arithmetic frontier
CrudeRows.lean blob e84f4b0e67ed7dbfd727f8ec2dbf05a8d1e5440c has gridPeriod_climb and endPeriod_le; replacing the tupleBound² estimate by the product in §3 could tighten the finite term in the latter, but endPeriod_le also uses weight-jet bounds, class counts and end branching. Its stated exp(x^200 b²) bound cannot be replaced by the short-row budget merely from the graph count. The route transports the original grid period with scalar CostsSquares(2m²); it does not construct a full-chain J_theta satisfying Θ_theta* J_theta=Γ_theta A_chain with the PRODUCT of the individual comparison Hecke-value factors. HeckeValueHeight.lean blob f61d2e3c521863d4f814e3338e37c4e2c2fd1f84 controls those factors, not an integral identification of the auxiliary target lattices. A proof of the full-chain comparator or an independent rank-filling argument remains necessary. No native verification, no verified supplier deletion, no independent RH proof.