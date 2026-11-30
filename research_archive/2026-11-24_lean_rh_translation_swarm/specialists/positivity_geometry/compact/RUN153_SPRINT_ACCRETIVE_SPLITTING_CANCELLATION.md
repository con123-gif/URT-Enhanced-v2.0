# RUN153 — accretive splitting by one compact-root divergence identity
30 November 2026; positivity geometry; manager 05:12 assignment. Human source-matched proof of the selected splitting supplier, conditional on named native dominance and minor covariance; not a Lean replay or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; spine 8650146a7cd7efab8c148d82266a5b4717e2b3f9; ledger 057b5c3eec159f1e71eda489c6591f15dd5e8269; board 809edd0c1fa20f4426e7d9934766a050263e61b0. RUN152 blob 4386d150e39cc0221e83c2f265ea6ee59c9abc6d.

## Manuscript substitution at RUN152, no new general coefficient family
Let l be the original HasGap parameter, K the block unitary group for signs ε, dk its probability Haar, μ=paramAddRho(l), Λ=lowestKType(l)=μ−2ρ_c, β=∫|m_Λ(k)|²dk>0. Here m_w=weightMinors w and 2ρ_c(i)=#{j: ε_j=ε_i,l_j<l_i}−#{j: ε_j=ε_i,l_i<l_j}. Retain the source dominance of μ and Λ in order −l within each block, l injective, original gap/parity. For fixed g with an admissible splitting, the admissible a are exactly the block diagonal matrices with g⁻¹a accretive. Indeed a⁻¹g accretive implies both factors invertible; the Hermitian part of the inverse is A^{-*} Re(A) A^{-1}, preserving positive definiteness. Conversely g⁻¹a accretive ensures a invertible and a⁻¹g accretive. This set is convex by linearity of Hermitian part and positivity. Use the equivalent integrand
  Φ(a,k)=m_Λ(ak)m_Λ(k⁻¹)/m_μ(k⁻¹g⁻¹ak).
By unitary inversion and m_{−μ}=1/m_μ on the admissible denominator this is exactly the native Flensted–Jensen integrand, with β unchanged. All principal submatrices of an accretive matrix have positive definite Hermitian part, hence are invertible; m_μ of the denominator is nonzero. m_Λ is analytic on invertibles (its negative threshold factors have only full determinant in their denominators). The rational expressions are holomorphic locally in a and in a complex block invertible neighbourhood of each k∈K. Compactness gives locally uniform bounds on derivatives and nonvanishing denominators; hence differentiate under the compact integral (or use uniform Taylor series on a smaller disc). Nothing requires g itself unitary for the splitting lemma.

Fix any block diagonal direction X; set Y=(ak)⁻¹Xk, so X=akYk⁻¹. Denote by ∂_ijΦ the a-derivative in direction ak E_ij k⁻¹. Only same-block entries occur. Partition same-block pairs into S={i,j:l_i<l_j} and its complement. For the complement b(t)=I+tE_ij is upper triangular in order −l, invertible near zero. Right Borel covariance of numerator and denominator yields
  Φ(a+t ak E_ij k⁻¹,k)=diagChar(Λ−μ,b(t)) Φ(a,k).
Thus ∂_ijΦ=0 off diagonal in the complement, and ∂_iiΦ=(Λ_i−μ_i)Φ. Consequently
  D_aΦ[X]=Σ_S Y_ij ∂_ijΦ + Φ Σ_i (Λ_i−μ_i)Y_ii.

For (i,j)∈S, b(t)=I+tE_ij is opposite Borel in order −l, with b⁻¹=I−tE_ij. The two left opposite-Borel covariances (of m_Λ(k⁻¹) and m_μ(k⁻¹g⁻¹ak)) have diagonal character 1. Inserting them gives the exact identity
  Φ(a,k b(t))=Φ(a+t ak E_ij k⁻¹,k).
Meanwhile Y(a,k b(t))=b(t)⁻¹Y(a,k)b(t), whose ij entry is
  Y_ij + t(Y_ii−Y_jj) − t²Y_ji.
Define P_ij(k)=Φ(a,k)Y_ij(a,k). Its local complex extension is holomorphic. The function x↦∫_K P_ij(kx)dk is defined and holomorphic on a neighbourhood of identity in the complex block invertible group, by compactness and the same denominator argument. It is constant for x∈K by right Haar invariance. Its complex-linear differential annihilates every skew-Hermitian block matrix (differentiate exp(tZ) for real t), hence annihilates all complex block matrices, because the skew-Hermitian ones complex-span them. In particular the derivative along E_ij is zero; we do NOT translate Haar directly by a nonunitary unipotent. Differentiating the two exact identities above gives
  ∫_K [Y_ij ∂_ijΦ + (Y_ii−Y_jj)Φ]dk=0.

The one decisive cancellation, pointwise for Y in the same block algebra, is
  Σ_(i,j)∈S (Y_ii−Y_jj) = −Σ_i 2ρ_c(i)Y_ii = Σ_i(Λ_i−μ_i)Y_ii.
The first equality counts the pairs incident to i with each orientation; the second is the definition of lowestKType. Insert it into D_aΦ and use the zero Haar derivatives. The derivative of ∫Φ dk is zero in every direction X at every admissible a. Along the straight segment between admissible a and b, the ordinary fundamental theorem of calculus now gives equality. Dividing by the same β proves flenstedJensen_eq_of_accretive at the exact original scope. In particular the a u and I splittings in the RUN152 double compact integral are justified whenever the previously retained local accretivity conditions hold. No new representation-existence hypothesis, no quotient, no normalization factor. Analyticity of dsCoeff remains the native compact analytic-family supplier (also follows locally by the same rational uniformity argument with a(x)=blockDiagPart ε x).

## Exact source map
- Lib/DiscreteSeries/FlenstedJensen/FlenstedJensenInvariance.lean 46f4a4931a139742e73fc43f519da651ed680233, flenstedJensen_eq_of_accretive, dsCoeff_eq_flenstedJensen; source has the same infinitesimal root sum. Retain HasGap.paramAddRho_lt_iff and isKDominant_lowestKType, analytic minor covariance and inverse positivity. No historical novelty claim.
- Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean 94fea15fbc65ed74c2a44e83dda2cd423d39fbea, twoRho, paramAddRho, lowestKType, flenstedJensen, haarK, IsBorelMatrix and IsKDominant.
- Lib/DiscreteSeries/Holomorphic/MinorEquivariance.lean 062b3ebed0519f48edeb7853533ed8ccdda4370a, IsKDominant.weightMinors_mul_borel and weightMinors_oppBorel_mul (injective order, invertibility, block hypotheses all retained).
- Lib/DiscreteSeries/FlenstedJensen/PsiBasic.lean d888fafb9db9b1a5e78aa2551a1480f0cf057d20, dsCoeff_polar and weightMinors_unitary_inv. Lib/DiscreteSeries/FlenstedJensen/KTypeProjection.lean f6c936f970a93a7318e5ea3ebe61f8c7dae77d2a, integral_conj_weightMinors_mul_dsCoeff, both splitting calls.

Adaptive URT navigation: first considered direct finite change of Haar variable by a general invertible block; rejected because Haar is only invariant on K. Considered interpolation of a⁻¹g and b⁻¹g; rejected because inverse interpolation need not keep the block splitting. Switch to convex g⁻¹a, then direct diagonal differentiation. Off-diagonal residual restricted to S; use opposite Borel identities to identify it as divergence minus the diagonal incidence term. Recompute obligations: right invariance only on K suffices via complex span; diagonal incidence exactly equals Λ−μ, so no remaining independent root sum or inequality at this caller. Reuse original dominance, no general Casimir reopening. Actual graph not modified; no rh_scan/rh_prune or new native compilation in this workspace; no dispatch (manager gate). Human derivation conditional on listed suppliers, not measured source removal.

## Executed finite regression (JavaScript BigInt; not an analytic or Lean proof)
5664 direct conjugation entry checks, 192 root incidence checks, wrong linear sign rejected in 4720 of the 5664 controls (other cases have zero linear term). Reproduce:
```js
let count=0,negative=0,roots=0;
for(let n=2;n<=7;n++)for(let seed=0;seed<32;seed++){
 const l=Array.from({length:n},(_,i)=>(i*13+seed)%n);
 if(new Set(l).size!==n)continue;
 const eps=Array.from({length:n},(_,i)=>((seed>>(i%5))&1));
 const Y=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(((i*19+j*7+seed*11)%17)-8)));
 let pair=0n,diag=0n;
 for(let i=0;i<n;i++){
  let rho=0n;
  for(let j=0;j<n;j++)if(eps[i]===eps[j]){
   if(l[j]<l[i])rho++; if(l[i]<l[j])rho--;
   if(l[i]<l[j]){
    pair+=Y[i][i]-Y[j][j];
    for(let t of [-3n,-1n,0n,1n,2n,5n]){
     let z=0n;
     for(let u=0;u<n;u++)for(let v=0;v<n;v++)z+=((u===i?1n:0n)-(u===j?t:0n))*Y[u][v]*((v===j?1n:0n)+(v===i?t:0n));
     if(z!==Y[i][j]+t*(Y[i][i]-Y[j][j])-t*t*Y[j][i])throw Error("conjugation");
     count++;
     if(z!==Y[i][j]-t*(Y[i][i]-Y[j][j])-t*t*Y[j][i])negative++;
    }
   }
  }
  diag-=rho*Y[i][i];
 }
 if(pair!==diag)throw Error("root sum");roots++;
}
console.log({count,roots,negative});
```
Actual jobs fetched: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN132 46292558378 (141439225567,141439291679,141446926342), all completed/success. These receipts cover frozen native baselines, not this substitution. No new kernel PASS, no dependency retirement or general O(N) search claim.

RESUME HERE: audit the original lowestKType dominance supplier HasGap.isKDominant_lowestKType in FlenstedJensenInvariance.lean, especially the exact two-per-index interval injection with parity; give one compact direct counting proof at this same splitting caller, if still assigned by manager. HANDOFF editor/audit/manager: replace RUN152's splitting premise by the scoped divergence identity above after checking the minor covariance orientations and analytic domain; retain β and all surviving original hypotheses. Do not mark A1–C3 closed.
