# RUN120 — Jacobi shared clause gate (30 November 2026)

Status: source-matched dependency audit; NO positive-net native candidate. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Manager 05:12 board 809edd0c1fa20f4426e7d9934766a050263e61b0; latest ledger c895b7643669fe502ce4409481f8498f1881746a, spine fe0fb7f260bb4f02d7a7ef955d264b68744a672d. Preserve native RUN109/RUN119/RUN132.

Inputs: compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. GaussSums.lean blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf, lines 96–138; ComponentBound.lean blob 61d0f229eda03e81c8d89372f05f7444ca45b09b, lines 64–186, 367–378, 438–449; OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195 lines 63–134. All read directly. RUN119 oddsha.json blob d65d579337a1d7960ac1615e68c0152bb5052970, artifact 15323328748, raw SHA256 a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff: reused named-edge projection, not newly streamed. RUN132 actual job list 46292558378 returned pick/run/record all completed success (run job 141439291679). No new Lean replay.

Read peer URT RUN147 d0c6d44983e17da485726eae93ab32a85046c008 (NO CANDIDATE for character assembly), math RUN150 91b1b2006959c6df79a9a97604a37cc96053cb2a (three Jacobi outputs used locally), finite-prime 955544d60e96b83bf17f4e649fb983239419804d (detector induction), acceleration RUN144 2a606dc14c4eecebfb10a1fe1fec4d492125f29e (already ran selected-graph deletion simulation; do not repeat). Ledger corrects odd-only hPhi; no division by 2 or phi(N).

## New source-matched reconciliation at actual shared supplier

Jacobi family has two direct VALUE callers in RUN119 projection, both mask 51 = roots 0,1,4,5 including accepted RUN132. Translator's three-output restriction is valid only for annihilator context (same original P,D,a,t,r,nu, odd character, local component and coefficient guards). To assess joint weakening inspect the *other* caller, exists_kolyvagin_cocycles, which feeds the detector at 438.

| Output of GaussSums 96–101 | Annihilator 372–378 | Derivative 64–186 |
|---|---|---|
| Davenport–Hasse torsion distribution | not needed locally | D at 114–120 and 178–186 |
| Equivariance | hJ.2.1 at 375,377 | T at 91,124,147,172 |
| Off-prime unit | used in local Artin alternative | V at 154,167,171 |
| floorDiff order | used in Artin sum | Q at 142 |
| Complex absolute value 1 | not exported to caller argument | discarded in 89 by underscore |
| Principal-unit shift | not needed locally | W at 170 |

Consequently the caller-level union is five outputs, not three. The sole output discarded by both is complex norm, but distribution itself is proved using isOfFinOrder_of_norm_eq_one at GaussSums 134–138. Erasing the exported norm clause alone does not remove that mathematics from the current proof. Retain the six-clause supplier and its proof until a genuinely shorter verified replacement for both callers exists. Do not infer unused kernel declarations from destructuring or conflate derivative twist e+1 and original component twist e; retain M=N*l^n and the variable enlarged M for auxiliary primes, p congruence, local place and coprimality guards. This is a source-level clause-use audit, not a proof of minimality or a fresh elaborated projection of each clause.

Adaptive search: first test the locally weaker three-output interface; backtrack on derivative D and W obligations. Merge common equivariance/unit/order state; recompute union as five outputs. Test removal of sixth output; backtrack on the norm-to-torsion proof, hence no positive-net candidate. No new alternate wrapper or dispatch. This supplements RUN150 without replacing its derivation or detector induction.

## Actual executable checks

Executed JS against direct connector readbacks: 15 assertions passed, after correcting a first attempted D line anchor 115 to 114. Reproduce using JSON parsed oddsha.json and split source text on newline (1-based lines). Check three blob identities above, t=target with last tagged ID exists_jacobi_family, t.mask===51, two callers both mask 51 and role value_constants. Assert ComponentBound line 89 contains 'choose D T V Q _ W', lines 114,91,154,142,170,375,372 contain respectively '@D','@T','V h','Q h','W h','(hJ 1).2.1','exists_jacobi_family'. Assert GaussSums line 134 contains 'isOfFinOrder_of_norm_eq_one'. Encode outputs in table order as bits 0..5: annihilator 14, derivative 47; union 47, intersection 14; derivative includes bits 0 and 5. These last two assertions check the bookkeeping of the source reading, not mathematical proof validity. No native scanner/pruner execution; no general O(N) proof search claim.

**RESUME HERE:** manager/integration should reject the Jacobi three-clause native deletion route. At next cycle select only a new board-assigned root-reachable target or verify a literal positive-net patch if one exists; preserve original graph, hypotheses, and independent audit. For the deadline, report conditional draft exists; A1–C3 OPEN, D/E conditional, original Main/independent human reconstruction OPEN; no verified source reduction. No new proof or retirement claimed.
