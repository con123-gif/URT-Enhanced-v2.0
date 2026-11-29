# RUN135 — C1 direct Fitting cost: exact live caller and surviving induction audit
29 November 2026, URT specialist lane, per manager board 17:13 GMT (blob 0cd1ccf604110801443deacf5cfdbf34d7039e90). Status: AUTHENTICATED EXISTING GRAPH ROLE AUDIT, source-matched caller delta; replacement Lean OPEN. No new build or canonical edit. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude.

## Result for the canonical C1 manuscript
Reuse the direct lattice duality proof in math/2026-11-29_DIRECT_FITTING_DUALITY_NO_NOETHERIAN_INDUCTION.md (blob e68780783789af087c1b2873c75cb567dd6faf6f), not a new variant. In the actual block proof set V first to the detector-vanishing module and next to the C-torsion module in the **enlarged** relation module after the triangle and constant-coefficient augmentation. For each invocation separately, the finite lattice quotient M/L has length relLength(formsMod,V), and the determinant multiplier is the product of its Smith inclusion factors. Thus the two multiplier valuations are bounded by the same native h3, while the triangle, determinant and Cramer's coefficient payments are unchanged. The original hypothesis quantifies over ALL linear Psi with Psi∘z in V; restricting to forms annihilating the current L only inside the proof is legitimate. Do not substitute the first M for the second, assume z spans E, divide by a scalar in the coefficient ring, or replace the triangle itself. This paragraph is a human source-matched integration of the existing abstract proof, not new Lean acceptance.

Pinned source reread:
- Lib/General/Algebra/FittingDuality.lean blob 50c522f409cc0214163df1d26b77aede4aa8100a, lines 247–280: formsMod is the image of compatibleMaps with zero target; exists_cost_le_relLength has full original all-Psi conclusion, Noetherian induction at 268, irreducible induction at 271, single-row Fitting supplier at 279.
- New/Selmer/RibetFirstOrder.lean blob a05cb18d1ee62520f104d41361099db4b23cbe1f, lines 30–55: first cost call line 35 with .pi L bot; triangle line 39, enlargement l' line 45, second cost call line 46 with torsionBy O _ C; original h3 combines costs at 52–54; determinant transports at 55. ribet_first_order calls the block at 195–204, with the actual character-dependent colon ideal.
- New/Selmer/RibetElement.lean blob 188eeb68d437bfa58bcc30042d4eee66c2111e18: ribet_columns at 122, actual call ribet_first_order at 171.
- New/Selmer/DenominatorBound.lean blob 5889d96fe1a6ad7926e0df09a7d183232f91c534: denominatorLe_rowBudget at 47, actual ribet_columns call 129.

## Executed artifact audit
Downloaded authenticated artifact 15298799303, run 46232195227 (RUN119). ZIP SHA256 439a0926350c72f0e007437c2d5e89da84f1753f13221c5c75025c11779d6eab matches API digest. Streamed raw graph SHA256 0c05b2c19c198d4dc1f3b9f99549d5bbfa3472fb031297ec0bcfdc813d2c4adb matches archive receipt. 208021 node records and membership records, 207937 mask-bit-256 nodes, as in audit-8.json. Graph membership masks are from the archived constructor-inclusive verifier; this run independently checked file hashes and counted masks and scanned exact VALUE/TYPE records, not a fresh structural closure extraction. All four main caller edges below are VALUE only; zero additional direct TYPE consumers for these targets in union. The graph stores sets of constants, not source-call multiplicity: the two calls are proved by pinned source inspection, not inferred from one graph edge.

| Supplier | All direct VALUE consumers in union | Masks |
|---|---|---|
| fittingIdeal.exists_cost_le_relLength | exists_mem_fittingIdeal_block | 511 |
| exists_mem_fittingIdeal_block | ribet_first_order | 511 |
| ribet_first_order | ribet_columns | 511 |
| ribet_columns | denominatorLe_rowBudget | 511 |
| denominatorLe_rowBudget | c2_exists_isFitFamily; exists_isFitFamily_finite_fused_run92 | 33; 478 |

Each supplier in first column has mask 511. Thus the actual accepted RUN119 terminal uses the finite fused fit caller (478 & 256), not the older c2_exists_isFitFamily (33 & 256 = 0). Replacing both calls in the block, then rebuilding the actual descendants through denominatorLe_rowBudget and exists_isFitFamily_finite_fused_run92 is the current native route. No change to coefficient ring, p, z, Phi, C, h2/h3, q, or shared fit data.

## Critical negative result: the global induction lemmas cannot be declared removed
All following consumers are VALUE, mask 511. No other direct TYPE consumers for these exact targets in the union.
- IsNoetherian.induction: 3 consumers, fittingIdeal.exists_cost_le_relLength plus PrimeSpectrum.exists_primeSpectrum_prod_le and PrimeSpectrum.exists_primeSpectrum_prod_le_and_ne_bot_of_domain.
- WfDvdMonoid.induction_on_irreducible: 5 consumers, fittingIdeal.exists_cost_le_relLength plus exists_isPencil (New.Selmer.TwistTheorem), WfDvdMonoid.exists_factors, exists_sq_mul_squarefree, UniqueFactorizationMonoid.induction_on_prime.
- fittingIdeal.mul_mem_of_smul_mem: 2 consumers, fittingIdeal.exists_cost_le_relLength and fittingIdeal.triangle._proof_1_4.
- fittingIdeal.triangle: sole consumer exists_mem_fittingIdeal_block.
- mem_of_forall_form_eq_zero: 3 consumers, fittingIdeal.exists_cost_le_relLength, exists_mem_fittingIdeal_block, ribet_first_order.

Both induction routes in the old relative-cost proof are still root-reachable. Even after a valid cost-body replacement, the general induction constants have distinct live routes; the single-row Fitting and annihilator helpers also have surviving direct routes unless separately replaced. No graph cut is claimed, and there is no reason to attack those unrelated global lemmas to finish this caller.

## Reproduction
Executed two streaming Python stdlib scans against the authenticated ZIP. First checked the four-call chain, both induction edges and helper consumers. Second expanded to all induction consumers and the exact denominator fit junction. Each scan hashed every decompressed byte and checked the node and terminal mask counts. Essential reproduction (same algorithm; output names may be printed sorted):
```python
import gzip, zipfile, json, hashlib, sys
p=sys.argv[1]
assert hashlib.file_digest(open(p,'rb'),'sha256').hexdigest() == '439a0926350c72f0e007437c2d5e89da84f1753f13221c5c75025c11779d6eab'
def key(x): return tuple(map(tuple,x))
names = ('fittingIdeal.exists_cost_le_relLength exists_mem_fittingIdeal_block ribet_first_order ribet_columns denominatorLe_rowBudget IsNoetherian.induction WfDvdMonoid.induction_on_irreducible fittingIdeal.mul_mem_of_smul_mem fittingIdeal.triangle mem_of_forall_form_eq_zero').split()
targets={tuple(('s',s) for s in n.split('.')):n for n in names}
b='job/outputs/run92/'
with zipfile.ZipFile(p) as z:
    masks={key(x['id']):x['root_mask'] for l in z.open(b+'root_membership.jsonl') for x in [json.loads(l)]}
    h=hashlib.sha256(); n=0
    with gzip.GzipFile(fileobj=z.open(b+'joined_root_graph.jsonl.gz')) as g:
        for l in g:
            h.update(l); x=json.loads(l)
            if x['record']!='node': continue
            n+=1; i=key(x['id'])
            if i in targets: print('target', targets[i], masks[i])
            for role in ('value_constants','type_constants'):
                for j in x[role]:
                    j=key(j)
                    if j in targets and j!=i:
                        print(targets[j],x['display'],masks[i],role)
    assert n==len(masks)==208021
    assert sum(bool(m&256) for m in masks.values())==207937
    assert h.hexdigest()=='0c05b2c19c198d4dc1f3b9f99549d5bbfa3472fb031297ec0bcfdc813d2c4adb'
```

Adaptive decision: after matching both cost uses, lower resistance of one shared replacement at the block rather than two independent new proofs. After seeing the triangle helper still live, reject trying to retire its single-row multiplier; after seeing remaining induction consumers, reject generic induction retirement. After denominator mask split, propagate only to the actual finite fused fit caller for the RUN119 terminal; do not reopen bypassed old fit route. All alternatives and accepted receipts retained. No new Lean proof, native engine execution, global O(N) proof discovery claim, or retirement. Human A1–C3 still OPEN.

RESUME HERE: translator supplies the exact full-type direct cost replacement; integration stages both block call substitutions in the shared environment, verifies standard axioms, checks absence of the OLD cost theorem at terminal bit 256 (if supported by the new constructor-inclusive graph), and compares all newly introduced dependencies. Retain the other live induction/helper routes. HANDOFF manager, translator, editor and integration. No duplicate native dispatch.
