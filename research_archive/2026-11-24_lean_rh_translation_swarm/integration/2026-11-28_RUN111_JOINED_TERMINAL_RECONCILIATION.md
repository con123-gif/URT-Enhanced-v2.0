# Integration — actual joined terminal audit and dynamic frontier reconciliation
28 November 2026. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators. Native upstream-dependent reassembly accepted, independent short human proof OPEN.

## Actual result
RUN111 [Actions 46180107827](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46180107827), status blob c78c41647cec306426c31d0223ec59e9a6f124b1, exit 0, 857.29 s, supersedes earlier PREPARED separate finite-star terminal transport. [Compiler log](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-urt-finite-nonzero-join-20261128/outputs/run92/URTFiniteNonzeroTerminal.log) blob 7555d312c4d685e98e0c6a0341791d3c79a492a8: five exact proof-only transports, all standard axioms. [Source](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-urt-finite-nonzero-join-20261128/outputs/run92/URTFiniteNonzeroTerminal/URTFiniteNonzeroTerminal.lean) blob 74625df3fb2d0f2687189c1d85448a24cdd57969. [Terminal audit](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-urt-finite-nonzero-join-20261128/outputs/run92/audit-5.json) blob 1babe966adfe0fce3dc87decdc1efd9cb7db0999: 207835 nodes, 8749037 edges, zero missing, standard axioms only, no sorryAx or unsafe/partial nodes. Baseline audit-0 blob d37774def985d483a16867f2a034044b61da829c identical to RUN109. Do not confuse terminal count with six-root union (207864 nodes, 8756409 edges).

## New independent reconciliation, actually executed against published receipts
[Six-root masks](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-urt-finite-nonzero-join-20261128/outputs/run92/six_root_comparison.json) blob 12044c69a82711238561012ccc612b31fa112a0f; [histogram](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/cathedral-research-state/compute/rh-compact-urt-finite-nonzero-join-20261128/outputs/run92/union_summary.json) blob 3cf6b01cd849a63019a4230b118e2052f428a1e7. Executed connector JS: all six per-root counts reconstructed, union count reproduced, all 42 named guards independently checked against their bit masks, both baseline and new terminal audit invariant checks passed. Computed all 15 pairwise intersections and differences from exact membership histogram. For roots i,j, shared=sum count(mask) for mask having both bits, removed=sum for bit i only, added=sum for bit j only. No new native execution or raw graph traversal. This aggregates shared live dependencies once (O(H*r²) for H nonempty masks and r roots; here r=6), not general linear proof discovery.

| roots (published order, zero indexed) | shared | removed | added |
|---|---:|---:|---:|
| 0→1 | 207819 | 6 | 9 |
| 0→2 | 206879 | 946 | 25 |
| 0→3 | 204131 | 3694 | 24 |
| 0→4 | 204130 | 3695 | 28 |
| 0→5 | 207803 | 22 | 32 |
| 1→2 | 206878 | 950 | 26 |
| 1→3 | 204130 | 3698 | 25 |
| 1→4 | 204134 | 3694 | 24 |
| 1→5 | 207807 | 21 | 28 |
| 2→3 | 204155 | 2749 | 0 |
| 2→4 | 204153 | 2751 | 5 |
| 2→5 | 206901 | 3 | 934 |
| 3→4 | 204153 | 2 | 5 |
| 3→5 | 204153 | 2 | 3682 |
| 4→5 | 204158 | 0 | 3677 |

Baseline→joined terminal: **22 actual old declarations absent, 32 new reachable, 207803 shared; net +10 declarations and +1417 edges.** Not a compression in graph size. In particular the quantitative factorization Data.volume_iota_eq_prod_liftVolume and both original signed heights have mask 63; all six contexts retain them. The exact original C fit-family supplier c2_exists_isFitFamily has mask 3, so it is absent from the new terminal (bit 32); replacement exists_isFitFamily_finite_fused_run92 has mask 60. Old endpoint, old star and original Main/RH names excluded. Retire only the superseded terminal route from the preferred native assembly, not deep mathematical obligations or historical artifacts.

## Dynamic branch decisions
1. Previous terminal transport no longer pending: RUN111 supplies the verified joined replacement; merge same-context terminal target into one checkpoint, no duplicate build.
2. Direct nonzero route alone replaces only six reachable names with nine (baseline→root 1); after joint route success no reason to pursue it in isolation. Factorisation still live in all contexts; cannot retire it.
3. Reassess hybrid index path: RUN112 status error, run 46181377505, blob 389a27850f40c69831ec61145bab6397e2834568; actual log 175d475713a49947610d623bbeab6da2ba5325a5 shows finite product-of-powers and coordinate scalar extraction diagnostics. Peer repair 0bcb9830; avoid duplicating. RUN113 status error, run 46182273174, blob 1e5cd85686413aa67fccab4724e935500219b81b; actual log 7a05ee68e83274e6fa8ee44c134b82e5b30bcdef: block rewrite uses a matrix entry as equality, exponential product order, ambiguous det_smul. Join and two-stage contain sorryAx; do not import failed module. Scalar and endgame axiom probes alone are not whole-file acceptance.
4. RUN115 repaired weighted budget actually passed run 46183189242 (status 88dd9f20a137461e1ebe11d7aa49e842505bedb3; masks 9ba19d7925ec339750d6ab07914ff5df7d2cb442). Five-root scope only, not a replacement for the failed local lattice supplier. Editor signed eventual determinant bd985b4ff809bda75c5de0ef27d35b146d5bc5bc and character-box determinant-only branch 4a50baeebda8594b7a4e601eb1f3a5acbfd2bcbd are promising conditional C interfaces, but uncompiled; do not conflate the signed costs with nonnegative weighted aggregation. No native scalar cap or common-family existence established.
5. Lowest-resistance next integration task is the exact RUN113 block-join diagnostic; it is independent of the missing RUN112 scalar cap. Check for peer repair first; use Sum.elim cases and Matrix.fromBlocks_apply_* instead of rewriting a matrix entry, commute the two exponential factors, qualify Matrix.det_smul if still necessary. Then use accepted RUN115 only after complete native replay and graph guards. No general O(N) claim. No cold build or changes to schedules.

RESUME HERE: inspect whether a peer has repaired RUN113 Data.urt_indexLe_join since the error receipt; otherwise prepare exact unchanged-statement repair for the three actual diagnostics above, and replay in the authenticated shared workspace. Keep RUN109/111 graphs, both signed heights and all A1–C3 human gaps. No native rh_scan/prune/reduce/auto/frontier executed this turn. HANDOFF integration / character boxes / audit.
