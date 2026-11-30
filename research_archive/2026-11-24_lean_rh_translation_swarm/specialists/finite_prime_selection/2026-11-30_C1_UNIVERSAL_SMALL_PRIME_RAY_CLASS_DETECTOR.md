# C1 — universal small-prime ray-class detector and exact count

30 November 2026, manager 15:15 GMT assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Upstream pin 72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Root AGENTS 8db0201d (subdirectory AGENTS absent), mission d659bda3, board e081fcbf, ledger d596382d, spine aa7a10de, Galois RUN125 and peer RUN159 small-prime/common receiver read. This pays the separate generator supplier, not the receiver, joint large-prime induction, or affine reservoir assigned to other lanes.

## 1. Universal homomorphism detector: one finite quotient

At Avatars.lean 209–235, let K be totally imaginary, G its absolute Galois group, S the given finite set of finite places, and J the finite ideles. Let A consist of ideles whose coordinates at S are m-th powers, B of ideles which are units outside S, and U of ideles that are units everywhere. Set H=K^×(A∩B). Assume I=[J:A] finite, as in the native statement (m is a natural number, not necessarily positive in the empty-S branch). Then

    [J:H] = [J:K^× B] [K^× B:H] divides h_K I.

Indeed U⊂B and J/(K^× U)=Cl(K), so the first factor divides h_K. The second factor is the order of a quotient of B/(A∩B) ≅ AB/A, hence divides I. This proves divisibility, not merely a size inequality. For positive m the power subgroups are open by the local structure theorem below; B is open for finite S. Thus H is open of finite index. For S=empty, A=J for every m including 0 and H=K^×U.

Classical global reciprocity and existence: each open finite-index subgroup of the idele class group is a norm subgroup of a finite abelian extension, and the Artin map identifies the quotient with its Galois group. Use Sharifi, Algebraic Number Theory, §§10.4, especially Theorem 10.4.14 and the global reciprocity law and local compatibility, https://www.math.ucla.edu/~sharifi/notes/algnum-ch10.html . Since K is totally imaginary, all infinite local factors are connected and have trivial image in finite quotients. Apply this to H times the full archimedean factors. It yields a surjection G→Q≅J/H. No Chebotarev or RH/GRH input.

For any locally constant additive homomorphism x:G→C into an arbitrary abelian group C, compactness gives finite image (equip C with the discrete topology); x defines a finite abelian extension through its open kernel. If mx=0 and x kills inertia off S, the composite of x with reciprocity kills A∩B by local compatibility: on S the m-th powers map to m times a value, off S the units map into inertia. Principal ideles are killed by global reciprocity. Thus x factors through this SAME Q, independently of C and x. Chosen places suffice since homomorphisms are invariant under conjugation. This uses the forward local/global reciprocity theorem, not RUN125's Kummer converse and not an assumption of detection. Decompose the finite abelian Q into cyclic factors of orders n_i≥2 (omit trivial factors), choose lifts b_i in G of their standard generators. Then n_i x(b_i)=0, and x=0 if all x(b_i)=0; product n_i=|Q| divides h_K I. This is exactly the native generator interface, including the separate zero-twist m=0, S=empty case for which product n_i divides h_K. No field assumption on C, no cyclicity assumption on Q, and the lifts are group elements, not asserted to be rational primes.

## 2. Local power index and explicit small-prime budget

At Avatars.lean 24–49, for m>0 and a nonarchimedean number-field completion K_v, with |π|_v=1/#k_v, the local index is

    [K_v^×:(K_v^×)^m] = m |μ_m(K_v)| |m|_v^(-1) ≤ m² |m|_v^(-1).

Proof: valuation gives the factor m; the local multiplicative group is Z times its finite torsion group times Z_p^[K_v:Q_p] (deep principal units via p-adic logarithm, then structure theorem for finitely generated Z_p-modules). The finite group's cokernel has cardinality its m-torsion; multiplication by m on the free Z_p-part has index p^[K_v:Q_p] v_p(m)=|m|_v^(-1). This also proves openness, including p=2 with sufficiently deep units, and needs no assumption that all m-th roots lie in K_v. See Sharifi, Ch. 6, Propositions 6.3.4 and 6.3.9 as cited in Lemma 10.8.3 (local structure; there his equality with m² uses the extra μ_m⊂K hypothesis; our inequality does not). Surjectivity of the finite coordinate projection from J gives I as the product of local indices. Product of norms of the S-parts of (m) is ≤ m^[K:Q], hence I≤m^(2|S|+d), d=[K:Q].

At OddShaBound.lean 19–57 use the *native* M=Nℓ²≥4, K=Q(μ_M), d=φ(M)≤M, S=places over ℓ, |S|≤d from the ramification/inertia degree identity. K is totally imaginary since M>2. The original cyclotomic discriminant formula gives |disc K|≤M^d. The actual classNumber_le in ClassNumberBound.lean is h_K≤(2^d |disc K|)^(d+1); it is NOT the sharper Minkowski bound alone. Therefore, with r the number of nontrivial cyclic factors,

    2^r ≤ product n_i ≤ h_K I
        ≤ (2^d M^d)^(d+1) M^(3d).
    r + φ(M) ≤ (d+1)d(1+log₂ M)+3d log₂ M+d
             ≤ M³+5M²+2M ≤ M⁴.

For the last step log₂ M≤M and d≤M. For M≥4, M²−M−5≥7, hence M⁴−M³−5M²−2M=M²(M²−M−5)−2M≥0. The intermediate polynomial is a conservative bound, not a claim about minimal generators. The actual finite image of the source sum type has at most φ(M)+r elements. With N≤y and ℓ≤y², M≤y⁵, hence #s≤M⁴≤y²⁰. This pays the quantitative hypothesis at the same caller; no use of the desired Sha length bound.

## 3. Universal cocycle transport, not a changed twist

Fix E embedded in Q(μ_N), G_E=Gal(Ω/E), and f=cyclotomic restriction G_E→(Z/M)^×. Its kernel identifies with G_K through the native restriction-of-scalars inclusion r, since E⊂K. Choose representatives in G_E for im(f) and the b_i∈G_K from §1 for m=M, S over ℓ. (The native invFun is indexed by all (Z/M)^×; arbitrary off-image values do not affect detection.) The detector set is these points together, independent of O,n,e, with count above.

For an original Selmer cocycle z:G_E→O/(ℓ^n)(−e), zero at these points, induct on k with ℓ^k z=0. Base k=0 immediate. Apply induction to ℓz in the *same* module, with all original inertia guards, to obtain ℓz=0. On ker f, the cyclotomic action is trivial modulo ℓ, hence acts trivially on the ℓ-torsion of O/(ℓ^n) for every integer Tate exponent e. Consequently z restricted along r is an additive locally constant homomorphism, killed by ℓ and hence M. At each finite place of K outside S, its inertia maps into inertia above the underlying place of E outside ℓ (place-over restriction), so the Selmer vanishing condition gives exactly the premise of §1. Thus z=0 on ker f. Write any g=h·a with h∈ker f and a the chosen lift of f(g); the cocycle law gives z(g)=z(h)+ρ(h)z(a)=0. No change to n, e or O, no division by ℓ, no coefficient finiteness assumption in the generator lemma. This handles n=0 as well. It is the native proof at lines 45–57 in readable form; RUN159 owns the separate same-twist common length receiver at 121–126.

## Exact source links and status

- [Avatars 24–49](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/Global/Avatars.lean#L24-L49), [209–235](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/Global/Avatars.lean#L209-L235) blob dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa: actual index and cyclic decomposition bodies read.
- [OddShaBound 19–57](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean#L19-L57), [80–85](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean#L80-L85), [121–126](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean#L121-L126) blob 71e1148ba135da7530abe211af57ba8a0d63f195.
- [ClassNumberBound 11–25](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/General/NumberTheory/ClassNumberBound.lean#L11-L25) e0078b852468ddabc3c288509bd9a45a79dc4aee. Retain its original Minkowski/ideal count and cyclotomic discriminant theorem as named known results.
- [SelmerBasic 55–73](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerBasic.lean#L55-L73) 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e: distinct finite-cocycle reservoir, not a substitute for the uniform generator bound.

Status: source-matched human derivation conditional on explicitly named classical global/local class field theory, local field structure, class number bound and cyclotomic discriminant. No identified additional premise at the universal detector interface under those inputs. No independent audit, fresh Lean execution, native PASS or source retirement in this run. No change to canonical files, schedules, frozen RUN109/119/132 or accepted literal comparator. URT navigation: selected the common finite quotient instead of counting each cocycle or invoking prime selection; actual generator budget is the reason, not an O(N) proof-discovery assertion.

**HANDOFF manager/editor/audit:** use §§1–3 as the single classical-citation paragraph behind RUN159; preserve the separate e=0 divisibility and same coefficient twist. Independent check of the local power-index scope (especially S empty/m=0), quotient index divisibility, polynomial bound, and image representatives before integration. No duplicate native build. This is not an independent RH proof.
