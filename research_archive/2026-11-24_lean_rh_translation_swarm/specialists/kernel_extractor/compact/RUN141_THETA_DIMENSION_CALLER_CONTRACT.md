# RUN141 — exact theta dimension premise-to-caller contract
1 December 2026. Source-matched human integration contract, not a new native proof or net compression. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 02:12 board c2dcd607840e640e9e25053b457826189900a02c, spine b3d21acb331b95b8055fcc6a8531d4654271f5c0, prior RUN140 b930d1bea876e58c1326722d32b9847684147ee6, independently accepted orbit audit RUN171 8290b192be1f2bab2a898564a06811e62b285ac0. Current ledger editor 02:54 reports 12644 whitespace words, +411, not subtraction. Pinned sprint/lightning directives fetched (blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec, c894234c49cf82dac100631755fe71fc01127a7b); five checkpoints, swarm/queue/expansion and root AGENTS fetched. Manager assigned caller-contract gate, not another graph scan or alternative analytic proof. No accepted replacement of the dimension theorem available in intake.

## Shared exact boundary

ThetaDimension.lean:148–197 assumes finite complex space V, full-rank lattice L, Appell–Humbert data (B, chi), positive Riemann form. Set H=B.thetaSpace chi, G=Ldual/L, n=|G|, d=dim_C H. Preserve all three outputs: span_C{thetaShiftEnd(a)}=End_C(H), d²=n, d>0. Scope includes scaled positive forms, self-dual overlattices, and varying positive forms used by the reduction argument, not just one selected theta fibre. No assumption on principal polarization at the generic theorem.

The following is the precise finite-dimensional sufficiency bridge for any analytic multiplicity-one result, not an independent proof of the unpaid analytic premise. With the original lattice and positive form, G is finite nonempty (full rank, nondegenerate dual, L contained in dual); its commutator pairing is perfect by the dual-family theorem. LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa:155–159,170–177,191–206 gives invertible projective translations U_a on H, scalar nonzero on replacing a by a+l, l in L. If H != 0 and the analytic upper bound d²<=n holds with H finite-dimensional, then no separate invocation of Schur or irreducibility is required: conjugation by U_b multiplies U_a by a distinct character of G for each a in G (up to a fixed inverse convention). Average these conjugations against the inverse character of a to isolate its coefficient in any linear dependence. Each U_a is invertible and nonzero on H; hence the n representatives are linearly independent in End(H), giving n<=d². Equality makes these representatives a basis; all three original outputs follow. This is the finite character-projector version of the source eigenspace argument. Alternatively, a rigorously matched classical dimension formula d²=n alone implies d>0 and finite-dimensionality in the Lean finrank convention because n>0, after which the same independence gives the required span. Do not confuse an asserted dimension of a different theta space with this premise.

Negative routes: (i) perfect commutator plus H!=0 alone supplies only the lower bound; two copies preserve commutator but have dimension squared 4n; (ii) irreducibility via the downstream Schur theorem is circular since that theorem calls the exact span conjunct; (iii) proving the orbit biconditional with a fixed common scalar does not replace the generic theta dimension theorem. Merge at the analytic upper bound with full original context. Retain native quotient-mean injectivity, analytic bounded exponential and dual-family coefficient vanishing unless replaced by an independently accepted proof. In particular, an injection H→C^G is not enough: source bounds arbitrary independent families by constructing H^k→C^G, and the finiteness/upper-bound argument is for k=d after finiteness is established.

## Actual caller coverage

Reused RUN140 authenticated literal original root membership (artifact 15389471717; both RH and GRH root mask 3 for every row). No graph rescan. All ten kernel consumers matched to source declarations/anchors below, including the two generated proof nodes matched to their enclosing source declarations. Executed six exact blob comparisons and ten declaration-plus-usage anchor checks, all passed; not a Lean run.

| Kernel consumer (short names, full names in RUN140) | Pinned file:call line | Receiver |
|---|---|---|
| IsAppellHumbert.thetaSpace_le_of_thetaShift_mem | ThetaDimension:206 | span, arbitrary nonzero f and arbitrary containing submodule |
| IsAppellHumbert.schur_lemma | ThetaDimension:214 | span, arbitrary commuting endomorphism |
| IsAppellHumbert.exists_theta_ne_zero._proof_1_8 | ThetaDimension:217 | positive dimension, nonzero theta |
| IsAppellHumbert.exists_nsmul_mem_of_mem_dualLattice | ThetaDimension:220 | index nonzero via dimension square and positivity, uniform N for all dual vectors |
| IsAppellHumbert.sum_shift_mul_shift | ThetaOrthogonality:214 | dimension square and positivity, plus span indirectly through Schur; arbitrary finite translation-permutable family |
| IsAppellHumbert.exists_proportional_orbit_lattice | ThetaOrthogonality:234 | index nonzero via dimension square and positivity; Schur sum indirect; all stable valuation submodules and one scalar before M |
| IsAppellHumbert.finrank_thetaSpace_nsmul | SigmaFunction:99 | dimension square under m!=0, scaled rank-two CM lattice; subsequent index calculation retained |
| PeriodMap.exists_thetaSpace_lagrangian_le_span._proof_1 | ThetaTorus:213 | dimension square for self-annihilating Lagrangian overlattice; index one via separate dual-lattice inclusions |
| ThetaTorus.isCutOutAt_reduction | RiemannRelation:161 | dimension square for R _ with its own IsPosRiemann; retains reduction-rank and overlattice calculation |
| IsHermitianAction.eventually_hasShiftBound | PeakContraction:181 | positive dimension for doubled form (A.nsmul 2), subsequent evaluation-span/shift argument retained |

Source blobs under grh-compact/src (all direct fetched at pin):
- Lib/Shimura/ComplexTheta/ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e
- Lib/Shimura/GoodReduction/ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028
- Lib/CM/Sigma/SigmaFunction.lean 08de17d5fa2f0e4c4cbc61c22d99a85ec367294e
- Lib/Shimura/ThetaModuli/ThetaTorus.lean 27aa9578fb986f3273d9ef98111a211bbc231656
- Lib/Shimura/ThetaNormality/RiemannRelation.lean 37fdb825dc9315adc224ca4bda0deac6cf128eb9
- Lib/Shimura/GoodReduction/PeakContraction.lean 8521ba62827fb8eafb7a0a97a6ca95e729e426cb

Reproduce the source check by fetching each blob at compact pin, comparing SHA, finding the enclosing lemma/def named in the table (remove namespace and generated proof suffix) and checking its given call line contains finrank_sq_eq_relIndex. For the PeriodMap and generated existence entries check the enclosing source body, not a separately named Lean declaration. RUN140 is the independent kernel-name and root-membership evidence; lexical checks are not a new dependency export.

## Decision and handoff

Actual Actions jobs API read for historical RUN109 46167991747: pick, run(rh-compact-urt-native-endpoint-join-20261128), record all completed success; no fresh proof execution. No native rh_scan/prune/reduce/auto/frontier, no CI dispatch, no new axiom receipt; unchanged source graph and original endpoint retained. No net verified subtraction (matched 76144 vs original 76149); A1–C3 open, D/E conditional. No general O(N) claim.

RESUME HERE / HANDOFF manager, integration, translator: evaluate the first independently audited analytic upper-bound candidate against the generic H^k injection or an equivalent finite-dimensional d²<=|G| proof, then apply the above character-independence bridge once, at the original three-output interface. Preserve all ten receivers and RUN139's independent deformation path. No further scan of unchanged theta incidence or speculative cuts. If no such candidate exists, retain the exact original proof and report the unpaid analytic premise, not another standalone variant.
