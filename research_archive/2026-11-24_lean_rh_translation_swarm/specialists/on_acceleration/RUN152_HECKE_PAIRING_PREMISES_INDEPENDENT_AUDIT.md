# RUN152 independent audit — actual Hecke pairing premises h and hn
30 November 2026. Scoped symbolic acceptance of the prime-window RUN152 derivation (blob 0e06af75dc9ec41f4a383b467ce41d7341335dbe), not native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Manager board 97eb241a110598707c2a74f28659c6e1962e1619, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 1a4bf60644a5bc147f91b205e538f98bf6a34e45, ledger e8e52915e0124f37063db7f9bd25fff9fbbe0eab. Read both directive revisions and five lightning checkpoints. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Independent derivation and precise scope
Actual caller New/TwistedHecke/ElementaryDivisors.lean 217–246 (blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307); Counting.lean 161–166 (42f70c497698b45ac20533664cb50929222151b9); TwistingData.lean 84–114 (fd376cc6956e23a5cc117093e5f4083238cbc144). Retain every original HasType premise, including finite indexing, characteristic-zero valuation domain O, local W, original twisting data T, nonunit p, w²=p, HeckeSizes, adjacent labels, both original surjective depth frames, both separate Q,d,R and Q',d',R' factorizations, and original projector b,Z with all three clauses. The first frame uses the bijection from hs on the finite index set and the second uses the product association/coset representatives. Neither is assumed to be the other.

Let L=(k+k²)(o₀N)N, A=p^L=w^(2L), c=2L+2, I=(w^c), D_b=diag(b). Counting gives y≥6c+2, so both y−(4c+2)≥2c and y≥2c. Nonunit p implies nonunit w; T.w_ne_zero gives w≠0 and hence Aw≠0. These are local facts, not assumptions on the more general of_pairing.

Write T₀ for the finite outer set indexing the u blocks (X times parahoric quotient), and H for their internal matrix index. The common outer index is T₀×H, with the monomial coordinate separate after the exact product reassociations in the two calls. Let U=blockDiag(u.1), V=blockDiag(u.2). On that common outer index U V=I: off-block terms are zero and on each block u.1 and u.2 are inverse matrices. Put M=(V⊗Z)R'^T and β=Q'^T(U⊗D_b) as in 236–237. Mixed product gives

    βM = Q'^T (I⊗D_b Z) R'^T.

For any column i and j, sum over the common outer index t, with q_t=(Q'e_i)_t and r_t=(R'^T e_j)_t. The difference from A(Q'^T R'^T)_ij is the sum over t of
    q_t^T D_b Z r_t − A q_t^T r_t.
Every summand belongs to I by hZ' and hQ' applied to e_i at the lower threshold y−(4c+2). All t are covered by hQ'. Since R'Q'=I, Q'^T R'^T=I. Thus w^c divides every entry of βM−AI; Aw=w^(c−1) divides w^c, giving h exactly. No use of hρ, no b/Z invertibility, no swapping transpose order. Empty sums are harmless.

For hn let s,t,F be arbitrary with Qs−Mt=Aw F. For every outer frame x the Kronecker expansion gives
    (Mt)_x = Z B_x,     B_x = Σ_j V_xj (R'^T t)_j.
The scalars V_xj lie in O and commute with entries of Z. By hQ at threshold y, (Qs)_x lies in excessCond(I,y), and by hZ so does Z B_x for every B_x. This is a submodule, so the difference belongs to it. For EVERY γ in the original Levi and EVERY α with some letter excess>y, apply the linear action and read the coefficient:
    w^c | Aw (ρ(γ)F_x)_α.
In the domain, w^c=Aw·w and Aw≠0; cancel that factor in the divisibility equation (not an inverse in O). Hence w divides the coefficient. Since w is a nonunit in the local valuation ring, it lies in the maximal ideal, which contains the coefficient. The result is precisely the original translatesIn condition with the same Levi/excess set, for all s,t,F,x,γ,α. It requires no uniqueness of F, no division by Z or b, and no restriction to standard basis vectors for hn. The basis-vector reduction was used only for h. The generic of_pairing is not being strengthened by adding the local nonzero guard to it.

**Acceptance:** both h and hn in RUN152 are valid with the retained depth and projector premises. This independently pays the actual caller junction and can be integrated once with RUN150; it does not prove the projector construction, determinant incidence, root lemma or final hρ image inclusion. Do not reopen the completed generic Smith argument, RUN151 depth cap or the peer's final image-map lane.

## Adaptive URT trace
Start at the two actual outstanding premises h and hn. Candidate 1 (pair inverse blocks before evaluating coefficients) pays h via the existing lower-threshold supplier; candidate 2 (start from the upper threshold y alone) is rejected because membership at y is weaker than membership at y−(4c+2). Recompute: h paid, hn unpaid; use the common Z reshape and merge the identical excessCond(I,y) contexts instead of solving for F by division. After the nonzero guard, propagate the common maximal-ideal condition to the generic pairing receiver. Reject cancellation without Aw≠0 (generic of_pairing allows zeros), or cancellation by b/Z (no such hypotheses). Both local premises paid conditional on named suppliers; remaining original projector and depth supplier dependencies retained. This is local adaptive symbolic routing on actual callers, not a new graph traversal benchmark or a hypothetical cut treated as actual deletion.

## Executed fail-on-error source gate
The following connector JS gate was executed on the actual complete pinned files. Result: 24/24 assertions (3 blob identities, 21 exact anchors). Reproduce in a connector-enabled JS session using the same GitHub file-read action. This gate authenticates the source; the mathematical proof is the symbolic argument above.

```js
const up="lsernau/grh-lean",ref="72fead102f663d5c7a407964a13dc0cf9d977207",base="grh-compact/src/New/TwistedHecke/";
const specs=[
["ElementaryDivisors.lean","1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307",["R * Q = 1","a * w ∣","Q *ᵥ u - M *ᵥ v = (a * w) • F","2 * c ≤ h → (Q *ᵥ j) ∘ (e, ·) ∈ T.excessCond","(θ - (4 * c + 2))","T.w ^ c ∣ y ⬝ᵥ (b * Z *ᵥ F) - T.p ^ ((k + k ^ 2) * (T.o₀ * N) * N) * y ⬝ᵥ F","set c := 2 * _ + 2","blockDiagonal (u · |>.2) ⊗ₖ Z * R'ᵀ","Q'ᵀ * blockDiagonal (u · |>.1) ⊗ₖ diagonal b","← transpose_eq_one.2 hR'","hQ' (Pi.single i 1)","pow_dvd_pow_iff T.w_ne_zero hu","sub_mem (hQ v x (by bound)) (hZ _)","kronecker_mulVec_vec","surjective_id.prodMap hs.bijective_of_finite.2"]],
["Counting.lean","42f70c497698b45ac20533664cb50929222151b9",["def HeckeSizes","6 * (2 * ((k + k ^ 2) * (d * N) * N) + 2 :) + 2 ≤"]],
["TwistingData.lean","fd376cc6956e23a5cc117093e5f4083238cbc144",["def translatesIn","∀ g ∈ @levi k W _ τ, ∀ β ∈ B","abbrev excessCond I h","lemma w_ne_zero [CharZero R]"]]];
let count=0;for (const [file,sha,anchors] of specs){let a=(await tools.mcp__GitHub__fetch_file({repository_full_name:up,path:base+file,ref})).result;if(a.sha!==sha)throw Error(file+" SHA");count++;for(const s of anchors){if(!a.content.includes(s))throw Error(file+" missing "+s);count++}}
if(count!==24)throw Error("wrong coverage");text({sourceAssertions:count});
```

Direct historical job-list reads for 46167991747, 46232195227 and 46292558378 returned all 9 jobs completed/success. No new Lean replay, native scanner/pruner run, graph retirement, or duplicate dispatch; no finite-model tests claimed. Canonical editor intake now 8796 whitespace words (−89 from 8885), historical 76149 versus 81138 lines, not a matched original-root comparator. No verified net native subtraction or independent RH proof; A1–C3 OPEN, D/E conditional. Do not interpret symbolic acceptance as kernel verification.

**RESUME HERE:** editor may insert the h/hn argument in the existing A1 pairing paragraph once, preserving the named projector/depth premises. Manager should select the next independent unpaid root-reachable audit after receiving prime-window's final image-map delta (247–261), not duplicate that lane's current derivation. HANDOFF manager/editor/integration.
