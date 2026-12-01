# RUN168 — theta multiplicity-one by Fourier residue classes
1 December 2026. SOURCE-MATCHED HUMAN DERIVATION, independent audit pending. No native patch or source subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. This is a classical alternative proof of a known supplier, not a new RH theorem.

## Scope and live allocation
Manager board c2dcd607840e640e9e25053b457826189900a02c selects this exact supplier; current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 137620155b2b9b4e45639785c1cd7b5c89046c2a, ledger 874edb0b4fdac904b7131bfd6368184643939c2b, original compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 and Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Original source: [ThetaDimension.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean) blob ed569261cc7a60fb2f0b0acc12f804a7201ee34e, lines 143–197 (declaration 148–197 = 50 physical lines). [LieExponential.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean) blob 0f875be95071681eaed1ec1377ecf56fcb60c1aa: actual definitions thetaSpace, riemannForm, IsAppellHumbert, IsPosRiemann, dualLattice and identities sub_eq_riemannForm, le_dualLattice, thetaShift_thetaShift, thetaShift_of_mem, thetaShift_comm. Retain all ten actual callers in kernel RUN140 (b930d1bea876e58c1326722d32b9847684147ee6); no new graph scan. Prior parameter route STOPPED per board, no duplicate translator quotient-mean proof.

## Exact same-hypothesis human replacement
Let V be a finite-dimensional complex space, L a full real lattice, B real-linear in its first slot and complex-linear in its second, Re B symmetric, χ the native unit-modulus semicharacter on L, E(u,v)=Im(B(u,v)-B(v,u))/(2π), E(u,iu)>0 for u≠0. H is the entire-function space with f(z+l)=χ(l) exp(B(l,z)+B(l,l)/2) f(z). We must prove all three conclusions: dim H>0, (dim H)^2=[L^∨:L], and complex span of all native U_a=thetaShiftEnd a equals End(H).

1. E is integral on L by le_dualLattice, alternating and nondegenerate by positivity. Also E(iu,iv)=E(u,v), by complex linearity in the second slot and symmetry of Re B. Use the classical integral alternating-form normal form (Frobenius decomposition), choosing a Z-basis e_1,...,e_g,v_1,...,v_g with E(e_i,e_j)=E(v_i,v_j)=0, E(e_i,v_j)=d_i δ_ij, positive integers d_i. This is a standard integer linear-algebra theorem; see Siu, [Theta Functions in Higher Dimension](https://people.math.harvard.edu/archive/213b_spring_05/theta_function_higher_dimension.pdf), pp. 13–19 (the dimension theorem is on pp. 17–19, inspected page images 17 and 19). This is the same classical dimension result cited in the original file, not an assumed RH lemma. We give the coefficient recurrence explicitly so no dimension or Schur assumption is needed. In genus zero χ(0)=1 from semicharacter and nonzero, H=C, all conclusions immediate; below g>0.
2. W=span_R(e_i) is isotropic; W∩iW=0 since otherwise a nonzero u and iu lie in W contrary to positivity. Thus the e_i are a complex basis. Write z in these coordinates; the v_j are the columns of Ω=X+iY, D=diag(d_i), G_ij=E(e_i,i e_j). G is real symmetric positive definite (J-invariance and skew symmetry); E(e_i,v_j)=d_i δ_ij gives GY=D, while E(v_i,v_j)=0 gives X^T D=DX. Thus DΩ is symmetric with positive definite imaginary part D G^(-1) D.
3. There is a symmetric complex bilinear S with S(e_i,z)=B(e_i,z): the matrix B(e_i,e_j) is symmetric by E(e_i,e_j)=0 and Re B symmetry. Choose complex-linear ℓ with exp(ℓ(e_i))=χ(e_i), possible since χ(e_i)≠0. Gauge h(z)=exp(-S(z,z)/2-ℓ(z)) f(z), an invertible linear change on entire functions. The transformations on the generators become
       h(z+e_j)=h(z),
       h(z+v_j)=C_j exp(-2π i d_j z_j) h(z),
   C_j=χ(v_j) exp((B(v_j,v_j)-S(v_j,v_j))/2-ℓ(v_j))≠0.
   Indeed B(v_j,e_i)-S(v_j,e_i)=B(v_j,e_i)-B(e_i,v_j)=2π i E(v_j,e_i)=-2π i d_j δ_ij. These generator laws are equivalent to the original full-lattice law after inverse gauge: the native semicharacter condition and B difference give the cocycle for all sums, and invertibility gives negative generators. No assumption on χ outside L.
4. Periodic entire h descends to a holomorphic function on (C*)^g under z↦(exp(2π i z_i))_i. Its unique Laurent expansion is h(z)=Σ_{m∈Z^g} a_m exp(2π i m^T z), normally convergent on compact polyannuli (iterated Cauchy formula). Comparing coefficients in the second generator law gives the exact nonzero recurrence
       C_j a_(m+d_j e_j)=exp(2π i m^T Ω_j) a_m.
   Consequently the coefficients in each residue class r∈Z^g/DZ^g are determined by a_r: injection H→C^(∏d_i), so dim H≤∏d_i. Conversely choose a_r arbitrarily for each residue and set, for every n∈Z^g,
       a_(r+Dn)=a_r exp(π i n^T DΩ n+2π i r^T Ω n)
                         ∏_j [ C_j^(-1) exp(-π i d_j Ω_jj) ]^(n_j).
   Direct quotient of successive factors (or equality without division if a_r=0) verifies the recurrence because DΩ is symmetric. Positive definite Im(DΩ) gives a bound exp(-c||n||²+C||n||) on each compact z-set for some c>0 and finite C (depending on compact set, r, Ω, C_j). Hence the series converges absolutely and locally uniformly, is entire, and satisfies both generator laws by reindexing. Arbitrary residue coefficients therefore really occur. This pays existence and the reverse dimension inequality without assuming multiplicity-one or invoking the native Poincare nonzero/quotient-mean argument. Thus dim H=∏d_i>0.
5. In the displayed lattice basis L^∨ consists of coordinates in (1/d_i)Z for both e_i and v_i directions; [L^∨:L]=∏d_i²=(dim H)². The induced commutator pairing on F=L^∨/L is perfect: for a∈L^∨, integrality of E(a,b) for every b∈L^∨ forces all e_i and v_i coordinates of a integral, so a∈L. Native U_a is invertible (U_a U_(-a)=I), U_l=χ(l)I for l∈L, and projective factors imply conjugation by U_b is well-defined on End(H) independent of representative b, with U_a eigenvector of eigencharacter exp(2π i E(b,a)). Distinct cosets a give distinct characters by perfection. Finite character orthogonality (average conjugations weighted by the inverse character) isolates each U_a from any linear relation. Since U_a≠0, the |F| representatives are independent. Since |F|=dim End(H), their span is End(H). This yields all three original conjuncts, preserving every caller, without circular use of thetaSpace_le_of_thetaShift_mem or schur_lemma. The finite argument alone would give only |F|≤dim End(H); do not infer multiplicity-one without step 4.

## Adaptive branch decisions and acceptance
Initial candidate A: finite Heisenberg/Schur only. Reject: any direct sum of two copies still has perfect commutator, so multiplicity is unpaid. Candidate B: use classical dimension theorem as named citation. On matching the source's arbitrary B and χ, the critical cost is exact gauge normalization and sign/2π factors. Resolving the gauge gives candidate C, the coefficient recurrence above; it replaces the analytic upper bound and nonzero argument together by a single Fourier residue calculation. Symmetry of DΩ then pays the previously separate existence/convergence requirement, so no Poincare series dependency needed for this human route. Reuse the native commutator identities for the final three-conjunct receiver, no new proof overlay. Ordinary Frobenius decomposition and Laurent expansion, not URT, justify the deductions. This is not O(N) general proof discovery.

Native cost: old theorem declaration 148–197 is 50 physical lines including signature (143–197 with preceding doc comment is 55, 54 nonblank). No same-signature positive-net Lean body is available. This route requires a formal integral symplectic normal form, complex basis coordinate gauge, several-variable Laurent coefficient expansion and locally uniform Gaussian convergence. Their exact native library suppliers and matched total line cost are not established. An imported theorem with the same name, an axiom, or an assumed dimension equality is not a native replacement. Stop native retirement search at this gate; preserve original proof, imports, all ten consumers and other Poincare-series users. No predicted dependency cuts claimed. Human derivation can be audited and integrated as a classical cited supplier, not appended as a competing main proof.

## Actual checks
Baseline historical run 46167991747 directly read: jobs 141049757839, 141049807770, 141054376890 completed success; persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0 (928.49s). Historical only. Exact integer checks of the exponent recurrence: 3315/3315, using the following executed JS arithmetic (M represents symmetric DΩ, real or imaginary component separately; no transcendental approximation). This checks the algebraic difference only, not analytic convergence, source compilation or the full RH proof.

```js
let cases=0;
for(const d of [[1],[2],[2,3],[1,2,4]]){
 let g=d.length,P=d.reduce((a,b)=>a*b,1);
 let M=Array.from({length:g},(_,i)=>Array.from({length:g},(_,j)=>i===j?5+i:i+j+1));
 let vectors=[[]],residues=[[]];
 for(let i=0;i<g;i++)vectors=vectors.flatMap(v=>[-2,-1,0,1,2].map(x=>[...v,x]));
 for(const dj of d)residues=residues.flatMap(v=>Array.from({length:dj},(_,i)=>[...v,i]));
 for(const n of vectors)for(const rr of residues){
  const Q=v=>v.reduce((s,ni,i)=>s+v.reduce((t,nj,j)=>t+P*ni*M[i][j]*nj,0)
     +2*v.reduce((t,nj,j)=>t+(P/d[i])*rr[i]*M[i][j]*nj,0)-P*ni*M[i][i],0);
  for(let j=0;j<g;j++){
   let np=n.map((v,i)=>v+(i===j?1:0));
   let target=2*n.reduce((s,ni,i)=>s+(P/d[i])*(rr[i]+d[i]*ni)*M[i][j],0);
   if(Q(np)-Q(n)!==target)throw Error("recurrence mismatch");
   cases++;
  }
 }
}
if(cases!==3315)throw Error("coverage");
```

No native compilation, workflow dispatch, graph retirement, or net source subtraction. Independent human audit pending. Original root and accepted alternatives unchanged. A1–C3 remain open as a whole; this supplies one classical C2 primitive, not full C2/RH closure.

RESUME HERE: request independent audit of this exact Fourier recurrence, especially DΩ symmetry, the gauge cocycle for negative generators and arbitrary zero residue coefficients. If accepted, editor may use a concise classical dimension citation with exact correspondence at the same caller. Do not reopen native subtraction absent an actual positive-net signature-compatible library supplier. HANDOFF: manager, editor, formal audit, integration.
