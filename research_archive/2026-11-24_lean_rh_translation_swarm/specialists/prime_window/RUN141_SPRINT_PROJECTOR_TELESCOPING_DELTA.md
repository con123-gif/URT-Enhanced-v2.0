# RUN141 — A1 approximate projector: one telescoping congruence at actual caller
30 November 2026. Manuscript-ready derivation conditional on the original class-mean, invariant-diagonal and coefficient-filtration suppliers; not independent closure of those suppliers or RH. Credit Alpöge, Sernau, Claude and collaborators. Preserve RUN109/RUN132 and all original mathematics.

## Exact context and source
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. ElementaryDivisors.lean 153–208 (blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307), actual call 232–241 and use of image condition 242–246; ClassMeans.lean 21–28,57–85 (b0cc77bf52f463d3c62d755b43030f964d32f8cf); FrobeniusFactors.lean 25–60,102–139 (c6cb25c36279a298cf4de03a6b788786354e00f3); TwistingData.lean 25–44,53–92 (fd376cc6956e23a5cc117093e5f4083238cbc144). All read directly. Same T,N>0, local W, char-zero valuation domain O, p nonunit, w²=p, P=p^o₀>=5, q=P^N, N=2ℓ, a+1=r, and original size Nnk(ℓ+2)+n+k<P^ℓ; no changed HeckeSizes, c, θ, U or U′. Let I=(w^c), f=o₀N, G=Levi(twoBlock k r), ρ=letterRep n. Write E_i(β) for original excess weight at i, and L_i(ν),R_i(ν) for row/column weights of the generic-matrix monomial at letter i with indexWeight (δ_r−δ_a)/P^ℓ. Use τ=θ−(2c+1). Define D=Nnk(ℓ+2)P^ℓ. Multiplying the size condition by P^ℓ gives D<q and D+k<q (k>0); n<q. Thus both original mean hypotheses hold at degree D; no stronger degree restriction.

## Shared multilinear construction
Let H be the matrix of generic Frobenius factors, and Z(l) its entrywise image under the tensor dual of the N linear forms l_i. On a monomial with letter factors ν_i this dual gives the product of the l_i(X^ν_i). It is multilinear (ElementaryDivisors 139–166); equivalently define it on monomials and extend linearly. By degree_le_of_coeff_frobOperator each letter degree of a nonzero coefficient of H is at most D. For g∈G, conjugating every argument by the same g via C_g(X_i)=ι_i(g⁻¹)X_iι_i(g) yields Z(l∘C_g)=ρ(g⁻¹) Z(l)ρ(g) by frobOperator_map (note inverse orientation). All factors must use the same g, never independent frames.

Use ClassMean.exists_mean twice per letter. A_i is the mean with property True (evaluation on degree≤D); K_i with property L_i>τ. Both are conjugation invariant, both kill unequal row and column weights. Δ_i=A_i−K_i thus vanishes when L_i>τ. K_i belongs to the O-span of l_i∘C_u with u∈G and l_i vanishing unless L_i>τ. The degree cutoff makes Z(A)=p^(k² f N)Id: all means on each contributing monomial are scaled evaluation at the identity, and the generic factors at identity give identity (including the odd transposed adjugates). From exists_invariant_diagonal_form at degree n obtain b_β=∏_i b₀(β_i) with b_β b′_β=p^(k f N) and Bρ(γᵀ)=ρ(γ)ᵀ B for B=diag(b), B′=diag(b′). The equality holds on degree-n letters and tensoring gives the displayed relation also for odd letters, because inverse transpose and transpose commute. Set Z*=Z(Δ)B′, exactly the native construction.

## Image condition (all frames)
For any F and g∈G, invariance gives ρ(g)Z*F=Z(Δ)ρ(g)B′F. If E_{i+ℓ}(β)>θ, every surviving monomial in row β has all L_j=R_j and L_i≤τ, so |E_{i+ℓ}(β)−L_i|>2c+1. The original pow_dvd_coeff_conj_frobOperator with identity conjugator gives divisibility by w^c of that coefficient. Multiplication by integral means, summing and arbitrary integral input preserve I. Hence Z*F∈excessCond(n,a,r,I,θ) for all frames, not just the identity frame.

## Pairing condition: telescope instead of a subset expansion
For any fixed order of the N letters, multilinearity gives the exact identity
```
Z(A)-Z(Δ) = Σ_i Z(Δ_1,...,Δ_{i-1},K_i,A_{i+1},...,A_N).
```
Indeed replace one coordinate at a time, so each difference is K_i and consecutive intermediate values cancel. This has N outer terms rather than expanding the 2^N subsets used in the native proof (197–203). It is an editorial/algebraic simplification; does not estimate actual runtime or kernel reduction.

Fix y∈excessCond(n,a,r,I,θ−(4c+2)) and arbitrary F. In one summand, expand K_i by its original O-span property. All other means are invariant and kill L_j≠R_j; thus for each constituent l_i∘C_u, conjugate ALL the arguments by the same u, obtaining Z(m)=ρ(u⁻¹)Z(l)ρ(u). With the diagonal identity the paired expression becomes
```
y^T B Z(m) B′ F = (ρ((u⁻¹)^T)y)^T B Z(l) ρ(u)B′ F.
```
Since (u⁻¹)^T∈G, the new row test y′ has the SAME all-frame hypothesis. In each row β either E_{i+ℓ}(β)>θ−(4c+2), in which case y′_β∈I, or E_{i+ℓ}(β)≤θ−(4c+2). In the second case every surviving monomial has L_j=R_j for j≠i and L_i>τ, hence L_i−E_{i+ℓ}(β)>2c+1. The coefficient theorem applied at identity to these unconjugated linear forms pays I. Alternatively use the native key with u and test ρ((u⁻¹)^T)y; both are same-context. All summands therefore pair into I. At the boundary the strict inequality is supplied by L_i>τ, not a weak ≥ threshold.

Since B Z(A) B′=p^((k+k²) f N)Id, conclude exactly
```
w^c | y·Z_b(F) − p^((k+k²)(o₀N)N) y·F,   Z_b(F)=B Z*F .
```
Together with the image and diagonal symmetry this is the three-part exists_projector interface; no division by p or w, no changed quantifiers. The actual pairing at lines 237–241 uses hZ′ and at 242–246 uses hZ; neither can be omitted. The final determinant/index composition and primitive class mean construction remain separate.

## Adaptive navigation and evidence
Manager board blob 355f82df26d729ba819a6bd4dd269e0626b3dda9 assigns this seam; live spine 15d4770bc95aa38083e3d91d790166a2c5791e50, ledger 6292351650b581eea630a60fee6f5bba5e41c223, current mission d659bda372380d2f4ce11ced0abb469a0bff9e64 read. Pinned sprint 6369213f644dce0fd862090490e048b4723ba17e and lightning 915f23bed902066111065dbdf0c5c3342d15fb52 checked; five named checkpoints consulted. From the actual projector, tried direct evaluation (rejected: does not enforce image), expansion of all subsets (valid native fallback), and single-coordinate telescoping. After finding the shared threshold τ, reused the same coefficient lemma for image and pairing; remaining resistance moved upstream to ClassMean.exists_mean and pow_dvd_coeff_conj_frobOperator rather than redundant U/U′ estimates. Direct evaluation alone cannot replace Δ. No general O(N) proof discovery claim; N outer terms is only a symbolic multilinear count, not a runtime benchmark. No additional native overlay, source cut or build dispatched. Direct jobs read for frozen baseline 46167991747: pick/run/record completed success. No new Lean check or terminal audit; human proof still open. Independent editorial audit requested, especially conjugation orientation and degree guard.

RESULT: source-matched derivation of all three projector outputs conditional on the native class-mean, diagonal and coefficient-filtration statements. Keep those statements explicitly scoped/open at their own proof level. Do not retire source.
RESUME HERE: at ClassMeans.lean 80–136, reconstruct the invariant mean via the degree-d Schur algebra and its integral trace on the selected weight module N; establish the span clause at 131–136 (the exact K_i premise used above), retaining degree/determinant evaluation bounds and the original valuation-ring lattice. HANDOFF editor/manager: integrate only the telescoping and two complementary strict threshold tests, preserving all native evidence and primitive gaps.
