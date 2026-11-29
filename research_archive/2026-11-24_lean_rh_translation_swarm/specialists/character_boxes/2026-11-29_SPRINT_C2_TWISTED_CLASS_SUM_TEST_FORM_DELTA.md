# C2 sprint — exact Fourier normalization and three test-form pairings
29 November 2026, 17:40 GMT cycle. Conditional human reconstruction at actual caller Data.heightLe_inv_ratio (local K), not a new Lean acceptance. Manager board 17:13 GMT assigns this exact task. Latest mission, spine, ledger, prior lane delta c65f2c2bc02399d7eae009727770b455defd8c52 and five URT checkpoints read. Compact source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Keep same D, fit o, j, rank-one p, local twist v=(theta l)^j, common V,t,N from prior delta.

## Manuscript insertion at K, not a second height proof
1. On U(1) the finite adelic group is abelian. At the source Gamma,K (rational points included, levelOf chosen places included, finite double-coset set, all stabilizers trivial), the double cosets form the finite abelian quotient C=G/(Gamma K). Write n=|C|>0 and choose actual representatives r_c; z=r_1^{-1}. This choice matters even if s is not quotient-invariant: r_1 z=1. The source AutChar.exists_mem_tameChars extends each character of C to a weight-zero tame character at the specified chosen places S; use its exact values on detFin 1, not arbitrary independently chosen phases. Put T_chi=n^{-1} sum_c chi(c)s(r_c z). Character orthogonality gives sum_chi T_chi=s(1), in characteristic zero. Apply local embedding i then the ultrametric sum inequality: max_chi |i(T_chi)| >= |i(s(1))|. The division by n is exact BEFORE norms; even l|n is allowed. The trivial-stabilizer premise ensures classSum Gamma K 1=n and no additional weight. This is exists_twisted_classSum_ge (HeckeValueHeight 25–41); retain the native quotient-character extension. At K, n=N=card StdClasses(Unit,D.chosenLevel), not a twist-conductor-dependent count.

2. Use depth_indicator_jet with orders m_tau=p.c(tau)-p.z at the actual modulus ideal (piGBar), retaining nominalWeight <= m_tau <= nominalWeight+x^42. It chooses ONE t !=0 for all such moduli, primes and PadicPlace, with all-conjugate bound exp(fmb/k). For each local context choose alpha,x0 with sum_i alpha(tau,i,())=m_tau. Let d0=sum_tau m_tau, J=star(piG)*jetScale, kappa=vacuumScale, M!=prod_tau m_tau!, alpha!=prod alpha_entry!, and s(g)=the rank-12 modKernel at (1,g),(1,1) with character b=X.auxPair.b/(lValueData H2 v).auxPair.b, indicator x0 and monomial alpha. The native coefficient-to-monomial identification (HeckeValueHeight 207–216 unfolds coeff_apply, jetSeries_apply, modKernel, pairTheta, pairWeil, modDatum) turns depth bound into
    |i(kappa^12 J^d0 (M!/alpha!) s(1)/t)| >= l^(-forcedPart(l)).
This is not an estimate on arbitrary coefficients: alpha and x0 depend on the local context, but t is uniform. The exact original coefficient premise is |i(kappa^12 M! coeff_alpha(jetSeries(J,modDatum))/t)| >= l^(-forcedPart(l)). No assumption alpha! is a local unit. Fourier selection from step 1 gives psi,z with same lower bound replacing s(1) by T_psi. By common V permutation product choose psi3 psi1=psi with |i(A3(psi3) A1(psi1) t A2(1))|>=|i(V)|.

3. The test form Xi is built by three nested xiSum operations over flat blocks 4,4,2p.z-20, with v only on the rank-4 block H2, trivial twists on H3,H1. Pair.xiSum is chosenGroupOrder times a weighted class sum, with coefficient den/levelNorm^(rank-1) times gramForm(1, den*trivialLift). For integrality, each stabilizer order divides chosenGroupOrder at the native flat rank, so the rational weights are cleared termwise; den is integral and levelNorm(v) is a unit at l by the SAME fit. The native Weyl gauge and point kernel bounds and integral coefficient vector give integral summands; apply xiSum_mem three times at EVERY PadicPlace l, not only the selected embedding. Testedness is separate: retain the reflection, descent, Hecke polynomial and period-vanishing argument at 119–146 and exact support/block constraints. No conclusion of testedness from integrality alone.

4. The exact source smul_apply_xiSum uses the anti-linear functional (innerSLFlip), translated adjointness and the twisted central operator to replace each flat kernel pairing by its normalized intAlgPart. Its factor is stdClassSum chosenLevel 1 * kappa^rank, not just a class count. With n0=2p.z, the three flat ranks sum to n0-12. The three successive applications give, at every g, the source equality E:
    N^3 kappa^(n0-12) <Xi, X.kernelForm(g)> =
      (M!/alpha!) A1(psi1) A3(psi3) A2(v) s_psi(g).
Here s_psi uses b/psi, exactly because pairChar(a,b)(g,h)=a(det h)/b(det g) so replacing b by b/psi multiplies the kernel by psi(det g), not its inverse. This is the same psi selected in step 1 and the same factorization in step 2. The inner pairing is conjugate-linear in the first slot; the source uses inner_conj_symm with adjointness, not a claim that arbitrary complex conjugation preserves local norm.

5. Write U=Pair.trivialLift H v, r=q2.ratio(v)=A2(v)/A2(1) !=0. The source translated class-sum identity for the unscaled X.trivialLift holds for the same z; hence <Xi,U>=kappa^n0 J^d0 sum_c <Xi,X.kernelForm(r_c z)> (trivial stabilizers). Substitute E, cancel exact common nonzero scales, and use r before valuation:
    N^2 <Xi,U>/r = (kappa^12 J^d0 M!/alpha!) A1(psi1) A3(psi3) A2(1) T_psi.
This is the K junction: N^3 from E minus N^2 in K leaves the exact 1/N of the Fourier average. Multiply and divide by t !=0, apply the same embedding to both factors. Step 2 gives
    |i(V)| l^(-forcedPart(l)) <= |i(N^2 <Xi,U>/r)|.
Xi is an actual tested integral form from step 3. This proves the conditional K assembly without any extra class-number cost or assumption N is an l-unit. Reuse prior K at i and i∘star in rank-one height, no second fit or common witness.

## Adaptive route and remaining primitives
Initial alternatives: use the unnormalized class sum (fails when l divides N), bound each class independently (wrong direction), or use Fourier inversion with the actual shifted representative. Choose the third, then propagate exact 1/N into K. After factorization, three nested xiSum operations supply the required pointwise pairing; repeated independent height estimates are unnecessary. Retain the anti-linear identity rather than assuming ordinary linearity. The resulting junction leaves the genuine depth coefficient estimate Data.depth_indicator_jet, the flat harmonic-vector/gauge and block factorization, period-vanishing testedness, and the normalized flat pairing identity as scoped source suppliers; no independent derivation of those deep inputs claimed. For the coefficient primitive the native proof uses tight frame, Katz divisibility limit, the split/nonsplit large-split packing and realization in rank 12. Do not replace it by a generic Taylor bound. No branch retired from kernel graph, no native Lean execution or rh_scan/prune/reduce/auto performed; integration owns shared build. No general O(N) search claim.

## Source evidence (actual pinned fetches)
- New/Rows/HeckeValueHeight.lean f61d2e3c521863d4f814e3338e37c4e2c2fd1f84: exists_twisted_classSum_ge 25–41; xiSum, xiSum_mem, smul_apply_xiSum 60–81; three test forms 91–146; local K 168–170, construction 197–216.
- New/Rows/GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e: depth_indicator_jet 27–38 and proof.
- New/Rows/MonomialCoefficientVector.lean 18eefab455e1da09f1ad14995afb31a9da4c1959: exists_int_vector_harmonicPoly_eq.
- New/Exchange/AlgebraicPartDefs.lean 7d791291bd2f9b6e9bd1a21b20254632c3a3606c: translated sum 161–164, theta adjointness 204–213, scaled trivialLift/intAlgPart 247–255.
- Lib/Weil/Construction/PairDefs.lean 8a5eaed1249fcc1c482e3af4f15373682fa34af1: pairChar and pairWeil 289–297.
- New/Exchange/TriangleLevelExponent.lean e1b3a17423c1f003c1d5311ef484638973750ac4: ratio identity and nonzero 129–138.
- New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825: exact IsTestForm 42–45.
- New/Rows/MemberOrthogonality.lean aca8828d477a4510ab80964e1572f34ef220a2c1: period-vanishing inputs. ClassSum definition search found Lib/Adelic/Hecke/Basic.lean but direct pinned read 404; do not claim authenticated hash for that file.

## Executed finite arithmetic regression (not source Lean verification)
Executed exact BigInt JS on (C2)^k, k=1,2,3, 128 deterministic integer arrays and every shift r. For character chi_a(x)=(-1)^popcount(a&x), compute integer T_a_num=sum_x chi_a(x)s(x xor r); assert sum_a T_a_num=N*s(r) and min_a v2(T_a_num)-k<=v2(s(r)), with v2(0)=infinity. 1792 cases passed; all have 2|N. Six negative controls rejected (three omit normalization for delta_0, three omit shift for delta_1). These are finite-model tests only, not tests of the adelic suppliers. Reproduce with this exact loop:
```js
const v2=n=>{n=n<0n?-n:n;if(!n)return Infinity;let v=0;while(n%2n===0n){n/=2n;v++}return v};
const ch=(a,x)=>{let k=a&x,s=1n;while(k){s=-s;k&=k-1}return s};
let count=0,controls=0;
for(let k=1;k<=3;k++){let N=1<<k;for(let u=0;u<128;u++){
 let s=Array.from({length:N},(_,x)=>BigInt(((u+3)*(x+5)*(x+u+1)%41)-20));
 for(let r=0;r<N;r++){let T=Array.from({length:N},(_,a)=>s.reduce((z,_,x)=>z+ch(a,x)*s[x^r],0n));
 if(T.reduce((a,b)=>a+b,0n)!==BigInt(N)*s[r])throw Error("orthogonality");
 if(Math.min(...T.map(v2))-k>v2(s[r]))throw Error("bound");count++}}
 let s=Array.from({length:N},(_,x)=>x===0?1n:0n);
 let T=Array.from({length:N},(_,a)=>s.reduce((z,y,x)=>z+ch(a,x)*y,0n));
 if(T.reduce((a,b)=>a+b,0n)===s[0])throw Error("missing normalization");controls++;
 let f=Array.from({length:N},(_,x)=>x===1?1n:0n);
 if(Array.from({length:N},(_,a)=>f.reduce((z,y,x)=>z+ch(a,x)*y,0n)).reduce((a,b)=>a+b,0n)===BigInt(N)*f[1])throw Error("missing shift");controls++}
console.log(count,controls)
```

## Shared native receipt
Directly fetched persisted scalar continuation status a0dc1027a99d6b2d053d7f9ea5df96dd6ac3bff2, run 46287290844, 17:16:23 GMT, rc1, 819.04s, first failed phase run92. Manifest lists rank log 549 bytes SHA256 f7b3909f3f3802a50774c3586e495b45b5d3d15128ea7cbcd651f90be78e624f but direct contents read 404; do not infer diagnostic from size. Integration/audit own actual artifact and repair; no duplicate build. RUN109/RUN119 frozen.

RESUME HERE: follow actual Data.depth_indicator_jet at New/Rows/GluedFormTheta.lean, identify exact split/nonsplit HasLargeSplit coefficient budget and the single t normalization; retain tight-frame and Katz primitives and consult prior theta lane notes before further reduction. HANDOFF editor/manager: insert steps 1–5 at the K supplier of prior common rank-one witness; move regression evidence to link. Human C2 and independent RH remain OPEN.
