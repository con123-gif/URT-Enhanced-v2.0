# RUN164 — stable-range dual datum by one common displacement
1 December 2026. O(N) acceleration lane, manager 01:12 assignment. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec; lightning c894234c49cf82dac100631755fe71fc01127a7b; all five checkpoints read (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c). Spine 137620155b2b9b4e45639785c1cd7b5c89046c2a (12233 whitespace words), ledger ebab1daa9ecd3ca3b05a615be867221eaa9d4077. RUN163 suffix already integrated: do not repeat.

## Source-matched mathematical derivation, for independent audit
Exact interface SharpData:245–278: m>2n, A finite, P_A f=f, b arbitrary original splitting character. There exists ONE f' independent of g such that
    <f', pairWeil(1,b;g,1) f> = 1_{g_f integral at A} <f,pairWeil(1,b;g,1) f>.
Keep the source's inner product, all WeilData and original localLevel (integral invertible, not just integral entries). Write B=A∪bar A, e_B its idempotent. Under the standard finite coordinates on Hom(S,T), let x be the m×n integral isotropic frame from SharpData:234–240, obtained by embedding two copies of n and using the unit of norm −1 on the second copy. Let J be its selected-row inclusion matrix, so x* x=0 and J* x=x* J=I. Here * is conjugate transpose, not just transpose. The standard multiplicative absolute value v has integral ball v≤1. By finite denominator clearing (AdeleTopology:99–101), choose N≠0 with N π_w^−1 j^−1 integral at every w∈B, where j is the native anti-invariant scalar; hence z=e_B j/N satisfies bar z=−z, v_w(z)>1 on B. Put C=I+z x x*, κ=onHom(1,C), e=e_B J. Then C* C=I by x*x=0; C is supported on B. Set H=finHeisOp, W=ω, and
    f'=H(e) W(κ)(Δ_f(κ_f^−1) f).
The nonzero native multiplier Δ_f is exactly the one in SharpData:255–256, not an arbitrary renormalization.

Integral branch: G.onHom_snd gives action on matrix coordinates Y↦hYg_f^−1; if g_f∈localLevel(A), pairWeil(g,1)f remains P_A-fixed by projOn_pairWeil. H(e) fixes that vector, so unitarity removes H(e) from the first slot. Insert P_A in the other slot using its self-adjointness. Projections:194 gives P_A W(κ) f=Δ_f(κ_f^−1)^−1 f, canceling exactly the chosen scalar. This proves equality, not equality of magnitudes.

Nonintegral branch: use inverse-surjectivity as in source, and write G for the finite matrix of the inverse of the point used in the second coefficient slot (equivalently evaluate the coefficient at g^−1 with G=g_f). The fixed characters and nonzero Δ_f may be canceled when deciding whether the coefficient vanishes. It suffices to examine M=<H(e)W(κ)f,W(onHom(g^−1,1))f>. If any entry in row i of G is nonintegral at w∈B, choose l with v_w(G_il)=max_k v_w(G_ik)>1. Choose μ in the local value group with v_w(μ)=max(v_w(z),v_w(G_il)), and let σ be the single-place finite adele μ^−1 at w, zero elsewhere, as in SharpData:266–269. For every d∈Ô put Y=J_l e_i^T dσ, Z=C Y G. Then YG is integral (only row i of G is used, bounded by the chosen maximum); CY is integral (each entry of C has value at most max(1,v_w(z))). Both are zero outside w. Thus H(e_B Z) fixes W(κ)f by covariance and vacuum invariance, and fixes W(onHom(g^−1,1))f by the same argument, since the second inverse action takes Z to ZG^−1=CY. This is the exact common displacement at SharpData:272–277. The Heisenberg commutator and unitarity imply
    M = conjugate(ψ₀(tr(e* Z))) M.
If M≠0, ψ₀(tr(e* Z))=1 for EVERY d∈Ô. Now the entire matrix calculation is one contraction:
    J* C J = (1+z) I,
    tr(e* Z) = (1+z) G_il dσ.
The term G_il dσ is integral, so self-duality of ψ₀ (FiniteHeisenberg:43–48) forces z G_il σ∈Ô. But
    v_w(z G_il σ) = min(v_w(z),v_w(G_il)) > 1,
a contradiction. This uses the full family d∈Ô, not just d=1; the latter would not characterize the conductor. Thus all entries are integral on B. Unitary inverse is conjugate transpose, so integrality at conjugate places pays inverse integrality too, giving localLevel(A), not just the monoid of integral matrices. Empty A has z=e=0 and κ=1; n=0 has no bad row and the source group is trivial. Strict m>2n is preserved even though the frame itself only needs 2n≤m. The proof uses the original finite-place valuation surjectivity and global conductor self-duality; neither is being replaced by an unproved approximation.

## Exact downstream sharp cutoff (RallisFormula:196–228)
Use the original sharp F, real v, φ=integrated(v,F), y rapid and J-right-invariant, y' rapid, and strict rank. On the domain localLevel(S₀ᶜ), the finite coefficient is dataInner(F,F) times the indicator of J∩K_f, by IsSharp.coeffIntegrand_eq, and the real factor separates by pairWeil_integrated_all/dataInner_integrated. Continuity at identity and nonzero self-pairing give an open neighborhood in J∩K_f (the source's proof that J is open); finite positive index and the native Haar normalization give its volume 1/stdLevelIndex(J). Thus c=dataInner(F,F)/stdLevelIndex(J)≠0. Retain all native character weights and the optional u finite in the original formula; finite and real translates commute and the right-J factor disappears. No positivity assumption on a general matrix coefficient.
For each finite R of places, A=R\S₀ is disjoint from S₀, so the SAME φ is P_A-fixed by IsSharp.vacuum_off. Apply the preceding dual datum to φ and this A (f'_R may vary with R, never with g). Doubling with the original clean φ and arbitrary f'_R is valid by SharpData:150–154. The zero lift of φ makes its Petersson pairing zero. Nonzero target quotient volume gives exactly zero partial integral of the ORIGINAL integrable self-coefficient times the Petersson translate over localLevel(R\S₀). No need for a bound uniform in f'_R: the integrand after exact cutoff is the same integrable function for all R. The indicators decrease to localLevel(S₀ᶜ); use tendsto_partialIntegral (SharpData:229–232), not a formal limit of different matrix coefficients. Taking u=1, the sharp mass identity gives c times the real integral, and cancel c≠0. This is the actual receiver of RallisFormula:221–228 used by ReproducingFormula; the convolution and zero-detection receivers are already established and are not repeated here.

## Editor delta, not a second manuscript
At the existing stable-range Rallis sentence in §4(iii), replace only the phrase "fixed cutoff" with a reference to this derivation and a short precise summary after independent acceptance:
"exact dual cutoff (integral isotropic frame x, J*x=x*J=I, C=I+zxx*, bar z=−z, v_w(z)>1; common Heisenberg displacement CYG for Y=J_l e_i^T dσ gives ψ₀((1+z)G_il dσ)=1 for all d∈Ô, forcing min(v_w(z),v_w(G_il))≤1; retain inverse integrality and normalized vacuum projection), followed by antitone partial integrals at R\S₀ and cancellation of nonzero sharp mass."
This is local gap payment, not net compression; no new overlay or source deletion. Keep the explicit remaining OPEN doubling/Siegel–Weil quotient-chart and classwise translate-span obligations. The local cutoff is reconstructed conditional on the named native Heisenberg projection, conductor and covariance identities; independent audit pending.

## Reproducible fail-closed source certificate
Executed seven pinned blob checks and 37 substring assertions via connector; all passed. The exact manifest follows. To replay against a local checkout at the pin, run Python below from the source repository root. The Git blob SHA checks reject any changed source. This certificate is source authentication, NOT a Lean kernel replay or a test of the RH theorem.
```python
from pathlib import Path
from hashlib import sha1
spec = [
("Lib/SiegelWeil/RallisInner/SharpData.lean","ea9f665a9a89411f1353d098ff2e0a4e59a719f5",["lemma exists_integral_isotropic_frame","lemma exists_dual_datum","hA.cj","let z := idem A.conjClosure","1 + z • x * xᴴ","finMultiplier κ.2⁻¹ • f","inv_surjective.forall.2","← projOn_pairWeil hf _","projOn_ω","Finite.exists_max","w.valuedAdicCompletion_surjective","forall_psi₀_mul_eq_one_iff","rw [V, finHeisOp_comm, V]","mem_intGL.2","lemma tendsto_partialIntegral"]),
("Lib/Weil/CompactLift/RallisFormula.lean","8d41f50fc88d20a40531973b916aaac7491b8e72",["lemma IsSharp.partialIntegral_eq","hF.mass_eq","isCompact_Kf.relIndex_ne_zero","hF.coeffIntegrand_eq","lemma integral_eq_zero_of_lift_eq_zero","inner_product_formula hM a b (hF.clean v) hy hy'","tendsto_partialIntegral S₀","exists_dual_datum b hM","disjoint_sdiff_right"]),
("Lib/Weil/Construction/Projections.lean","7a187f8be18a00b889082b56818393f20a7f88e4",["lemma omega_finHeisOp","lemma dataInner_finHeisOp","lemma finHeisOp_comm","lemma finHeisOp_projOn","lemma dataInner_projOn","lemma projOn_ω"]),
("Lib/Weil/Construction/FiniteHeisenberg.lean","be448ff4db1da9bfa0fe7bd637272be079be2285",["lemma forall_psi₀_mul_eq_one_iff","self_dual","lemma psi₀_eq_one_of_mem"]),
("Lib/Adelic/Adeles/AdeleTopology.lean","4ef9cd90918e4a0bae2e3d42e99c29cad9da8aa2",["lemma exists_forall_mul_mem_Ô"]),
("Lib/Weil/DualPair/PairSumNegation.lean","d2f45383d2e972574a7e749da0f2b4bb9283c6da",["lemma projOn_pairWeil"]),
("Lib/Weil/DualPair/PairSplitting.lean","7060d2715dc64318e5f657357bce32c32bf11772",["lemma G.onHom_snd","p.2.2 ⊗ₖ p.1.2⁻¹.1.1ᵀ"])]
count=0
for p,h,guards in spec:
    b=(Path("grh-compact/src")/p).read_bytes()
    assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==h,p
    t=b.decode()
    for g in guards:
        assert g in t,(p,g)
        count+=1
assert count==37
print("7 blobs, 37 source guards")
```
Native endpoint run 46167991747 directly reread: pick/run/record completed success (3/3 historical). No new CI, native replay, graph rescan, rh_scan/prune/reduce/auto/frontier execution or retirement. Native subtraction remains zero. Adaptive path: rejected choosing independent f'_g (wrong quantifiers); rejected direct cutoff by merely replacing P_A f (already fixed and not a coefficient support condition); selected isotropic shear and common translation; recomputed after contraction, used conductor instead of a second estimate; merged fixed-integrand limit with prior sharp receiver. The unresolved local charge is the underlying analytic doubling identity at SharpData:150–195 with its two majorants and quotient normalization, and any still-unpaid finite projection foundations. No claim of O(N) general proof discovery.

RESUME HERE: have a peer audit the common-displacement and inverse-coordinate convention at SharpData:253–278; then inspect actual remaining doubling supplier SharpData:150–195 against already accepted clean graph and two-majorant audits, stop at first genuinely unpaid named chart/measure lemma, subject to manager assignment. No duplicate proof or live manuscript edit.
