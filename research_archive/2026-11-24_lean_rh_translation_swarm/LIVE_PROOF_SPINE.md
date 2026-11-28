# RH — live proof spine (compact source)

28 November 2026. **INCOMPLETE.** This is the sole concise editorial proof path, not an independently established RH proof or a completed ten-page paper. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. The old source pin and full research evidence remain separate.

The ten-page target includes essential derivations and references, not just a statement of A/B/C as assumptions. This spine is a conditional assembly to be filled in with the shortest audited proofs of its actual suppliers. For the exact live gaps see [LIVE_OBLIGATIONS.md](LIVE_OBLIGATIONS.md). For full derivations and prior attempts see [HUMAN_PROOF_COMPACT.md](HUMAN_PROOF_COMPACT.md).

## 1. Governing inequality

For the SAME native admissible data D, put d=dim(rows)>0, v=dim(columns)>0, B=fa(log b)^3, L=(log b)B, H=mk dirCost, R=remainder, h=H-mR+L. The goal is mR <= (log b)^2 B. Fix parameters and scales exactly as in the source. Do not independently optimize choices in A, B or C.

## 2. A — short integral forms

For the native maps B_s=qP_s, a single rational normalization q=prod_l l^floor(allowedLoss(l)-1_nonsplit(l) gain(l)) makes the local and archimedean constraints simultaneous. Height cancellation gives heightPerRow<=H-mR+B. The required A output is a spanning set S of integral ramified columns, squared norms of Theta_1 B_s(phi) <= exp(h) at every conjugate, and IndexLe budget delta <= |t|vB for each finite translate selection t and its independent rows. Actual lift norms, marked local divisibility, short-column span and scale guards must be proved or cited precisely: A1–A3 in ledger.

## 3. B — enough of the same forms

Native IsSpread with eta=b^-2 gives a translate increasing a span of rank deficit r by at least v(r/(2d)-eta). While r>4eta d, the potential 5d log(1+r/(eta d)) decreases by at least v. Thus choose t with |t|v<=5d log(1+b²) and span dimension n>=(1-4/b²)d. Extract ONE independent basis y from the images B_s(S). Then delta<=5d log(1+b²)B, and the all-conjugate squared Gram determinant is <=exp(V) with V=nh by Hadamard.

The spread supplier still requires B1–B4. The [link-to-pair caller audit](integration/2026-11-27_INTERACTIVE_LINK_PAIR_CALLER_AUDIT.md) records the native suppliers. The joint eleven-declaration labelled/skew count-to-energy module has passed whole-file kernel execution, five complete original-statement comparisons, standard axiom checks and its eight-root constructor-inclusive dependency audit. [Accepted evidence and remaining scope](integration/2026-11-27_B2_C2_GRAPH_AUDIT.md). The weighted packing primitives and complete human assembly remain open. The B3 direct-chart floor/self/position chain now has an accepted six-root native receipt (run 46082365501, [actual receipt](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-b3-direct-term-repair-20261127/outputs/b3/run86_receipt.json), blob e8e0f2b74b30ae902042f24852d1c673402ed239): 42,657 union declarations, 952,599 edges, zero missing, 13 guards; original gauge and Parseval dependencies retained as specified. The two exact shell callers are [prepared](specialists/landau_criterion/COMPACT_RUN90_SHELL_CALLER_TRANSPORT.lean), not replayed. Both B2 energy paths now feed the common A/B/C star in a [single integration candidate](integration/2026-11-28_BOTH_ENERGY_COMMON_ABC_STAR.lean), also not replayed. No B3/B4 root closure.

## 4. C — reciprocal height

For the same independent y, same D and one actual fit-twist family theta, use the native two signed HeightLe bounds on the SAME nonzero chain-volume ratio z(theta)/z(1):
- HeightLe(V+2delta+db, z(theta)/z(1)).
- HeightLe(2d(2L-H), z(1)^2/z(theta)^2).

Write r_i=z(theta_i)/z(1) != 0, a=V+2delta+db and c=d(2L-H). Square the FIRST height and multiply by the second: HeightLe(2a+2c, r²·r⁻²)=HeightLe(2a+2c,1). At the witness level, if the two original nonzero global witnesses are U,W with archimedean budgets α,β and local budgets e_l,f_l, use U²W, 2α+β, 2e_l+f_l, and a common sufficiently large cutoff. All embeddings and signs are retained; neither a nor c is assumed nonnegative. The product formula gives 0<=2(a+c), so V+2delta>=d(H-2L-b)>=d(H-3L) since b<=L and d>=0. No square root or separate local witness choices are necessary. This is the actual native LongForms.lean `Data.integral_forms_long` argument (blob 9eff36cf003ac398fbd24361e80e95a03d0b0e05; Heights.lean blob a18a99e1f76a6e963113cae8f906ddc99814f518). The shorter [squared-witness replacement](specialists/character_boxes/RUN90_COMPACT_C2_SQUARED_WITNESS.lean) is PREPARED, not replayed; the older root-based generic proof and its verified graph remain valid archive evidence. C1–C3 are still required. The preferred direct determinant-line replacement and its complete determinant/Carrier statements have passed local kernel and full transitive audits. General real matching and exchange are absent from the determinant path; the Carrier's separate complement retains them. [Current proof and exact evidence](integration/2026-11-27_DIRECT_DETERMINANT_LINE.md). The four actual integral-measure, signed-family, common-twist and fit-family transports have now passed the shared C2 replay and its 12-root consumer graph (run 46055305146, [pipeline receipt](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-c1-fit-budget-replay-20261127/outputs/c2_value_family/value_family_pipeline_results.json), blob 413058eacfda8683f5fb28c68148fd45d1bf1770). The separate C1 split in that same run failed with sorryAx in two fit-family candidates; do not import those candidates. The C2 result does not discharge C1 or the actual reciprocal-height callers. The generic single-witness junction has passed the normal kernel and its complete four-root supplier audit; [exact scope](integration/2026-11-27_COMMON_WITNESS_KERNEL_JUNCTION.md). The actual comparison-to-height and lower-bound callers remain prepared, not replayed.

## 5. The common term disappears

Use |H|+m|R|<=b²x^99 and L>=0, so -h<=b²x^99. The missing rank term costs at most (d-n)(-h)<=4dx^99. Hence

    d(H-3L) <= nh+2delta
              <= d[h+4x^99+10 log(1+b²)B].

Substitute h and cancel H; the native HasLogBound gives

    mR <= 4L+4x^99+10 log(1+b²)B <= fa(log b)^5.

This is the actual central star inequality conditional on the suppliers, not a new unconditional theorem.

## 6. From star to RH — exact native caller, RH-only exposition

Fix M=18480 and the unit class a₀=9239 mod M. Indeed 9239²=1 mod M and 9239=7 mod 8; every prime d in that class is coprime to M and admissible for the native Parameters with q=1. Fix d and 0<ε<1/100 **before** x grows. Write T=towerDeg D.s, h₀=#D.thick, and a=D.a (not a₀). The native DataExist gives, for all sufficiently large x, D with logB=x^ε, m≥√x, h₀≥T/logB and log x₁≥(10⁶ log x)². The polar-window theorem gives u∈[t,t²], t=10⁶ log x, for X=T/h₀ with 0≤X≤exp(t), such that Q=R_M(exp u)−X R_1(exp u)≤exp(−t). Replace logX₁ by u in the SAME data, preserving admissibility by the native scale guards. Call this adjusted record D′. Its row witnesses must be for D′, not those of the old endpoint.

The exact native remainder identity (ShortAndEnough.lean, b99eea0689be372d84362c58272b705e104b6a3a) yields

    R_M(x) = mR(D′)/(m a h₀) + Q
           ≤ φ(M) x^(6ε−1/2) + x^(−10⁶)
           ≤ x^(8ε−1/2)     (eventually, for fixed d and ε).

Here the first inequality uses star on D′, f=φ(M)T and h₀≥T/logB: (logB)^2 budget/(m a h₀)=f(logB)^5/(m h₀)≤φ(M)(logB)^6/√x. The last comparison follows by dividing by x^(8ε−1/2): φ(M)x^(−2ε)+x^(−10⁶+1/2−8ε)→0. No uniform cutoff over d is needed. In particular the positive ε margin absorbs all fixed multiplicative constants; do not replace the exact star with an unproved signed cancellation over primes.

For a hypothetical nontrivial zero ρ with Reρ>1/2 choose ε=(min(Reρ,1)−1/2)/51; then 0<ε<1/100 and β=1/2+8ε<Reρ. The preceding bound is available for every prime d in the class (with individual eventual cutoffs). The native entireL_ne_zero_of_primeError_le at M, β and a₀ first selects a twist by its internal avoidance theorem, then excludes every entireL zero with Re>β. A principal modulus-one ζ zero away from 1 induces a zero at modulus M by the change-level Euler-factor identity, without dividing by any Euler factor. Contradiction. Reflection via the completed zeta functional equation excludes Reρ<1/2, excluding the stated trivial zeros and pole (ζ(0)≠0). This is RH-only; there is no need to establish all moduli. The alternative cofinal selected-pair criterion remains conditional on its packing/cost premises and is not a substitute for star.

**Native and human evidence, 28 November.** Exact original source Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65, DataExist.lean 634c6a1f88791a3bb770326785b70411e8289b41, OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3, AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834. D1 human audit 39478bf0 and E1 signed-residue human audit remain in the archive; this section is the compact exact caller exposition, retaining the native polar and twist suppliers rather than adding an external PNT assumption.

- RUN91 squared C/star module: [actual compiler receipt](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-c2-path-repair-20261128/outputs/run92/run92_squared_star_results.json), blob 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831, run 46131256694. Normal kernel exit 0, six standard axiom reports and exact C supplier statement guards; aggregate ERROR because native_graph was not executable. Do not equate this with a complete graph audit. The original A/B family and deep C suppliers survive.
- RUN94 conditional endpoint: [actual receipt](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-prime-star-grid-20261128/outputs/run95_star_grid_receipt.json), blob b58fac802d12d1f3313fe5dc65ab06520577b841, run 46102281476. Kernel and five-root graph accepted, 124661 union nodes, 4046494 edges, zero missing, 15 reachability guards. Original-definition bridge and arithmetic premise explicitly false in receipt; no joined theorem.
- Current shortest native integration route: [direct endpoint](integration/2026-11-28_URT_NATIVE_ENDPOINT_FALLBACK.lean), blob 1e2430169b5806ae30cc0758d1575b6e7ee1a730, selected in existing RUN109 queue by 439846536182d338e962c876f1bc8a72095f4f66. It retains the native all-moduli analytic body solely for low-risk replay, not as a human RH-only requirement. Independently compared the three complete declarations (including types and bodies) to original Main after the four identifier substitutions including comment rename: 3/3 exact, 3/3 altered-body negative controls rejected. Six native data/window/caller source anchors matched; integer congruence checks passed. No Lean execution or new graph evidence from this editorial check. Direct job state was 404 at inspection, not proof of failure. The six-module RUN108 and editor remainder-junction candidate remain archived, no duplicate job.
- The stronger signed C/star constant candidates and sign leaf remain distinct from the accepted RUN91 baseline. The canonical rank-index positivity audit c71fef20f5ed1858bfff50fe0d9dc4d8eb93b428 rejects cancellation of nonnegative costs across primes on its specific canonical interface; it does not establish impossibility of a sharper C bound. Keep all unresolved A1–C3 suppliers and original graphs.

## Editorial rule

Only one preferred proof per actual interface, with source, premises, caller and status. Historical variants, duplicate algebra, failed ideas, benchmark output, and exhaustive dependency evidence remain in the archive, not in this spine. A local reduction, tested scalar identity, or prepared Lean file is not a closed root obligation. This document is deliberately a short skeleton, not the ten-page finished paper.

## RESUME HERE — editor, 28 November (direct native caller)

Inspect actual published RUN109 receipt under compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/ (run92_squared_star_results.json and six_root_comparison.json), including exact terminal graph masks and all original A/B/C suppliers, before claiming joined kernel/graph acceptance. If no receipt, continue with the existing shared job; do not launch a duplicate. Require absence of the original Main/RH/star roots, standard axioms, and complete constructor-inclusive graph. The human reconstruction still needs the actual A/B/C mathematical suppliers, not just successful upstream-dependent assembly; keep their ledger entries OPEN. No native rh_scan/prune/reduce/auto/frontier execution in this editorial turn; exact source comparison only. HANDOFF TO integration / kernel / audit.
