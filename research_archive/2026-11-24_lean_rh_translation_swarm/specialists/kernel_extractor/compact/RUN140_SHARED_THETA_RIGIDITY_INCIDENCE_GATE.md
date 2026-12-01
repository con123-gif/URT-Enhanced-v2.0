# RUN140 — shared theta dimension, orthogonality and rigidity incidence gate
1 December 2026. Authenticated original kernel incidence and source-matched blocker; not a new mathematical proof or native compression. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 3937ae291b2d588e830b08cd376777b26ff089f5 (01:12), spine 137620155b2b9b4e45639785c1cd7b5c89046c2a, ledger ebab1daa9ecd3ca3b05a615be867221eaa9d4077, RUN139 c4f7239ea134c265a0147f6e793973f6eea04e4d. Pinned directives 6369213f and 915f23be, all five lightning checkpoints, AGENTS/swarm/queue/expansion fetched. Reviewed integration RUN166 23be12c797f2fe7cce5fb5dc06c6e8f2004fb91a and URT RUN166 508011495b282b36eb47195008310473077254cf: no literal same-signature positive-net patch for the 54-line parameter theorem in these inputs; preserve its universal test and independent deformation consumer. The manager explicitly assigns the next unpaid rigidity incidence rather than repeating RUN139.

Translator RUN169 17539ea02854d95fba2125cede1a38c887d42099 and new RUN170 8c884b66e7cb271eb7ab0795dfbd739269623bc7 read. RUN170 reconstructs the proportional-orbit statement conditional on theta dimension/span, pending peer audit. Its first deeper unpaid primitive is IsAppellHumbert.finrank_sq_eq_relIndex, not an unqualified use of Schur's lemma.

## Executed graph query

Artifact 15389471717 of original literal run 46437806433 fetched. ZIP SHA256 981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5; raw union SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb; raw membership SHA256 38d4425fd647b328d2b8610f77ea3cecf590cb42be4a428216237dd431aa6be2. All matched in executed Python/orjson scan of 207754 node records and membership, 10.317 seconds including ZIP authentication. Nine exact names, 36 direct nonself incidences, all VALUE edges; all targets and named consumers root_mask=3 (literal RH and New.grh). No type, constructor, projection, literal, parent, group, mutual-block, quotient or recursor-rule nonself incidence to these exact target names. This is not a helper-prefix or hypothetical cut audit.

| Exact supplier | Direct consumers (all value, original both roots) |
|---|---|
| IsAppellHumbert.exists_proportional_orbit_lattice | HasGoodReduction.exists_smul_thetaNorm_eq; exists_sections_of_translation_stable |
| IsAppellHumbert.sum_shift_mul_shift | IsAppellHumbert.exists_proportional_orbit_lattice; Space.exists_entireTheta_eq; ThetaTorus.riemann_relation |
| IsAppellHumbert.finrank_sq_eq_relIndex | IsAppellHumbert.exists_nsmul_mem_of_mem_dualLattice; IsAppellHumbert.exists_proportional_orbit_lattice; IsAppellHumbert.exists_theta_ne_zero._proof_1_8; IsAppellHumbert.finrank_thetaSpace_nsmul; IsAppellHumbert.schur_lemma; IsAppellHumbert.sum_shift_mul_shift; IsAppellHumbert.thetaSpace_le_of_thetaShift_mem; IsHermitianAction.eventually_hasShiftBound; PeriodMap.exists_thetaSpace_lagrangian_le_span._proof_1; ThetaTorus.isCutOutAt_reduction |
| IsAppellHumbert.schur_lemma | IsAppellHumbert.sum_shift_mul_shift; IsHermitianAction.exists_sum_normShift_eq_smul |
| IsAppellHumbert.thetaSpace_le_of_thetaShift_mem | PeriodMap.exists_uniformisation_of_dense; Space.exists_entireTheta_eq; bddAbove_of_mem_sizes |
| IsAppellHumbert.exists_theta_ne_zero | IsAppellHumbert.exists_apply_ne_zero; IsHermitianAction.hasShiftBound_one_of_ker; LatticeForm.HasShiftBound.of_isPosRiemann_sub; exists_sigma |
| IsAppellHumbert.exists_nsmul_mem_of_mem_dualLattice | HasGoodReduction.exists_smul_thetaNorm_eq; IsAmpleType.thetaNorm_thetaShift; LatticeForm.HasShiftBound.of_isPosRiemann_sub; PeriodMap.dualLattice_le_latticeOver_top; PeriodMap.hasGoodReduction_trivial; Space.exists_entireTheta_eq; bddAbove_of_mem_sizes |
| ThetaObject.TorusModel.isRigid_pullback | ThetaFamily.IsPointOf.eq_iff; UniversalFamily.congruence_step; nonempty_universalFamily |
| exists_sections_of_translation_stable | ThetaObject.TorusModel.isRigid_pullback; exists_section_of_hasThetaCoords |

## Source checks and adaptive decision

Direct pinned reads under grh-compact/src/:
- Lib/Shimura/GoodReduction/ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028:209–221 finite Schur sum for arbitrary finite representative family admitting translation permutation modulo L (not only the full quotient); 226–250 valuation-domain proportional orbit. Preserve finite families with selected nonzero members, positive form, N unit, N L-dual subset L, all product units c(a)c(-a), one nonzero scalar before ALL stable submodules.
- Lib/Shimura/ComplexTheta/ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e:143–197 actual three-part dimension theorem: span of twisted translations is all End, finrank squared equals relative index, positive finrank. Lines 199–220 derive orbit span, Schur, existence and finite exponent. This is a known Frobenius dimension/irreducibility theorem, not a new RH result; native source credits Frobenius, Birkenhake–Lange and Bump–Pekker. A cited human proof must match the exact Appell–Humbert positive-form and full-rank lattice scope and all three conclusions, not just the dimension count.
- Lib/Shimura/ThetaGroup/ComplexComparison.lean c793a64ee6c2dfc39e5d47f28dc611056a1b1aad:69–82 proportional orbit at 79; Lib/Shimura/ThetaNormality/NormalGeneration.lean 90c68d7979dae05f271a4421aa6f90a72176adfc:144–150 separately uses the singleton theorem for theta-norm comparison with c=1, then intersects all shift-comaps. This is not rigidity.
- Lib/Shimura/ThetaNormality/RiemannRelation.lean 37fdb825dc9315adc224ca4bda0deac6cf128eb9:87–92 Schur sum in Riemann relation; 158–162 dimension at reduction. Lib/Weil/Construction/FockThetaFunctions.lean 80c7d6ba1d8942e206e7420f62e85d0209c56ae4:108–112 Schur sum for Fock entire-theta comparison. Lib/Shimura/GoodReduction/PeakContraction.lean 8521ba62827fb8eafb7a0a97a6ca95e729e426cb:66–72 separate Schur application to norm-shift sum; 179–184 positive finrank for shift bound.
- Lib/Shimura/ThetaGroup/RigidFibres.lean 14bbae52b66264c378408640299431ed179755ca:23–77 actual local Noetherian rigidity; Lib/Shimura/IntegralModel/UniversalPoints.lean 351bd08e69b067f029357acbe4de7f8d7e87d6ac:203–209 independent point-equality receiver; Lib/Shimura/ThetaModuli/UniversalFamily.lean b49eb22689f215ae9d81ccad33b24eff8e7fe961:226–229 independent tangent-bound receiver. Lib/Shimura/Extension/ArcExtension.lean 26b4e18b5b6ca8cc1c1b9b2b10883bd921e64e8f:36–42 independent stable-sections receiver.

Start with replacing only congruence rigidity; the point-equality and tangent-bound consumers survive. Recompute route: replacing only the rigidity proof cannot remove the stable-sections theorem because ArcExtension consumes it separately. Recompute: replacing only stable-sections cannot remove proportional orbit because NormalGeneration uses it separately. Propagate: proportional-orbit bypass cannot retire the finite Schur sum (Riemann relation and Fock consumers); bypassing Schur alone cannot retire dimension/span (ten exact consumers including norm, reduction and CM sigma machinery). Merge at the actual shared dimension/span theorem for human reconstruction, with full premises. Prefer scoped citation of the classical theorem if exact equivalence is independently established, otherwise the existing source proof. Do not credit any retirement on the unchanged graph. No repeat of RUN139 or speculative deletion count; no new competing geometry.

## Reproduction
The following is the compact equivalent of the executed focused query, with additional explicit assertions for the printed mask and incidence results. Use the authenticated artifact ZIP and Python 3 + orjson.
```python
import collections,gzip,hashlib,sys,zipfile,orjson
p=sys.argv[1]
with open(p,'rb') as f:
    assert hashlib.file_digest(f,'sha256').hexdigest()=='981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5'
prefix='IsAppellHumbert.'
names=[prefix+n for n in ('exists_proportional_orbit_lattice','sum_shift_mul_shift',
    'finrank_sq_eq_relIndex','schur_lemma','thetaSpace_le_of_thetaShift_mem',
    'exists_theta_ne_zero','exists_nsmul_mem_of_mem_dualLattice')]
names+=['ThetaObject.TorusModel.isRigid_pullback','exists_sections_of_translation_stable']
key=lambda x:tuple(map(tuple,x))
keys={tuple(('s',v) for v in n.split('.')):n for n in names}
roles=('value_constants','type_constants','value_projections','type_projections',
    'value_literals','type_literals','constructors','group','parent','mutual_block','quotient_package')
inc=collections.defaultdict(set); found=set(); h=hashlib.sha256(); count=0
with zipfile.ZipFile(p) as z,gzip.open(z.open('job/outputs/literal/literal_main_union.jsonl.gz')) as f:
    for line in f:
        h.update(line); d=orjson.loads(line)
        if d.get('record')!='node': continue
        count+=1; ident=key(d['id'])
        if ident in keys: found.add(ident)
        def visit(v,role):
            k=key(v)
            if k!=ident and k in keys: inc[k].add((ident,d['display'],role))
        for role in roles:
            for v in d[role]: visit(v,role)
        for rule in d['rules']:
            visit(rule['constructor'],'rule_constructor')
            for role in ('constants','projections','literals'):
                for v in rule[role]: visit(v,'rule_'+role)
assert count==207754 and h.hexdigest()=='7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb'
assert found==set(keys)
assert [len(inc[k]) for k in keys]==[2,3,10,2,3,4,7,3,2]
assert all(role=='value_constants' for a in inc.values() for _,_,role in a)
wanted=found|{ident for a in inc.values() for ident,_,_ in a}
h=hashlib.sha256(); masks={}
with zipfile.ZipFile(p) as z,gzip.open(z.open('job/outputs/literal/root_membership.jsonl.gz')) as f:
    for line in f:
        h.update(line); d=orjson.loads(line); k=key(d['id'])
        if k in wanted: masks[k]=d['root_mask']
assert h.hexdigest()=='38d4425fd647b328d2b8610f77ea3cecf590cb42be4a428216237dd431aa6be2'
assert set(masks)==wanted and set(masks.values())=={3}
for k,n in keys.items(): print(n,masks[k],sorted(display for _,display,_ in inc[k]))
```

Direct actual Actions job reads today: 46167991747 and 46437806433 each three completed-success jobs (historical, not new). Prior frozen graph/axioms retained. No new native rh_scan/prune/reduce/auto/frontier, no dispatch, no candidate kernel proof or fresh axiom collection. Net verified source subtraction ZERO; matched 76144 vs original 76149, A1–C3 OPEN, D/E conditional, current ledger whole spine 12233 words, ten-page target unmet. No O(N) general proof discovery claim.

**RESUME HERE / HANDOFF manager, translator, integration:** audit any independently accepted exact three-part theta dimension/span human derivation or citation at ThetaDimension:143–197 against the ten named consumers. Until a same-signature proof with actual net source reduction arrives, retain the full shared theorem and do not rescan its unchanged incidence. Keep RUN139 deformation and parameter gates intact.
